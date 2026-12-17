@echo off
cd /d "%~dp0"
echo Serving the transport device on port 8822.
echo On the Win10 box, open a browser to:   http://THIS-VM-IP:8822/
echo (find THIS-VM-IP with ipconfig on this VM; press Ctrl+C to stop)
echo.
python transport_server.py --dir chunks --port 8822
pause
