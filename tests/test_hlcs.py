"""HLCS (hybrid lexical-LM selection): merge logic, B5 ablation identity, runs on fake LM
scores, and lab.py wiring. The real LM scorer is smoke-tested in test_compress_smoke.py."""

import json
import os
import random

import pytest

from repoqa_ctx import compress_cache, run
from repoqa_ctx import tasks as T
from repoqa_ctx.codeparse import split_window
from repoqa_ctx.strategies import hlcs, lm_rank, rag_fn_bm25, rag_fn_bm25_ablation, rag_fn_bm25_plus
import dataclasses

from repoqa_ctx.strategies.base import StrategyInput
from repoqa_ctx.tokens import count_tokens


def test_round_robin():
    assert hlcs.round_robin([1, 2, 3], [3, 4, 5], [1, 1]) == [1, 3, 2, 4, 5]
    assert hlcs.round_robin([1, 2, 3], [4, 5, 6], [2, 1]) == [1, 2, 4, 3, 5, 6]
    assert hlcs.round_robin([1, 2], [3, 4], [1, 0]) == [1, 2, 3, 4]
    assert hlcs.round_robin([1, 2], [3, 4], [0, 1]) == [3, 4, 1, 2]
    with pytest.raises(ValueError):
        hlcs.round_robin([1], [2], [0, 0])


def test_intersection_first():
    # 3 is 2nd in both lists -> before 1 (1st and last) and 4 (last and 1st)
    assert hlcs.intersection_first([1, 3, 2, 4], [4, 3, 2, 1])[:1] == [3]
    order = hlcs.intersection_first([1, 2], [2, 1])
    assert sorted(order) == [1, 2]


def _inputs(mini_dataset, n=12):
    dataset, _ = mini_dataset
    tasks = T.build_tasks(dataset, limit=n)
    return [StrategyInput(t["uid"], t["language"], t["code_context"], t["description"], 2048, {}, 0)
            for t in tasks]  # fmt: skip


def test_bm25_ablation_identity(mini_dataset, task_cache, monkeypatch):
    monkeypatch.setattr(T, "TASK_CACHE_DIR", task_cache)
    for inp in _inputs(mini_dataset):
        same = rag_fn_bm25_ablation.build_context(inp).code_context
        assert same == rag_fn_bm25_plus.build_context(inp).code_context
        off = dataclasses.replace(inp, params={"functions_only": False, "stopwords": False})
        assert rag_fn_bm25_ablation.build_context(off).code_context == rag_fn_bm25.build_context(inp).code_context


def _fake_scores(inputs, cache_dir, seed=0):
    """Write a budget-free lm_rank cache with random scores for the given tasks."""
    rng = random.Random(seed)
    params = dict(lm_rank.DEFAULT_PARAMS)
    for inp in inputs:
        units = split_window(inp.code_context, inp.language)
        scores = [[i, rng.random()] for i in lm_rank.function_units(units)]
        entry = {
            "uid": inp.uid, "strategy": "lm_rank", "params": params, "budget": None,
            "compressor_model": params["compressor_model"], "device": "cpu", "compress_s": 1.0,
            "compress_tokens": 100, "code_context": "",
            "meta": {"scores": scores, "n_units": len(units), "units_digest": lm_rank.units_digest(units)},
        }  # fmt: skip
        compress_cache.append("lm_rank", params, None, entry)


def test_hlcs_contexts(mini_dataset, task_cache, tmp_path, monkeypatch):
    monkeypatch.setattr(T, "TASK_CACHE_DIR", task_cache)
    monkeypatch.setattr(compress_cache, "COMPRESS_DIR", str(tmp_path / "cache"))
    monkeypatch.setattr(lm_rank, "_loaded", {})
    inputs = _inputs(mini_dataset)
    _fake_scores(inputs, tmp_path)
    for inp in inputs:
        for params in ({}, {"mode": "intersection"}, {"ratio": [3, 1]}, {"ratio": [1, 0]}):
            out = hlcs.build_context(dataclasses.replace(inp, params=params))
            assert count_tokens(out.code_context) <= inp.budget
            assert out.meta["compress"]["compress_tokens"] == 100
        # ratio [1, 0] = lexical only = rag_fn_bm25_plus
        lex_only = hlcs.build_context(dataclasses.replace(inp, params={"ratio": [1, 0]})).code_context
        assert lex_only == rag_fn_bm25_plus.build_context(inp).code_context
        assert count_tokens(lm_rank.build_context(inp).code_context) <= inp.budget


def test_hlcs_missing_scores_fail(mini_dataset, task_cache, tmp_path, monkeypatch):
    monkeypatch.setattr(T, "TASK_CACHE_DIR", task_cache)
    monkeypatch.setattr(compress_cache, "COMPRESS_DIR", str(tmp_path / "empty"))
    monkeypatch.setattr(lm_rank, "_loaded", {})
    with pytest.raises(RuntimeError, match="no LM scores"):
        hlcs.build_context(_inputs(mini_dataset, 6)[0])


def test_hlcs_fake_pipeline(mini_dataset, task_cache, tmp_path, monkeypatch):
    _, path = mini_dataset
    monkeypatch.setattr(T, "TASK_CACHE_DIR", task_cache)
    monkeypatch.setattr(compress_cache, "COMPRESS_DIR", str(tmp_path / "cache"))
    monkeypatch.setattr(lm_rank, "_loaded", {})
    _fake_scores(_inputs(mini_dataset), tmp_path)
    argv = ["--strategy", "hlcs", "--budget", "2048", "--llm", "fake", "--fake-mode", "oracle",
            "--limit", "12", "--dataset-path", path, "--result-dir", str(tmp_path / "ctx")]  # fmt: skip
    run_dir = run.run_experiment(run.parse_args(argv))
    records = run.read_jsonl(os.path.join(run_dir, "outputs.jsonl"))
    assert len(records) == 12
    assert all(r["ctx"]["ctx_tokens"] <= 2048 for r in records)
    calls = run.read_jsonl(os.path.join(run_dir, "calls.jsonl"))
    assert [c["stage"] for c in calls] == ["answer"] * 12  # no extra LLM call


def test_lab_wiring():
    from repoqa_ctx import lab

    cfg = {"compress_device": "auto"}
    hl = {"strategy": "hlcs", "args": {"ratio": [3, 1]}, "budget": 2048, "limit": None}
    cmd = lab.compress_command(cfg, hl)
    assert cmd[cmd.index("--strategy") + 1] == "lm_rank"
    assert json.loads(cmd[cmd.index("--strategy-args") + 1]) == {}
    assert "--budget" not in cmd  # one score cache for every budget
    lm = {"strategy": "lm_rank", "args": {}, "budget": 1024, "limit": 30}
    cmd = lab.compress_command(cfg, lm)
    assert "--budget" not in cmd and cmd[cmd.index("--limit") + 1] == "30"
    assert lab.compress_command(cfg, {"strategy": "rag_fn_bm25_plus", "args": {}, "budget": 2048,
                                      "limit": None}) is None  # fmt: skip
    for name in ("HLCS", "HLCS_intersection", "HLCS_3_1", "HLCS_1_3", "LM_only",
                 "B5_no_stopwords", "B5_all_chunks"):  # fmt: skip
        assert name in lab.CATALOG


def test_unload_ollama_before_compress(monkeypatch):
    import io
    import json as _json

    from repoqa_ctx import lab

    sent = []

    def fake_urlopen(req, timeout=0):
        if isinstance(req, str):  # GET /api/ps
            return io.BytesIO(_json.dumps({"models": [{"name": "qwen2.5-coder:7b-instruct"}]}).encode())
        sent.append((req.full_url, _json.loads(req.data)))
        return io.BytesIO(b"{}")

    monkeypatch.setattr(lab.urllib.request, "urlopen", fake_urlopen)
    lab.unload_ollama({"ollama_url": "http://x:1"})
    assert sent == [("http://x:1/api/generate", {"model": "qwen2.5-coder:7b-instruct", "keep_alive": 0})]

    def down(*a, **k):
        raise OSError("refused")

    monkeypatch.setattr(lab.urllib.request, "urlopen", down)
    lab.unload_ollama({})  # no exception when Ollama is not running
