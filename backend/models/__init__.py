"""
SQLAlchemy models for the Proof of Learning system.
"""
from models.user import User
from models.challenge import Challenge
from models.submission import Submission
from models.proof import Proof

__all__ = ["User", "Challenge", "Submission", "Proof"]
