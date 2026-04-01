"""
Challenge model - represents a skill challenge in the system.
"""
from datetime import datetime
from sqlalchemy import Column, String, Integer, DateTime, Text, Enum
from sqlalchemy.orm import relationship
import enum
from database import Base


class SkillType(str, enum.Enum):
    """Skill categories."""
    DSA = "DSA"
    BACKEND = "backend"
    MATH = "math"
    WRITING = "writing"


class Difficulty(str, enum.Enum):
    """Challenge difficulty levels."""
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class Challenge(Base):
    __tablename__ = "challenges"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    skill_type = Column(Enum(SkillType), nullable=False)
    difficulty = Column(Enum(Difficulty), nullable=False)
    rubric = Column(Text, nullable=False)
    passing_score = Column(Integer, default=70, nullable=False)  # 0-100
    time_limit_minutes = Column(Integer, default=60, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    submissions = relationship("Submission", back_populates="challenge", cascade="all, delete-orphan")
    proofs = relationship("Proof", back_populates="challenge", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Challenge(id={self.id}, title={self.title}, skill_type={self.skill_type})>"
