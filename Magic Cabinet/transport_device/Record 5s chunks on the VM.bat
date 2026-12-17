@echo off
cd /d "%~dp0"
if not exist chunks mkdir chunks
del /q chunks\*.mp4 >nul 2>&1
echo Recording 20 seconds of THIS screen into 5-second chunks (video only)...
echo (Make sure the video you want is playing on THIS machine, HARDWARE ACCELERATION OFF in the browser.)
echo.
ffmpeg -y -f gdigrab -framerate 30 -i desktop -t 20 -c:v libx264 -preset veryfast -pix_fmt yuv420p -g 150 -keyint_min 150 -sc_threshold 0 -an -f segment -segment_time 5 -reset_timestamps 1 -segment_format mp4 chunks\chunk_%%03d.mp4
echo.
echo Done. Chunks are in the "chunks" folder. Now run "Start the transport server.bat".
pause
