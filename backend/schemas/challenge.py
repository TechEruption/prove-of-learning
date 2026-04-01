"""
Pydantic schemas for challenge-related requests and responses.
"""
from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from models.challenge import SkillType, Difficulty


class ChallengeCreate(BaseModel):
    """Schema for creating a challenge."""
    title: str
    description: str
    skill_type: SkillType
    difficulty: Difficulty
    rubric: str
    passing_score: int = 70
    time_limit_minutes: int = 60


class ChallengeResponse(BaseModel):
    """Schema for challenge response."""
    id: int
    title: str
    description: str
    skill_type: SkillType
    difficulty: Difficulty
    rubric: str
    passing_score: int
    time_limit_minutes: int
    created_at: datetime

    class Config:
        from_attributes = True
