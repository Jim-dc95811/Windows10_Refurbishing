@echo off
cd /d "%~dp0"
echo Starting the Browser Recorder at  http://localhost:8823/
echo Leave this window open while you record. Press Ctrl+C or close it when done.
echo.
start "" http://localhost:8823/
where /q python && goto :runpython
py recorder_server.py
goto :done
:runpython
python recorder_server.py
:done
pause
