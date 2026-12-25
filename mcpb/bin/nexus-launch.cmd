@echo off
rem Firefly Nexus launcher for plugin hosts on Windows.
rem Starts the locked server: uv run --frozen ... server.py, with firefly-nexus==0.3.2 pinned by hash in uv.lock.
rem Apps opened from the desktop UI may start with a minimal PATH, so uv is also
rem looked up in the usual uv install locations.
set "ROOT=%~dp0.."
set "UV="
for /f "delims=" %%i in ('where uv 2^>nul') do if not defined UV set "UV=%%i"
if not defined UV if exist "%USERPROFILE%\.local\bin\uv.exe" set "UV=%USERPROFILE%\.local\bin\uv.exe"
if not defined UV if exist "%USERPROFILE%\.cargo\bin\uv.exe" set "UV=%USERPROFILE%\.cargo\bin\uv.exe"
if not defined UV goto missing
"%UV%" run --directory "%ROOT%" --project "%ROOT%" --frozen --isolated --no-dev --no-build --no-config --no-python-downloads "%ROOT%\src\server.py" %*
exit /b %errorlevel%

:missing
echo Firefly Nexus could not start: "uv" was not found. 1>&2
echo Looked on PATH and in %USERPROFILE%\.local\bin and %USERPROFILE%\.cargo\bin. 1>&2
echo Install uv, then restart the app: 1>&2
echo   Windows:   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex" 1>&2
echo   Or:        winget install --id=astral-sh.uv -e 1>&2
echo   More options: https://docs.astral.sh/uv/getting-started/installation/ 1>&2
exit /b 127
