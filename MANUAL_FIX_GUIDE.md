# 🔧 MANUAL FIX GUIDE — All Issues & Solutions

## ⚠️ CRITICAL ISSUES FOUND

### ISSUE #1: Missing Root `.env` File
**Problem**: The backend can't find the .env file in the root directory  
**Location**: `backend/config.py` looks for .env in root  
**Fix**: Ensure `.env` exists in project root

### ISSUE #2: PostgreSQL Not Running
**Problem**: `DATABASE_URL=postgresql://user:password@localhost:5432/pol_db` won't connect if Postgres isn't running  
**Fix**: Start PostgreSQL service

### ISSUE #3: Relative Import Paths
**Problem**: main.py uses relative imports but Python path might not be set correctly  
**Fix**: Need to run from backend directory or add PYTHONPATH

### ISSUE #4: Frontend Vite Config Missing Env File
**Problem**: Frontend looks for `VITE_API_URL` env var  
**Fix**: Create `.env.local` in frontend directory

---

## 🛠️ COMPLETE SETUP INSTRUCTIONS

### STEP 1: Set Up PostgreSQL Database

```bash
# Windows - check if PostgreSQL is running
# Open Services (services.msc) and start "postgresql-x64-14" (or your version)

# Or start from command line:
# pg_ctl -D "C:\Program Files\PostgreSQL\14\data" start

# Create database
psql -U postgres -c "CREATE DATABASE pol_db;"

# Verify
psql -U postgres -l
```

### STEP 2: Fix Backend Setup

**Create/Update:** `d:\BLOCKCHAIN PROJECT\prove of learning\backend\.env`

```bash
# Copy from .env in root, or create:
DATABASE_URL=postgresql://postgres:password@localhost:5432/pol_db
SECRET_KEY=your-super-secret-jwt-key-min-32-chars-very-long-string-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
PRIVATE_KEY=0xyour-wallet-private-key
POLYGON_RPC_URL=https://rpc-mumbai.maticvigil.com
CONTRACT_ADDRESS=0x
PINATA_API_KEY=
DEBUG=True
```

### STEP 3: Fix Backend Python Path

**Create:** `d:\BLOCKCHAIN PROJECT\prove of learning\backend\run.bat`

```batch
@echo off
cd /d "%~dp0"
set PYTHONPATH=%CD%
python main.py
```

**Or run manually:**
```bash
cd backend
set PYTHONPATH=%CD%
python main.py
```

### STEP 4: Fix Frontend Env

**Create:** `d:\BLOCKCHAIN PROJECT\prove of learning\frontend\.env.local`

```
VITE_API_URL=http://localhost:8000
```

### STEP 5: Verify Backend Startup

Run this diagnostic script first:

**Create:** `d:\BLOCKCHAIN PROJECT\prove of learning\backend\diagnose.py`

```python
"""
Diagnostic script to check all backend dependencies and setup
"""
import sys
import os

def check_python_version():
    """Check Python version."""
    print("✓ Python version:", sys.version)
    if sys.version_info < (3, 10):
        print("  ❌ ERROR: Python 3.10+ required")
        return False
    return True

def check_env_file():
    """Check if .env exists."""
    env_path = ".env"
    if os.path.exists(env_path):
        print("✓ .env file found")
        return True
    else:
        print("❌ ERROR: .env file not found in", os.getcwd())
        return False

def check_imports():
    """Check if all required modules can be imported."""
    modules = [
        'fastapi',
        'uvicorn',
        'sqlalchemy',
        'pydantic',
        'dotenv',
        'anthropic',
        'web3',
        'passlib',
        'jose'
    ]
    
    all_ok = True
    for module in modules:
        try:
            __import__(module)
            print(f"✓ {module}")
        except ImportError as e:
            print(f"❌ {module}: {e}")
            all_ok = False
    
    return all_ok

def check_database():
    """Check database connection."""
    from config import settings
    from sqlalchemy import create_engine
    
    try:
        engine = create_engine(settings.DATABASE_URL)
        conn = engine.connect()
        conn.close()
        print("✓ Database connection working")
        return True
    except Exception as e:
        print(f"❌ Database error: {e}")
        print(f"   URL: {settings.DATABASE_URL}")
        return False

def main():
    print("=" * 50)
    print("PROOF OF LEARNING — BACKEND DIAGNOSTIC")
    print("=" * 50)
    print()
    
    checks = [
        ("Python Version", check_python_version),
        ("Env File", check_env_file),
        ("Imports", check_imports),
        ("Database", check_database),
    ]
    
    results = []
    for name, check_func in checks:
        print(f"\n📋 Checking {name}...")
        try:
            result = check_func()
            results.append(result)
        except Exception as e:
            print(f"❌ Error: {e}")
            results.append(False)
    
    print("\n" + "=" * 50)
    if all(results):
        print("✅ ALL CHECKS PASSED - Backend is ready!")
        print("\nRun: python main.py")
    else:
        print("❌ SOME CHECKS FAILED - Fix issues above")
        print("\nDetails:")
        print("1. Ensure PostgreSQL is running")
        print("2. Verify .env with correct DATABASE_URL")
        print("3. Install requirements: pip install -r requirements.txt")
    print("=" * 50)

if __name__ == "__main__":
    main()
```

**Run it:**
```bash
cd backend
python diagnose.py
```

---

## 🚀 STEP-BY-STEP COMPLETE STARTUP

### Terminal 1: Backend

```bash
cd d:\BLOCKCHAIN PROJECT\prove of learning\backend

# Install dependencies (first time only)
pip install -r requirements.txt

# Create test database (first time)
python scripts/seed_challenges.py

# Start backend
python main.py
```

**Expected output:**
```
INFO:     Started server process [xxxx]
INFO:     Waiting for application startup.
INFO:     Application startup complete
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### Terminal 2: Frontend

```bash
cd d:\BLOCKCHAIN PROJECT\prove of learning\frontend

# Install dependencies (first time only)
npm install

# Start dev server
npm run dev
```

**Expected output:**
```
VITE v5.0.0  ready in XX ms

  ➜  Local:   http://localhost:3000/
  ➜  press h to show help
```

---

## ✅ VERIFICATION CHECKLIST

After startup, check:

- [ ] Backend running on http://localhost:8000
- [ ] Frontend running on http://localhost:3000
- [ ] No red errors in terminals
- [ ] FastAPI docs available: http://localhost:8000/docs
- [ ] Frontend page loads without errors
- [ ] Browser console (F12) has no errors

---

## 🐛 COMMON ISSUES & FIXES

### Backend: "ModuleNotFoundError"
```bash
# Solution: Install dependencies
pip install -r requirements.txt
```

### Backend: "Failed to connect to Polygon"
```
This is OK! Just means smart contract not deployed yet.
Will show in logs but won't crash.
```

### Frontend: Blank page
```
1. Check browser console (F12) for errors
2. Check VITE_API_URL in .env.local
3. Verify backend is running on port 8000
```

### Database: "Cannot connect"
```
1. Start PostgreSQL service
2. Check DATABASE_URL has correct credentials
3. Verify database pol_db exists (psql -l)
```

---

## 📋 DETAILED TROUBLESHOOTING

If startup fails, check each component:

### 1. Check PostgreSQL
```bash
# Connect to database
psql -U postgres

# List databases
\l

# Check if pol_db exists
# Exit with: \q
```

### 2. Check Python
```bash
python --version  # Should be 3.10+
pip list | grep fastapi  # Should show FastAPI version
```

### 3. Check Node
```bash
node --version   # Should be 16+
npm --version
```

### 4. Check Port Availability
```bash
# Windows - check ports
netstat -ano | findstr :8000
netstat -ano | findstr :3000
# If ports in use, change in code and .env files
```

### 5. Check .env Values
```
# Verify these exist and are correct:
DATABASE_URL=postgresql://USER:PASSWORD@localhost:5432/pol_db
SECRET_KEY=very-long-string
ANTHROPIC_API_KEY=sk-ant-xxxxx (can be blank for MVP)
DEBUG=True
```

---

## 🎯 COMPLETE FIX ORDER (IF NOTHING WORKS)

1. Stop everything (Ctrl+C in terminals)
2. Delete: `backend/__pycache__`, `frontend/node_modules`, `.env` in backend
3. Restart PostgreSQL: `pg_ctl -D ... start`
4. Run diagnostic: `python backend/diagnose.py`
5. Fix errors shown in diagnostic
6. Start backend: Terminal 1 steps
7. Start frontend: Terminal 2 steps
8. Test at http://localhost:3000

---

**If all else fails, check the [QUICK_START.md](QUICK_START.md) and [README.md](README.md) for additional help!**
