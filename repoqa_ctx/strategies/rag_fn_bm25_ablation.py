"""Ablation of rag_fn_bm25_plus: switch off one of its two differences from rag_fn_bm25.

functions_only=True, stopwords=True   identical ranking to rag_fn_bm25_plus
functions_only=False                  candidates = every non-empty non-header unit (rag_fn_bm25)
stopwords=False                       no stop set on query and units (rag_fn_bm25)
Both False gives the rag_fn_bm25 ranking. A separate module so that the identity (and the
finished lab runs) of rag_fn_bm25 and rag_fn_bm25_plus stay unchanged.
"""

from repoqa_ctx.bm25 import ENGLISH_STOP_WORDS, bm25_scores, rank, tokenize
from repoqa_ctx.codeparse import split_window
from repoqa_ctx.strategies.base import StrategyInput, StrategyOutput, merge_params
from repoqa_ctx.strategies.common import greedy_select

NEEDS_BUDGET = True
DEFAULT_PARAMS = {"functions_only": True, "stopwords": True, "k1": 1.5, "b": 0.75}


def build_context(inp: StrategyInput, llm=None) -> StrategyOutput:
    params = merge_params(DEFAULT_PARAMS, inp.params)
    units = split_window(inp.code_context, inp.language)
    if params["functions_only"]:
        cands = [i for i, u in enumerate(units) if u.kind == "function"]
    else:
        cands = [i for i, u in enumerate(units) if u.kind != "header" and u.text.strip()]
    stop = ENGLISH_STOP_WORDS if params["stopwords"] else None
    scores = bm25_scores(
        tokenize(inp.description, stop),
        [tokenize(units[i].text, stop) for i in cands],
        k1=params["k1"],
        b=params["b"],
    )
    ranked = [cands[j] for j in rank(scores)]
    context, selected = greedy_select(units, ranked, inp.budget)
    return StrategyOutput(
        code_context=context,
        meta={"n_candidates": len(cands), "n_selected": len(selected)},
    )
