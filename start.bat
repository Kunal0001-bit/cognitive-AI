@echo off
setlocal
:: Always run from the directory where this .bat file lives
cd /d "%~dp0"

echo ============================================================
echo   Cognitive AI V3  --  Desktop GUI Launcher
echo ============================================================

:: Require Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not found. Install Python 3.12+ and add it to PATH.
    pause & exit /b 1
)

:: Create virtual environment if missing
if not exist "venv" (
    echo [*] Creating virtual environment...
    python -m venv venv
)

:: Activate venv
call venv\Scripts\activate.bat

:: Upgrade pip using python -m pip (the correct way inside a venv)
echo [*] Upgrading pip...
python -m pip install --upgrade pip --quiet

:: Install all project dependencies
echo [*] Installing dependencies...
python -m pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Dependency installation failed.
    pause & exit /b 1
)

:: Create .env from example if missing
if not exist ".env" (
    echo [!] .env not found -- copying from .env.example
    copy .env.example .env >nul
    echo.
    echo  Please open .env and paste your GROQ_API_KEY, then re-run this script.
    echo.
    pause & exit /b 1
)

:: Launch the GUI
echo [*] Starting Cognitive AI V3...
python launcher.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Application exited with an error. Check logs\app.log for details.
    pause
)

endlocal
