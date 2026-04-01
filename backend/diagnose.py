"""
Diagnostic script to check all backend dependencies and setup
Run this from backend directory: python diagnose.py
"""
import sys
import os

print("=" * 60)
print("PROOF OF LEARNING — BACKEND DIAGNOSTIC")
print("=" * 60)
print()

# Check 1: Python Version
print("📋 Checking Python Version...")
print(f"   Version: {sys.version}")
if sys.version_info < (3, 10):
    print("   ❌ ERROR: Python 3.10+ required")
    sys.exit(1)
else:
    print("   ✅ OK - Python 3.10+")
print()

# Check 2: .env File
print("📋 Checking .env File...")
if os.path.exists(".env"):
    print("   ✅ .env found in current directory")
    with open(".env") as f:
        lines = f.readlines()
    print(f"   Contains {len(lines)} lines")
elif os.path.exists("../.env"):
    print("   ⚠️  .env found in parent directory")
    print("   Copy it to backend/.env")
else:
    print("   ❌ ERROR: .env file not found")
    print("   Create d:\\BLOCKCHAIN PROJECT\\prove of learning\\backend\\.env")
    sys.exit(1)
print()

# Check 3: Required Modules
print("📋 Checking Python Modules...")
modules_required = {
    'fastapi': 'FastAPI web framework',
    'uvicorn': 'ASGI server',
    'sqlalchemy': 'Database ORM',
    'pydantic': 'Data validation',
    'dotenv': 'Env variable loader',
}

missing_modules = []
for module, description in modules_required.items():
    try:
        __import__(module)
        print(f"   ✅ {module:<12} - {description}")
    except ImportError:
        print(f"   ❌ {module:<12} - MISSING!")
        missing_modules.append(module)

if missing_modules:
    print()
    print("   FIX: Run this command:")
    print("   pip install -r requirements.txt")
    sys.exit(1)
print()

# Check 4: Load Configuration
print("📋 Loading Configuration...")
try:
    from config import settings
    print(f"   ✅ CONFIG loaded")
    print(f"   DATABASE_URL: {settings.DATABASE_URL[:50]}...")
    print(f"   DEBUG: {settings.DEBUG}")
except Exception as e:
    print(f"   ❌ ERROR loading config: {e}")
    sys.exit(1)
print()

# Check 5: Database Connection
print("📋 Testing Database Connection...")
try:
    from sqlalchemy import create_engine, text
    engine = create_engine(settings.DATABASE_URL, echo=False)
    conn = engine.connect()
    result = conn.execute(text("SELECT NOW();"))
    timestamp = result.scalar()
    conn.close()
    engine.dispose()
    print(f"   ✅ Connected to PostgreSQL")
    print(f"   Server time: {timestamp}")
except Exception as e:
    print(f"   ❌ DATABASE ERROR: {e}")
    print()
    print("   FIXES:")
    print("   1. Ensure PostgreSQL is running")
    print("   2. Check DATABASE_URL in .env:")
    print(f"      Current: {settings.DATABASE_URL}")
    print("   3. Verify database exists:")
    print("      psql -U postgres -l")
    print("   4. Create database if needed:")
    print("      psql -U postgres -c \"CREATE DATABASE pol_db;\"")
    sys.exit(1)
print()

# Check 6: Models
print("📋 Checking Database Models...")
try:
    from database import Base
    from models.user import User
    from models.challenge import Challenge
    from models.submission import Submission
    from models.proof import Proof
    print("   ✅ User model")
    print("   ✅ Challenge model")
    print("   ✅ Submission model")
    print("   ✅ Proof model")
except Exception as e:
    print(f"   ❌ ERROR loading models: {e}")
    sys.exit(1)
print()

# Check 7: Routers
print("📋 Checking API Routers...")
try:
    from routers import auth, challenges, submissions, proofs
    print("   ✅ Auth router")
    print("   ✅ Challenges router")
    print("   ✅ Submissions router")
    print("   ✅ Proofs router")
except Exception as e:
    print(f"   ❌ ERROR loading routers: {e}")
    sys.exit(1)
print()

# Check 8: Services
print("📋 Checking External Services...")
try:
    from services.ai_evaluator import get_evaluator
    print("   ✅ AI Evaluator service")
except Exception as e:
    print(f"   ⚠️  AI Evaluator config issue (OK if ANTHROPIC_API_KEY not set)")
    print(f"      {e}")

try:
    from services.proof_hasher import get_proof_hasher
    print("   ✅ Proof Hasher service")
except Exception as e:
    print(f"   ❌ Proof Hasher error: {e}")

try:
    from services.blockchain import get_blockchain_service
    print("   ✅ Blockchain service")
except Exception as e:
    print(f"   ⚠️  Blockchain config issue (OK if CONTRACT_ADDRESS not set)")
    print(f"      {e}")
print()

# Check 9: FastAPI App
print("📋 Checking FastAPI App...")
try:
    from main import app
    print("   ✅ FastAPI app initialized")
    router_count = len(app.routes)
    print(f"   Routes registered: {router_count}")
except Exception as e:
    print(f"   ❌ ERROR loading app: {e}")
    sys.exit(1)
print()

# Final Summary
print("=" * 60)
print("✅ DIAGNOSTIC COMPLETE - All systems ready!")
print("=" * 60)
print()
print("🚀 To start the backend, run:")
print()
print("   python main.py")
print()
print("Expected output:")
print("   INFO:     Uvicorn running on http://127.0.0.1:8000")
print()
print("Then visit: http://localhost:8000/docs")
print()
