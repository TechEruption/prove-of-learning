@echo off
REM ===================================================================
REM Proof of Learning — Complete System Startup (Windows)
REM ===================================================================
REM This script starts both backend and frontend automatically
REM ===================================================================

setlocal enabledelayedexpansion

cd /d "%~dp0"
cls

echo ===================================================================
echo PROOF OF LEARNING - COMPLETE SYSTEM STARTUP
echo ===================================================================
echo.

REM Check prerequisites
echo [CHECKING PREREQUISITES]
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python not installed
    echo Install Python 3.10+ from python.org
    pause
    exit /b 1
)
echo ✅ Python installed

node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Node.js not installed
    echo Install Node.js 16+ from nodejs.org
    pause
    exit /b 1
)
echo ✅ Node.js installed

where psql >nul 2>&1
if errorlevel 1 (
    echo ⚠️  WARNING: PostgreSQL client not in PATH
    echo Verify PostgreSQL server is running
)
echo.

REM Get project root
set SCRIPT_DIR=%~dp0
echo Project location: %SCRIPT_DIR%
echo.

REM Check backend/requirements.txt
if not exist "backend\requirements.txt" (
    echo ❌ ERROR: backend\requirements.txt not found
    pause
    exit /b 1
)
echo ✅ Backend requirements found

if not exist "frontend\package.json" (
    echo ❌ ERROR: frontend\package.json not found
    pause
    exit /b 1
)
echo ✅ Frontend package.json found
echo.

REM Create .env if doesn't exist
if not exist ".env" (
    echo Creating template .env file...
    call (
        echo # Database
        echo DATABASE_URL=postgresql://postgres:password@localhost:5432/pol_db
        echo.
        echo # Auth
        echo SECRET_KEY=your-super-secret-jwt-key-change-this-in-production
        echo ALGORITHM=HS256
        echo ACCESS_TOKEN_EXPIRE_MINUTES=1440
        echo.
        echo # Anthropic
        echo ANTHROPIC_API_KEY=sk-ant-your-api-key-here
        echo.
        echo # Blockchain
        echo PRIVATE_KEY=your-wallet-private-key-for-minting
        echo POLYGON_RPC_URL=https://rpc-mumbai.maticvigil.com
        echo CONTRACT_ADDRESS=0x
        echo.
        echo # IPFS
        echo PINATA_API_KEY=
        echo.
        echo # App
        echo DEBUG=True
    ) > .env
    echo ✅ Created .env template
    echo.
    echo ⚠️  UPDATE .env with your settings before continuing!
) else (
    echo ✅ .env file exists
)
echo.

echo ===================================================================
echo STARTING SERVICES
echo ===================================================================
echo.

REM Install backend dependencies if needed
echo Installing backend dependencies...
cd backend
pip install -q -r requirements.txt >nul 2>&1
if errorlevel 1 (
    echo Installing backend dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Failed to install backend dependencies
        pause
        exit /b 1
    )
)
cd ..
echo ✅ Backend dependencies ready
echo.

REM Install frontend dependencies if needed
echo Installing frontend dependencies...
cd frontend
if not exist "node_modules" (
    call npm install -q >nul 2>&1
    if errorlevel 1 (
        echo Installing frontend dependencies...
        call npm install
        if errorlevel 1 (
            echo ❌ Failed to install frontend dependencies
            pause
            exit /b 1
        )
    )
)
cd ..
echo ✅ Frontend dependencies ready
echo.

REM Create .env.local for frontend if needed
if not exist "frontend\.env.local" (
    echo VITE_API_URL=http://localhost:8000 > frontend\.env.local
    echo ✅ Created frontend\.env.local
)
echo.

echo ===================================================================
echo READY TO START SERVICES
echo ===================================================================
echo.
echo This will open two new terminal windows:
echo   1. Backend on port 8000 (FastAPI)
echo   2. Frontend on port 3000 (React+Vite)
echo.
echo After both start, visit: http://localhost:3000
echo.
echo Press any key to continue...
pause >nul
echo.

REM Start backend in new window
echo Starting Backend Server...
start "Proof of Learning - Backend" cmd /k "cd /d "%SCRIPT_DIR%backend" && set PYTHONPATH=. && python main.py"
timeout /t 2 >nul

REM Start frontend in new window
echo Starting Frontend Dev Server...
start "Proof of Learning - Frontend" cmd /k "cd /d "%SCRIPT_DIR%frontend" && npm run dev"

echo.
echo ===================================================================
echo ✅ STARTUP COMPLETE
echo ===================================================================
echo.
echo Backend: http://localhost:8000
echo   - API: http://localhost:8000/docs
echo   - Health: http://localhost:8000/health
echo.
echo Frontend: http://localhost:3000
echo.
echo Both services are starting in separate windows...
echo.
echo FIRST TIME SETUP:
echo 1. Wait 5-10 seconds for both services to fully start
echo 2. Open browser to http://localhost:3000
echo 3. Create an account and test!
echo.
echo TROUBLESHOOTING:
echo - If backend fails: Check PostgreSQL is running
echo - If frontend fails: Check Node.js is installed
echo - Check .env has correct DATABASE_URL
echo.
echo Press any key to exit this window...
pause >nul
