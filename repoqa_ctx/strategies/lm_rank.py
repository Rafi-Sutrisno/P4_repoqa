"""LM-only ranking (ablation of hlcs): function units ranked by an LM relevance score, whole
units packed within the budget in that order, rendered in original order.

LM score of a unit u for query q = PPL(q) - PPL(q | u): how much u lowers a small code LM's
perplexity of the description. Computed with the official LongCodeZip
CodeCompressor.get_condition_ppl(u, q, condition_in_question="prefix") (the AMI score of
LongCodeZip, docs/DECISIONS.md T7), but on our tree-sitter function units instead of
LongCodeZip's regex chunks, so that it ranks the same units as BM25.

Scores are computed once per task by the compress stage (python -m repoqa_ctx.compress
--strategy lm_rank, .venv-compress, budget-free cache) and read here.
"""

import hashlib
from typing import Dict, List, Tuple

from repoqa_ctx import compress_cache
from repoqa_ctx.codeparse import Unit, split_window
from repoqa_ctx.strategies.base import StrategyInput, StrategyOutput, merge_params
from repoqa_ctx.strategies.common import greedy_select

NEEDS_BUDGET = True
COMPRESS_BUDGET_FREE = True  # one score file per compressor model, shared by all budgets
DEFAULT_PARAMS = {"compressor_model": "Qwen/Qwen2.5-Coder-1.5B-Instruct"}

_loaded: Dict[str, Dict[str, Dict]] = {}


def function_units(units: List[Unit]) -> List[int]:
    return [i for i, u in enumerate(units) if u.kind == "function"]


def units_digest(units: List[Unit]) -> str:
    """Fingerprint of the function units, to check both venvs split the window alike."""
    blob = "\x00".join(units[i].text for i in function_units(units))
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()[:16]


def load_scores(inp: StrategyInput, units: List[Unit], model: str) -> Tuple[Dict[int, float], Dict]:
    """unit index -> LM score from the compress cache, and the cost record of that task."""
    params = {"compressor_model": model}
    path = compress_cache.cache_path("lm_rank", params, None)
    entries = _loaded.get(path)
    if entries is None or inp.uid not in entries:
        entries = _loaded[path] = compress_cache.load("lm_rank", params, None)
    entry = entries.get(inp.uid)
    if entry is None:
        raise RuntimeError(
            f"no LM scores for task {inp.uid} in {path}; run the compress stage first: "
            "python -m repoqa_ctx.compress --strategy lm_rank"
        )
    meta = entry["meta"]
    if meta["units_digest"] != units_digest(units):
        raise RuntimeError(f"LM scores for {inp.uid} were computed on different units")
    cost = {
        "model": entry["compressor_model"],
        "device": entry.get("device"),
        "compress_s": entry["compress_s"],
        "compress_tokens": entry["compress_tokens"],
    }
    return {int(i): float(s) for i, s in meta["scores"]}, cost


def rank_by_lm(scores: Dict[int, float]) -> List[int]:
    """Higher score first; ties keep the original order (as the official sort)."""
    return sorted(scores, key=lambda i: (-scores[i], i))


def build_context(inp: StrategyInput, llm=None) -> StrategyOutput:
    params = merge_params(DEFAULT_PARAMS, inp.params)
    units = split_window(inp.code_context, inp.language)
    scores, cost = load_scores(inp, units, params["compressor_model"])
    context, selected = greedy_select(units, rank_by_lm(scores), inp.budget)
    return StrategyOutput(
        code_context=context,
        meta={"n_functions": len(scores), "n_selected": len(selected), "compress": cost},
    )
