# PHASE 5 — TESTING & DEPLOYMENT
## Proof of Learning Protocol

This document covers testing and preparing PoL for production.

---

## ✅ TESTING CHECKLIST

### 1. Backend Unit Tests

```bash
cd backend

# Install pytest
pip install pytest pytest-asyncio

# Create test file
mkdir tests
touch tests/test_auth.py tests/test_submissions.py
```

**test_auth.py:**
```python
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_register():
    response = client.post("/auth/register", json={
        "email": "test@example.com",
        "password": "testpass123"
    })
    assert response.status_code == 201
    assert response.json()["email"] == "test@example.com"

def test_login():
    client.post("/auth/register", json={
        "email": "test@example.com",
        "password": "testpass123"
    })
    response = client.post("/auth/login", json={
        "email": "test@example.com",
        "password": "testpass123"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()
```

Run tests:
```bash
pytest -v
```

### 2. API Integration Tests

**Manual testing with curl:**

```bash
# 1. Register
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"alice@example.com","password":"pass123"}'

# 2. Login (save token)
TOKEN=$(curl -s -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"alice@example.com","password":"pass123"}' \
  | jq -r '.access_token')

echo "Token: $TOKEN"

# 3. List challenges
curl -X GET http://localhost:8000/challenges \
  -H "Authorization: Bearer $TOKEN"

# 4. Submit to challenge 1
curl -X POST http://localhost:8000/submissions/submit \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "challenge_id": 1,
    "answer_text": "Binary search is a search algorithm that works on sorted arrays..."
  }'

# 5. Get submissions
curl -X GET http://localhost:8000/submissions/me \
  -H "Authorization: Bearer $TOKEN"

# 6. Verify proof (get token_id from submission response)
curl -X GET http://localhost:8000/proof/0
```

### 3. Frontend Testing

**Manual testing flow:**

1. **Register**
   - Go to http://localhost:3000/register
   - Fill form, click "Sign up"
   - Verify redirected to /challenges

2. **View Challenges**
   - Click through challenge cards
   - Verify filters work (DSA, Backend, etc.)

3. **Take Challenge**
   - Click "Start challenge"
   - Type answer
   - Click "Submit for AI evaluation"
   - Wait for Claude to evaluate (30-60 seconds)
   - Verify score and feedback appear

4. **Check Dashboard**
   - Click "Dashboard"
   - Verify stats show correct counts
   - Check NFT cards if passed

5. **Verify Proof**
   - Go to /verify (no login needed)
   - Enter Token ID from submission
   - Verify correct learner and score shown

### 4. Blockchain Testing

```bash
# Check contract deployed
npx hardhat run scripts/verify_deployment.py

# Check Mumbai faucet worked
curl https://mumbai.polygonscan.com/api?module=account&action=balance&address=0x...

# View NFT on explorer
# https://mumbai.polygonscan.com/nft/{contract_address}/{token_id}
```

---

## 🚀 DEPLOYMENT

### Backend — Railway

1. **Create Railway account**
   - Go to https://railway.app
   - Sign up with GitHub

2. **Connect GitHub repo**
   - New Project → GitHub repo
   - Enable auto-deploy

3. **Add environment variables**
   ```
   DATABASE_URL=postgresql://...
   SECRET_KEY=very-long-random-string
   ANTHROPIC_API_KEY=sk-ant-...
   PRIVATE_KEY=0x...
   POLYGON_RPC_URL=https://rpc-mumbai.maticvigil.com
   CONTRACT_ADDRESS=0x...
   DEBUG=False
   ```

4. **Set startup command**
   ```
   cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT
   ```

5. **Add PostgreSQL**
   - Add PostgreSQL plugin in Railway
   - Copy DATABASE_URL to env vars

6. **Deploy**
   - Push to GitHub
   - Railway auto-deploys

### Frontend — Vercel

1. **Create Vercel account**
   - Go to https://vercel.com
   - Import GitHub repo

2. **Build settings**
   ```
   Framework: Vite
   Root directory: frontend
   Build command: npm run build
   Output directory: dist
   ```

3. **Environment variables**
   ```
   VITE_API_URL=https://your-railway-backend.railway.app
   ```

4. **Deploy**
   - Click Deploy
   - Vercel handles SSL automatically

### Smart Contract — Already Deployed

Contract is permanent on Polygon Mumbai testnet. No redeployment needed.

If you need to redeploy (e.g., to mainnet):

```bash
cd contracts

# For Polygon Mumbai (testnet)
npx hardhat run scripts/deploy.js --network mumbai

# For Polygon Mainnet (production, requires MATIC)
# npx hardhat run scripts/deploy.js --network polygon
```

---

## 📋 PRE-PRODUCTION CHECKLIST

- [ ] All tests passing
- [ ] No console.log or debug code in frontend
- [ ] No console output in backend (use logging module)
- [ ] .env not committed to git (.gitignore)
- [ ] PRIVATE_KEY not exposed anywhere
- [ ] CORS settings reviewed (restrict to your domain)
- [ ] Database backups configured
- [ ] Error tracking set up (e.g., Sentry)
- [ ] Rate limiting added to API
- [ ] API keys rotated
- [ ] Frontend build optimized
- [ ] Backend logging configured
- [ ] Database migrations tested

---

## 🔒 SECURITY HARDENING

### Backend

**Update `main.py`:**
```python
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

# Add trusted host middleware
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["yourdomain.com"])

# Add rate limiting to auth routes
@app.post("/auth/login")
@limiter.limit("5/minute")
async def login(request: Request, ...):
    ...
```

### Frontend

**Update `frontend/vite.config.js`:**
```javascript
export default defineConfig({
  define: {
    'process.env.NODE_ENV': JSON.stringify('production'),
  },
  build: {
    rollupOptions: {
      output: {
        manualChunks: {
          'vendor': ['react', 'react-dom', 'axios'],
        },
      },
    },
  },
});
```

---

## 📊 MONITORING

### Application Performance

**Add New Relic or DataDog:**

```bash
# Backend - install newrelic
pip install newrelic

# Modify startup
NEW_RELIC_CONFIG_FILE=newrelic.ini newrelic-admin run-program uvicorn main:app

# Frontend - add Sentry
npm install @sentry/react @sentry/tracing

# In App.jsx
import * as Sentry from "@sentry/react";

Sentry.init({
  dsn: "https://...",
  tracesSampleRate: 0.1,
  environment: "production",
});
```

### Database Monitoring

Monitor PostgreSQL logs:
```sql
-- Check slow queries
SELECT query, calls, total_time FROM pg_stat_statements 
ORDER BY total_time DESC LIMIT 10;
```

---

## 📈 SCALING CONSIDERATIONS

### Current Bottlenecks

1. **Claude API rate limits** — Currently 10 req/min free tier
   - Solution: Upgrade to Production tier
   - Or: Queue submissions with Celery

2. **Database connections** — Default 5 per Railway
   - Solution: Increase pool size in SQLAlchemy

3. **NFT minting cost** — ~$0.10 per mint on Mumbai
   - Solutions: 
     - Batch minting (mint multiple proofs in one TX)
     - Use layer 2 (already using Mumbai!)
     - Consider gasless transactions with Relayers

### Scalability Improvements

```python
# backend/config.py - Increase DB pool
engine = create_engine(
    settings.DATABASE_URL,
    pool_size=20,           # Increased from default
    max_overflow=40,        # Queued connections
    pool_pre_ping=True,     # Verify connections alive
)

# Add Redis cache
from redis import Redis
cache = Redis(host='localhost', port=6379)

# Cache challenge list
if cache.exists('challenges'):
    challenges = json.loads(cache.get('challenges'))
else:
    challenges = db.query(Challenge).all()
    cache.setex('challenges', 3600, json.dumps([...]))
```

---

## 🐛 ERROR HANDLING

### Backend Errors to Handle

```python
# Wrap all API calls
try:
    evaluation = evaluator.evaluate_submission(...)
except anthropic.APIError as e:
    logger.error(f"Anthropic API error: {e}")
    raise HTTPException(status_code=503, detail="AI service temporarily unavailable")
    
except Exception as e:
    logger.error(f"Unexpected error: {e}", exc_info=True)
    raise HTTPException(status_code=500, detail="Internal server error")
```

### Frontend Error Boundaries

```jsx
// Add error boundary
function ErrorBoundary({ children }) {
  const [error, setError] = React.useState(null);
  
  React.useEffect(() => {
    const handler = (e) => setError(e.message);
    window.addEventListener('error', handler);
    return () => window.removeEventListener('error', handler);
  }, []);

  if (error) return <div className="alert alert-error">{error}</div>;
  return children;
}
```

---

## 📞 CUSTOMER SUPPORT

### Common Issues & Fixes

| Issue | Cause | Fix |
|-------|-------|-----|
| "AI evaluation failed" | API quota exceeded | Upgrade Anthropic tier |
| "NFT not minting" | Insufficient MATIC | Use testnet faucet |
| "CORS error" | Frontend on different domain | Update backend CORS |
| "Login redirects" | Token expired | Clear localStorage |

---

## 🎯 POST-LAUNCH

1. **Monitor user feedback**
   - Set up email for support requests
   - Track user flows with Mixpanel

2. **Analyze usage patterns**
   - Which challenges are most popular?
   - What's the average pass rate?
   - How long do users spend per challenge?

3. **Iterate**
   - Add more challenges based on demand
   - Improve AI rubrics based on feedback
   - Optimize UX based on analytics

4. **Scale**
   - Move to Polygon mainnet (production)
   - Add more skill categories
   - Build mobile app

---

## 🔗 USEFUL LINKS

- [Railway Docs](https://docs.railway.app)
- [Vercel Docs](https://vercel.com/docs)
- [Polygon RPC Endpoints](https://wiki.polygon.technology/docs/develop/network-details/network/)
- [Hardhat Deployment Guide](https://hardhat.org/hardhat-runner/docs/guides/deploying)
- [FastAPI Production Guide](https://fastapi.tiangolo.com/deployment/)
- [React Production Build](https://react.dev/learn/start-a-new-react-project#production-grade-react-frameworks)

---

**That's the complete Proof of Learning Protocol!** 🎉

From blockchain to React, all phases complete. Ready to launch.
