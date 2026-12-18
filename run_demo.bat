@echo off
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" live_demo.py
) else (
  python live_demo.py
)
if errorlevel 1 pause
