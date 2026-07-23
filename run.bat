@echo off
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
    echo Python was not found on PATH. Install it from https://python.org and try again.
    pause
    exit /b 1
)

start "Bike Park Finder Server (close this window to stop)" cmd /k python serve.py
timeout /t 1 /nobreak >nul
start http://localhost:8010
