@echo off
setlocal
cd /d "%~dp0"
title PRODIGY'S GRASSY - GIT PUSH
color 0A
where git >nul 2>nul
if errorlevel 1 (
 echo [ERROR] Git is not installed or not in PATH.
 pause
 exit /b 1
)
git rev-parse --is-inside-work-tree >nul 2>nul
if errorlevel 1 git init
git branch -M main
git add .
git status --short
set /p MSG=Commit message [Update Prodigy's Grassy]:
if "%MSG%"=="" set MSG=Update Prodigy's Grassy
git commit -m "%MSG%"
if errorlevel 1 (
 echo [INFO] Nothing committed or Git identity needs configuration.
 pause
 exit /b 1
)
git remote get-url origin >nul 2>nul
if errorlevel 1 git remote add origin https://github.com/rdineshr176-ux/prodigys-grassy.git
git push -u origin main
if errorlevel 1 (echo [ERROR] Push failed. Check GitHub authentication.) else echo [SUCCESS] Pushed to prodigys-grassy.
pause
endlocal
