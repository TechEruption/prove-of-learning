# Proof of Learning Protocol 

Complete full-stack web application where users complete skill challenges, get evaluated by AI, and receive verifiable on-chain proof (NFT) of their demonstrated skill.

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    FULL APPLICATION FLOW                    │
└─────────────────────────────────────────────────────────────┘

1. User Registration & Login
   └─→ JWT authentication
   └─→ Session stored in localStorage

2. Browse Challenges
   └─→ Filter by skill type & difficulty
   └─→ View rubrics & passing scores

3. Submit Challenge Answer
   └─→ Backend sends to Claude AI for evaluation
   └─→ AI returns score (0-100) + feedback
   └─→ If passed: generate SHA-256 proof hash

4. Mint NFT (if passed)
   └─→ web3.py calls PoLNFT contract on Polygon Mumbai
   └─→ NFT minted to user's wallet
   └─→ Token ID stored in database

5. Verify Proof (Public)
   └─→ Anyone can verify a proof using Token ID
   └─→ Check on-chain hash matches database hash
   └─→ View learner, skill, score, transaction
```

## 🗁️ Project Structure

```
pol-protocol/
│
├── backend/
│   ├── main.py                  # FastAPI entry point
│   ├── config.py                # Settings from .env
│   ├── database.py              # SQLAlchemy setup
│   ├── models/
│   │   ├── user.py              # User model
│   │   ├── challenge.py         # Challenge model
│   │   ├── submission.py        # Submission + AI results
│   │   └── proof.py             # On-chain proof records
│   ├── schemas/                 # Pydantic validators
│   ├── routers/
│   │   ├── auth.py              # JWT auth endpoints
│   │   ├── challenges.py        # Challenge listing
│   │   ├── submissions.py       # Submit + evaluate
│   │   └── proofs.py            # Public verification
│   ├── services/
│   │   ├── ai_evaluator.py      # Claude API integration
│   │   ├── proof_hasher.py      # SHA-256 proof generation
│   │   └── blockchain.py        # web3.py — NFT minting
│   ├── alembic/                 # DB migrations
│   └── requirements.txt          # Python dependencies
│
├── contracts/
│   ├── PoLNFT.sol               # ERC-721 smart contract
│   ├── hardhat.config.js        # Hardhat config for Mumbai
│   ├── package.json             # Hardhat dependencies
│   └── scripts/
│       └── deploy.js            # Deploy to Polygon
│
├── frontend/
│   ├── src/
│   │   ├── main.jsx             # React entry
│   │   ├── App.jsx              # Routing
│   │   ├── styles/
│   │   │   └── global.css       # Design system (no Tailwind)
│   │   ├── context/
│   │   │   └── AuthContext.jsx  # JWT + user state
│   │   ├── api/
│   │   │   └── client.js        # Axios instance
│   │   ├── pages/
│   │   │   ├── Home.jsx
│   │   │   ├── Login.jsx
│   │   │   ├── Register.jsx
│   │   │   ├── Challenges.jsx
│   │   │   ├── ChallengeDetail.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   └── Verify.jsx
│   │   └── components/
│   │       └── Navbar.jsx
│   ├── package.json
│   ├── vite.config.js
│   └── index.html
│
├── scripts/
│   ├── seed_challenges.py       # Populate DB with samples
│   └── verify_deployment.py     # Check contract deployed
│
├── .env                         # Environment vars
├── docker-compose.yml           # Postgres + backend
└── README.md                    # This file
```

## 🚀 Quick Start

### Prerequisites
- Node.js 18+
- Python 3.9+
- PostgreSQL
- Git

### 1. Clone & Setup

```bash
git clone <repo> pol-protocol
cd pol-protocol
cp .env.example .env   # Configure with your keys
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # or: venv\Scripts\activate on Windows
pip install -r requirements.txt

# Run migrations
alembic upgrade head

# Seed database
python ../scripts/seed_challenges.py

# Start server
python main.py
```

Backend runs on `http://localhost:8000`  
API docs at `http://localhost:8000/docs`

### 3. Smart Contract Deployment

```bash
cd contracts
npm install
npx hardhat compile

# Get test MATIC from https://faucet.polygon.technology/

npx hardhat run scripts/deploy.js --network mumbai
# Copy CONTRACT_ADDRESS output → update .env
```

### 4. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on `http://localhost:3000`

### 5. Test End-to-End

1. Register account at http://localhost:3000/register
2. Browse challenges at /challenges
3. Take a challenge → submit answer → AI evaluates
4. View your proof NFT on dashboard
5. Share token ID → anyone can verify at /verify

## 📝 Environment Variables

Create `.env` in project root:

```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/pol_db

# Auth
SECRET_KEY=your-super-secret-jwt-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# Anthropic (AI Evaluation)
ANTHROPIC_API_KEY=sk-ant-...

# Blockchain (Polygon Mumbai)
PRIVATE_KEY=0x...  # Your wallet private key (DO NOT EXPOSE)
POLYGON_RPC_URL=https://rpc-mumbai.maticvigil.com
CONTRACT_ADDRESS=0x...  # Deployed PoLNFT contract address

# Frontend
VITE_API_URL=http://localhost:8000
```

## 🔐 Core Endpoints

### Authentication
- `POST /auth/register` — Create account
- `POST /auth/login` — Get JWT token
- `GET /auth/me` — Current user profile (requires token)

### Challenges
- `GET /challenges` — List all challenges
- `GET /challenges/{id}` — Get specific challenge

### Submissions
- `POST /submissions/submit` — Submit answer + trigger AI evaluation
- `GET /submissions/me` — Your submission history
- `GET /submissions/{id}` — View specific submission

### Proofs (Public)
- `GET /proof/{token_id}` — Get proof details + verify hash
- `GET /proof/verify/{token_id}/{proof_hash}` — Direct hash verification

## 🤖 How AI Evaluation Works

When you submit an answer:

```python
# Backend calls Claude Opus 4.5
prompt = f"""
Challenge: {title}
Rubric: {rubric}

Answer:
{user_answer}
"""

# Claude returns JSON:
{
  "score": 82,
  "passed": true,
  "feedback": "Strong solution with good complexity analysis...",
  "strengths": ["Correct algorithm", "Edge cases handled"],
  "improvements": ["Could optimize space complexity"]
}
```

Score ≥ 70 = PASSED → NFT is minted

## ⛓️ Smart Contract (PoLNFT)

ERC-721 contract on Polygon Mumbai storing:

- **Learner address** — Wallet that owns the proof
- **Skill** — Demonstrated skill type
- **Score** — Achieved score (0-100)
- **Proof hash** — SHA-256(user_id + challenge_id + score + timestamp)
- **Timestamp** — Block timestamp of minting

```solidity
function mintProof(
  address learner,
  string memory skill,
  uint8 score,
  bytes32 proofHash,
  string memory tokenURI
) external onlyOwner returns (uint256)
```

## 🎨 Design System

**Colors:**
- Cream background: `#FAF7F2`
- Chocolate primary: `#3B1F0E`
- Amber accents: `#D4821A`
- Green verified: `#2E7D4F`
- Red failed: `#B83232`

**Typography:**
- Body: Inter 15px
- H1: 28px bold
- H2: 22px semibold
- H3: 17px semibold

All CSS in `frontend/src/styles/global.css` — no Tailwind.

## 🧪 Testing

### Unit Tests
```bash
cd backend
pytest
```

### Integration Test (Manual)
1. Register
2. Take challenge
3. Submit answer
4. Verify score appears
5. Check NFT minted
6. Verify proof from dashboard

### Load Testing
```bash
# Start backend
python main.py

# In another terminal
ab -n 100 -c 10 http://localhost:8000/challenges
```

## 📦 Deployment

### Backend (Railway/Render)
```bash
# Add Procfile
echo "web: uvicorn main:app --host 0.0.0.0 --port \$PORT" > Procfile

# Deploy
git push railway   # or render
```

### Frontend (Vercel)
```bash
npm run build
# Connect GitHub to Vercel, auto-deploys on push
```

### Smart Contract (Already on Mumbai testnet)
No redeploy needed — contract is permanent at CONTRACT_ADDRESS

## 🐛 Troubleshooting

**"AI evaluation failed"**
- Set `ANTHROPIC_API_KEY` in .env
- Check API key is valid

**"Contract not found"**
- Verify `CONTRACT_ADDRESS` in .env
- Run `python scripts/verify_deployment.py`

**"Database connection failed"**
- Ensure PostgreSQL running
- Check `DATABASE_URL` format

**"CORS errors"**
- Backend CORS middleware should allow all origins
- Check `http://localhost:8000/health` returns 200

**"NFT not minting"**
- Wallet must have test MATIC (get from faucet)
- Check `PRIVATE_KEY` is valid hex string
- Verify `CONTRACT_ADDRESS` is deployed

## 📚 API Documentation

Full interactive docs available at:
```
http://localhost:8000/docs      (Swagger UI)
http://localhost:8000/redoc     (ReDoc)
```

## 🔗 Links

- [Polygon Mumbai Testnet](https://mumbai.polygonscan.com/)
- [Polygon Faucet](https://faucet.polygon.technology/)
- [Claude API Docs](https://docs.anthropic.com/)
- [OpenZeppelin ERC-721](https://docs.openzeppelin.com/contracts/4.x/erc721/)
- [Hardhat Docs](https://hardhat.org/)
- [React Router](https://reactrouter.com/)

## 📄 License

MIT

---

**Questions?** Check the phase-specific setup guides:
- [Phase 1: Foundation](backend/PHASE_1_SETUP.md)
- [Phase 2: Core Flow](backend/PHASE_2_SETUP.md)
- [Phase 3: Blockchain](PHASE_3_SETUP.md)
- [Phase 4: Frontend](frontend/SETUP.md)

Rate my project :
https://proofol.netlify.app/
(under development)
