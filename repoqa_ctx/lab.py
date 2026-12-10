"""One entry point for the lab, driven by lab.toml (standard library only).

    python lab.py setup    venvs, packages, LongCodeZip, Ollama models, 600 tasks
    python lab.py check    is Ollama set up correctly? (scripts/lab_check.py)
    python lab.py plan     show what `run` would do, without running anything
    python lab.py run      run everything that is switched on in lab.toml
    python lab.py retention  dev-split needle retention, no answering model (retention_check)
    python lab.py report   summary table (preliminary) or reports/<date>_lab/ (main runs,
                           with per-task paired tests and overlap groups)

Every run is resumable: running `python lab.py run` again skips finished runs and continues
unfinished ones; nothing is overwritten. A failing run is recorded and the next one starts.
"""

import argparse
import datetime
import glob
import json
import os
import shutil
import subprocess
import sys
import tomllib
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = os.path.join(ROOT, "lab.toml")
LONGCODEZIP_COMMIT = "617a30b"

S1_WEIGHTS = [3, 1, 1, 3]  # chosen on the dev split, reports/struct_weights_dev.md

# Name used in lab.toml -> (strategy, strategy args). Variants get their own name.
CATALOG = {
    # baselines
    "full": ("full", {}),
    "no_context": ("no_context", {}),
    "random_line": ("random_line", {}),
    "random_token": ("random_token", {}),
    "rag_fn_bm25": ("rag_fn_bm25", {}),
    "rag_fn_bm25_plus": ("rag_fn_bm25_plus", {}),
    "rag_sw_bm25_256": ("rag_sw_bm25", {"window": 256}),
    "rag_sw_bm25_512": ("rag_sw_bm25", {"window": 512}),
    "rag_fn_unixcoder": ("rag_fn_unixcoder", {}),
    "rag_sw_unixcoder": ("rag_sw_unixcoder", {}),
    "rag_paper_unixcoder": ("rag_paper_unixcoder", {}),
    "llmlingua": ("llmlingua", {}),
    "llmlingua2": ("llmlingua2", {}),
    "llmlingua2_no_newline": ("llmlingua2", {"force_tokens": ["?"]}),
    "longllmlingua": ("longllmlingua", {}),
    "longcodezip_1.5b": ("longcodezip", {"compressor_model": "Qwen/Qwen2.5-Coder-1.5B-Instruct"}),
    "longcodezip_0.5b": ("longcodezip", {"compressor_model": "Qwen/Qwen2.5-Coder-0.5B-Instruct"}),
    # proposals
    "S1": ("struct_bm25", {"weights": S1_WEIGHTS}),
    "S1_equal_weights": ("struct_bm25", {}),
    "S1_skeleton": ("struct_bm25", {"weights": S1_WEIGHTS, "skeleton": True}),
    "S2": ("index_select", {}),
    "S2_doc": ("index_select", {"index": "doc"}),
    "S3": ("cascade", {}),
    "S4_margin": ("adaptive_k", {"signal": "margin", "weights": S1_WEIGHTS}),
    "S4_units": ("adaptive_k", {"signal": "units", "weights": S1_WEIGHTS}),
    "S4_llm": ("adaptive_k", {"signal": "llm", "weights": S1_WEIGHTS}),
    "S5_s1": ("hyde_code", {"then": "s1", "weights": S1_WEIGHTS}),
    "S5_s3": ("hyde_code", {"then": "s3", "weights": S1_WEIGHTS}),
    "S6": ("pair_verify", {"weights": S1_WEIGHTS}),
    "S7": ("graph_neighbors", {"weights": S1_WEIGHTS}),
    "S8_pointer": ("pointer", {"weights": S1_WEIGHTS}),
    "X1_sum": ("index_select", {"index": "sum"}),
    # v2 proposal: hybrid lexical-LM selection (docs/pribadi/USULAN.md) and its ablations
    "HLCS": ("hlcs", {}),
    "HLCS_intersection": ("hlcs", {"mode": "intersection"}),
    "HLCS_3_1": ("hlcs", {"ratio": [3, 1]}),
    "HLCS_1_3": ("hlcs", {"ratio": [1, 3]}),
    "LM_only": ("lm_rank", {}),
    "LM_only_05b": ("lm_rank", {"compressor_model": "Qwen/Qwen2.5-Coder-0.5B-Instruct"}),
    # ablations of rag_fn_bm25_plus (fallback path)
    "B5_no_stopwords": ("rag_fn_bm25_ablation", {"stopwords": False}),
    "B5_all_chunks": ("rag_fn_bm25_ablation", {"functions_only": False}),
}
NO_BUDGET = {"full", "no_context", "rag_paper_unixcoder", "pointer"}
COMPRESSED = {
    "rag_fn_unixcoder",
    "rag_sw_unixcoder",
    "rag_paper_unixcoder",
    "longcodezip",
    "llmlingua",
    "llmlingua2",
    "longllmlingua",
    "lm_rank",
}
# Strategies whose compress stage is another strategy's (hlcs reads the lm_rank scores).
COMPRESS_SOURCE = {"hlcs": "lm_rank"}
BUDGET_FREE_COMPRESS = {"lm_rank"}  # one cache for all budgets
PRELIMINARY_TASKS = 30


def venv_python(venv: str) -> str:
    windows = os.path.join(ROOT, venv, "Scripts", "python.exe")
    return windows if os.name == "nt" else os.path.join(ROOT, venv, "bin", "python")


def load_config() -> dict:
    with open(CONFIG, "rb") as f:
        cfg = tomllib.load(f)
    problems = []
    if not cfg.get("models"):
        problems.append("`models` is empty")
    for name, group in cfg.get("groups", {}).items():
        unknown = [s for s in group.get("strategies", []) if s not in CATALOG]
        if unknown:
            problems.append(f"group {name}: unknown strategies {unknown}")
        tasks = group.get("tasks", "all")
        if tasks != "all" and not isinstance(tasks, int):
            problems.append(f"group {name}: tasks must be \"all\" or a number")
    if problems:
        sys.exit("lab.toml: " + "; ".join(problems) + f"\nknown strategies: {', '.join(CATALOG)}")
    return cfg


def result_dir(cfg: dict) -> str:
    return "results/preliminary" if cfg.get("preliminary") else "results/ctx"


def build_plan(cfg: dict) -> list:
    """Runs in order: model -> group (file order) -> strategy -> budget. Duplicates dropped."""
    runs, seen = [], set()
    for model in cfg["models"]:
        for gname, group in cfg.get("groups", {}).items():
            if not group.get("on", False):
                continue
            tasks = group.get("tasks", "all")
            limit = PRELIMINARY_TASKS if cfg.get("preliminary") else (None if tasks == "all" else tasks)
            for name in group.get("strategies", []):
                strategy, args = CATALOG[name]
                budgets = [None] if strategy in NO_BUDGET else group.get("budgets", [2048])
                for budget in budgets:
                    key = (model, strategy, json.dumps(args, sort_keys=True), budget, limit)
                    if key in seen:
                        continue
                    seen.add(key)
                    runs.append(
                        {
                            "model": model, "group": gname, "name": name, "strategy": strategy,
                            "args": args, "budget": budget, "limit": limit,
                        }
                    )  # fmt: skip
    return runs


def describe(run: dict) -> str:
    budget = f"B={run['budget']}" if run["budget"] else "no budget"
    tasks = f"{run['limit']} tasks" if run["limit"] else "600 tasks"
    return f"{run['model']} | {run['group']} | {run['name']} | {budget} | {tasks}"


def compress_device(cfg: dict, strategy: str) -> str:
    """CPU for compressors listed in compress_on_cpu (too big for the GPU), else compress_device."""
    if strategy in cfg.get("compress_on_cpu", []):
        return "cpu"
    return cfg.get("compress_device", "auto")


def compress_command(cfg: dict, run: dict):
    """Compress-stage command of a run, or None if the run needs no compress stage."""
    source = COMPRESS_SOURCE.get(run["strategy"])
    if source is None and run["strategy"] not in COMPRESSED:
        return None
    strategy = source or run["strategy"]
    args = run["args"]
    if source:  # only the scorer model is shared with the source strategy
        args = {k: v for k, v in run["args"].items() if k == "compressor_model"}
    extra = []
    if run["budget"] and strategy not in BUDGET_FREE_COMPRESS:
        extra += ["--budget", str(run["budget"])]
    if run["limit"]:
        extra += ["--limit", str(run["limit"])]
    return [venv_python(".venv-compress"), "-m", "repoqa_ctx.compress", "--strategy", strategy,
            "--strategy-args", json.dumps(args), "--device", compress_device(cfg, strategy)] + extra  # fmt: skip


def run_commands(cfg: dict, run: dict) -> list:
    extra = []
    if run["budget"]:
        extra += ["--budget", str(run["budget"])]
    if run["limit"]:
        extra += ["--limit", str(run["limit"])]
    sargs = json.dumps(run["args"])
    commands = []
    compress = compress_command(cfg, run)
    if compress:
        commands.append(compress)
    commands.append(
        [venv_python(".venv"), "-m", "repoqa_ctx.run", "--resume", "auto",
         "--result-dir", result_dir(cfg), "--ollama-url", cfg.get("ollama_url", "http://localhost:11434"),
         "--model", run["model"], "--strategy", run["strategy"], "--strategy-args", sargs] + extra
    )  # fmt: skip
    return commands


def child_env() -> dict:
    return {**os.environ, "PYTHONIOENCODING": "utf-8"}


def call(command: list) -> int:
    return subprocess.call(command, cwd=ROOT, env=child_env())


def unload_ollama(cfg: dict) -> None:
    """Free the GPU before a compress stage: Ollama keeps the answering model loaded for a
    few minutes after the last call, and together with a compressor model a 12 GB card runs
    out of memory on long chunks. keep_alive=0 unloads; the next answer call reloads it."""
    url = cfg.get("ollama_url", "http://localhost:11434").rstrip("/")
    try:
        with urllib.request.urlopen(f"{url}/api/ps", timeout=10) as r:
            loaded = [m["name"] for m in json.load(r).get("models", [])]
        for name in loaded:
            body = json.dumps({"model": name, "keep_alive": 0}).encode()
            req = urllib.request.Request(f"{url}/api/generate", data=body,
                                         headers={"Content-Type": "application/json"})  # fmt: skip
            urllib.request.urlopen(req, timeout=60).read()
            print(f"unloaded {name} from Ollama before the compress stage", flush=True)
    except OSError as e:  # Ollama not running: nothing to free
        print(f"note: could not reach Ollama to unload models ({e})", flush=True)


# --- commands ------------------------------------------------------------------------------


def cmd_plan(cfg: dict) -> None:
    runs = build_plan(cfg)
    kind = "PRELIMINARY (not thesis results)" if cfg.get("preliminary") else "MAIN RUN"
    print(f"{kind}: {len(runs)} runs -> {result_dir(cfg)}")
    for i, run in enumerate(runs, 1):
        print(f"  {i:3d}. {describe(run)}")


def cmd_run(cfg: dict) -> None:
    runs = build_plan(cfg)
    out = result_dir(cfg)
    os.makedirs(os.path.join(ROOT, out), exist_ok=True)
    fail_log = os.path.join(ROOT, out, "lab_failures.log")
    failed = []
    try:
        for i, run in enumerate(runs, 1):
            print(f"\n===== [{i}/{len(runs)}] {describe(run)}", flush=True)
            for command in run_commands(cfg, run):
                if "repoqa_ctx.compress" in command:
                    unload_ollama(cfg)
                if call(command) != 0:
                    step = "compress" if "repoqa_ctx.compress" in command else "run"
                    failed.append(f"{step}: {describe(run)}")
                    print(f"!!! FAILED {failed[-1]}", flush=True)
                    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    with open(fail_log, "a", encoding="utf-8") as f:
                        f.write(f"{stamp} {failed[-1]}\n")
                    break  # a failed compress stage skips its run
    except KeyboardInterrupt:
        sys.exit("\nStopped. Run `python lab.py run` again to continue where it stopped.")
    if failed:
        print(f"\n===== {len(failed)} failed (also in {out}/lab_failures.log):")
        for line in failed:
            print("  " + line)
        print("Send this list to the laptop, fix, then run `python lab.py run` again.")
        sys.exit(1)
    print(f"\n===== all {len(runs)} runs finished. Next: python lab.py report")


def cmd_check(cfg: dict) -> None:
    sys.exit(call([venv_python(".venv"), "scripts/lab_check.py", "--models", *cfg["models"]]))


def cmd_retention(cfg: dict) -> None:
    """Needle retention on the dev split without the answering model (dry-run contexts).

    Uses every group with `retention_check = true` (whether `on` or not): compress stage if
    needed, then contexts only, then a dev-split summary in reports/<date>_retention_dev/.
    """
    groups = {n: g for n, g in cfg.get("groups", {}).items() if g.get("retention_check")}
    if not groups:
        sys.exit("lab.toml: no group with retention_check = true")
    out_dir = "results/retention"
    failed = []
    for gname, group in groups.items():
        for name in group.get("strategies", []):
            strategy, args = CATALOG[name]
            for budget in [None] if strategy in NO_BUDGET else group.get("budgets", [2048]):
                run = {"model": None, "group": gname, "name": name, "strategy": strategy,
                       "args": args, "budget": budget, "limit": None}  # fmt: skip
                print(f"\n===== retention: {name} B={budget}", flush=True)
                commands = []
                compress = compress_command(cfg, run)
                if compress:
                    commands.append(compress)
                commands.append(
                    [venv_python(".venv"), "-m", "repoqa_ctx.run", "--dry-run", "--resume", "auto",
                     "--result-dir", out_dir, "--strategy", strategy,
                     "--strategy-args", json.dumps(args)]
                    + (["--budget", str(budget)] if budget else [])
                )  # fmt: skip
                for command in commands:
                    if call(command) != 0:
                        failed.append(f"{name} B={budget}")
                        break
    if failed:
        sys.exit("FAILED: " + ", ".join(failed) + ". Send the error above to the laptop.")
    out = f"reports/{datetime.date.today():%Y-%m-%d}_retention_dev"
    code = call([venv_python(".venv"), "-m", "repoqa_ctx.summarize", out_dir, "--split", "dev",
                 "--by-language", "--out", f"{out}/summary.md"])  # fmt: skip
    if code:
        sys.exit(code)
    print(f"\nRetention report in {out}/. Send it back with:")
    print(f"  git add {out}")
    print(f'  git commit -m "reports: dev retention {datetime.date.today():%Y-%m-%d}"')
    print("  git push")


def cmd_report(cfg: dict) -> None:
    py = venv_python(".venv")
    if cfg.get("preliminary"):
        print("PRELIMINARY summary (not thesis results); send this table to the laptop:\n")
        sys.exit(call([py, "-m", "repoqa_ctx.summarize", "results/preliminary"]))
    out = f"reports/{datetime.date.today():%Y-%m-%d}_lab"
    os.makedirs(os.path.join(ROOT, out), exist_ok=True)
    for name, split in (("summary.md", "test"), ("summary_all.md", "all")):
        code = call([py, "-m", "repoqa_ctx.summarize", "results/ctx", "--split", split,
                     "--by-language", "--out", f"{out}/{name}"])  # fmt: skip
        if code:
            sys.exit(code)
    code = call([py, "-m", "repoqa_ctx.analyze", "results/ctx", "--out", out])
    if code:
        sys.exit(code)
    checks = sorted(glob.glob(os.path.join(ROOT, "results", "lab_check", "*.json")))
    if checks:
        shutil.copy(checks[-1], os.path.join(ROOT, out, "lab_check.json"))
    print(f"\nReport in {out}/. Send it back with:")
    print(f"  git add {out}")
    print(f'  git commit -m "reports: lab results {datetime.date.today():%Y-%m-%d}"')
    print("  git push")


def cmd_setup(cfg: dict) -> None:
    py, cpy = venv_python(".venv"), venv_python(".venv-compress")
    steps = []
    if not os.path.exists(py):
        steps.append(("create .venv", [sys.executable, "-m", "venv", ".venv"]))
    steps.append(("packages .venv", [py, "-m", "pip", "install", "-r", "requirements-ctx.txt"]))
    if not os.path.exists(cpy):
        steps.append(("create .venv-compress", [sys.executable, "-m", "venv", ".venv-compress"]))
    cuda = cfg.get("torch_cuda", "cu124")
    steps += [
        ("torch (" + cuda + ")", [cpy, "-m", "pip", "install", "torch", "--index-url",
                                  f"https://download.pytorch.org/whl/{cuda}"]),
        ("packages .venv-compress", [cpy, "-m", "pip", "install", "-r", "requirements-compress.txt"]),
    ]  # fmt: skip
    lcz = os.path.join(ROOT, "third_party", "LongCodeZip")
    if not os.path.isdir(lcz):
        steps.append(("clone LongCodeZip", ["git", "clone", "https://github.com/YerbaPage/LongCodeZip.git",
                                            "third_party/LongCodeZip"]))  # fmt: skip
    steps.append(("LongCodeZip @" + LONGCODEZIP_COMMIT,
                  ["git", "-C", "third_party/LongCodeZip", "checkout", "-q", LONGCODEZIP_COMMIT]))  # fmt: skip
    if os.name == "nt":
        for key, value in (("OLLAMA_NUM_PARALLEL", "1"), ("OLLAMA_MAX_LOADED_MODELS", "1"),
                           ("OLLAMA_KEEP_ALIVE", "30m")):  # fmt: skip
            steps.append((f"setx {key}", ["setx", key, value]))
    for model in cfg["models"]:
        steps.append((f"ollama pull {model}", ["ollama", "pull", model]))
    steps += [
        ("600 tasks (about 10 min the first time)",
         [py, "-c", "from repoqa_ctx.tasks import load_dataset, build_tasks; "
                    "print('tasks:', len(build_tasks(load_dataset())))"]),
        ("GPU for the compress stage",
         [cpy, "-c", "import torch; print('torch', torch.__version__, 'cuda', torch.cuda.is_available())"]),
    ]  # fmt: skip
    for title, command in steps:
        print(f"\n===== setup: {title}", flush=True)
        if call(command) != 0:
            sys.exit(f"setup step failed: {title}. Send the error above to the laptop.")
    print("\n===== setup done. If setx ran: quit Ollama from the tray and start it again.")
    print("Next: python lab.py check")


def main():
    p = argparse.ArgumentParser(prog="lab.py", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)  # fmt: skip
    p.add_argument("command", choices=["setup", "check", "plan", "run", "retention", "report"])
    command = p.parse_args().command
    cfg = load_config()
    {"setup": cmd_setup, "check": cmd_check, "plan": cmd_plan, "run": cmd_run,
     "retention": cmd_retention, "report": cmd_report}[command](cfg)  # fmt: skip


if __name__ == "__main__":
    main()
