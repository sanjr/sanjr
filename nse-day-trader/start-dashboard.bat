@echo off
REM Double-click: starts the NSE Day Trader dashboard and opens it in your browser.
REM Your files (config, paper trades) go in a "trader" folder next to this file.
cd /d "%~dp0"
where python >nul 2>nul && (python web\app.py --open --trader-dir "%~dp0trader") || (py web\app.py --open --trader-dir "%~dp0trader")
pause
