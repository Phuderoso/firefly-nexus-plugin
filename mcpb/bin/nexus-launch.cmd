#!/bin/sh
goto :WINDOWS_BATCH
# Unix entry: macOS and Linux hosts can execute this file through the shebang.
# Apps opened from the Dock often start with PATH=/usr/bin:/bin, so uv is also
# looked up in the usual install directories.
HERE=${0%/*}
[ "$HERE" = "$0" ] && HERE="."
ROOT=$(CDPATH= cd -- "$HERE/.." && pwd)

UV=""
if command -v uv >/dev/null 2>&1; then
  UV="uv"
else
  for d in "$HOME/.local/bin" "$HOME/.cargo/bin" /opt/homebrew/bin /usr/local/bin; do
    if [ -n "$d" ] && [ -x "$d/uv" ]; then
      UV="$d/uv"
      break
    fi
  done
fi

if [ -n "$UV" ]; then
  exec "$UV" run --directory "$ROOT" --project "$ROOT" --frozen --isolated --no-dev --no-build --no-config --no-python-downloads "$ROOT/src/server.py" "$@"
fi

printf '%s\n' \
  'Firefly Nexus could not start: "uv" was not found.' \
  'Looked on PATH and in ~/.local/bin, ~/.cargo/bin, /opt/homebrew/bin and /usr/local/bin.' \
  'Install uv, then restart the app:' \
  '  macOS / Linux:  curl -LsSf https://astral.sh/uv/install.sh | sh' \
  '  Homebrew:       brew install uv' \
  '  Windows:        powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"' \
  '  More options:   https://docs.astral.sh/uv/getting-started/installation/' \
  >&2
exit 127

:WINDOWS_BATCH
@echo off
rem Firefly Nexus launcher for plugin hosts on Windows.
rem Starts the locked server: uv run --frozen ... server.py, with firefly-nexus==0.3.4 pinned by hash in uv.lock.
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
