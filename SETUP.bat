@echo off
REM ===================================================================
REM Proof of Learning — Automatic Setup & Fix (Windows)
REM ===================================================================
REM Run this ONCE to set up the entire project properly
REM ===================================================================

setlocal enabledelayedexpansion

cd /d "%~dp0"
cls

echo ===================================================================
echo PROOF OF LEARNING - AUTOMATIC SETUP
echo ===================================================================
echo.
echo This script will:
echo   1. Check system prerequisites
echo   2. Install all dependencies
echo   3. Create configuration files
echo   4. Verify database setup
echo   5. Prepare everything for startup
echo.
echo Press any key to continue...
pause >nul
echo.

REM ===================================================================
REM STEP 1: Check Prerequisites
REM ===================================================================
echo ===================================================================
echo STEP 1: CHECKING PREREQUISITES
echo ===================================================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python not installed
    echo.
    echo Please install Python 3.10 or higher:
    echo   https://www.python.org/downloads/
    echo.
    echo After installation, close and reopen this terminal.
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✅ Python %PYTHON_VERSION% installed

node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Node.js not installed
    echo.
    echo Please install Node.js 16 or higher:
    echo   https://nodejs.org/
    echo.
    echo After installation, close and reopen this terminal.
    pause
    exit /b 1
)

for /f %%i in ('node --version') do set NODE_VERSION=%%i
echo ✅ Node.js %NODE_VERSION% installed

psql --version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  PostgreSQL client not detected
    echo Your PostgreSQL server should be running
    echo Check Services: search for "postgresql" in Services.msc
)
echo.


REM ===================================================================
REM STEP 2: Install Backend Dependencies
REM ===================================================================
echo ===================================================================
echo STEP 2: INSTALLING BACKEND DEPENDENCIES
echo ===================================================================
echo.

cd backend
echo Installing Python packages from requirements.txt...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Error installing backend dependencies
    pause
    exit /b 1
)
echo ✅ Backend dependencies installed

REM Run backend diagnostic
echo.
echo Running backend diagnostic...
python diagnose.py
if errorlevel 1 (
    echo ❌ Backend diagnostic failed
    echo Check the errors above and fix them
    pause
    exit /b 1
)
cd ..
echo.


REM ===================================================================
REM STEP 3: Install Frontend Dependencies
REM ===================================================================
echo ===================================================================
echo STEP 3: INSTALLING FRONTEND DEPENDENCIES
echo ===================================================================
echo.

cd frontend
echo Installing npm packages...
call npm install
if errorlevel 1 (
    echo ❌ Error installing frontend dependencies
    pause
    exit /b 1
)
echo ✅ Frontend dependencies installed

if not exist ".env.local" (
    echo Creating .env.local...
    call (
        echo VITE_API_URL=http://localhost:8000
    ) > .env.local
    echo ✅ Created .env.local
)
cd ..
echo.


REM ===================================================================
REM STEP 4: Create Configuration Files
REM ===================================================================
echo ===================================================================
echo STEP 4: VERIFYING CONFIGURATION FILES
echo ===================================================================
echo.

if not exist ".env" (
    echo Creating .env template...
    (
        echo # ============================================
        echo # Proof of Learning - Configuration
        echo # ============================================
        echo.
        echo # DATABASE
        echo DATABASE_URL=postgresql://postgres:password@localhost:5432/pol_db
        echo.
        echo # AUTHENTICATION
        echo SECRET_KEY=your-super-secret-key-change-in-production-minimum-32-chars
        echo ALGORITHM=HS256
        echo ACCESS_TOKEN_EXPIRE_MINUTES=1440
        echo.
        echo # AI EVALUATION (Optional for MVP - can be blank if testing without AI)
        echo ANTHROPIC_API_KEY=sk-ant-your-api-key-from-console.anthropic.com
        echo.
        echo # BLOCKCHAIN
        echo PRIVATE_KEY=0xyour-wallet-private-key-for-minting
        echo POLYGON_RPC_URL=https://rpc-mumbai.maticvigil.com
        echo CONTRACT_ADDRESS=0x
        echo.
        echo # IPFS (Optional)
        echo PINATA_API_KEY=
        echo.
        echo # DEBUG
        echo DEBUG=True
    ) > .env
    
    echo ⚠️  Created .env file with defaults
    echo    MODIFY THESE SETTINGS:
    echo    - DATABASE_URL: your PostgreSQL credentials
    echo    - SECRET_KEY: choose a random security key
    echo    - ANTHROPIC_API_KEY: get from https://console.anthropic.com
    echo.
    echo Press any key to edit .env in notepad...
    pause >nul
    notepad .env
) else (
    echo ✅ .env file already exists
)
echo.


REM ===================================================================
REM STEP 5: Seed Database (Optional)
REM ===================================================================
echo ===================================================================
echo STEP 5: DATABASE SETUP
echo ===================================================================
echo.

echo Would you like to seed sample challenges into the database? (Y/N)
set /p seed_choice="Choice: "

if /i "%seed_choice%"=="Y" (
    cd backend
    echo Seeding challenges...
    python scripts/seed_challenges.py
    if errorlevel 1 (
        echo ⚠️  Seed might have failed - but this is OK
        echo You can seed later manually
    ) else (
        echo ✅ Sample challenges seeded
    )
    cd ..
) else (
    echo Skipping seed...
)
echo.


REM ===================================================================
REM STEP 6: Summary
REM ===================================================================
echo ===================================================================
echo ✅ SETUP COMPLETE!
echo ===================================================================
echo.
echo All components are now ready to run!
echo.
echo TO START THE ENTIRE SYSTEM:
echo.
echo Option 1 (RECOMMENDED) - Run START_ALL.bat:
echo   > Double-click: START_ALL.bat
echo.
echo Option 2 - Run manually:
echo   Terminal 1: backend\start_backend.bat
echo   Terminal 2: frontend\start_frontend.bat
echo.
echo AFTER STARTUP:
echo   Backend: http://localhost:8000
echo   Frontend: http://localhost:3000
echo   API Docs: http://localhost:8000/docs
echo.
echo NEXT STEPS:
echo   1. Visit http://localhost:3000
echo   2. Click "Sign Up"
echo   3. Create account with email and password
echo   4. Click "Challenges"
echo   5. Take a challenge!
echo.
echo TROUBLESHOOTING:
echo   - If backend fails to start: Check PostgreSQL is running
echo   - If database connection fails: Update DATABASE_URL in .env
echo   - If frontend won't load: Check backend is running first
echo   - If AI evaluation fails: Get ANTHROPIC_API_KEY from console.anthropic.com
echo.
echo ===================================================================
echo.
echo Press any key to exit...
pause >nul
