@echo off
setlocal
cd /d "%~dp0"
title PRODIGY'S GRASSY - SETUP
color 0A
echo.
echo +-------------------------------------------------------+
echo ^|              PRODIGY'S GRASSY - SETUP                ^|
echo ^|       Dependencies? We keep the garden lean.         ^|
echo +-------------------------------------------------------+
where py >nul 2>nul
if errorlevel 1 (
 echo [MISSING] Python 3 launcher. Install Python 3 first.
 pause
 exit /b 1
)
py -3 --version
if not exist config mkdir config
if not exist logs mkdir logs
if not exist outputs mkdir outputs
if not exist inputs mkdir inputs
if not exist config\local.env (
 >config\local.env echo ORACLE_USER=SYSTEM
 >>config\local.env echo ORACLE_PASSWORD=oracle
 >>config\local.env echo ORACLE_CONNECT_SUFFIX=
 echo [PRIVATE] Created local Oracle config. Git ignores this file.
) else echo [OK] Local Oracle config already exists.
where sqlplus >nul 2>nul
if errorlevel 1 (echo [OPTIONAL FOR DBMS] SQL*Plus not in PATH.) else echo [OK] SQL*Plus detected.
where tshark >nul 2>nul
if errorlevel 1 echo [OPTIONAL] TShark not detected. Offline PCAP reader works without it.
where wsl >nul 2>nul
if errorlevel 1 echo [OPTIONAL] WSL not detected. Python simulation fallbacks are included.
echo.
echo [DONE] Run RUN_LABS.bat
pause
endlocal
