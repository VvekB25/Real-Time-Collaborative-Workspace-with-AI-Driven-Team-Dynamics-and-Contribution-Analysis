@echo off
:: start.bat — CollabLens unified launcher (Command Prompt / double-click)
:: Usage:
::   start.bat               → dev mode (all services + Cloudflare tunnel)
::   start.bat --no-mongo    → skip starting mongod
::   start.bat --no-tunnel   → skip Cloudflare tunnel
::   start.bat --prod        → production mode

setlocal
cd /d "%~dp0"

echo.
echo   CollabLens -- Starting All Services
echo.

node "%~dp0scripts\start-services.js" %*

