@echo off
cd /d "%~dp0"
echo ============================================================
echo  PITCH RIG  -  step 1 of 2  (run this ON THE VM)
echo  Starts the tone-sender server and opens it in a browser.
echo ============================================================
echo.
where py >nul 2>nul && (start "pitch-recorder" py -3 recorder_server.py) || (start "pitch-recorder" python recorder_server.py)
timeout /t 2 >nul
start "" http://127.0.0.1:8823/
echo A browser tab opened: the TONE SENDER.
echo   - set minutes (3 is a good test), click "Start sending".
echo   - it records a known 1000 Hz tone + a frame counter, continuously.
echo Leave this window AND the little server window open while testing.
echo.
pause
