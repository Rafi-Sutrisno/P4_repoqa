"""LongCodeZip budget fallback (collapsed markers) and re-compression of over-budget cache."""

import json

import pytest

pytest.importorskip("torch")

from repoqa_ctx import compress_cache  # noqa: E402
from repoqa_ctx import tasks as T  # noqa: E402
from repoqa_ctx.compress import __main__ as C  # noqa: E402
from repoqa_ctx.compress.methods import LongCodeZipRankOnly as LCZ  # noqa: E402
from repoqa_ctx.tokens import count_tokens  # noqa: E402


def test_render_official_unchanged_and_collapsed():
    chunks = ["a()", "b()", "c()", "d()"]
    assert LCZ._render(chunks, {0}, "cpp") == "a()\n\n// ... \n\n// ... \n\n// ... "
    assert LCZ._render(chunks, {0, 3}, "cpp", collapse=True) == "a()\n\n// ... \n\nd()"


def test_fit_falls_back_when_markers_alone_exceed_budget():
    chunks = [f"int f{i}() {{ return {i}; }}" for i in range(400)]
    order = list(range(400))
    official, kept = LCZ._fit(chunks, [0, 1], order, "cpp", 1024, collapse=False)
    assert count_tokens(official) > 1024 and kept == []  # official rendering cannot fit
    context, kept = LCZ._fit(chunks, [0, 1], order, "cpp", 1024, collapse=True)
    assert count_tokens(context) <= 1024 and kept == [0, 1]


def test_over_budget_cache_entries_are_compressed_again(mini_dataset, task_cache, tmp_path, monkeypatch):
    _, path = mini_dataset
    monkeypatch.setattr(T, "TASK_CACHE_DIR", task_cache)
    monkeypatch.setattr(compress_cache, "COMPRESS_DIR", str(tmp_path / "cc"))
    monkeypatch.setattr(C, "make_compressor", lambda *a: lambda task, budget: ("short", {}, 1))
    args = C.parse_args(["--strategy", "longcodezip", "--budget", "64", "--limit", "6",
                         "--dataset-path", path, "--device", "cpu"])  # fmt: skip
    params = {"compressor_model": "Qwen/Qwen2.5-Coder-0.5B-Instruct"}
    uids = [t["uid"] for t in T.build_tasks(T.load_dataset(path), 16 * 1024, None, 6)]
    for uid in uids:
        ctx = "x " * 500 if uid == uids[0] else "ok"
        compress_cache.append("longcodezip", params, 64, {"uid": uid, "code_context": ctx})
    C.run_compress(args)
    entries = compress_cache.load("longcodezip", params, 64)
    assert entries[uids[0]]["code_context"] == "short"
    assert all(entries[u]["code_context"] == "ok" for u in uids[1:])
    lines = open(compress_cache.cache_path("longcodezip", params, 64), encoding="utf-8").readlines()
    assert len(lines) == len(uids) + 1 and json.loads(lines[-1])["uid"] == uids[0]
