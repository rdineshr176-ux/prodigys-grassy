@echo off
setlocal
title PRODIGY'S GRASSY - CURL DOWNLOADER
color 0A
echo.
echo +-------------------------------------------------------+
echo ^|         PRODIGY'S GRASSY - CMD DOWNLOADER             ^|
echo ^|       Public GitHub repo. No Git required.           ^|
echo +-------------------------------------------------------+
echo.
where curl.exe >nul 2>nul
if errorlevel 1 (
 echo [ERROR] curl.exe was not found.
 pause
 exit /b 1
)
set "URL=https://github.com/rdineshr176-ux/prodigys-grassy/archive/refs/heads/main.zip"
set "ZIP=prodigys-grassy-main.zip"
set /p PROXY=Approved lab proxy URL (leave blank for direct connection):
if not defined PROXY goto DIRECT
set /p PROXY_USER=Proxy username:
echo.
echo [INFO] curl will request the proxy password interactively.
curl.exe --proxy "%PROXY%" --proxy-user "%PROXY_USER%" --location --fail --retry 2 --output "%ZIP%" "%URL%"
goto CHECK
:DIRECT
curl.exe --location --fail --retry 2 --output "%ZIP%" "%URL%"
:CHECK
if errorlevel 1 (
 echo.
 echo [FAILED] Download blocked or unavailable.
 echo Ask your lab administrator whether github.com is allowed and which proxy to use.
 echo Do not disable the firewall or bypass certificate checks.
 pause
 exit /b 1
)
where tar.exe >nul 2>nul
if errorlevel 1 (
 echo [ERROR] tar.exe not found. ZIP is downloaded to %CD%\%ZIP%.
 pause
 exit /b 1
)
tar.exe -xf "%ZIP%"
if errorlevel 1 (
 echo [ERROR] Could not extract %ZIP%.
 pause
 exit /b 1
)
echo.
echo [SUCCESS] Downloaded and extracted prodigys-grassy-main.
echo Next: cd prodigys-grassy-main
echo Then: SETUP.bat
echo Then: RUN_LABS.bat
pause
endlocal
