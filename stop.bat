@echo off
:: stop.bat — CollabLens service stopper (Command Prompt)
cd /d "%~dp0"
node "%~dp0scripts\stop-services.js"

