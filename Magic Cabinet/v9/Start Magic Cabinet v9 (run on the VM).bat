@echo off
cd /d "%~dp0"
title Magic Cabinet v9.1
where /q python && (python "System Files\relay_server.py") || (py "System Files\relay_server.py")
pause
