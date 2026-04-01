"""
Challenges router - GET /challenges endpoints.
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models.challenge import Challenge
from schemas.challenge import ChallengeResponse

router = APIRouter(prefix="/challenges", tags=["challenges"])


@router.get("", response_model=List[ChallengeResponse])
def list_challenges(
    skip: int = 0,
    limit: int = 100,
    skill_type: str | None = None,
    difficulty: str | None = None,
    db: Session = Depends(get_db)
):
    """
    List all available challenges.

    - **skip**: Number of challenges to skip (pagination)
    - **limit**: Maximum number of challenges to return
    - **skill_type**: Filter by skill type (DSA, backend, math, writing)
    - **difficulty**: Filter by difficulty (easy, medium, hard)
    """
    query = db.query(Challenge)

    # Apply filters
    if skill_type:
        query = query.filter(Challenge.skill_type == skill_type)
    if difficulty:
        query = query.filter(Challenge.difficulty == difficulty)

    challenges = query.offset(skip).limit(limit).all()
    return challenges


@router.get("/{challenge_id}", response_model=ChallengeResponse)
def get_challenge(challenge_id: int, db: Session = Depends(get_db)):
    """
    Get a specific challenge by ID.

    - **challenge_id**: ID of the challenge
    """
    challenge = db.query(Challenge).filter(Challenge.id == challenge_id).first()
    if not challenge:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Challenge not found"
        )
    return challenge
