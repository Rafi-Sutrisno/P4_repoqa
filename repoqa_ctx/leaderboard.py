"""Leaderboard of the paper line-up (baseline / competitor / proposal / ablation), interim-safe.

    python -m repoqa_ctx.leaderboard results/ctx --out reports/<date>_interim

Read-only on results/: safe to run while `python lab.py run` is still going. Finished runs are
compared on the tasks they all share (per budget); unfinished runs get their own table where
each is compared with B5 and full on exactly the tasks it has done so far.

Writes <out>/leaderboard.md with, per budget (2048 first):
  ranking       pass@1 (BLEU >= 0.8, ignore_comments=True), McNemar vs B5 and vs full (Holm)
  thresholds    pass@1 at BLEU 0.5 ... 1.0 and the mean over 0.0 ... 1.0 (area under the curve)
  languages     pass@1 per language and the number of languages where the run is best
  overlap       pass@1 per lexical-overlap group (low / medium / high) and the worst group
  cost          answer input tokens, extra LLM tokens, compressor tokens, seconds per task
  ranks         rank per metric and the mean rank

Pass/fail and similarity per task come from the original repoqa.compute_score, as in
summarize.py and analyze.py, so the numbers match summary.md for finished runs.
"""

import argparse
import io
import os
from contextlib import redirect_stdout
from statistics import mean
from typing import Dict, List, Optional

from repoqa.compute_score import THRESHOLDS, compute_score
from repoqa_ctx.analyze import GROUPS, holm, lexical_overlap, paired, run_label, tercile_groups
from repoqa_ctx.summarize import INDEX_STAGE, load_runs
from repoqa_ctx.tasks import gold_functions, load_dataset

MAIN = 0.8
SHOWN_THRESHOLDS = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
B5, FULL, PROPOSAL = "rag_fn_bm25_plus", "full", "HLCS"

# Line-up of docs/pribadi/USULAN.md section 8. Anything else counts as "other" (shown with --all).
ROLES = {
    "baseline": ["full", "no_context", "random_line", "random_token", "rag_fn_bm25",
                 "rag_sw_bm25_256", "rag_sw_bm25_512", "llmlingua2", "llmlingua2_no_newline"],
    "competitor": ["longcodezip_1.5b", "longcodezip_0.5b", "longllmlingua", "rag_fn_unixcoder",
                   "rag_sw_unixcoder", "rag_paper_unixcoder", "rag_fn_bm25_plus"],
    "proposal": ["HLCS"],
    "ablation": ["LM_only", "LM_only_05b", "HLCS_intersection", "HLCS_3_1", "HLCS_1_3", "B5_no_stopwords",
                 "B5_all_chunks"],
}  # fmt: skip
ROLE_OF = {name: role for role, names in ROLES.items() for name in names}
ROLE_ORDER = ["proposal", "ablation", "competitor", "baseline", "other"]


def base(label: str) -> str:
    return label.rsplit("@", 1)[0]


def budget_of(label: str) -> Optional[int]:
    return int(label.rsplit("@", 1)[1]) if "@" in label else None


def role(label: str) -> str:
    return ROLE_OF.get(base(label), "other")


# --- per-task data -------------------------------------------------------------------------


def task_rows(model: str, dataset: Dict, records: List[Dict]) -> Dict[str, Dict]:
    """uid -> similarity (-1 if the closest function is not the needle), costs, language."""
    with redirect_stdout(io.StringIO()):
        out = compute_score(model, dataset, records, True)[model]["results"]
    rows = {}
    for lang, results in out.items():
        lang_records = [r for r in records if r["language"] == lang]
        assert len(lang_records) == len(results)
        for rec, res in zip(lang_records, results):
            assert rec["name"] == res["name"] and rec["repo"] == res["repo"]
            calls = rec.get("calls", [])
            meta = rec["ctx"]["meta"]
            compress = meta.get("compress", {})
            rows[rec["uid"]] = {
                "sim": res["best_similar_score"] if res["is_best_similar"] else -1.0,
                "language": rec["language"],
                "input_tokens": sum(c["prompt_tokens"] for c in calls if c["stage"] == "answer"),
                "extra_tokens": sum(
                    c["prompt_tokens"] + c["completion_tokens"]
                    for c in calls
                    if c["stage"] not in ("answer", INDEX_STAGE)
                ),
                "compress_tokens": compress.get("compress_tokens", 0),
                "seconds": rec["ctx"]["build_s"]
                + sum(c["latency_s"] for c in calls)
                + compress.get("compress_s", 0.0),
                "retained": int(rec["ctx"]["needle_retained"]),
            }
    return rows


def passes(rows: Dict[str, Dict], threshold: float = MAIN) -> Dict[str, int]:
    return {u: int(r["sim"] >= threshold) for u, r in rows.items()}


def collect(root: str, split: str, include_other: bool):
    """-> (finished {label: rows}, partial {label: rows}, task info)."""
    runs = [r for r in load_runs(root) if r["records"] and not r["cfg"]["identity"]["dry_run"]]
    runs.sort(key=lambda r: (r["complete"], len(r["records"])), reverse=True)
    datasets, finished, partial, tasks = {}, {}, {}, {}
    for run in runs:
        ident = run["cfg"]["identity"]
        label = run_label(ident)
        if role(label) == "other" and not include_other:
            continue
        # The larger finished run wins (600 over an older 120-task sweep); an unfinished rerun is
        # still shown when it already has more tasks than the finished run with that label.
        if run["complete"] and label in finished:
            continue
        if not run["complete"] and (
            label in partial or len(finished.get(label, {})) >= len(run["records"])
        ):
            continue
        path = ident["dataset_path"]
        if path not in datasets:
            datasets[path] = load_dataset(path)
        records = [r for r in run["records"] if split == "all" or r["split"] == split]
        if not records:
            continue
        rows = task_rows(ident["model"], datasets[path], records)
        (finished if run["complete"] else partial)[label] = rows
        for rec in run["records"]:  # all splits: overlap terciles as in analyze.py
            tasks.setdefault(rec["uid"], {"description": rec["description"],
                                          "language": rec["language"], "dataset_path": path})  # fmt: skip
    return finished, partial, tasks, datasets


def overlap_groups(tasks: Dict, datasets: Dict) -> Dict[str, str]:
    """Terciles of lexical overlap over the tasks seen (all 600 once `full` has finished)."""
    gold = {}
    for path in {t["dataset_path"] for t in tasks.values()}:
        gold.update(gold_functions(datasets[path]))
    overlap = {u: lexical_overlap(t["description"], gold[u]) for u, t in tasks.items()}
    return tercile_groups(overlap)[0]


# --- metrics -------------------------------------------------------------------------------


def pct(values: List[int]) -> Optional[float]:
    return 100 * sum(values) / len(values) if values else None


def metrics(rows: Dict[str, Dict], uids: List[str], group: Dict[str, str], langs: List[str]):
    sub = [rows[u] for u in uids]
    m = {f"pass@{t}": pct([int(r["sim"] >= t) for r in sub]) for t in THRESHOLDS}
    m["auc"] = mean(m[f"pass@{t}"] for t in THRESHOLDS)
    for lang in langs:
        m[lang] = pct([int(r["sim"] >= MAIN) for u, r in zip(uids, sub) if r["language"] == lang])
    for g in GROUPS:
        m[g] = pct([int(rows[u]["sim"] >= MAIN) for u in uids if group.get(u) == g])
    groups = [m[g] for g in GROUPS if m[g] is not None]
    m["worst_group"] = min(groups) if groups else None
    for key in ("input_tokens", "extra_tokens", "compress_tokens", "seconds", "retained"):
        m[key] = mean(r[key] for r in sub)
    m["retained"] *= 100
    return m


def ranks(values: Dict[str, Optional[float]], higher_better: bool) -> Dict[str, float]:
    """Competition ranking (1 = best, ties share the best rank)."""
    known = {k: v for k, v in values.items() if v is not None}
    eps = 1e-9
    return {
        k: 1 + sum(1 for w in known.values() if (w > v + eps if higher_better else w < v - eps))
        for k, v in known.items()
    }


def fmt(value, digits: int = 1) -> str:
    return "-" if value is None else f"{value:.{digits}f}"


def p_text(p: Optional[float]) -> str:
    return "-" if p is None else f"{p:.3g}"


# --- report --------------------------------------------------------------------------------


def budget_section(budget, labels, finished, group) -> List[str]:
    uids = sorted(set.intersection(*(set(finished[l]) for l in labels)))
    if not uids:
        return [f"## Anggaran {budget}", "", "Tidak ada tugas yang dimiliki semua run.", ""]
    langs = sorted({finished[labels[0]][u]["language"] for u in uids})
    m = {l: metrics(finished[l], uids, group, langs) for l in labels}
    main = {l: m[l][f"pass@{MAIN}"] for l in labels}
    order = sorted(labels, key=lambda l: (-main[l], ROLE_ORDER.index(role(l)), l))

    refs = {}
    for ref_name in (B5, FULL, PROPOSAL):
        ref = next((l for l in labels if base(l) == ref_name), None)
        if ref is None:
            continue
        others = [l for l in order if l != ref]
        stats = [paired(passes(finished[o]), passes(finished[ref]), uids) for o in others]
        adjusted = holm([s["p"] for s in stats])
        refs[ref_name] = {o: (s, p) for o, s, p in zip(others, stats, adjusted)}

    def vs(ref_name, label):
        if ref_name not in refs or label not in refs[ref_name]:
            return "-", "-"
        s, p = refs[ref_name][label]
        mark = "*" if p < 0.05 else ""
        return f"{s['delta']:+.1f}", f"{p_text(p)}{mark}"

    best_lang = {lang: max(m[l][lang] for l in labels) for lang in langs}
    wins = {l: sum(1 for lang in langs if m[l][lang] == best_lang[lang]) for l in labels}

    md = [f"## Anggaran {budget if budget else '-'} ({len(uids)} tugas bersama, {len(labels)} run)", ""]

    md += ["### Peringkat utama (pass@1, BLEU ≥ 0,8)", "",
           "| # | run | peran | pass@1 | Δ vs B5 | p vs B5 (Holm) | Δ vs full | p vs full (Holm) | "
           "Δ vs HLCS | p vs HLCS (Holm) | token input | retensi |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]  # fmt: skip
    rank_main = ranks(main, True)
    for l in order:
        d5, p5 = vs(B5, l)
        df, pf = vs(FULL, l)
        dh, ph = vs(PROPOSAL, l)
        md.append(
            f"| {rank_main[l]} | {l} | {role(l)} | {fmt(main[l])} | {d5} | {p5} | {df} | {pf} | {dh} | {ph} | "
            f"{fmt(m[l]['input_tokens'], 0)} | {fmt(m[l]['retained'])} |"
        )
    md += ["", "`*` = p (Holm) < 0,05. Δ dalam poin persen.", ""]

    md += ["### Per ambang BLEU", "",
           "| run | " + " | ".join(f"≥{t}" for t in SHOWN_THRESHOLDS) + " | rata-rata 0,0–1,0 |",
           "|---|" + "---|" * (len(SHOWN_THRESHOLDS) + 1)]  # fmt: skip
    best_t = {t: max(m[l][f"pass@{t}"] for l in labels) for t in SHOWN_THRESHOLDS}
    for l in order:
        cells = [
            ("**" + fmt(m[l][f"pass@{t}"]) + "**") if m[l][f"pass@{t}"] == best_t[t]
            else fmt(m[l][f"pass@{t}"])
            for t in SHOWN_THRESHOLDS
        ]  # fmt: skip
        md.append(f"| {l} | " + " | ".join(cells) + f" | {fmt(m[l]['auc'])} |")
    md += ["", "Tebal = terbaik di ambang itu.", ""]

    md += ["### Per bahasa", "",
           "| run | " + " | ".join(langs) + " | menang di |",
           "|---|" + "---|" * (len(langs) + 1)]  # fmt: skip
    for l in order:
        cells = [
            ("**" + fmt(m[l][lang]) + "**") if m[l][lang] == best_lang[lang] else fmt(m[l][lang])
            for lang in langs
        ]
        md.append(f"| {l} | " + " | ".join(cells) + f" | {wins[l]}/{len(langs)} |")
    md += ["", "Menang = skor tertinggi di bahasa itu (seri dihitung menang).", ""]

    counts = {g: sum(1 for u in uids if group.get(u) == g) for g in GROUPS}
    md += ["### Per kelompok tumpang-tindih kata", "",
           "| run | " + " | ".join(f"{g} (n={counts[g]})" for g in GROUPS) + " | terburuk |",
           "|---|" + "---|" * (len(GROUPS) + 1)]  # fmt: skip
    for l in order:
        md.append(
            f"| {l} | " + " | ".join(fmt(m[l][g]) for g in GROUPS) + f" | {fmt(m[l]['worst_group'])} |"
        )
    md.append("")

    md += ["### Biaya per tugas (rata-rata)", "",
           "| run | token input penjawab | token LLM tambahan | token kompresor/penilai | detik |",
           "|---|---|---|---|---|"]  # fmt: skip
    for l in sorted(order, key=lambda l: m[l]["input_tokens"]):
        md.append(
            f"| {l} | {fmt(m[l]['input_tokens'], 0)} | {fmt(m[l]['extra_tokens'], 0)} | "
            f"{fmt(m[l]['compress_tokens'], 0)} | {fmt(m[l]['seconds'], 2)} |"
        )
    md += ["", "Token kompresor/penilai memakai tokenizer model kompresor itu sendiri (dicatat "
           "terpisah). Detik = bangun konteks + panggilan LLM + tahap kompresi.", ""]  # fmt: skip

    metric_dirs = [
        ("pass@1", {l: main[l] for l in labels}, True),
        ("rata-rata BLEU", {l: m[l]["auc"] for l in labels}, True),
        ("menang bahasa", {l: float(wins[l]) for l in labels}, True),
        ("kelompok terburuk", {l: m[l]["worst_group"] for l in labels}, True),
        ("token input", {l: m[l]["input_tokens"] for l in labels}, False),
        ("token tambahan", {l: m[l]["extra_tokens"] + m[l]["compress_tokens"] for l in labels}, False),
        ("detik", {l: m[l]["seconds"] for l in labels}, False),
    ]
    table = {name: ranks(vals, hb) for name, vals, hb in metric_dirs}
    mean_rank = {l: mean(table[name][l] for name, _, _ in metric_dirs if l in table[name]) for l in labels}
    md += ["### Peringkat per metrik", "",
           "| run | " + " | ".join(name for name, _, _ in metric_dirs) + " | rata-rata peringkat |",
           "|---|" + "---|" * (len(metric_dirs) + 1)]  # fmt: skip
    for l in sorted(labels, key=lambda l: (mean_rank[l], -main[l])):
        cells = [str(table[name].get(l, "-")) for name, _, _ in metric_dirs]
        md.append(f"| {l} | " + " | ".join(cells) + f" | {mean_rank[l]:.1f} |")
    md += ["", "1 = terbaik. Akurasi: makin tinggi makin baik; biaya: makin rendah makin baik. "
           "Rata-rata peringkat hanya gambaran, bukan uji statistik.", ""]  # fmt: skip
    return md


def partial_section(partial, finished) -> List[str]:
    if not partial:
        return []
    md = ["## Run yang belum selesai", "",
          "Dibandingkan dengan B5 dan full **hanya pada tugas yang sudah dikerjakan** run itu. "
          "Urutan tugas berjalan per bahasa, jadi angka ini bisa condong ke bahasa tertentu.", "",
          "| run | peran | tugas selesai | bahasa | pass@1 | B5 di tugas sama | full di tugas sama | "
          "p vs B5 |",
          "|---|---|---|---|---|---|---|---|"]  # fmt: skip
    for l in sorted(partial):
        rows = partial[l]
        uids = sorted(rows)
        langs = ",".join(sorted({r["language"] for r in rows.values()}))
        b5 = next((x for x in finished if base(x) == B5 and budget_of(x) == budget_of(l)), None)
        full = next((x for x in finished if base(x) == FULL), None)
        s5 = paired(passes(rows), passes(finished[b5]), uids) if b5 else None
        sf = paired(passes(rows), passes(finished[full]), uids) if full else None
        md.append(
            f"| {l} | {role(l)} | {len(uids)} | {langs} | {fmt(pct(list(passes(rows).values())))} | "
            f"{fmt(s5['b']) if s5 else '-'} | {fmt(sf['b']) if sf else '-'} | "
            f"{p_text(s5['p']) if s5 else '-'} |"
        )
    md.append("")
    return md


def build_report(root: str, split: str, include_other: bool) -> str:
    finished, partial, tasks, datasets = collect(root, split, include_other)
    if not finished:
        raise SystemExit(f"no finished runs in {root}")
    group = overlap_groups(tasks, datasets)
    budgets = sorted({budget_of(l) for l in finished if budget_of(l)}, key=lambda b: (b != 2048, b))
    free = [l for l in finished if budget_of(l) is None]

    md = [
        "# Leaderboard sementara (susunan USULAN.md §8)",
        "",
        f"Dibuat oleh `python -m repoqa_ctx.leaderboard`. Split: **{split}**. Skor dari "
        "`compute_score` asli RepoQA, `ignore_comments=True`. Setiap anggaran dibandingkan pada "
        "tugas yang dimiliki **semua** run selesai di anggaran itu. Run tanpa anggaran (full, "
        "no_context) ikut di setiap anggaran.",
        "",
        f"Run selesai: {len(finished)}. Run belum selesai: {len(partial)}.",
        "",
        "Peran: proposal = usulan, ablation = ablasi, competitor = pesaing, baseline = acuan.",
        "",
    ]
    for budget in budgets:
        labels = [l for l in finished if budget_of(l) == budget] + free
        # Older sweeps on fewer tasks (e.g. 120) would shrink the shared task set; list them apart.
        largest = max(len(finished[l]) for l in labels)
        small = [l for l in labels if len(finished[l]) < 0.9 * largest]
        labels = [l for l in labels if l not in small]
        md += budget_section(budget, labels, finished, group)
        if small:
            md += [f"Tidak ikut di anggaran {budget} karena tugasnya lebih sedikit: "
                   + ", ".join(f"{l} ({len(finished[l])} tugas)" for l in sorted(small)), ""]  # fmt: skip
    md += partial_section(partial, finished)
    return "\n".join(md)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("root", nargs="?", default=os.path.join("results", "ctx"))
    p.add_argument("--out", required=True, help="report folder, e.g. reports/<date>_interim")
    p.add_argument("--split", choices=["test", "dev", "all"], default="all")
    p.add_argument("--all", action="store_true", help="also include runs outside the line-up")
    args = p.parse_args()
    text = build_report(args.root, args.split, args.all)
    os.makedirs(args.out, exist_ok=True)
    path = os.path.join(args.out, "leaderboard.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"-> {path}")


if __name__ == "__main__":
    main()
