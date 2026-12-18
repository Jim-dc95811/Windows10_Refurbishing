@echo off
cd /d "%~dp0"
echo Serving the continuous feed to OTHER machines on the network.
echo (If Windows Firewall asks, click Allow so the other machine can reach this box.)
echo The address to open on the OTHER machine is printed below.
echo.
where /q python && goto :runpython
py transport_server.py
goto :done
:runpython
python transport_server.py
:done
pause
