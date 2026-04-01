@echo off
REM ============================================
REM Proof of Learning - Startup Script
REM ============================================

setlocal enabledelayedexpansion

echo.
echo ╔════════════════════════════════════════════╗
echo ║  Proof of Learning - Full System Startup   ║
echo ╚════════════════════════════════════════════╝
echo.

cd /d "d:\BLOCKCHAIN PROJECT\prove of learning"

REM Check if Python is installed
echo [1/5] Checking Python environment...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found! Install Python 3.10+
    exit /b 1
)
echo ✅ Python found

REM Check if Node.js is installed
echo [2/5] Checking Node.js environment...
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js not found! Install Node.js 18+
    exit /b 1
)
echo ✅ Node.js found

REM Activate Python venv
echo [3/5] Activating Python virtual environment...
call backend\.venv\Scripts\activate.bat >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Virtual environment not found, creating...
    python -m venv backend\.venv
    call backend\.venv\Scripts\activate.bat
    pip install -r backend\requirements.txt
)
echo ✅ Virtual environment activated

REM Check backend dependencies
echo [4/5] Verifying backend dependencies...
python -c "import fastapi; import sqlalchemy; import anthropic; import web3" >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Installing missing dependencies...
    pip install -r backend\requirements.txt
)
echo ✅ Backend dependencies OK

REM Check frontend dependencies
echo [5/5] Verifying frontend dependencies...
if not exist "frontend\node_modules" (
    echo ⚠️  Installing frontend dependencies...
    cd frontend
    call npm install
    cd ..
)
echo ✅ Frontend dependencies OK

echo.
echo ╔════════════════════════════════════════════╗
echo ║  ✅ All systems ready for launch!          ║
echo ╚════════════════════════════════════════════╝
echo.
echo Usage:
echo   Backend:   python backend\main.py
echo   Frontend:  npm run dev (from frontend folder)
echo   Docs:      http://localhost:8000/docs
echo.
echo.
pause
