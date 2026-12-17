@echo off
setlocal enableextensions
cd /d "%~dp0"
title Magic Cabinet - launcher

echo ============================================================
echo    MAGIC CABINET  -  start the video hub + audio service
echo ============================================================
echo.

REM --- all three runtime files must sit in this folder (goto, no paren-blocks) ---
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

REM ------------------------------------------------------------
REM  Each service runs in its OWN window as a DIRECT child of cmd
REM  (no pipe), so closing that window stops the service.
REM  Python is run with -u (UNBUFFERED) and its stdout+stderr are
REM  redirected to a log file -- that is the built-in error logger,
REM  and -u makes it write live instead of buffering to nothing.
REM  The windows run from THIS folder, so the relative paths below
REM  resolve here and carry no spaces (nothing to quote).
REM ------------------------------------------------------------

echo Starting VIDEO HUB  (port 8810)   log: logs\video_hub.log
start "Magic Cabinet - VIDEO HUB :8810" cmd /k "%PY% -u brick6_vm_hub.py 1>logs\video_hub.log 2>&1"

echo Starting AUDIO      (port 8811)   log: logs\audio.log
start "Magic Cabinet - AUDIO :8811" cmd /k "%PY% -u cabinet_audio.py 1>logs\audio.log 2>&1"

echo.
echo ------------------------------------------------------------
echo  Two service windows just opened (titled VIDEO HUB / AUDIO).
echo  They look mostly blank ON PURPOSE - all their output, and any
echo  crash traceback, is written to the log files, not the screen:
echo       %~dp0logs\video_hub.log
echo       %~dp0logs\audio.log
echo  (fresh each run; open them if something misbehaves.)
echo.
echo  OPEN THE MAP on the viewing machine:
echo       http://THIS-VM-LAN-IP:8810/
echo       (on this VM itself:  http://localhost:8810/ )
echo.
echo  REMINDER - the player showing the content on THIS VM must have
echo  HARDWARE ACCELERATION OFF or the capture cannot see the video
echo  (Edge/Chrome: Settings - System - "Use graphics acceleration" OFF, restart).
echo.
echo  TO STOP a service: CLOSE its window (that now kills it cleanly),
echo  or press Ctrl+C inside it.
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
