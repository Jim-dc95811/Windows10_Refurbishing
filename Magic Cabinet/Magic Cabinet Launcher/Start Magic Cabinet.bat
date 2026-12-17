@echo off
setlocal enableextensions
cd /d "%~dp0"
title Magic Cabinet - launcher

echo ============================================================
echo    MAGIC CABINET  -  start the video hub + audio service
echo ============================================================
echo.

REM --- all three files must sit in this folder (no paren-blocks; use goto) ---
if not exist "%~dp0brick6_vm_hub.py"   goto :missing
if not exist "%~dp0cabinet_audio.py"   goto :missing
if not exist "%~dp0brick6_viewer.html" goto :missing

REM --- find Python (prefer the py launcher, fall back to python) ---
set "PY=py -3"
where py >nul 2>&1 && goto :havepy
set "PY=python"
where python >nul 2>&1 && goto :havepy
echo ERROR: Python 3 was not found on PATH.
echo Install it from python.org and tick "Add python.exe to PATH", then retry.
goto :end

:havepy
if not exist "%~dp0logs" mkdir "%~dp0logs"

REM --- one timestamped log pair per run (the built-in error logger) ---
for /f %%T in ('powershell -NoProfile -Command "Get-Date -Format yyyy-MM-dd_HHmmss"') do set "TS=%%T"
set "VLOG=%~dp0logs\video_hub_%TS%.log"
set "ALOG=%~dp0logs\audio_%TS%.log"

echo Starting VIDEO HUB  (port 8810)
echo    log: %VLOG%
start "Magic Cabinet - VIDEO HUB :8810" powershell -NoProfile -NoExit -Command "%PY% '%~dp0brick6_vm_hub.py' 2>&1 | Tee-Object -FilePath '%VLOG%'"

echo Starting AUDIO      (port 8811)
echo    log: %ALOG%
start "Magic Cabinet - AUDIO :8811" powershell -NoProfile -NoExit -Command "%PY% '%~dp0cabinet_audio.py' 2>&1 | Tee-Object -FilePath '%ALOG%'"

echo.
echo ------------------------------------------------------------
echo  Both services are starting in their own windows.
echo.
echo  OPEN THE MAP on the viewing machine:
echo     http://THIS-VM-LAN-IP:8810/
echo     (on this VM itself you can use http://localhost:8810/ )
echo.
echo  REMINDER - the player showing the content on THIS VM must have
echo  HARDWARE ACCELERATION OFF, or the capture cannot see the video:
echo     Edge/Chrome: Settings - System and performance -
echo                  turn OFF "Use graphics acceleration when available", restart.
echo.
echo  THE ERROR LOG for this run (full output + any crash traceback):
echo     %VLOG%
echo     %ALOG%
echo  If a service window vanished on its own, open its log to see why
echo  (a "ModuleNotFoundError" there means a pip install is needed).
echo.
echo  TO STOP: close the two service windows (or press Ctrl+C in each).
echo ------------------------------------------------------------
echo.
goto :end

:missing
echo ERROR: a required file is missing from this folder.
echo This folder must contain ALL FOUR of:
echo     Start Magic Cabinet.bat   (this file)
echo     brick6_vm_hub.py
echo     cabinet_audio.py
echo     brick6_viewer.html
echo Keep the .bat together with those three files and run it again.

:end
echo.
pause
