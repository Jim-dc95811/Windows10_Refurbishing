@echo off
cd /d "%~dp0"
title Magic Cabinet v8
echo Starting Magic Cabinet v8 ...
echo The recorder page will open on THIS machine (the VM).
echo The Win10 watch address is printed below - open it in a browser on the Win10 box.
echo.
where /q python && (python "System Files\relay_server.py") || (py "System Files\relay_server.py")
echo.
echo (server stopped)
pause
