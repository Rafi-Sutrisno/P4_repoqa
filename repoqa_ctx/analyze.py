"""Per-task analysis of finished runs: paired tests and lexical-overlap groups.

    python -m repoqa_ctx.analyze results/ctx --out reports/<date>_lab

Writes into --out:
  per_task.csv   one row per task: uid, split, language, repo, overlap, overlap group, and
                 one 0/1 column per run (pass at threshold 0.8, ignore_comments=True)
  analysis.md    paired comparisons (exact McNemar, Holm, bootstrap CI) and pass@1 per
                 overlap group

Pass/fail per task comes from the original repoqa.compute_score (same call as summarize.py),
so the numbers match summary.md. Needle text is used here for evaluation only, never by a
strategy.

Lexical overlap of a task = share of distinct description terms that also occur in the needle
function. Terms come from repoqa_ctx.bm25.tokenize (camelCase/snake_case split, lowercase,
length > 1) minus the Lucene English stop set. Groups are terciles of the overlap over all
600 tasks (low / medium / high).
"""

import argparse
import csv
import io
import math
import os
from contextlib import redirect_stdout
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np

from repoqa.compute_score import compute_score
from repoqa_ctx.bm25 import ENGLISH_STOP_WORDS, tokenize
from repoqa_ctx.lab import CATALOG, NO_BUDGET
from repoqa_ctx.strategies import get_strategy
from repoqa_ctx.strategies.base import merge_params
from repoqa_ctx.summarize import load_runs
from repoqa_ctx.tasks import gold_functions, load_dataset

THRESHOLD = 0.8
GROUPS = ("low", "medium", "high")
BOOTSTRAP = 10000
SEED = 0


# --- statistics ----------------------------------------------------------------------------


def mcnemar_exact(b: int, c: int) -> float:
    """Two-sided exact McNemar p-value: binomial test of b vs c discordant pairs, p = 0.5."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2**n
    return min(1.0, 2 * tail)


def holm(pvalues: Sequence[float]) -> List[float]:
    """Holm-Bonferroni adjusted p-values, in the input order."""
    m = len(pvalues)
    order = sorted(range(m), key=lambda i: pvalues[i])
    adjusted, running = [0.0] * m, 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * pvalues[i]))
        adjusted[i] = running
    return adjusted


def bootstrap_ci(diff: np.ndarray, n: int = BOOTSTRAP, seed: int = SEED) -> Tuple[float, float]:
    """95% percentile CI of the mean paired difference (resampling tasks)."""
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(diff), size=(n, len(diff)))
    means = diff[idx].mean(axis=1)
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def paired(a: Dict[str, int], b: Dict[str, int], uids: Sequence[str]) -> Optional[Dict]:
    """Compare run a with run b on the tasks both have; a - b in percentage points."""
    common = [u for u in uids if u in a and u in b]
    if not common:
        return None
    x = np.array([a[u] for u in common], dtype=float)
    y = np.array([b[u] for u in common], dtype=float)
    only_a = int(((x == 1) & (y == 0)).sum())
    only_b = int(((x == 0) & (y == 1)).sum())
    lo, hi = bootstrap_ci(x - y)
    return {
        "n": len(common),
        "a": 100 * x.mean(),
        "b": 100 * y.mean(),
        "delta": 100 * (x.mean() - y.mean()),
        "ci": (100 * lo, 100 * hi),
        "only_a": only_a,
        "only_b": only_b,
        "p": mcnemar_exact(only_a, only_b),
    }


# --- overlap -------------------------------------------------------------------------------


def lexical_overlap(description: str, needle: str) -> float:
    query = set(tokenize(description, ENGLISH_STOP_WORDS))
    if not query:
        return 0.0
    return len(query & set(tokenize(needle))) / len(query)


def tercile_groups(values: Dict[str, float]) -> Tuple[Dict[str, str], Tuple[float, float]]:
    arr = np.array(list(values.values()))
    q1, q2 = (float(q) for q in np.quantile(arr, [1 / 3, 2 / 3]))
    group = {u: "low" if v <= q1 else ("medium" if v <= q2 else "high") for u, v in values.items()}
    return group, (q1, q2)


# --- runs ----------------------------------------------------------------------------------


def run_label(ident: Dict) -> str:
    """lab.toml name of the run (e.g. S1@2048); falls back to strategy + params."""
    strategy, params, budget = ident["strategy"], ident["params"], ident["budget"]
    name = None
    for catalog_name, (cat_strategy, args) in CATALOG.items():
        if cat_strategy != strategy:
            continue
        if merge_params(get_strategy(strategy).DEFAULT_PARAMS, args) == params:
            name = catalog_name
            break
    if name is None:
        extra = " ".join(f"{k}={v}" for k, v in sorted(params.items()))
        name = f"{strategy}[{extra}]"
    return name if budget is None else f"{name}@{budget}"


def per_task_pass(model: str, dataset: Dict, records: List[Dict]) -> Dict[str, int]:
    """uid -> 1/0 with the original scorer (ignore_comments=True, threshold 0.8)."""
    with redirect_stdout(io.StringIO()):
        out = compute_score(model, dataset, records, True)[model]["results"]
    passed = {}
    for lang, results in out.items():
        lang_records = [r for r in records if r["language"] == lang]
        assert len(lang_records) == len(results)
        for rec, res in zip(lang_records, results):
            assert rec["name"] == res["name"] and rec["repo"] == res["repo"]
            passed[rec["uid"]] = int(res["is_best_similar"] and res["best_similar_score"] >= THRESHOLD)
    return passed


def collect(root: str) -> Tuple[Dict[str, Dict[str, int]], Dict[str, Dict], Dict]:
    """Finished, non-dry runs -> ({label: {uid: pass}}, {uid: task info}, dataset)."""
    runs = [r for r in load_runs(root) if r["complete"] and not r["cfg"]["identity"]["dry_run"]]
    models = sorted({r["cfg"]["identity"]["model"] for r in runs})
    # A run on all tasks supersedes an earlier --limit run with the same label (e.g. a 120-task
    # budget sweep later redone on all 600); identical task counts are still an error.
    runs.sort(key=lambda r: len(r["records"]), reverse=True)
    datasets, results, tasks, sizes = {}, {}, {}, {}
    for run in runs:
        ident = run["cfg"]["identity"]
        path = ident["dataset_path"]
        if path not in datasets:
            datasets[path] = load_dataset(path)
        label = run_label(ident)
        if len(models) > 1:
            label = f"{ident['model']}/{label}"
        if label in results:
            if sizes[label] == len(run["records"]):
                raise SystemExit(f"two finished runs with the same label {label}; keep one in {root}")
            print(f"{label}: using the {sizes[label]}-task run, skipping a {len(run['records'])}-task run")
            continue
        sizes[label] = len(run["records"])
        results[label] = per_task_pass(ident["model"], datasets[path], run["records"])
        for rec in run["records"]:
            tasks.setdefault(
                rec["uid"],
                {"split": rec["split"], "language": rec["language"], "repo": rec["repo"],
                 "description": rec["description"], "dataset_path": path},
            )  # fmt: skip
    return results, tasks, datasets


# --- report --------------------------------------------------------------------------------


def _budget(label: str) -> Optional[int]:
    return int(label.rsplit("@", 1)[1]) if "@" in label else None


def _base(label: str) -> str:
    return label.rsplit("@", 1)[0]


def comparison_table(results, uids, reference: str, others: List[str]) -> List[str]:
    rows = []
    for other in others:
        stats = paired(results[other], results[reference], uids)
        if stats:
            rows.append((other, stats))
    adjusted = holm([s["p"] for _, s in rows])
    lines = [
        f"| run | n | run pass@1 | {reference} pass@1 | delta (pp) | 95% CI | only run | "
        f"only ref | p (McNemar) | p (Holm) |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for (other, s), p_holm in zip(rows, adjusted):
        lines.append(
            f"| {other} | {s['n']} | {s['a']:.1f}% | {s['b']:.1f}% | {s['delta']:+.1f} | "
            f"[{s['ci'][0]:+.1f}, {s['ci'][1]:+.1f}] | {s['only_a']} | {s['only_b']} | "
            f"{s['p']:.3g} | {p_holm:.3g} |"
        )
    return lines


def group_table(results, uids, group: Dict[str, str], labels: List[str]) -> List[str]:
    counts = {g: sum(1 for u in uids if group[u] == g) for g in GROUPS}
    lines = [
        "| run | " + " | ".join(f"{g} (n={counts[g]})" for g in GROUPS) + " | high - low |",
        "|---|" + "---|" * (len(GROUPS) + 1),
    ]
    for label in labels:
        cells = []
        for g in GROUPS:
            vals = [results[label][u] for u in uids if group[u] == g and u in results[label]]
            cells.append(100 * sum(vals) / len(vals) if vals else None)
        text = [f"{c:.1f}%" if c is not None else "-" for c in cells]
        gap = f"{cells[-1] - cells[0]:+.1f}" if None not in (cells[0], cells[-1]) else "-"
        lines.append(f"| {label} | " + " | ".join(text) + f" | {gap} |")
    return lines


def write_report(results, tasks, datasets, out: str) -> None:
    gold = {}
    for path in {t["dataset_path"] for t in tasks.values()}:
        gold.update(gold_functions(datasets[path]))
    overlap = {u: lexical_overlap(t["description"], gold[u]) for u, t in tasks.items()}
    group, (q1, q2) = tercile_groups(overlap)
    labels = sorted(results)

    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "per_task.csv"), "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["uid", "split", "language", "repo", "overlap", "overlap_group"] + labels)
        for uid in sorted(tasks, key=lambda u: (tasks[u]["language"], tasks[u]["repo"], u)):
            t = tasks[uid]
            row = [uid, t["split"], t["language"], t["repo"], f"{overlap[uid]:.4f}", group[uid]]
            writer.writerow(row + [results[label].get(uid, "") for label in labels])

    md = [
        "# Per-task analysis",
        "",
        "Generated by `python -m repoqa_ctx.analyze`. Pass = threshold 0.8, ignore_comments=True "
        "(same as `pass@1` in summary.md). Paired tests use only the tasks both runs have.",
        "",
        "- delta = run minus reference, in percentage points; 95% CI = paired bootstrap over "
        f"tasks ({BOOTSTRAP} resamples, seed {SEED}).",
        "- only run / only ref = discordant tasks; p = exact two-sided McNemar; Holm = corrected "
        "within each table.",
        f"- Overlap groups: terciles over all {len(overlap)} tasks, cut points "
        f"{q1:.3f} and {q2:.3f} (share of description terms found in the needle).",
        "",
    ]
    for split in ("test", "all"):
        uids = [u for u in tasks if split == "all" or tasks[u]["split"] == split]
        md += [f"## Split: {split}", ""]
        for budget in sorted({_budget(l) for l in labels if _budget(l)}):
            same = [l for l in labels if _budget(l) == budget]
            free = [l for l in labels if _budget(l) is None and _base(l) not in ("no_context",)]
            ref = next((l for l in same if _base(l).endswith("S1")), None)
            if ref:
                others = [l for l in same + free if l != ref]
                md += [f"### Against {ref}", ""] + comparison_table(results, uids, ref, others) + [""]
        full = next((l for l in labels if _base(l).endswith("full")), None)
        if full:
            others = [l for l in labels if l != full and not _base(l).endswith("no_context")]
            md += [f"### Against {full}", ""] + comparison_table(results, uids, full, others) + [""]
        md += ["### pass@1 per overlap group", ""] + group_table(results, uids, group, labels) + [""]
        md += ["### Mean overlap per language", "", "| language | n | mean overlap |", "|---|---|---|"]
        for lang in sorted({tasks[u]["language"] for u in uids}):
            vals = [overlap[u] for u in uids if tasks[u]["language"] == lang]
            md.append(f"| {lang} | {len(vals)} | {sum(vals) / len(vals):.3f} |")
        md.append("")
    with open(os.path.join(out, "analysis.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("root", nargs="?", default=os.path.join("results", "ctx"))
    p.add_argument("--out", required=True, help="report folder, e.g. reports/<date>_lab")
    args = p.parse_args()
    results, tasks, datasets = collect(args.root)
    if not results:
        raise SystemExit(f"no finished runs in {args.root}")
    write_report(results, tasks, datasets, args.out)
    print(f"{len(results)} runs, {len(tasks)} tasks -> {args.out}/per_task.csv, analysis.md")


if __name__ == "__main__":
    main()
