"""HLCS, hybrid lexical-LM context selection (working name; docs/pribadi/USULAN.md).

Two scorer families rank the same function units:
  lexical  BM25 with the stop set (= rag_fn_bm25_plus)
  LM       PPL(q) - PPL(q | u), precomputed by the compress stage (= lm_rank)
The two rankings are merged into one order, whole units are taken in that order while they
fit the budget, and rendered in original order.

mode="union":        weighted round robin, `ratio` = [lexical, LM] units per turn
                     ([1, 1] = alternate; no tuned parameter); duplicates skipped
mode="intersection": units ranked well by both first: sort by max(rank_lex, rank_lm), then by
                     the sum of both ranks, then by position
"""

from typing import List

from repoqa_ctx.codeparse import split_window
from repoqa_ctx.strategies import lm_rank, rag_fn_bm25_plus
from repoqa_ctx.strategies.base import StrategyInput, StrategyOutput, merge_params
from repoqa_ctx.strategies.common import greedy_select

NEEDS_BUDGET = True
DEFAULT_PARAMS = {
    "mode": "union",
    "ratio": [1, 1],
    "compressor_model": lm_rank.DEFAULT_PARAMS["compressor_model"],
    "k1": 1.5,
    "b": 0.75,
}


def round_robin(first: List[int], second: List[int], ratio: List[int]) -> List[int]:
    take_a, take_b = ratio
    if take_a < 0 or take_b < 0 or take_a + take_b == 0:
        raise ValueError(f"ratio needs two non-negative counts, not both 0: {ratio}")
    out, seen = [], set()
    pos = [0, 0]

    def take(k: int, ranking: List[int]) -> bool:
        while pos[k] < len(ranking) and ranking[pos[k]] in seen:
            pos[k] += 1
        if pos[k] == len(ranking):
            return False
        seen.add(ranking[pos[k]])
        out.append(ranking[pos[k]])
        return True

    while True:
        added = [take(0, first) for _ in range(take_a)] + [take(1, second) for _ in range(take_b)]
        if not any(added):
            break
    for u in first + second:  # a list with ratio 0 still fills what is left
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def intersection_first(first: List[int], second: List[int]) -> List[int]:
    pos_a = {u: r for r, u in enumerate(first)}
    pos_b = {u: r for r, u in enumerate(second)}
    worst = len(first) + len(second)
    units = set(first) | set(second)

    def key(u):
        a, b = pos_a.get(u, worst), pos_b.get(u, worst)
        return (max(a, b), a + b, u)

    return sorted(units, key=key)


def merge(lexical: List[int], lm: List[int], params) -> List[int]:
    if params["mode"] == "union":
        return round_robin(lexical, lm, params["ratio"])
    if params["mode"] == "intersection":
        return intersection_first(lexical, lm)
    raise ValueError(f"mode must be union or intersection, got {params['mode']!r}")


def build_context(inp: StrategyInput, llm=None) -> StrategyOutput:
    params = merge_params(DEFAULT_PARAMS, inp.params)
    units = split_window(inp.code_context, inp.language)
    _, lexical = rag_fn_bm25_plus.rank_functions(inp.description, units, params["k1"], params["b"])
    scores, cost = lm_rank.load_scores(inp, units, params["compressor_model"])
    order = merge(lexical, lm_rank.rank_by_lm(scores), params)
    context, selected = greedy_select(units, order, inp.budget)
    top_lex = set(lexical[:3])
    return StrategyOutput(
        code_context=context,
        meta={
            "n_functions": len(lexical),
            "n_selected": len(selected),
            "mode": params["mode"],
            "top3_agree": len(top_lex & set(lm_rank.rank_by_lm(scores)[:3])),
            "compress": cost,
        },
    )
