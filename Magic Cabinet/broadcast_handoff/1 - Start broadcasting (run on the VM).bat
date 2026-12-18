@echo off
title Broadcast Handoff
cd /d "%~dp0System Files"
set "PYEXE=python"
where py >nul 2>nul && set "PYEXE=py -3"
echo Starting the broadcast server...
start "Broadcast server" %PYEXE% broadcast_server.py
timeout /t 2 >nul
start "" http://localhost:8850/record
echo.
echo  The recorder just opened in your browser (this VM).
echo  Click "Start broadcasting" and pick the tab playing your video.
echo.
echo  On the Win10 box, open this in ITS browser (try each IPv4 shown):
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /c:"IPv4"') do echo     http://%%a:8850/view
echo.
echo  Leave this window open while broadcasting. Close it to stop.
pause
