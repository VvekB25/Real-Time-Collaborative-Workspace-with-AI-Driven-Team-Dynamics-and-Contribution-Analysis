# start.ps1 — CollabLens unified launcher (PowerShell)
# Usage:
#   .\start.ps1              → dev mode (all services + Cloudflare tunnel)
#   .\start.ps1 --no-mongo   → skip starting mongod
#   .\start.ps1 --no-tunnel  → skip Cloudflare tunnel
#   .\start.ps1 --prod       → production build/preview mode

$ErrorActionPreference = 'Stop'
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $scriptDir

Write-Host ""
Write-Host "  CollabLens — Starting All Services" -ForegroundColor Cyan
Write-Host ""

# Pass through any extra args to the Node orchestrator
$extraArgs = $args -join ' '
node "$scriptDir\scripts\start-services.js" $extraArgs

