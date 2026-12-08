"""Per-task analysis: statistics helpers and an end-to-end run on fake-LLM results."""

import csv
import os

import pytest

from repoqa_ctx import analyze as A
from repoqa_ctx import run
from repoqa_ctx import tasks as T


def test_mcnemar_exact():
    assert A.mcnemar_exact(0, 0) == 1.0
    assert A.mcnemar_exact(5, 5) == 1.0
    # 10 vs 0 discordant pairs: 2 * 0.5**10
    assert A.mcnemar_exact(10, 0) == pytest.approx(2 / 1024)
    assert A.mcnemar_exact(3, 9) == A.mcnemar_exact(9, 3)


def test_holm():
    assert A.holm([0.01, 0.04, 0.03]) == pytest.approx([0.03, 0.06, 0.06])
    assert A.holm([0.5]) == [0.5]


def test_paired_counts():
    a = {"t1": 1, "t2": 1, "t3": 0, "t4": 0}
    b = {"t1": 1, "t2": 0, "t3": 0, "t4": 1, "t5": 1}
    s = A.paired(a, b, ["t1", "t2", "t3", "t4", "t5"])
    assert s["n"] == 4 and s["only_a"] == 1 and s["only_b"] == 1 and s["delta"] == 0


def test_lexical_overlap():
    assert A.lexical_overlap("Parse the config file", "def parseConfigFile(path): ...") == 1.0
    assert A.lexical_overlap("Parse the config file", "def load(x): ...") == 0.0


def test_run_label():
    ident = {"strategy": "struct_bm25", "params": {"skeleton": False, "rrf_k": 60, "k1": 1.5,
             "b": 0.75, "weights": [3, 1, 1, 3]}, "budget": 2048}  # fmt: skip
    assert A.run_label(ident) == "S1@2048"
    ident["params"]["weights"] = [1, 1, 1, 1]
    assert A.run_label(ident) == "S1_equal_weights@2048"
    assert A.run_label({"strategy": "full", "params": {}, "budget": None}) == "full"


def test_analyze_end_to_end(mini_dataset, task_cache, tmp_path, monkeypatch):
    _, path = mini_dataset
    monkeypatch.setattr(T, "TASK_CACHE_DIR", task_cache)
    root = str(tmp_path / "ctx")
    for strategy, budget in (("full", None), ("struct_bm25", "2048")):
        argv = ["--strategy", strategy, "--llm", "fake", "--fake-mode", "oracle",
                "--limit", "12", "--dataset-path", path, "--result-dir", root]  # fmt: skip
        if budget:
            argv += ["--budget", budget, "--strategy-args", '{"weights": [3, 1, 1, 3]}']
        run.run_experiment(run.parse_args(argv))

    out = str(tmp_path / "report")
    results, tasks, datasets = A.collect(root)
    assert sorted(results) == ["S1@2048", "full"]
    A.write_report(results, tasks, datasets, out)

    with open(os.path.join(out, "per_task.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 12
    assert {r["overlap_group"] for r in rows} <= set(A.GROUPS)
    text = open(os.path.join(out, "analysis.md"), encoding="utf-8").read()
    assert "### Against S1@2048" in text and "### Against full" in text


def test_collect_prefers_larger_run(mini_dataset, task_cache, tmp_path, monkeypatch):
    """A 12-task rerun supersedes a 6-task run with the same label (budget sweep redone)."""
    _, path = mini_dataset
    monkeypatch.setattr(T, "TASK_CACHE_DIR", task_cache)
    root = str(tmp_path / "ctx")
    for limit in ("6", "12"):
        argv = ["--strategy", "full", "--llm", "fake", "--fake-mode", "oracle",
                "--limit", limit, "--dataset-path", path, "--result-dir", root]  # fmt: skip
        run.run_experiment(run.parse_args(argv))
    results, _, _ = A.collect(root)
    assert sorted(results) == ["full"] and len(results["full"]) == 12
