"""
Updated submissions router with NFT minting on successful submission.
"""
import json
import logging
from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from routers.auth import get_current_user
from models.user import User
from models.submission import Submission
from models.challenge import Challenge
from models.proof import Proof
from schemas.submission import SubmissionCreate, SubmissionResponse
from services.ai_evaluator import get_evaluator
from services.proof_hasher import get_proof_hasher
from services.blockchain import get_blockchain_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/submissions", tags=["submissions"])


@router.post("/submit", response_model=SubmissionResponse)
def submit_challenge(
    submission_data: SubmissionCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Session = Depends(get_db)
):
    """
    Submit an answer to a challenge.

    The submission is evaluated by Claude AI.
    If score >= passing_threshold, an NFT proof is minted on Polygon Mumbai.

    - **challenge_id**: ID of the challenge
    - **answer_text**: The learner's answer/submission
    """
    try:
        # Verify challenge exists
        challenge = db.query(Challenge).filter(Challenge.id == submission_data.challenge_id).first()
        if not challenge:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Challenge not found"
            )

        # Create submission record
        submission = Submission(
            user_id=current_user.id,
            challenge_id=challenge.id,
            answer_text=submission_data.answer_text
        )
        db.add(submission)
        db.commit()
        db.refresh(submission)

        # Evaluate using AI
        evaluator = get_evaluator()
        challenge_dict = {
            "title": challenge.title,
            "description": challenge.description,
            "rubric": challenge.rubric
        }

        try:
            evaluation = evaluator.evaluate_submission(
                challenge=challenge_dict,
                answer=submission_data.answer_text,
                passing_threshold=challenge.passing_score
            )
        except Exception as e:
            logger.error(f"AI evaluation failed: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"AI evaluation failed: {str(e)}"
            )

        # Update submission with evaluation results
        submission.score = evaluation["score"]
        submission.passed = evaluation["passed"]
        submission.feedback = evaluation["feedback"]
        submission.strengths = json.dumps(evaluation.get("strengths", []))
        submission.improvements = json.dumps(evaluation.get("improvements", []))

        # Generate proof hash if passed
        if submission.passed:
            proof_hasher = get_proof_hasher()
            submission.proof_hash = proof_hasher.generate_proof_hash(
                user_id=current_user.id,
                challenge_id=challenge.id,
                score=submission.score,
                timestamp=submission.submitted_at
            )

            # Try to mint NFT
            try:
                blockchain = get_blockchain_service()

                # Prepare metadata URI (simplified version)
                metadata_uri = f"https://pol-api.example.com/nft/{challenge.id}/{current_user.id}"

                # Mint proof NFT
                mint_result = blockchain.mint_proof(
                    learner_wallet=current_user.wallet_address or "0x0000000000000000000000000000000000000000",
                    skill=challenge.skill_type.value,
                    score=submission.score,
                    proof_hash=submission.proof_hash,
                    metadata_uri=metadata_uri
                )

                if mint_result["success"]:
                    # Extract token ID from transaction receipt
                    # Note: In production, you'd parse the event logs to get the token ID
                    # For now, we query the contract to get the last minted token
                    token_id = blockchain.get_total_supply() - 1

                    submission.token_id = token_id

                    # Create proof record
                    proof = Proof(
                        user_id=current_user.id,
                        challenge_id=challenge.id,
                        submission_id=submission.id,
                        token_id=token_id,
                        proof_hash=submission.proof_hash,
                        tx_hash=mint_result["tx_hash"]
                    )
                    db.add(proof)

                    logger.info(f"✅ NFT minted for user {current_user.id}. Token ID: {token_id}")
                else:
                    logger.warning(f"⚠️ NFT minting failed but storing proof hash: {submission.proof_hash}")

            except Exception as e:
                logger.error(f"❌ Failed to mint NFT: {str(e)}")
                # Don't fail the submission if minting fails - just log the error
                # The proof hash is still stored for later minting

        db.commit()
        db.refresh(submission)
        return submission

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error in submission: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Submission failed: {str(e)}"
        )


@router.get("/me", response_model=list[SubmissionResponse])
def get_user_submissions(
    current_user: Annotated[User, Depends(get_current_user)],
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Get current user's submissions.

    - **skip**: Number of submissions to skip (pagination)
    - **limit**: Maximum number of submissions to return
    """
    submissions = db.query(Submission).filter(
        Submission.user_id == current_user.id
    ).offset(skip).limit(limit).all()
    return submissions


@router.get("/{submission_id}", response_model=SubmissionResponse)
def get_submission(
    submission_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Session = Depends(get_db)
):
    """
    Get a specific submission (only owner can view).

    - **submission_id**: ID of the submission
    """
    submission = db.query(Submission).filter(Submission.id == submission_id).first()
    if not submission:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Submission not found"
        )

    # Only owner can view their submission
    if submission.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to view this submission"
        )

    return submission
