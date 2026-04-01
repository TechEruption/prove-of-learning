"""
Phase 3 Setup Guide - Blockchain Integration

READ BEFORE DEPLOYING:
This guide walks you through deploying the PoLNFT contract to Polygon Mumbai testnet.

PREREQUISITES:
1. Node.js and npm installed
2. .env file configured with:
   - PRIVATE_KEY (your wallet private key)
   - POLYGON_RPC_URL (already set to Mumbai)
3. Test MATIC tokens in your wallet (from Mumbai faucet)
4. Python packages installed: pip install -r backend/requirements.txt

STEP 1: Set up Hardhat
------------------------
cd contracts
npm install

STEP 2: Compile the smart contract
-----------------------------------
npx hardhat compile

Expected output:
  ✔ Compiled 1 Solidity file successfully

STEP 3: Get test MATIC tokens
------------------------------
Go to: https://faucet.polygon.technology/
- Select "Mumbai" network
- Enter your wallet address
- Request 0.5 MATIC
- Wait 2-5 minutes for confirmation

Check balance:
  https://mumbai.polygonscan.com/address/YOUR_WALLET_ADDRESS

STEP 4: Deploy to Mumbai testnet
---------------------------------
npx hardhat run scripts/deploy.js --network mumbai

Expected output:
  Deploying PoLNFT contract to Polygon Mumbai...
  ✅ PoLNFT deployed to: 0x1234...
  ✅ Contract address saved to contract_config.json

STEP 5: Verify deployment
---------------------------
python ../scripts/verify_deployment.py

Expected output:
  ✅ Contract deployment verified!
     Contract Address: 0x1234...
     Network: mumbai
     Deployed at: 2026-04-01T...

STEP 6: Update environment
---------------------------
Copy the contract address from output and add to .env:
  CONTRACT_ADDRESS=0x1234...

STEP 7: Test end-to-end flow
-----------------------------
cd backend
python main.py

Then test:
  curl -X POST http://localhost:8000/auth/register \
    -H "Content-Type: application/json" \
    -d '{"email":"test@example.com","password":"test123"}'

  # Get token from login response
  TOKEN=<token_from_login>

  # Submit challenge (will trigger AI evaluation + NFT minting)
  curl -X POST http://localhost:8000/submissions/submit \
    -H "Authorization: Bearer $TOKEN" \
    -H "Content-Type: application/json" \
    -d '{"challenge_id":1,"answer_text":"My solution..."}'

  # Verify NFT
  curl -X GET http://localhost:8000/proof/0

TROUBLESHOOTING:
================

Q: "Failed to connect to Polygon Mumbai RPC"
A: Check POLYGON_RPC_URL in .env is correct:
   https://rpc-mumbai.maticvigil.com

Q: "Insufficient funds for gas"
A: Get more test MATIC from the faucet
   https://faucet.polygon.technology/

Q: "InvalidPrivateKey"
A: Make sure PRIVATE_KEY in .env is:
   - Hex format (64 characters, starting with 0x)
   - Corresponds to a valid wallet address
   - Not exposed publicly!

Q: "Contract address is 0x0"
A: Double-check output of deploy.js script
   Make sure npx hardhat compile ran successfully first

Q: "Token URI not set"
A: This is normal for MVP - NFT metadata is basic
   In production, you'd store metadata on IPFS

NEXT STEPS:
===========
✅ Phase 3 (Blockchain) complete!
→ Move to Phase 4 (Frontend)
"""
