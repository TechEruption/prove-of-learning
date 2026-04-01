"""
Proofs router - GET /proof/{token_id} verification endpoint.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models.proof import Proof
from services.blockchain import get_blockchain_service
from pydantic import BaseModel
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/proof", tags=["proofs"])


class ProofResponse(BaseModel):
    """Response model for proof verification."""
    token_id: int
    learner: str
    skill: str
    score: int
    challenge_title: str
    timestamp: int
    tx_hash: str
    verified: bool
    blockchain_verified: bool
    proof_hash: str

    class Config:
        from_attributes = True


class VerifyProofResponse(BaseModel):
    """Response model for proof hash verification."""
    token_id: int
    proof_hash: str
    verified: bool
    matches_database: bool
    blockchain_verified: bool

    class Config:
        from_attributes = True


@router.get("/{token_id}", response_model=ProofResponse)
async def get_proof(token_id: int, db: Session = Depends(get_db)):
    """
    Get and verify a proof NFT (public endpoint).

    Anyone can verify a proof using the token ID. Returns on-chain data
    and verifies it matches the stored hash in the database.

    - **token_id**: NFT token ID on Polygon Mumbai
    """
    try:
        # Get proof from database
        db_proof = db.query(Proof).filter(Proof.token_id == token_id).first()
        if not db_proof:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Proof not found in database"
            )

        # Get blockchain service
        blockchain = get_blockchain_service()

        # Get proof from blockchain
        on_chain_proof = blockchain.get_proof(token_id)

        # Verify the proof hash
        is_verified = blockchain.verify_proof(token_id, db_proof.proof_hash)

        # Get submission details
        from models.submission import Submission
        from models.challenge import Challenge
        submission = db.query(Submission).filter(
            Submission.id == db_proof.submission_id
        ).first()
        challenge = db.query(Challenge).filter(
            Challenge.id == db_proof.challenge_id
        ).first()

        return {
            "token_id": token_id,
            "learner": on_chain_proof["learner"],
            "skill": on_chain_proof["skill"],
            "score": on_chain_proof["score"],
            "challenge_title": challenge.title if challenge else "Unknown",
            "timestamp": on_chain_proof["timestamp"],
            "tx_hash": db_proof.tx_hash,
            "verified": is_verified,
            "blockchain_verified": is_verified and on_chain_proof["proofHash"] == db_proof.proof_hash,
            "proof_hash": db_proof.proof_hash,
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving proof {token_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve proof: {str(e)}"
        )


@router.get("/verify/{token_id}/{proof_hash}", response_model=VerifyProofResponse)
async def verify_proof_hash(
    token_id: int,
    proof_hash: str,
    db: Session = Depends(get_db)
):
    """
    Verify a specific proof hash against blockchain.

    This is a public verification endpoint.

    - **token_id**: NFT token ID
    - **proof_hash**: The proof hash to verify (hex string)
    """
    try:
        # Get blockchain service
        blockchain = get_blockchain_service()

        # Verify on-chain
        is_verified = blockchain.verify_proof(token_id, proof_hash)

        # Also check database
        db_proof = db.query(Proof).filter(Proof.token_id == token_id).first()

        return {
            "token_id": token_id,
            "proof_hash": proof_hash,
            "verified": is_verified,
            "matches_database": db_proof.proof_hash == proof_hash if db_proof else False,
            "blockchain_verified": is_verified,
        }

    except Exception as e:
        logger.error(f"Error verifying proof: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to verify proof: {str(e)}"
        )
