@echo off
cd /d "%~dp0.."
python backend/services/build_data.py
if errorlevel 1 exit /b 1
python backend/services/build_experience.py
if errorlevel 1 exit /b 1
python backend/services/build_attrition.py
if errorlevel 1 exit /b 1
python backend/services/build_employee360.py
if errorlevel 1 exit /b 1
python backend/services/build_planning.py
if errorlevel 1 exit /b 1
pause
