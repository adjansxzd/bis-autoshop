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
powershell -NoProfile -Command "Compress-Archive -Path 'dist\frontend\browser\*' -DestinationPath '%~dp0frontend_build.zip' -Force"
echo.
echo Done: frontend_build.zip is in the project folder. Upload it to PythonAnywhere (docs/DEPLOYMENT.md, step 4).
pause
