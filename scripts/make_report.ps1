<#
PowerShell version of scripts/make_report.sh. Summarizes every run under results/ctx into
reports/<date>_lab/ (to commit and push back):
    summary.md / summary.csv          test split (main report)
    summary_all.md / summary_all.csv  all 600 tasks (comparison with the papers)

    .\scripts\make_report.ps1
#>
$ErrorActionPreference = "Stop"
Set-Location (Split-Path -Parent $PSScriptRoot)

$PY = if ($env:PYTHON) { $env:PYTHON } elseif (Test-Path ".venv\Scripts\python.exe") { ".venv\Scripts\python.exe" } else { "python" }
$env:PYTHONIOENCODING = "utf-8"
$ResultDir = if ($env:RESULT_DIR) { $env:RESULT_DIR } else { "results/ctx" }
$Out = if ($env:REPORT_DIR) { $env:REPORT_DIR } else { "reports/$(Get-Date -Format 'yyyy-MM-dd')_lab" }
New-Item -ItemType Directory -Force -Path $Out | Out-Null

& $PY -m repoqa_ctx.summarize $ResultDir --split test --by-language --out "$Out/summary.md"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $PY -m repoqa_ctx.summarize $ResultDir --split all --by-language --out "$Out/summary_all.md"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Write-Host "Wrote $Out/summary.md, summary.csv, summary_all.md, summary_all.csv"
