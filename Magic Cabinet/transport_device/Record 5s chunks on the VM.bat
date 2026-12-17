@echo off
cd /d "%~dp0"
if not exist chunks mkdir chunks
del /q chunks\*.mp4 >nul 2>&1
echo Recording 20 seconds of THIS screen WITH its sound, into 5-second chunks...
echo (Play the video you want on THIS machine with sound ON and HARDWARE ACCELERATION OFF in the browser.)
echo.
ffmpeg -y -f gdigrab -framerate 30 -i desktop -f dshow -i audio="virtual-audio-capturer" -map 0:v -map 1:a -c:v libx264 -preset veryfast -pix_fmt yuv420p -g 150 -keyint_min 150 -sc_threshold 0 -c:a aac -b:a 160k -f segment -segment_time 5 -reset_timestamps 1 -segment_format mp4 chunks\chunk_%%03d.mp4
echo.
echo Done. Chunks are in the chunks folder. Now run "Start the transport server.bat".
pause
