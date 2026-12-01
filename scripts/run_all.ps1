<#
PowerShell version of scripts/run_all.sh (same runs, same order, same behaviour), for Windows
machines without bash.

    .\scripts\run_all.ps1 1        # round 1 only (--limit 30)
    .\scripts\run_all.ps1 2        # round 2 only
    .\scripts\run_all.ps1          # round 1, then round 2

Environment variables (set with $env:NAME = "value" before running):
    TIERS            tiers to run, default "A B C D" (B includes the S8 tool-assisted track)
    RESULT_DIR       default results/ctx
    OLLAMA_URL       default http://localhost:11434
    COMPRESS_DEVICE  default auto

A failing run does not stop the script: it is printed, appended to
$RESULT_DIR/run_all_failures.log, and the next run starts. If a compress stage fails, its run
is skipped. At the end all failures are listed and the exit code is 1.
Safe to re-run: --resume auto skips finished runs and continues unfinished ones.
#>
param([string]$Rounds = "1 2")

$ErrorActionPreference = "Continue"
Set-Location (Split-Path -Parent $PSScriptRoot)

function Get-VenvPython([string]$venv) {
    if (Test-Path "$venv\Scripts\python.exe") { return "$venv\Scripts\python.exe" }
    if (Test-Path "$venv/bin/python") { return "$venv/bin/python" }
    return "python"
}

$PY = if ($env:PYTHON) { $env:PYTHON } else { Get-VenvPython ".venv" }
$CPY = if ($env:COMPRESS_PYTHON) { $env:COMPRESS_PYTHON } else { Get-VenvPython ".venv-compress" }
$env:PYTHONIOENCODING = "utf-8"

$QWEN = "qwen2.5-coder:7b-instruct"
$DEEPSEEK = "deepseek-coder:6.7b-instruct"
$ResultDir = if ($env:RESULT_DIR) { $env:RESULT_DIR } else { "results/ctx" }
$OllamaUrl = if ($env:OLLAMA_URL) { $env:OLLAMA_URL } else { "http://localhost:11434" }
$CompressDevice = if ($env:COMPRESS_DEVICE) { $env:COMPRESS_DEVICE } else { "auto" }
$Tiers = " " + $(if ($env:TIERS) { $env:TIERS } else { "A B C D" }) + " "
$FailLog = Join-Path $ResultDir "run_all_failures.log"
$script:Failed = @()
$script:Round = ""
New-Item -ItemType Directory -Force -Path $ResultDir | Out-Null

$W = '"weights": [3, 1, 1, 3]'                                    # S1 weights (reports/struct_weights_dev.md)
$STRUCT_W = "{$W}"
$LCZ_A = '{"compressor_model": "Qwen/Qwen2.5-Coder-1.5B-Instruct"}' # longcodezip, tiers A/C
$LCZ_B = '{"compressor_model": "Qwen/Qwen2.5-Coder-0.5B-Instruct"}' # longcodezip, tier B
$COMPRESSED = @("rag_fn_unixcoder", "rag_sw_unixcoder", "rag_paper_unixcoder", "longcodezip",
                "llmlingua", "llmlingua2", "longllmlingua")

# Windows PowerShell 5.1 (and PowerShell < 7.3) drops the double quotes inside arguments
# passed to native programs, which would break the JSON strategy args. Escape them there.
$LegacyQuoting = $PSVersionTable.PSVersion -lt [version]"7.3"
function ConvertTo-NativeArg([string]$s) {
    if ($LegacyQuoting) { return $s -replace '"', '\"' }
    return $s
}

function Add-Failure([string]$message) {
    $script:Failed += $message
    Write-Host "!!! FAILED $message" -ForegroundColor Red
    $stamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Add-Content -Path $FailLog -Value "$stamp round=$($script:Round) $message" -Encoding UTF8
}

function Invoke-Config([string]$model, [string]$strategy, [string]$sargs, [string]$budget, [string]$limit) {
    $extra = @()
    if ($budget -ne "-") { $extra += @("--budget", $budget) }
    if ($limit -ne "-") { $extra += @("--limit", $limit) }
    $label = "$model $strategy $sargs budget=$budget limit=$limit"
    $nativeArgs = ConvertTo-NativeArg $sargs
    if ($COMPRESSED -contains $strategy) {
        & $CPY -m repoqa_ctx.compress --strategy $strategy --strategy-args $nativeArgs `
            --device $CompressDevice @extra
        if ($LASTEXITCODE -ne 0) {
            Add-Failure "compress: $label (run skipped)"
            return
        }
    }
    & $PY -m repoqa_ctx.run --resume auto --result-dir $ResultDir --ollama-url $OllamaUrl `
        --model $model --strategy $strategy --strategy-args $nativeArgs @extra
    if ($LASTEXITCODE -ne 0) { Add-Failure "run: $label" }
}

function Invoke-TierABudgeted([string]$m, [string]$b, [string]$l) {
    Invoke-Config $m "rag_fn_bm25" "{}" $b $l
    Invoke-Config $m "rag_fn_bm25_plus" "{}" $b $l
    Invoke-Config $m "rag_fn_unixcoder" "{}" $b $l
    Invoke-Config $m "struct_bm25" $STRUCT_W $b $l
    Invoke-Config $m "index_select" "{}" $b $l
    Invoke-Config $m "cascade" "{}" $b $l
    Invoke-Config $m "longcodezip" $LCZ_A $b $l
}

function Invoke-TierA([string]$m, [string]$l) {
    Invoke-Config $m "full" "{}" "-" $l
    Invoke-Config $m "no_context" "{}" "-" $l
    Invoke-TierABudgeted $m "2048" $l
}

function Invoke-TierB([string]$m, [string]$l) {
    Invoke-Config $m "rag_sw_bm25" '{"window": 256}' "2048" $l
    Invoke-Config $m "rag_sw_bm25" '{"window": 512}' "2048" $l
    Invoke-Config $m "rag_sw_unixcoder" "{}" "2048" $l
    Invoke-Config $m "struct_bm25" "{}" "2048" $l
    Invoke-Config $m "struct_bm25" '{"weights": [3, 1, 1, 3], "skeleton": true}' "2048" $l
    Invoke-Config $m "index_select" '{"index": "doc"}' "2048" $l
    Invoke-Config $m "longllmlingua" "{}" "2048" $l
    Invoke-Config $m "llmlingua" "{}" "2048" $l
    Invoke-Config $m "llmlingua2" "{}" "2048" $l                       # force_tokens with newline and "?"
    Invoke-Config $m "llmlingua2" '{"force_tokens": ["?"]}' "2048" $l  # without the newline
    Invoke-Config $m "longcodezip" $LCZ_B "2048" $l
    Invoke-Config $m "rag_paper_unixcoder" "{}" "-" $l                 # paper version, no budget
    Invoke-Config $m "adaptive_k" "{`"signal`": `"margin`", $W}" "2048" $l   # S4
    Invoke-Config $m "adaptive_k" "{`"signal`": `"units`", $W}" "2048" $l
    Invoke-Config $m "adaptive_k" "{`"signal`": `"llm`", $W}" "2048" $l
    Invoke-Config $m "hyde_code" "{`"then`": `"s1`", $W}" "2048" $l         # S5
    Invoke-Config $m "hyde_code" "{`"then`": `"s3`", $W}" "2048" $l
    Invoke-Config $m "pair_verify" "{$W}" "2048" $l                          # S6
    Invoke-Config $m "graph_neighbors" "{$W}" "2048" $l                      # S7
    Invoke-Config $m "index_select" '{"index": "sum"}' "2048" $l            # X1-sum
    Invoke-Config $m "random_line" "{}" "2048" $l
    Invoke-Config $m "random_token" "{}" "2048" $l
}

function Invoke-TierBTool([string]$m, [string]$l) {
    Write-Host "--- tier B, tool-assisted track (dibantu alat): the system copies the answer"
    Invoke-Config $m "pointer" "{$W}" "-" $l
}

function Invoke-TierC([string]$m, [string]$l) {
    Invoke-TierABudgeted $m "1024" $l
    Invoke-TierABudgeted $m "4096" $l
}

function Test-Tier([string]$name) { return $Tiers.Contains(" $name ") }

foreach ($round in ($Rounds -split "\s+" | Where-Object { $_ })) {
    $script:Round = $round
    if ($round -eq "1") {
        Write-Host "=== round 1 (--limit 30), tiers:$Tiers"
        if (Test-Tier "A") { Invoke-TierA $QWEN "30" }
        if (Test-Tier "B") { Invoke-TierB $QWEN "30"; Invoke-TierBTool $QWEN "30" }
        if (Test-Tier "C") { Invoke-TierC $QWEN "30" }
        if (Test-Tier "D") { Invoke-TierA $DEEPSEEK "30" }
    } else {
        Write-Host "=== round 2: Qwen A (600), B (120), C (120); DeepSeek A (600), tiers:$Tiers"
        if (Test-Tier "A") { Invoke-TierA $QWEN "-" }
        if (Test-Tier "B") { Invoke-TierB $QWEN "120"; Invoke-TierBTool $QWEN "120" }
        if (Test-Tier "C") { Invoke-TierC $QWEN "120" }
        if (Test-Tier "D") { Invoke-TierA $DEEPSEEK "-" }
    }
}

if ($script:Failed.Count -gt 0) {
    Write-Host "=== $($script:Failed.Count) failed run(s) (also in $FailLog):" -ForegroundColor Red
    $script:Failed | ForEach-Object { Write-Host "  $_" }
    exit 1
}
Write-Host "=== all runs finished without errors"
