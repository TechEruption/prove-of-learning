"""
Pydantic schemas for submission-related requests and responses.
"""
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List


class SubmissionCreate(BaseModel):
    """Schema for creating a submission."""
    challenge_id: int
    answer_text: str


class SubmissionResponse(BaseModel):
    """Schema for submission response."""
    id: int
    user_id: int
    challenge_id: int
    answer_text: str
    score: Optional[int] = None
    passed: bool
    feedback: Optional[str] = None
    strengths: Optional[List[str]] = None
    improvements: Optional[List[str]] = None
    proof_hash: Optional[str] = None
    token_id: Optional[int] = None
    submitted_at: datetime

    class Config:
        from_attributes = True
