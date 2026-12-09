"""Leaderboard on fake-oracle runs: finished runs, an unfinished run, and the ranking helper."""

import os
import shutil

from repoqa_ctx import leaderboard as L
from repoqa_ctx import run
from repoqa_ctx import tasks as T


def test_ranks_ties_and_direction():
    assert L.ranks({"a": 90.0, "b": 90.0, "c": 80.0, "d": None}, True) == {"a": 1, "b": 1, "c": 3}
    assert L.ranks({"a": 100.0, "b": 50.0}, False) == {"a": 2, "b": 1}


def test_leaderboard_end_to_end(mini_dataset, task_cache, tmp_path, monkeypatch):
    _, path = mini_dataset
    monkeypatch.setattr(T, "TASK_CACHE_DIR", task_cache)
    root = str(tmp_path / "ctx")
    common = ["--llm", "fake", "--fake-mode", "oracle", "--dataset-path", path, "--result-dir", root]
    run.run_experiment(run.parse_args(["--strategy", "full", "--limit", "12"] + common))
    run.run_experiment(run.parse_args(
        ["--strategy", "rag_fn_bm25_plus", "--budget", "2048", "--limit", "12"] + common))
    partial_dir = run.run_experiment(run.parse_args(
        ["--strategy", "random_line", "--budget", "2048", "--limit", "12"] + common))
    os.remove(os.path.join(partial_dir, "complete.json"))  # pretend it is still running

    text = L.build_report(root, "all", include_other=False)
    assert "## Anggaran 2048" in text
    assert "| rag_fn_bm25_plus@2048 | competitor |" in text
    assert "### Per ambang BLEU" in text and "### Peringkat per metrik" in text
    assert "## Run yang belum selesai" in text and "random_line@2048" in text
    shutil.rmtree(root)
