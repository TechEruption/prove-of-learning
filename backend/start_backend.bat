@echo off
REM ===================================================================
REM Proof of Learning — Backend Startup Script (Windows)
REM ===================================================================

cd /d "%~dp0"
cls

echo ===================================================================
echo PROOF OF LEARNING - BACKEND STARTUP
echo ===================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found in PATH
    echo Install Python 3.10+ from python.org
    pause
    exit /b 1
)

echo [1/4] Checking Python...
python --version
echo OK
echo.

REM Check if pip packages installed
echo [2/4] Checking dependencies...
pip show fastapi >nul 2>&1
if errorlevel 1 (
    echo ERROR: FastAPI not installed
    echo Running: pip install -r requirements.txt
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install requirements
        pause
        exit /b 1
    )
)
echo OK
echo.

REM Check if .env exists
echo [3/4] Checking configuration...
if not exist ".env" (
    echo ERROR: .env file not found
    echo Create .env with DATABASE_URL and other settings
    echo See .env.example for template
    pause
    exit /b 1
)
echo .env found
echo OK
echo.

REM Check database
echo [4/4] Running diagnostic...
python diagnose.py
if errorlevel 1 (
    pause
    exit /b 1
)
echo.

echo ===================================================================
echo Starting Backend Server...
echo ===================================================================
echo.
echo Backend will be available at: http://127.0.0.1:8000
echo API Documentation: http://127.0.0.1:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo.

set PYTHONPATH=%CD%
python main.py

pause
