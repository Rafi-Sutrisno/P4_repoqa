#!/usr/bin/env bash
# All lab runs, by tier:
#   A  600 tasks, B=2048: full, no_context, rag_fn_bm25, rag_fn_bm25_plus, rag_fn_unixcoder,
#      struct_bm25 (dev-selected weights), index_select, cascade, longcodezip (1.5B)
#   B  120 tasks (20 per language), B=2048: every other strategy/variant, incl. S4-S7,
#      X1-sum, rag_paper_unixcoder (no budget), llmlingua2 x2, longcodezip 0.5B;
#      then S8 pointer as a separate tool-assisted track (no budget)
#   C  120 tasks: B=1024 and B=4096 for the budgeted tier-A strategies
#   D  DeepSeek: tier A only
# Two rounds: round 1 = every config with --limit 30 (5 per language) to catch errors;
# round 2 = the sizes above. Qwen first, then DeepSeek.
#
#   bash scripts/run_all.sh        # round 1, then round 2
#   bash scripts/run_all.sh 1      # round 1 only
#   bash scripts/run_all.sh 2      # round 2 only
#   TIERS="A" bash scripts/run_all.sh 2   # only some tiers: A, B (incl. S8 track), C, D
#
# A failing run does not stop the script: the failure is printed, appended to
# $RESULT_DIR/run_all_failures.log, and the next run starts. If a compress stage fails, its
# run is skipped. At the end all failed runs are listed and the exit code is 1.
#
# Compressed strategies first run the compress stage in .venv-compress (cached per task, so
# 30 -> 120 -> 600 reuses work). Safe to re-run: --resume auto skips finished runs and
# continues unfinished ones; every run has its own folder, nothing is overwritten.
# Environment: RESULT_DIR (results/ctx), OLLAMA_URL (http://localhost:11434),
#              COMPRESS_DEVICE (auto). Run scripts/lab_check.py and
#              scripts/setup_compress.sh first; afterwards scripts/make_report.sh.
set -euo pipefail
cd "$(dirname "$0")/.."

pick_python() {  # pick_python <venv dir>
  if [ -x "$1/bin/python" ]; then echo "$1/bin/python"
  elif [ -x "$1/Scripts/python.exe" ]; then echo "$1/Scripts/python.exe"
  else echo python; fi
}
PY="${PYTHON:-$(pick_python .venv)}"
CPY="${COMPRESS_PYTHON:-$(pick_python .venv-compress)}"
export PYTHONIOENCODING=utf-8

QWEN="qwen2.5-coder:7b-instruct"
DEEPSEEK="deepseek-coder:6.7b-instruct"
ROUNDS="${1:-1 2}"
RESULT_DIR="${RESULT_DIR:-results/ctx}"
OLLAMA_URL="${OLLAMA_URL:-http://localhost:11434}"
COMPRESS_DEVICE="${COMPRESS_DEVICE:-auto}"
TIERS=" ${TIERS:-A B C D} "
FAIL_LOG="$RESULT_DIR/run_all_failures.log"
FAILED=()
mkdir -p "$RESULT_DIR"
STRUCT_W='{"weights": [3, 1, 1, 3]}'  # reports/struct_weights_dev.md
W='"weights": [3, 1, 1, 3]'           # the same S1 weights inside S4-S8
LCZ_A='{"compressor_model": "Qwen/Qwen2.5-Coder-1.5B-Instruct"}'  # longcodezip, tiers A/C
LCZ_B='{"compressor_model": "Qwen/Qwen2.5-Coder-0.5B-Instruct"}'  # longcodezip, tier B
COMPRESSED=" rag_fn_unixcoder rag_sw_unixcoder rag_paper_unixcoder longcodezip llmlingua llmlingua2 longllmlingua "

cfg() {  # cfg <model> <strategy> <strategy args JSON> <budget or -> <limit or ->
  local model=$1 strategy=$2 sargs=$3 budget=$4 limit=$5
  local extra=()
  [ "$budget" != "-" ] && extra+=(--budget "$budget")
  [ "$limit" != "-" ] && extra+=(--limit "$limit")
  local label="$model $strategy $sargs budget=$budget limit=$limit"
  if [[ "$COMPRESSED" == *" $strategy "* ]]; then
    if ! "$CPY" -m repoqa_ctx.compress --strategy "$strategy" --strategy-args "$sargs" \
      --device "$COMPRESS_DEVICE" ${extra[@]+"${extra[@]}"}; then
      fail "compress: $label (run skipped)"
      return 0
    fi
  fi
  if ! "$PY" -m repoqa_ctx.run --resume auto --result-dir "$RESULT_DIR" --ollama-url "$OLLAMA_URL" \
    --model "$model" --strategy "$strategy" --strategy-args "$sargs" ${extra[@]+"${extra[@]}"}; then
    fail "run: $label"
  fi
}

fail() {  # fail <message>: remember a failure, log it, keep going
  FAILED+=("$1")
  echo "!!! FAILED $1" >&2
  echo "$(date '+%Y-%m-%d %H:%M:%S') round=$round $1" >> "$FAIL_LOG"
}

tier() {  # tier <name>: is this tier selected?
  [[ "$TIERS" == *" $1 "* ]]
}

tier_a_budgeted() {  # tier_a_budgeted <model> <budget> <limit>
  local m=$1 b=$2 l=$3
  cfg "$m" rag_fn_bm25 '{}' "$b" "$l"
  cfg "$m" rag_fn_bm25_plus '{}' "$b" "$l"
  cfg "$m" rag_fn_unixcoder '{}' "$b" "$l"
  cfg "$m" struct_bm25 "$STRUCT_W" "$b" "$l"
  cfg "$m" index_select '{}' "$b" "$l"
  cfg "$m" cascade '{}' "$b" "$l"
  cfg "$m" longcodezip "$LCZ_A" "$b" "$l"
}

tier_a() {  # tier_a <model> <limit>
  cfg "$1" full '{}' - "$2"
  cfg "$1" no_context '{}' - "$2"
  tier_a_budgeted "$1" 2048 "$2"
}

tier_b() {  # tier_b <model> <limit>
  local m=$1 l=$2
  cfg "$m" rag_sw_bm25 '{"window": 256}' 2048 "$l"
  cfg "$m" rag_sw_bm25 '{"window": 512}' 2048 "$l"
  cfg "$m" rag_sw_unixcoder '{}' 2048 "$l"
  cfg "$m" struct_bm25 '{}' 2048 "$l"
  cfg "$m" struct_bm25 '{"weights": [3, 1, 1, 3], "skeleton": true}' 2048 "$l"
  cfg "$m" index_select '{"index": "doc"}' 2048 "$l"
  cfg "$m" longllmlingua '{}' 2048 "$l"
  cfg "$m" llmlingua '{}' 2048 "$l"
  cfg "$m" llmlingua2 '{}' 2048 "$l"                          # force_tokens with newline and "?"
  cfg "$m" llmlingua2 '{"force_tokens": ["?"]}' 2048 "$l"     # without the newline
  cfg "$m" longcodezip "$LCZ_B" 2048 "$l"
  cfg "$m" rag_paper_unixcoder '{}' - "$l"                    # paper version, no budget
  cfg "$m" adaptive_k "{\"signal\": \"margin\", $W}" 2048 "$l"  # S4
  cfg "$m" adaptive_k "{\"signal\": \"units\", $W}" 2048 "$l"
  cfg "$m" adaptive_k "{\"signal\": \"llm\", $W}" 2048 "$l"
  cfg "$m" hyde_code "{\"then\": \"s1\", $W}" 2048 "$l"     # S5
  cfg "$m" hyde_code "{\"then\": \"s3\", $W}" 2048 "$l"
  cfg "$m" pair_verify "{$W}" 2048 "$l"                        # S6
  cfg "$m" graph_neighbors "{$W}" 2048 "$l"                    # S7
  cfg "$m" index_select '{"index": "sum"}' 2048 "$l"          # X1-sum
  cfg "$m" random_line '{}' 2048 "$l"
  cfg "$m" random_token '{}' 2048 "$l"
}

tier_b_tool() {  # tier_b_tool <model> <limit>: S8, separate track "dibantu alat"
  echo "--- tier B, tool-assisted track (dibantu alat): the system copies the answer"
  cfg "$1" pointer "{$W}" - "$2"
}

tier_c() {  # tier_c <model> <limit>
  tier_a_budgeted "$1" 1024 "$2"
  tier_a_budgeted "$1" 4096 "$2"
}

for round in $ROUNDS; do
  if [ "$round" = "1" ]; then
    echo "=== round 1 (--limit 30), tiers:$TIERS"
    if tier A; then tier_a "$QWEN" 30; fi
    if tier B; then tier_b "$QWEN" 30; tier_b_tool "$QWEN" 30; fi
    if tier C; then tier_c "$QWEN" 30; fi
    if tier D; then tier_a "$DEEPSEEK" 30; fi
  else
    echo "=== round 2: Qwen A (600), B (120), C (120); DeepSeek A (600), tiers:$TIERS"
    if tier A; then tier_a "$QWEN" -; fi
    if tier B; then tier_b "$QWEN" 120; tier_b_tool "$QWEN" 120; fi
    if tier C; then tier_c "$QWEN" 120; fi
    if tier D; then tier_a "$DEEPSEEK" -; fi
  fi
done

if [ ${#FAILED[@]} -gt 0 ]; then
  echo "=== ${#FAILED[@]} failed run(s) (also in $FAIL_LOG):"
  printf '  %s
' "${FAILED[@]}"
  exit 1
fi
echo "=== all runs finished without errors"
