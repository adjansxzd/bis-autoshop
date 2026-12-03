@echo off
REM First-time backend setup on Windows (run again after moving the folder or if the backend won't start)
cd /d "%~dp0src\backend"
if not exist .venv\Scripts\python.exe python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe manage.py migrate
.venv\Scripts\python.exe manage.py seed
echo.
echo Backend ready. Run start_backend.bat
pause
