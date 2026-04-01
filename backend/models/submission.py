"""
Submission model - represents a user's response to a challenge.
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Submission(Base):
    __tablename__ = "submissions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    challenge_id = Column(Integer, ForeignKey("challenges.id"), nullable=False, index=True)
    answer_text = Column(Text, nullable=False)
    score = Column(Integer, nullable=True)  # 0-100, null before evaluation
    passed = Column(Boolean, default=False, nullable=False)
    feedback = Column(Text, nullable=True)
    strengths = Column(Text, nullable=True)  # JSON list as string
    improvements = Column(Text, nullable=True)  # JSON list as string
    proof_hash = Column(String(255), nullable=True, index=True)
    token_id = Column(Integer, nullable=True, index=True)  # NFT token ID if minted
    submitted_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="submissions")
    challenge = relationship("Challenge", back_populates="submissions")
    proof = relationship("Proof", back_populates="submission", uselist=False)

    def __repr__(self):
        return f"<Submission(id={self.id}, user_id={self.user_id}, challenge_id={self.challenge_id}, score={self.score})>"
