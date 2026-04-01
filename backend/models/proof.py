"""
Proof model - represents an on-chain proof record.
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from database import Base


class Proof(Base):
    __tablename__ = "proofs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    challenge_id = Column(Integer, ForeignKey("challenges.id"), nullable=False, index=True)
    submission_id = Column(Integer, ForeignKey("submissions.id"), nullable=False, index=True, unique=True)
    token_id = Column(Integer, nullable=False, index=True, unique=True)
    proof_hash = Column(String(255), nullable=False, index=True)
    tx_hash = Column(String(255), nullable=True, index=True)  # Blockchain transaction hash
    minted_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="proofs")
    challenge = relationship("Challenge", back_populates="proofs")
    submission = relationship("Submission", back_populates="proof")

    def __repr__(self):
        return f"<Proof(id={self.id}, token_id={self.token_id}, proof_hash={self.proof_hash})>"
