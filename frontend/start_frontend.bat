@echo off
REM ===================================================================
REM Proof of Learning — Frontend Startup Script (Windows)
REM ===================================================================

cd /d "%~dp0"
cls

echo ===================================================================
echo PROOF OF LEARNING - FRONTEND STARTUP
echo ===================================================================
echo.

REM Check if Node is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js not found in PATH
    echo Install Node.js 16+ from nodejs.org
    pause
    exit /b 1
)

echo [1/3] Checking Node.js...
node --version
npm --version
echo OK
echo.

REM Check if node_modules exist
echo [2/3] Checking dependencies...
if not exist "node_modules" (
    echo Installing npm packages...
    call npm install
    if errorlevel 1 (
        echo ERROR: Failed to install packages
        pause
        exit /b 1
    )
) else (
    echo npm packages already installed
)
echo OK
echo.

REM Check .env.local
echo [3/3] Checking configuration...
if not exist ".env.local" (
    echo Creating .env.local...
    call (
        echo VITE_API_URL=http://localhost:8000
    ) > .env.local
    echo Created with default settings
) else (
    echo .env.local found
)
echo OK
echo.

echo ===================================================================
echo Starting Frontend Dev Server...
echo ===================================================================
echo.
echo Frontend will be available at: http://localhost:3000
echo.
echo Press Ctrl+C to stop the server
echo.

call npm run dev

pause
