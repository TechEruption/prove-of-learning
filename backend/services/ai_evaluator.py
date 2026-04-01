"""
AI Evaluator service - evaluates submissions using Claude API.
"""
import anthropic
import json
from config import settings


class AIEvaluator:
    """Service for evaluating submissions using Claude."""

    SYSTEM_PROMPT = """
You are a strict but fair skill evaluator. You will be given:
1. A challenge description and rubric
2. A learner's answer/submission

You must evaluate the submission and return ONLY a JSON object with this exact format:
{
  "score": <integer 0-100>,
  "passed": <true if score >= passing_threshold, else false>,
  "feedback": "<2-3 sentences of constructive feedback>",
  "strengths": ["<strength 1>", "<strength 2>"],
  "improvements": ["<area to improve 1>"]
}

Be objective. Do not be lenient. A score of 70+ means the learner genuinely demonstrated the skill.
Return ONLY the JSON. No extra text.
"""

    def __init__(self):
        """Initialize the Anthropic client."""
        self.client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)

    def evaluate_submission(self, challenge: dict, answer: str, passing_threshold: int = 70) -> dict:
        """
        Evaluate a submission using Claude.

        Args:
            challenge: Dictionary with 'title', 'description', 'rubric'
            answer: The learner's answer/submission text
            passing_threshold: Score threshold for passing (default 70)

        Returns:
            Dictionary with 'score', 'passed', 'feedback', 'strengths', 'improvements'
        """
        prompt = f"""
Challenge: {challenge['title']}
Description: {challenge['description']}
Rubric: {challenge['rubric']}
Passing threshold: {passing_threshold}

Learner's submission:
{answer}
"""
        message = self.client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            system=self.SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt}]
        )

        raw = message.content[0].text
        result = json.loads(raw)

        # Ensure passed field matches the threshold
        result["passed"] = result["score"] >= passing_threshold

        return result


# Global evaluator instance
evaluator = AIEvaluator()


def get_evaluator() -> AIEvaluator:
    """Get the AI evaluator instance."""
    return evaluator
