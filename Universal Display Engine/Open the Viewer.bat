@echo off
rem ============================================================
rem  Universal Display Engine - one-click launcher
rem  Checks for Python, offers to install it if missing,
rem  then starts the local viewer and opens your browser.
rem ============================================================
setlocal
pushd "%~dp0"
title Universal Display Engine

rem ---- find a real Python 3 ------------------------------------------
set "PYEXE="

rem try the Windows Python launcher first
py -3 --version >nul 2>&1 && set "PYEXE=py -3"
if defined PYEXE goto haspy

rem try plain python, but make sure it is REAL (not the Microsoft Store stub)
for /f "delims=" %%V in ('python --version 2^>^&1') do set "PYVER=%%V"
echo %PYVER% | findstr /I /C:"Python 3" >nul && set "PYEXE=python"
if defined PYEXE goto haspy

rem ---- no Python found: offer to install, never silently ------------
echo.
echo   Python 3 was not found on this PC.
echo   The viewer needs it to run its small local web server.
echo.
where winget >nul 2>&1 && goto offerwinget
goto offerweb

:offerwinget
echo   Press  I  to install Python now with winget,
echo   or     D  to open the official download page instead.
echo.
set "CH="
set /p CH="   Your choice [I/D]: "
if /I "%CH%"=="I" goto dowinget
goto offerweb

:dowinget
echo.
echo   Installing Python 3 with winget - watch for any prompts...
winget install -e --id Python.Python.3.12
echo.
echo   When it finishes: close this window and run this file again.
goto end

:offerweb
echo.
echo   Opening the Python download page in your browser.
echo   Install Python 3 - be sure to tick  "Add python.exe to PATH"  -
echo   then close this window and run this file again.
start "" "https://www.python.org/downloads/windows/"
goto end

rem ---- Python is present: start the viewer --------------------------
:haspy
echo   Found Python:  %PYEXE%
echo.
echo   Opening the viewer in your browser:
echo       http://localhost:8080/index.html
echo.
echo   Keep THIS window open while you use the viewer.
echo   Close it, or press Ctrl+C, to stop.
echo.
start "" "http://localhost:8080/index.html"
%PYEXE% "server\serve.py" --dir "." --port 8080

:end
popd
echo.
pause
endlocal
