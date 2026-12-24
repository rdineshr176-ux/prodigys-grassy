@echo off
setlocal
cd /d "%~dp0"
title PRODIGY'S GRASSY - CYBER LAB TERMINAL
color 0A
echo [GRASSY BOOT] Waking up the terminal garden...
where py >nul 2>nul
if errorlevel 1 (
 echo [ERROR] Python 3 launcher not found. Install Python 3 and enable PATH.
 pause
 exit /b 1
)
rem Add --skip-animation to this command to bypass the animated intro.
py -3 core\launcher.py %*
if errorlevel 1 pause
endlocal
