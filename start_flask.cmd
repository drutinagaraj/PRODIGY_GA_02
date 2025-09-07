@echo off
setlocal

rem Change to this script's directory
cd /d "%~dp0"

rem Check for existing venv and ensure it's not using Python 3.12/3.13
if exist ".venv\Scripts\python.exe" (
	for /f "delims=" %%V in ('".\.venv\Scripts\python.exe" -c "import sys; print(sys.version)" 2^>nul') do set PYVER=%%V
	echo Detected existing venv Python: %PYVER%
	echo %PYVER% | findstr /C:"3.12" /C:"3.13" >nul
	if %errorlevel%==0 (
		echo Recreating venv with Python 3.11 (or default) for compatibility...
		rmdir /s /q .venv
	)
)

:CREATE_VENV
if not exist ".venv\Scripts\python.exe" (
	echo Creating virtual environment (trying Python 3.11)...
	py -3.11 -m venv .venv 2>nul
	if errorlevel 1 (
		echo Python 3.11 not found, falling back to default Python...
		py -3 -m venv .venv 2>nul || python -m venv .venv
	)
)

if not exist ".venv\Scripts\python.exe" (
	echo Failed to create virtual environment. Please install Python (prefer 3.11).
	echo Detected Python installations:
	py -0p
	pause
	exit /b 1
)

set "PYEXE=%CD%\.venv\Scripts\python.exe"
echo Using interpreter: %PYEXE%

"%PYEXE%" -m pip install --upgrade pip setuptools wheel

rem Install requirements (includes pinned huggingface_hub to avoid cached_download error)
"%PYEXE%" -m pip install -r requirements.txt

rem Quick check diffusers/huggingface_hub
"%PYEXE%" -c "import diffusers, huggingface_hub as h; print('diffusers', diffusers.__version__, 'hub', h.__version__)"

echo.
echo Starting Flask app at http://localhost:5000
echo Press Ctrl+C to stop.
"%PYEXE%" run_flask.py

endlocal
pause 