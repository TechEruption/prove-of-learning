"""
Verify Hardhat deployment and wallet setup.

Run from contracts directory:
    cd contracts
    npm install
    npx hardhat compile
    npx hardhat run scripts/deploy.js --network mumbai

Then run this script to verify:
    cd ../scripts
    python verify_deployment.py
"""
import os
import json
from pathlib import Path

def verify_deployment():
    """Verify that the contract has been deployed."""
    config_file = Path("../backend/contract_config.json")

    if not config_file.exists():
        print("❌ contract_config.json not found")
        print("   Run: cd contracts && npx hardhat run scripts/deploy.js --network mumbai")
        return False

    with open(config_file, "r") as f:
        config = json.load(f)

    contract_address = config.get("contractAddress")
    if not contract_address or contract_address == "0x":
        print("❌ Invalid contract address")
        return False

    print("✅ Contract deployment verified!")
    print(f"   Contract Address: {contract_address}")
    print(f"   Network: {config.get('network', 'unknown')}")
    print(f"   Deployed at: {config.get('deployedAt', 'unknown')}")
    print("\n📝 Next steps:")
    print(f"   1. Update .env with:")
    print(f"      CONTRACT_ADDRESS={contract_address}")
    print(f"   2. Ensure .env has PRIVATE_KEY and POLYGON_RPC_URL")
    print(f"   3. Restart backend server")
    return True


def verify_env():
    """Verify required environment variables."""
    env_file = Path("../.env")
    if not env_file.exists():
        print("❌ .env file not found")
        return False

    required_vars = [
        "DATABASE_URL",
        "SECRET_KEY",
        "ANTHROPIC_API_KEY",
        "PRIVATE_KEY",
        "POLYGON_RPC_URL",
        "CONTRACT_ADDRESS",
    ]

    with open(env_file, "r") as f:
        env_content = f.read()

    missing = []
    for var in required_vars:
        if f"{var}=" not in env_content:
            missing.append(var)

    if missing:
        print("❌ Missing environment variables:")
        for var in missing:
            print(f"   - {var}")
        return False

    print("✅ All required environment variables found")
    return True


if __name__ == "__main__":
    print("🔍 Verifying Proof of Learning Phase 3 setup...\n")
    print("1️⃣  Checking environment:")
    env_ok = verify_env()

    print("\n2️⃣  Checking contract deployment:")
    deploy_ok = verify_deployment()

    if env_ok and deploy_ok:
        print("\n✅ Phase 3 setup complete! Ready to test.")
    else:
        print("\n❌ Phase 3 setup incomplete. See above for details.")
