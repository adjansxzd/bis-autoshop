@echo off
cd /d "%~dp0src\backend"
REM installs new packages and applies new migrations from teammates (fast when nothing changed)
.venv\Scripts\python.exe -m pip install -q -r requirements.txt
.venv\Scripts\python.exe manage.py migrate
.venv\Scripts\python.exe manage.py runserver 8000
