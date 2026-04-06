@echo off
REM Jaden Full Stack Website - Windows Startup Script
setlocal enabledelayedexpansion

echo.
echo =============================================
echo Jaden Full Stack Website - Starting
echo =============================================
echo.

REM Change to script directory
cd /d "%~dp0"

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    echo.
    pause
    exit /b 1
)

REM Check if pip is available
pip --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: pip is not available
    pause
    exit /b 1
)

echo [1/4] Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo Virtual environment created.
) else (
    echo Virtual environment already exists.
)

echo.
echo [2/4] Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo [3/4] Installing dependencies...
pip install -r requirements.txt --quiet
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo [4/4] Starting Flask server...
echo.
echo =============================================
echo Server is running on http://localhost:5000
echo Admin panel: http://localhost:5000/admin
echo Press Ctrl+C to stop the server
echo =============================================
echo.

REM Start the Flask app
python server.py

pause
