@echo off
cd /d "%~dp0"
echo Recorder at  http://localhost:8823/   (record here, on THIS machine)
echo Set the segment length, then record. Leave this window open while recording.
echo.
start "" http://localhost:8823/
where /q python && goto :runpython
py recorder_server.py
goto :done
:runpython
python recorder_server.py
:done
pause
