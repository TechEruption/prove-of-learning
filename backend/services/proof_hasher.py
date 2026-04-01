"""
Proof Hasher service - generates unique, deterministic proof hashes.
"""
import hashlib
from datetime import datetime


class ProofHasher:
    """Service for generating proof hashes."""

    @staticmethod
    def generate_proof_hash(
        user_id: int,
        challenge_id: int,
        score: int,
        timestamp: datetime | None = None
    ) -> str:
        """
        Generate a proof hash from challenge completion data.

        The hash is deterministic - same input always produces same hash.
        This makes the proof unforgeable and verifiable on-chain.

        Args:
            user_id: ID of the user
            challenge_id: ID of the challenge
            score: The score achieved
            timestamp: Timestamp of completion (if None, uses current time)

        Returns:
            SHA-256 hex digest as proof hash
        """
        if timestamp is None:
            timestamp = datetime.utcnow()

        # Convert timestamp to ISO string for determinism
        timestamp_str = timestamp.isoformat()

        # Create the data to hash
        data = f"{user_id}:{challenge_id}:{score}:{timestamp_str}"

        # Generate SHA256 hash
        hash_obj = hashlib.sha256(data.encode('utf-8'))
        return hash_obj.hexdigest()

    @staticmethod
    def verify_proof_hash(
        user_id: int,
        challenge_id: int,
        score: int,
        stored_hash: str,
        timestamp: datetime
    ) -> bool:
        """
        Verify that a stored hash matches the computed hash.

        Args:
            user_id: ID of the user
            challenge_id: ID of the challenge
            score: The score achieved
            stored_hash: The hash to verify against
            timestamp: Timestamp of completion

        Returns:
            True if the hashes match, False otherwise
        """
        computed_hash = ProofHasher.generate_proof_hash(
            user_id, challenge_id, score, timestamp
        )
        return computed_hash == stored_hash


# Global proof hasher instance
proof_hasher = ProofHasher()


def get_proof_hasher() -> ProofHasher:
    """Get the proof hasher instance."""
    return proof_hasher
