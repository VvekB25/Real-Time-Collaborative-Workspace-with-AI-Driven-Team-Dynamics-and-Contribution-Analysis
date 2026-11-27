# stop.ps1 — CollabLens service stopper (PowerShell)
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $scriptDir
node "$scriptDir\scripts\stop-services.js"

