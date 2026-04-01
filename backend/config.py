"""
Configuration settings for the Proof of Learning backend.
"""
import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    # Database
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://user:password@localhost:5432/pol_db"
    )

    # Auth
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-super-secret-jwt-key")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(
        os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "1440")
    )

    # Anthropic API
    ANTHROPIC_API_KEY: str = os.getenv("ANTHROPIC_API_KEY", "")

    # Blockchain
    PRIVATE_KEY: str = os.getenv("PRIVATE_KEY", "")
    POLYGON_RPC_URL: str = os.getenv(
        "POLYGON_RPC_URL",
        "https://rpc-mumbai.maticvigil.com"
    )
    CONTRACT_ADDRESS: str = os.getenv("CONTRACT_ADDRESS", "0x")

    # IPFS (optional)
    PINATA_API_KEY: str = os.getenv("PINATA_API_KEY", "")

    # App
    DEBUG: bool = os.getenv("DEBUG", "True").lower() == "true"


settings = Settings()
