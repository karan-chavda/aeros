@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  echo Install Python 3.13 from python.org first, with the Python launcher enabled.
  pause
  exit /b 1
)
if not exist .venv\Scripts\python.exe py -3.13 -m venv .venv
if errorlevel 1 goto fail
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto fail
echo.
echo AEROS is starting. Open http://127.0.0.1:8000 in your browser.
.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
pause
exit /b
:fail
echo Setup failed. Check the error above and confirm Python 3.13 is installed.
pause
