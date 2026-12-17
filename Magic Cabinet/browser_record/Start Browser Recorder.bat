@echo off
cd /d "%~dp0"
echo Starting the Browser Recorder at  http://localhost:8823/
echo Leave this window open while you use it. Press Ctrl+C or close it when done.
echo.
start "" http://localhost:8823/
python -m http.server 8823
pause
