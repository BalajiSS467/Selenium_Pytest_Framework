@echo off
echo =========================================
echo Running Selenium Sanity Tests
echo =========================================

REM Move to project root (where run.bat is located)
cd /d "%~dp0"

REM Run pytest using venv Python (DO NOT use plain pytest)
.\venv\Scripts\python -m pytest -v -s -m sanity .\testCases

pause
