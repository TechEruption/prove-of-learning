# 🚀 PROOF OF LEARNING — STARTUP GUIDE (WINDOWS)

**Status**: ✅ All code complete and ready to run  
**Last Updated**: April 1, 2026

---

## ⚡ QUICKEST START (3 Steps)

### Step 1: Run Setup (First Time Only)
Double-click this file in your project root:
```
SETUP.bat
```
Let it install everything. This takes 2-5 minutes.

### Step 2: Run All Services
Double-click this file:
```
START_ALL.bat
```
Wait for 2 terminal windows to open (Backend + Frontend).

### Step 3: Test
Open browser: **http://localhost:3000**

Done! ✅

---

## 📖 DETAILED STARTUP OPTIONS

### Option A: Automatic (Easiest for First Time)
```
Double-click: SETUP.bat          (first time only)
Double-click: START_ALL.bat      (every time after)
```

### Option B: Manual (Terminal Commands)

**Terminal 1 - Backend:**
```bash
cd backend
python -m pip install -r requirements.txt
python main.py
```

**Terminal 2 - Frontend (while backend runs):**
```bash
cd frontend
npm install
npm run dev
```

### Option C: Using the Individual Startup Scripts

**Terminal 1:**
```bash
cd backend
start_backend.bat
```

**Terminal 2:**
```bash
cd frontend
start_frontend.bat
```

---

## ✅ VERIFICATION CHECKLIST

After startup, verify:

- [ ] **Backend** running at http://localhost:8000
  - [ ] Docs available: http://localhost:8000/docs
  - [ ] Health check: http://localhost:8000/health
  - [ ] No red errors in terminal

- [ ] **Frontend** running at http://localhost:3000
  - [ ] Page loads without errors
  - [ ] Browser console (F12) has no red errors
  - [ ] Navigation bar visible

- [ ] **Database** connected
  - [ ] Backend terminal shows no "psycopg2" errors
  - [ ] Registration works (create test account)

---

## 🎯 WORKING THROUGH YOUR FIRST TEST

### 1. Register Account
- Go to http://localhost:3000
- Click "Sign Up"
- Fill in email + password
- Click "Sign up"
- Should redirect to Challenges page

### 2. View Challenges
- You should see 3 sample challenges
- Try clicking filter buttons (DSA, Backend, etc.)
- Click on "Binary Search" (easiest challenge)

### 3. Submit Challenge
- Read the challenge
- In textarea, paste an answer like:
  ```
  Binary search works by dividing sorted array in half.
  Time complexity: O(log n).
  Steps: Compare middle, if equal return, else search half based on value.
  Example: [1,3,5,7,9] target=7 → found at index 3
  ```
- Click "Submit for AI evaluation"
- **Wait 30-60 seconds** (Claude AI evaluating)
- Should see green score (≥70) if answer is good

### 4. View Dashboard
- Click "Dashboard"
- See stats: "1 Challenge Passed"
- See NFT card (if minting worked)

### 5. Verify Proof (Public)
- Click "Verify"
- Should NOT require login
- Enter Token ID from dashboard
- See your proof details!

---

## 🐛 TROUBLESHOOTING

### Backend Won't Start

**Error: "ModuleNotFoundError: No module named 'fastapi'"**
```bash
cd backend
pip install -r requirements.txt
python main.py
```

**Error: "psycopg2.OperationalError - could not connect to server"**
1. PostgreSQL not running
2. Open Services.msc
3. Find "postgresql-x64-XX"
4. Right-click → Start
5. Try again

**Error: "database pol_db does not exist"**
```bash
psql -U postgres -c "CREATE DATABASE pol_db;"
```

**Error: "ANTHROPIC_API_KEY not set"**
- This is OK for MVP testing
- Leave blank or get key from: https://console.anthropic.com
- AI evaluation will fail but submission still works

---

### Frontend Won't Start

**Blank white page**
1. Open browser console: F12
2. Look for red errors
3. Check .env.local exists with: `VITE_API_URL=http://localhost:8000`
4. Verify backend is running on port 8000

**Error in console: "Failed to fetch"**
- Backend not running
- Check http://localhost:8000/docs is accessible
- If not, start backend first

**node_modules errors**
```bash
cd frontend
rm -Force -Recurse node_modules
npm install
npm run dev
```

---

### Database Connection Issues

**Check PostgreSQL is running:**
```bash
psql -U postgres
# Should connect successfully
# Type: \q to quit
```

**Check database exists:**
```bash
psql -U postgres -l
# Look for "pol_db" in the list
```

**Create database if missing:**
```bash
psql -U postgres -c "CREATE DATABASE pol_db;"
```

**Check .env DATABASE_URL:**
```
DATABASE_URL=postgresql://postgres:password@localhost:5432/pol_db
```
Make sure:
- `postgres` = your PostgreSQL username
- `password` = your PostgreSQL password  
- `localhost` = server location (usually localhost)
- `5432` = PostgreSQL port (default)
- `pol_db` = database name

---

### AI Evaluation Not Working

**Error: "ANTHROPIC_API_KEY not set"**
1. Get API key: https://console.anthropic.com
2. Add to .env: `ANTHROPIC_API_KEY=sk-ant-xxxxx`
3. Restart backend

**Evaluation hangs for >2 minutes**
- Normal response: 30-60 seconds
- If longer, check internet connection
- Check Anthropic service status

---

### NFT Minting Issues

**Error: "No such contract"**
- This is EXPECTED if you haven't deployed the smart contract
- Submission still works and saves locally
- NFT minting will fail gracefully (doesn't block submission)
- To fix: Deploy contract to Mumbai testnet (see PHASE_3_SETUP.md)

**Error: "Insufficient funds"**
- Wallet doesn't have Mumbai MATIC
- Go to: https://faucet.polygon.technology/
- Paste your wallet address
- Get test MATIC

---

## 🔧 MANUAL DIAGNOSTICS

Run diagnostic script to check everything:

**From backend folder:**
```bash
python diagnose.py
```

This checks:
- ✅ Python version
- ✅ .env file
- ✅ Required modules
- ✅ Configuration loading
- ✅ Database connection
- ✅ Models
- ✅ Routers
- ✅ Services

If any checks fail, the script will tell you how to fix it.

---

## 📝 FILE PURPOSES

| File | Purpose | When To Use |
|------|---------|-------------|
| `SETUP.bat` | Install everything | First time only |
| `START_ALL.bat` | Start both services | Every time |
| `backend/start_backend.bat` | Start backend only | Manual startup |
| `frontend/start_frontend.bat` | Start frontend only | Manual startup |
| `backend/diagnose.py` | Check setup | If things fail |

---

## 🎯 COMMON WORKFLOWS

### Workflow 1: First-Time Setup
```
1. Double-click SETUP.bat              (2-5 min)
2. Follow prompts                      (1 min)
3. Double-click START_ALL.bat          (opens 2 terminals)
4. Wait 5 seconds for both to start
5. Open http://localhost:3000
6. Sign up and test!
```

### Workflow 2: Daily Development
```
1. Ensure PostgreSQL is running
2. Double-click START_ALL.bat
3. Wait for both services to start
4. Work on code
5. Changes auto-reload (Vite for frontend, Uvicorn for backend)
6. Test locally at http://localhost:3000
7. Ctrl+C to stop
```

### Workflow 3: Restart After Code Changes
```
1. If frontend changes: Auto-reloads (no restart needed)
2. If backend changes: May need to Ctrl+C and restart backend
3. If database changes: Need to restart backend
```

---

## 🔐 SECURITY NOTES

- **DO NOT** commit `.env` to git (already in .gitignore)
- **DO NOT** share `PRIVATE_KEY` in `.env` publicly
- **DO NOT** use real wallet on testnet code
- For production: Use environment variables, not `.env` files

---

## 📞 STILL STUCK?

1. **Check docs**: [README.md](README.md)
2. **Check architecture**: [ARCHITECTURE.md](ARCHITECTURE.md)  
3. **Check manual fix guide**: [MANUAL_FIX_GUIDE.md](MANUAL_FIX_GUIDE.md)
4. **Run diagnostic**: `python backend/diagnose.py`
5. **Check browser console**: F12 → Console tab
6. **Check terminal output**: Look for red errors

---

## 🎉 YOU'RE READY!

Everything is set up. Just run:

```
SETUP.bat    (first time)
START_ALL.bat
```

Then visit: **http://localhost:3000**

Happy testing! 🚀
