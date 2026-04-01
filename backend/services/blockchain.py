"""
Blockchain service - handles NFT minting and verification via web3.py
"""
import json
from web3 import Web3
from web3.contract import Contract
from config import settings
import logging

logger = logging.getLogger(__name__)


class BlockchainService:
    """Service for interacting with PoLNFT smart contract on Polygon Mumbai."""

    # Smart contract ABI (Application Binary Interface)
    CONTRACT_ABI = [
        {
            "anonymous": False,
            "inputs": [
                {"indexed": True, "name": "tokenId", "type": "uint256"},
                {"indexed": True, "name": "learner", "type": "address"},
                {"indexed": False, "name": "skill", "type": "string"},
                {"indexed": False, "name": "score", "type": "uint8"},
                {"indexed": False, "name": "proofHash", "type": "bytes32"},
                {"indexed": False, "name": "timestamp", "type": "uint256"},
            ],
            "name": "ProofMinted",
            "type": "event",
        },
        {
            "inputs": [
                {"name": "learner", "type": "address"},
                {"name": "skill", "type": "string"},
                {"name": "score", "type": "uint8"},
                {"name": "proofHash", "type": "bytes32"},
                {"name": "tokenURI", "type": "string"},
            ],
            "name": "mintProof",
            "outputs": [{"name": "", "type": "uint256"}],
            "stateMutability": "nonpayable",
            "type": "function",
        },
        {
            "inputs": [{"name": "tokenId", "type": "uint256"}],
            "name": "getProof",
            "outputs": [
                {"name": "learner", "type": "address"},
                {"name": "skill", "type": "string"},
                {"name": "score", "type": "uint8"},
                {"name": "proofHash", "type": "bytes32"},
                {"name": "timestamp", "type": "uint256"},
            ],
            "stateMutability": "view",
            "type": "function",
        },
        {
            "inputs": [
                {"name": "tokenId", "type": "uint256"},
                {"name": "proofHash", "type": "bytes32"},
            ],
            "name": "verifyProof",
            "outputs": [{"name": "", "type": "bool"}],
            "stateMutability": "view",
            "type": "function",
        },
        {
            "inputs": [],
            "name": "getTotalSupply",
            "outputs": [{"name": "", "type": "uint256"}],
            "stateMutability": "view",
            "type": "function",
        },
    ]

    def __init__(self):
        """Initialize Web3 connection and contract."""
        self.w3 = Web3(Web3.HTTPProvider(settings.POLYGON_RPC_URL))

        if not self.w3.is_connected():
            raise ConnectionError("Failed to connect to Polygon Mumbai RPC")

        # Get contract instance
        self.contract: Contract = self.w3.eth.contract(
            address=Web3.to_checksum_address(settings.CONTRACT_ADDRESS),
            abi=self.CONTRACT_ABI,
        )

        # Account for minting (backend wallet)
        self.account = self.w3.eth.account.from_key(settings.PRIVATE_KEY)
        logger.info(f"Blockchain service initialized. Account: {self.account.address}")

    def mint_proof(
        self,
        learner_wallet: str,
        skill: str,
        score: int,
        proof_hash: str,
        metadata_uri: str = "",
    ) -> dict:
        """
        Mint a new proof NFT on-chain.

        Args:
            learner_wallet: Ethereum address of the learner
            skill: Skill type (e.g., "DSA", "backend")
            score: Score achieved (0-100)
            proof_hash: SHA-256 hash as hex string
            metadata_uri: URI pointing to NFT metadata (IPFS or centralized)

        Returns:
            Dictionary with transaction hash and token ID
        """
        try:
            # Convert proof hash to bytes32
            proof_hash_bytes = bytes.fromhex(proof_hash.replace("0x", ""))

            # Build transaction
            tx = self.contract.functions.mintProof(
                Web3.to_checksum_address(learner_wallet),
                skill,
                score,
                proof_hash_bytes,
                metadata_uri or f"ipfs://metadata/{proof_hash}",
            ).build_transaction(
                {
                    "from": self.account.address,
                    "nonce": self.w3.eth.get_transaction_count(self.account.address),
                    "gas": 300000,
                    "gasPrice": self.w3.eth.gas_price,
                    "chainId": 80001,  # Polygon Mumbai
                }
            )

            # Sign transaction
            signed_tx = self.w3.eth.account.sign_transaction(tx, self.account.key)

            # Send transaction
            tx_hash = self.w3.eth.send_raw_transaction(signed_tx.rawTransaction)
            tx_receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)

            logger.info(f"✅ Proof minted. TX: {tx_hash.hex()}")

            return {
                "tx_hash": tx_hash.hex(),
                "tx_receipt": tx_receipt,
                "success": tx_receipt["status"] == 1,
            }

        except Exception as e:
            logger.error(f"❌ Failed to mint proof: {str(e)}")
            raise

    def get_proof(self, token_id: int) -> dict:
        """
        Retrieve proof record from blockchain.

        Args:
            token_id: NFT token ID

        Returns:
            Dictionary with learner, skill, score, proofHash, timestamp
        """
        try:
            proof = self.contract.functions.getProof(token_id).call()
            return {
                "learner": proof[0],
                "skill": proof[1],
                "score": proof[2],
                "proofHash": proof[3].hex(),
                "timestamp": proof[4],
            }
        except Exception as e:
            logger.error(f"❌ Failed to get proof {token_id}: {str(e)}")
            raise

    def verify_proof(self, token_id: int, proof_hash: str) -> bool:
        """
        Verify a proof hash on-chain.

        Args:
            token_id: NFT token ID
            proof_hash: SHA-256 hash as hex string

        Returns:
            True if hash matches, False otherwise
        """
        try:
            proof_hash_bytes = bytes.fromhex(proof_hash.replace("0x", ""))
            is_valid = self.contract.functions.verifyProof(
                token_id, proof_hash_bytes
            ).call()
            return is_valid
        except Exception as e:
            logger.error(f"❌ Failed to verify proof: {str(e)}")
            raise

    def get_total_supply(self) -> int:
        """Get total number of minted NFTs."""
        try:
            return self.contract.functions.getTotalSupply().call()
        except Exception as e:
            logger.error(f"❌ Failed to get supply: {str(e)}")
            raise


# Global blockchain service instance
_blockchain_service = None


def get_blockchain_service() -> BlockchainService:
    """Get or create blockchain service instance."""
    global _blockchain_service
    if _blockchain_service is None:
        _blockchain_service = BlockchainService()
    return _blockchain_service
