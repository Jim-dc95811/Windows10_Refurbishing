@echo off
cd /d "%~dp0"
echo ============================================================
echo  PITCH RIG  -  step 2 of 2  (run this ON THE VM, too)
echo  Serves the feed + the PITCH METER to the Win10 box on the LAN.
echo  It will print the exact URL to open on the Win10 box below.
echo ============================================================
echo.
where py >nul 2>nul && (py -3 measure_transport_server.py) || (python measure_transport_server.py)
echo.
pause
