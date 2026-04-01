"""
Seed script - populate the database with initial challenges.

Run from backend directory:
    python ../scripts/seed_challenges.py
"""
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from database import SessionLocal, engine, Base
from models.challenge import Challenge, SkillType, Difficulty

# Create all tables
Base.metadata.create_all(bind=engine)

# Create session
db = SessionLocal()

# Check if challenges already exist
existing = db.query(Challenge).first()
if existing:
    print("Challenges already exist in database. Skipping seed.")
    db.close()
    sys.exit(0)

# Seed challenges
challenges = [
    Challenge(
        title="Reverse a Linked List",
        skill_type=SkillType.DSA,
        difficulty=Difficulty.MEDIUM,
        description="Write a function to reverse a singly linked list. Explain the time and space complexity.",
        rubric="Award marks for: correct algorithm (40pts), complexity analysis (30pts), edge cases handled (20pts), code clarity (10pts)",
        passing_score=70,
        time_limit_minutes=45
    ),
    Challenge(
        title="Design a REST API for a To-Do App",
        skill_type=SkillType.BACKEND,
        difficulty=Difficulty.EASY,
        description="List all the endpoints, HTTP methods, request/response formats for a simple to-do app REST API.",
        rubric="Award marks for: CRUD coverage (30pts), correct HTTP methods (20pts), proper status codes (20pts), request/response structure (20pts), auth consideration (10pts)",
        passing_score=65,
        time_limit_minutes=30
    ),
    Challenge(
        title="Explain Binary Search",
        skill_type=SkillType.DSA,
        difficulty=Difficulty.EASY,
        description="Explain binary search in your own words, write the algorithm, and state when it can and cannot be used.",
        rubric="Award marks for: correct explanation (30pts), working algorithm (40pts), preconditions stated (20pts), examples given (10pts)",
        passing_score=60,
        time_limit_minutes=25
    ),
]

db.add_all(challenges)
db.commit()

print("✅ Database seeded with 3 challenges:")
for challenge in challenges:
    print(f"  - {challenge.title} ({challenge.skill_type.value}, {challenge.difficulty.value})")

db.close()
