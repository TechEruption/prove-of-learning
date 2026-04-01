# 🚀 PROOF OF LEARNING — QUICK START

## One-Command Setup

```bash
# 1. Backend
cd backend
pip install -r requirements.txt
python main.py

# 2. Frontend (new terminal)
cd frontend
npm install
npm run dev

# 3. Smart Contract (new terminal)
cd contracts
npm install
npx hardhat compile

# 4. Seed data
python scripts/seed_challenges.py
```

---

## First Test

1. **Register**: Go to http://localhost:3000/register
   - Email: `alice@example.com`
   - Password: `password123`
   - Click "Sign up"

2. **Take Challenge**: 
   - You'll see 3 sample challenges
   - Click any one
   - Type a detailed answer
   - Click "Submit for AI evaluation"
   - Wait 30-60 seconds for Claude to evaluate

3. **View Result**:
   - Green score = Passed! (≥70)
   - Red score = Try again (<70)
   - Feedback shows what went well

4. **See Dashboard**:
   - Click "Dashboard"
   - See your stats and proof NFT (if passed)

5. **Verify Public**:
   - Go to http://localhost:3000/verify (no login needed)
   - Enter Token ID from submission
   - Publicly verify the proof!

---

## Environment Setup

Create `.env` in root:

```
# Backend
DATABASE_URL=postgresql://user:password@localhost/pol_db
SECRET_KEY=your-super-secret-key-here-make-it-long
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxx  # Get from https://console.anthropic.com
DEBUG=True

# Blockchain
PRIVATE_KEY=0xyourwalletsecretkey
POLYGON_RPC_URL=https://rpc-mumbai.maticvigil.com
CONTRACT_ADDRESS=0xdeployed_contract_address
```

---

## Database Setup

```bash
# Create PostgreSQL database
createdb pol_db

# Backend auto-creates tables on startup
python backend/main.py
```

---

## Smart Contract Deployment

```bash
# 1. Get test MATIC
# Visit: https://faucet.polygon.technology/
# Paste your wallet address
# Receive 0.5 test MATIC

# 2. Deploy contract
cd contracts
npx hardhat run scripts/deploy.js --network mumbai

# 3. Copy address from output
# Paste into CONTRACT_ADDRESS in .env
```

---

## Architecture Overview

```
User Registration
        ↓
   Takes Challenge
        ↓
  Submits Answer
        ↓
   Claude AI Evaluates (30-60s)
        ↓
    Score ≥ 70?
      ↙        ↘
   Yes          No
     ↓          ↓
Mint NFT    Try Again
     ↓
Stored on-chain
     ↓
Anyone can verify!
```

---

## File Structure

```
proof-of-learning/
├── backend/              # FastAPI + SQLAlchemy
│   ├── main.py          # App entry point
│   ├── config.py        # Settings
│   ├── database.py      # DB connection
│   ├── models/          # User, Challenge, Submission, Proof
│   ├── schemas/         # Pydantic validators
│   ├── routers/         # auth, challenges, submissions, proofs
│   ├── services/        # AI evaluator, blockchain, proof hasher
│   ├── requirements.txt
│   └── alembic/         # Migrations
├── frontend/            # React + Vite
│   ├── src/
│   │   ├── pages/       # 7 pages (Home, Login, etc.)
│   │   ├── components/  # Navbar, ProtectedRoute
│   │   ├── context/     # AuthContext
│   │   ├── api/         # Axios client
│   │   ├── styles/      # global.css (design system)
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── contracts/           # Solidity smart contract
│   ├── PoLNFT.sol       # ERC-721 NFT contract
│   ├── hardhat.config.js
│   ├── scripts/deploy.js
│   └── package.json
├── scripts/
│   ├── seed_challenges.py   # Load sample data
│   └── verify_deployment.py # Check setup
├── README.md            # Full documentation
├── PHASE_3_SETUP.md    # Blockchain guide
└── PHASE_5_TESTING_DEPLOYMENT.md
```

---

## API Endpoints

| Method | Path | Auth | Purpose |
|--------|------|------|---------|
| POST | `/auth/register` | No | Create account |
| POST | `/auth/login` | No | Get JWT token |
| GET | `/auth/me` | Yes | Current user |
| GET | `/challenges` | Yes | List challenges |
| GET | `/challenges/{id}` | Yes | Single challenge |
| POST | `/submissions/submit` | Yes | Submit answer |
| GET | `/submissions/me` | Yes | User's submissions |
| GET | `/proof/{token_id}` | No | Get proof details |
| GET | `/proof/verify/{token_id}/{hash}` | No | Verify proof |

---

## Key Technologies

| Layer | Tech | Why |
|-------|------|-----|
| Backend | FastAPI | Fast, auto-docs, async support |
| Database | PostgreSQL + SQLAlchemy | Reliable, migrations, ORM |
| AI | Claude (Anthropic) | Most accurate evaluation |
| Frontend | React + Vite | Fast builds, great DX |
| Blockchain | Polygon Mumbai | Cheap ($0.01 per mint), EVM-compatible |
| NFT Standard | ERC-721 | Industry standard, OpenZeppelin |

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'fastapi'"
```bash
cd backend
pip install -r requirements.txt
```

### "CORS error on frontend"
Backend needs to allow frontend domain. In `main.py`:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### "Contract call failed"
1. Check `.env` has CONTRACT_ADDRESS
2. Verify contract deployed: `npx hardhat run scripts/verify_deployment.py`
3. Check wallet has MATIC: https://mumbai.polygonscan.com

### "AI evaluation taking too long"
Claude takes 30-60 seconds. This is normal. Check console for errors.

### "Token ID returns 404"
NFT might not have minted yet. Wait 2 minutes and retry.

---

## Next Steps

1. ✅ Run backend locally
2. ✅ Run frontend locally  
3. ✅ Complete one full challenge submission
4. ✅ Check NFT on [Mumbai PolygonScan](https://mumbai.polygonscan.com)
5. 📝 Read full docs: `README.md`
6. 🚀 Deploy to production: See `PHASE_5_TESTING_DEPLOYMENT.md`

---

## Support Resources

- **Backend Issues**: See `backend/main.py` comments
- **Frontend Issues**: Check browser console (F12)
- **Blockchain Issues**: [Polygon Docs](https://wiki.polygon.technology)
- **Contract Issues**: [Hardhat Docs](https://hardhat.org)

---

**That's it! You now have a production-ready Proof of Learning protocol.**

Start by running:
```bash
python backend/main.py  # Terminal 1
npm run dev            # Terminal 2 (from frontend/)
```

Then visit http://localhost:3000 and sign up! 🎉
