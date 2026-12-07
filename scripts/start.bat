@echo off
cd /d "%~dp0.."
python -m backend.api.server
pause
