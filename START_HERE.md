# 🚀 PROOF OF LEARNING PROTOCOL

## A Blockchain-Verified Skill Proof Platform

Learners complete challenges. AI evaluates them. They receive verifiable NFT proofs. Anyone can verify their skills on-chain.

---

## ⚡ GET STARTED IN 20 MINUTES

```bash
# 1. Backend (Terminal 1)
cd backend
pip install -r requirements.txt
python main.py

# 2. Frontend (Terminal 2)
cd frontend
npm install
npm run dev

# 3. Visit in browser
# http://localhost:3000
```

For detailed instructions, see **[QUICK_START.md](QUICK_START.md)**

---

## 📚 DOCUMENTATION ROADMAP

### 🟢 **Start Here** (Choose your path)

| Need | Read | Time |
|------|------|------|
| **Quick setup** | [QUICK_START.md](QUICK_START.md) | 5 min |
| **Full overview** | [README.md](README.md) | 15 min |
| **Tech architecture** | [ARCHITECTURE.md](ARCHITECTURE.md) | 30 min |
| **All docs index** | [DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md) | 5 min (reference) |
| **Project summary** | [PROJECT_COMPLETION.md](PROJECT_COMPLETION.md) | 10 min |

### 🔵 **Specific Topics**

| Need | Read |
|------|------|
| Blockchain setup | [PHASE_3_SETUP.md](PHASE_3_SETUP.md) |
| Testing & deployment | [PHASE_5_TESTING_DEPLOYMENT.md](PHASE_5_TESTING_DEPLOYMENT.md) |

---

## 📋 PROJECT STRUCTURE

```
proof-of-learning/
│
├─ backend/                    # FastAPI + SQLAlchemy
│  ├─ main.py
│  ├─ config.py
│  ├─ models/
│  │  ├─ user.py
│  │  ├─ challenge.py
│  │  ├─ submission.py
│  │  └─ proof.py
│  ├─ routers/
│  │  ├─ auth.py
│  │  ├─ challenges.py
│  │  ├─ submissions.py
│  │  └─ proofs.py
│  ├─ services/
│  │  ├─ ai_evaluator.py      (Claude API)
│  │  ├─ blockchain.py         (web3.py)
│  │  └─ proof_hasher.py      (SHA-256)
│  └─ requirements.txt
│
├─ frontend/                   # React + Vite
│  ├─ src/
│  │  ├─ pages/
│  │  │  ├─ Home.jsx
│  │  │  ├─ Login.jsx
│  │  │  ├─ Register.jsx
│  │  │  ├─ Challenges.jsx
│  │  │  ├─ ChallengeDetail.jsx
│  │  │  ├─ Dashboard.jsx
│  │  │  └─ Verify.jsx
│  │  ├─ components/
│  │  ├─ context/             (AuthContext)
│  │  ├─ api/                 (Axios client)
│  │  ├─ styles/              (global.css)
│  │  └─ main.jsx
│  ├─ package.json
│  └─ vite.config.js
│
├─ contracts/                  # ERC-721 Smart Contract
│  ├─ PoLNFT.sol
│  ├─ hardhat.config.js
│  ├─ scripts/deploy.js
│  └─ package.json
│
├─ scripts/
│  ├─ seed_challenges.py
│  └─ verify_deployment.py
│
├─ Documentation
│  ├─ README.md               (Full documentation)
│  ├─ QUICK_START.md         (5-min setup guide)
│  ├─ ARCHITECTURE.md        (Design & rationale)
│  ├─ PHASE_3_SETUP.md       (Blockchain guide)
│  ├─ PHASE_5_TESTING_DEPLOYMENT.md
│  ├─ PROJECT_COMPLETION.md  (Status report)
│  ├─ DOCUMENTATION_INDEX.md (This index)
│  ├─ START_HERE.md          (This file)
│  └─ .env.example           (Environment template)
```

---

## 🎯 FEATURES

✅ **User Accounts**
- Email/password registration
- JWT authentication
- Wallet address support

✅ **Challenges**
- Multiple skills (DSA, Backend, Math, Writing)
- 3 difficulty levels
- Rich rubric descriptions

✅ **AI Evaluation**
- Claude API integration (Opus 4.5)
- Deterministic scoring (0-100)
- Detailed feedback

✅ **NFT Proofs**
- ERC-721 standard
- Auto-minting on pass
- On-chain verification
- Polygon Mumbai testnet

✅ **Dashboard**
- User statistics
- Proof gallery
- Submission history

✅ **Public Verification**
- Share proofs publicly
- No login required
- Tamper-proof

---

## 🛠 TECH STACK

| Layer | Technology |
|-------|-----------|
| **Backend** | FastAPI + SQLAlchemy + PostgreSQL |
| **Frontend** | React 18 + Vite + Axios |
| **Auth** | JWT + bcrypt |
| **AI** | Claude (Anthropic) |
| **Blockchain** | Solidity + web3.py + Hardhat |
| **Network** | Polygon Mumbai (testnet) |
| **NFT** | ERC-721 (OpenZeppelin) |

---

## 🔄 WORKFLOW

```
┌──────────────┐
│ User Signup  │
└──────┬───────┘
       ↓
┌──────────────────┐
│ Browse/Filter    │
│  Challenges      │
└──────┬───────────┘
       ↓
┌──────────────────┐
│ Submit Answer    │
│ (Text input)     │
└──────┬───────────┘
       ↓
┌──────────────────┐
│ AI Evaluation    │
│ (Claude API)     │
│ (30-60 seconds)  │
└──────┬───────────┘
       ↓
   ┌───┴────┐
   ↓        ↓
 Pass?    Fail
   │       │
   ↓ Yes   └→ [Feedback shown]
┌──────────────┐
│ Mint NFT     │
│ (On-chain)   │
└──────┬───────┘
       ↓
┌──────────────────┐
│ View on Dashboard│
│ Share/Verify     │
│ NFT Proof        │
└──────────────────┘
```

---

## 🚀 DEPLOYMENT

### Local Development
```bash
python backend/main.py    # Port 8000
npm run dev             # Port 3000 (frontend folder)
```

### Production
- **Backend**: Railway, Render, AWS
- **Frontend**: Vercel, Netlify
- **Contract**: Polygon Mainnet
- **Database**: Managed PostgreSQL

See [PHASE_5_TESTING_DEPLOYMENT.md](PHASE_5_TESTING_DEPLOYMENT.md) for detailed instructions.

---

## 📖 READING PATH

### For Developers

**Beginner Path** (2 hours)
1. [QUICK_START.md](QUICK_START.md) — Get it running (20 min)
2. [README.md](README.md) — Understand features (20 min)
3. Run locally and test (30 min)
4. [ARCHITECTURE.md](ARCHITECTURE.md) — Understand design (50 min)

**Intermediate Path** (5 hours)
- Read all "Beginner Path"
- [PHASE_3_SETUP.md](PHASE_3_SETUP.md) — Deploy smart contract (30 min)
- [PHASE_5_TESTING_DEPLOYMENT.md](PHASE_5_TESTING_DEPLOYMENT.md) — Production (60 min)

**Advanced Path** (explore code)
- All above paths
- Read source code in `backend/`, `frontend/`, `contracts/`
- Modify for your use case
- Deploy to production

---

## ❓ FAQ

**Q: Can I run this locally?**
A: Yes! Just follow QUICK_START.md (20 minutes)

**Q: Do I need to deploy smart contracts?**
A: Only for production. Local development uses Mumbai testnet.

**Q: What AI model is used?**
A: Claude Opus 4.5 (Anthropic). Extremely accurate for technical evaluation.

**Q: Can I modify the design system?**
A: Yes! Check `frontend/src/styles/global.css` for colors and styles.

**Q: Is this production-ready?**
A: Yes! All best practices implemented. Follow PHASE_5 deployment guide.

**Q: How do I add more challenges?**
A: Add to database manually or use `scripts/seed_challenges.py` as template.

---

## 🐛 TROUBLESHOOTING

### Backend won't start
```bash
# Check port 8000 is free
lsof -i :8000
# Check PostgreSQL running
psql

# Install dependencies
pip install -r requirements.txt
```

### Frontend build errors
```bash
# Clear cache
rm -rf node_modules package-lock.json
npm install

# Check Node version
node --version  # Should be 16+
```

### NFT not minting
- Check wallet has Mumbai MATIC faucet
- Verify CONTRACT_ADDRESS in .env
- Check gas estimation

See full troubleshooting section in [README.md](README.md#troubleshooting)

---

## 📞 NEED HELP?

1. **Quick reference**: [QUICK_START.md](QUICK_START.md)
2. **Full docs**: [README.md](README.md)
3. **Architecture**: [ARCHITECTURE.md](ARCHITECTURE.md)
4. **All guides**: [DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md)
5. **Deployment**: [PHASE_5_TESTING_DEPLOYMENT.md](PHASE_5_TESTING_DEPLOYMENT.md)

---

## 🎓 LEARNING OUTCOMES

By working through this project, you'll master:

- ✅ Full-stack web development (Python, JavaScript)
- ✅ Blockchain development (Solidity, web3.py)
- ✅ Database design (PostgreSQL, migrations)
- ✅ API design (REST, JWT auth)
- ✅ AI integration (Claude API)
- ✅ Smart contracts (ERC-721)
- ✅ DevOps & deployment
- ✅ Security best practices

---

## 🎉 YOU'RE READY!

### Next 20 Minutes:
1. Open terminal
2. Run `python backend/main.py`
3. Open another terminal, `cd frontend && npm run dev`
4. Visit http://localhost:3000
5. Sign up and take a challenge!

### Then:
- Read [ARCHITECTURE.md](ARCHITECTURE.md) to understand why
- Follow [PHASE_5_TESTING_DEPLOYMENT.md](PHASE_5_TESTING_DEPLOYMENT.md) for production
- Explore the code, modify, and extend!

---

**Status**: ✅ **COMPLETE & READY TO USE**

**Generated**: December 2024  
**Built with**: FastAPI + React + Solidity + Claude AI  
**Deployed on**: Polygon Mumbai testnet

---

**👉 Start here:** [QUICK_START.md](QUICK_START.md)
