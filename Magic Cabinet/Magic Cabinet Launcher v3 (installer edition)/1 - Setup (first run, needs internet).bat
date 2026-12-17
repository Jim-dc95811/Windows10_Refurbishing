@echo off
setlocal enableextensions
cd /d "%~dp0"
title Magic Cabinet - Setup (first run)

echo ============================================================
echo    MAGIC CABINET  -  SETUP   (run this once, with internet)
echo ============================================================
echo.
echo This checks for Python 3 and installs the libraries the
echo video hub and audio service need. Run it on the VM that
echo will CAPTURE and serve the screen. Internet is needed ONLY
echo for this one-time setup; after it, the box can go offline.
echo.

REM --- is Python already here? ---
set "PY=py -3"
where py >nul 2>&1 && goto :haspy
set "PY=python"
where python >nul 2>&1 && goto :haspy
goto :nopy

:nopy
echo Python 3 was NOT found on this machine.
echo.
where winget >nul 2>&1 && goto :wingetpy
echo Opening the official Python download page in your browser.
echo   1) Download Python 3 (latest).
echo   2) RUN the installer and TICK  "Add python.exe to PATH".
echo   3) When it finishes, CLOSE this window and run Setup again.
start "" https://www.python.org/downloads/windows/
goto :end

:wingetpy
echo Installing Python 3 via winget (a prompt may ask you to approve)...
winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
echo.
echo ------------------------------------------------------------
echo  Python was requested through winget.
echo  IMPORTANT: CLOSE this window and run Setup AGAIN, so Windows
echo  picks up the new PATH and Setup can finish the libraries.
echo  If winget could not install it, use python.org instead:
echo    https://www.python.org/downloads/windows/   (tick Add to PATH)
echo ------------------------------------------------------------
goto :end

:haspy
echo Found Python:
%PY% --version
echo.
echo Installing / updating the required libraries (this can take a minute)...
echo    video hub : dxcam  opencv-python  numpy
echo    audio     : PyAudioWPatch
echo.
%PY% -m pip install --upgrade pip
%PY% -m pip install --upgrade dxcam opencv-python numpy PyAudioWPatch
echo.
echo ------------------------------------------------------------
echo  Verifying the installs:
set "OK=1"
%PY% -c "import dxcam, cv2, numpy"
if errorlevel 1 goto :vfail
echo    VIDEO deps  : OK
goto :checkaudio
:vfail
echo    VIDEO deps  : FAILED  (see the pip output above)
set "OK=0"
:checkaudio
%PY% -c "import pyaudiowpatch"
if errorlevel 1 goto :afail
echo    AUDIO dep   : OK
goto :verdict
:afail
echo    AUDIO dep   : FAILED  (see the pip output above)
set "OK=0"
:verdict
echo ------------------------------------------------------------
echo.
if "%OK%"=="0" goto :incomplete

echo SETUP COMPLETE.  No other programs are required.
echo.
echo NEXT:
echo   - Double-click  "2 - Start Magic Cabinet.bat"  to run it.
echo   - On the VM, play your content in a player with HARDWARE
echo     ACCELERATION OFF (Edge/Chrome: Settings - System -
echo     "Use graphics acceleration when available" OFF, then restart it),
echo     or the capture cannot see the video.
goto :end

:incomplete
echo SETUP DID NOT FULLY COMPLETE - a library failed to install.
echo Re-run Setup on a working internet connection. If it keeps failing,
echo copy the red pip text above and send it over.

:end
echo.
pause
