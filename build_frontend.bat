@echo off
REM Builds the Angular site for the server and packs it into frontend_build.zip (see docs/DEPLOYMENT.md)
cd /d "%~dp0src\frontend"
call npm install
call npm run build
if errorlevel 1 (
  echo Build failed.
  pause
  exit /b 1
)
REM tar (built into Windows 10/11) writes a standard zip with "/" in paths, so Linux unzip on the server reads it cleanly
if exist "%~dp0frontend_build.zip" del "%~dp0frontend_build.zip"
tar -a -c -f "%~dp0frontend_build.zip" -C dist\frontend\browser .
echo.
echo Done: frontend_build.zip is in the project folder. Upload it to PythonAnywhere (docs/DEPLOYMENT.md, step 4).
pause
