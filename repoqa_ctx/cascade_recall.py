"""Feasibility of a BM25 -> LM cascade: does the needle survive a BM25 pre-filter?

    python -m repoqa_ctx.cascade_recall --out reports/<date>_cascade_recall.md

For every task: function units (tree-sitter, as all strategies), BM25+ ranking (exactly
rag_fn_bm25_plus.rank_functions), rank of the unit that contains the needle. Reports recall@N
(needle among the top N BM25 units) and the share of unit tokens the LM scorer would still
read (top N units / all function units, CodeLlama tokens as a proxy for scorer cost), per
split and per lexical-overlap group. Candidate pools by token size are reported too.

Needle text is used for evaluation only (which unit is the needle), never for ranking.
No LLM, no GPU.
"""

import argparse
import os
from statistics import mean, median
from typing import Dict, List

from repoqa_ctx.analyze import GROUPS, lexical_overlap, tercile_groups
from repoqa_ctx.codeparse import split_window
from repoqa_ctx.strategies.rag_fn_bm25_plus import DEFAULT_PARAMS, rank_functions
from repoqa_ctx.tasks import build_tasks, gold_functions, load_dataset, load_split, split_of
from repoqa_ctx.tokens import count_tokens

TOP_N = [5, 10, 20, 30, 40, 60]
POOL_TOKENS = [4096, 6144, 8192]  # candidate pool = BM25 order until this many unit tokens


def _strip(text: str) -> str:
    return "".join(text.split())


def task_row(task: Dict, gold: str) -> Dict:
    units = split_window(task["code_context"], task["language"])
    cands, ranked = rank_functions(task["description"], units, DEFAULT_PARAMS["k1"], DEFAULT_PARAMS["b"])
    needle = _strip(gold)
    pos = next((r for r, i in enumerate(ranked, 1) if needle in _strip(units[i].text)), None)
    tokens = [count_tokens(units[i].text) for i in ranked]
    return {"n_functions": len(cands), "rank": pos, "tokens": tokens}


def recall_table(rows: List[Dict], label: str) -> List[str]:
    total = [sum(r["tokens"]) for r in rows]
    lines = [
        f"### {label} (n = {len(rows)})",
        "",
        "| saringan | recall needle | token yang dibaca penilai LM | fungsi yang dinilai |",
        "|---|---|---|---|",
        f"| tanpa saringan (= LM_only) | {pct(sum(r['rank'] is not None for r in rows), len(rows))} | "
        f"100% | {mean(r['n_functions'] for r in rows):.0f} |",
    ]
    for n in TOP_N:
        hit = sum(1 for r in rows if r["rank"] is not None and r["rank"] <= n)
        share = mean(sum(r["tokens"][:n]) / t for r, t in zip(rows, total) if t)
        kept = mean(min(n, r["n_functions"]) for r in rows)
        lines.append(f"| top-{n} | {pct(hit, len(rows))} | {100 * share:.0f}% | {kept:.0f} |")
    for budget in POOL_TOKENS:
        hit, shares, kept = 0, [], []
        for r, t in zip(rows, total):
            used, k = 0, 0
            for tok in r["tokens"]:
                if used + tok > budget and k > 0:
                    break
                used, k = used + tok, k + 1
            hit += r["rank"] is not None and r["rank"] <= k
            shares.append(used / t if t else 1.0)
            kept.append(k)
        lines.append(
            f"| pool {budget} token | {pct(hit, len(rows))} | {100 * mean(shares):.0f}% | {mean(kept):.0f} |"
        )
    return lines + [""]


def pct(a: int, b: int) -> str:
    return f"{100 * a / b:.1f}%" if b else "-"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True)
    p.add_argument("--limit", type=int)
    args = p.parse_args()

    dataset = load_dataset()
    tasks = build_tasks(dataset, 16 * 1024, None, args.limit)
    gold = gold_functions(dataset)
    split = load_split()
    rows = {}
    for k, task in enumerate(tasks, 1):
        rows[task["uid"]] = {**task_row(task, gold[task["uid"]]), "split": split_of(task, split)}
        if k % 100 == 0:
            print(f"{k}/{len(tasks)}")
    overlap = {t["uid"]: lexical_overlap(t["description"], gold[t["uid"]]) for t in tasks}
    group = tercile_groups(overlap)[0]

    ranks = [r["rank"] for r in rows.values() if r["rank"] is not None]
    missing = sum(r["rank"] is None for r in rows.values())
    md = [
        "# Kelayakan kaskade BM25 → penilai LM",
        "",
        "Dibuat oleh `python -m repoqa_ctx.cascade_recall` (laptop, tanpa LLM/GPU). Untuk tiap tugas: "
        "unit fungsi AST, peringkat BM25+ (sama persis dengan `rag_fn_bm25_plus`), lalu peringkat "
        "unit yang memuat needle. Teks needle hanya dipakai untuk evaluasi.",
        "",
        "- **recall needle** = needle ada di kandidat yang lolos saringan (syarat agar penilai LM bisa "
        "memilihnya).",
        "- **token yang dibaca penilai LM** = token unit kandidat / token semua unit fungsi (tokenizer "
        "CodeLlama sebagai pendekatan biaya penilai).",
        "- **pool N token** = kandidat diambil menurut urutan BM25 sampai N token unit.",
        "",
        f"Peringkat needle di BM25: median {median(ranks):.0f}, rata-rata {mean(ranks):.1f}, "
        f"maksimum {max(ranks)}. Needle tidak ditemukan sebagai satu unit utuh: {missing} tugas.",
        "",
    ]
    md += recall_table(list(rows.values()), "Semua tugas")
    for s in ("dev", "test"):
        md += recall_table([r for r in rows.values() if r["split"] == s], f"Split {s}")
    for g in GROUPS:
        md += recall_table([r for u, r in rows.items() if group[u] == g], f"Tumpang-tindih kata: {g}")
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    print(f"-> {args.out}")


if __name__ == "__main__":
    main()
