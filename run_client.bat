@echo off
cd /d %~dp0\client_web

echo === START CLIENT ===
python -m http.server 5500

pause
