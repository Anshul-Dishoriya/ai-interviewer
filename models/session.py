"""
Data models for interview sessions.
Uses Pydantic for validation and serialization.
"""

from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class ConversationModel(BaseModel):
    """Model for a single question-answer pair."""

    question_number: int
    question: str
    user_answer: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())


class SessionModel(BaseModel):
    """Model for an interview session."""

    session_id: str
    created_at: str = Field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = Field(default_factory=lambda: datetime.now().isoformat())
    agent_type: str
    status: str = "in_progress"  # "in_progress" or "completed"
    total_questions: int = 5
    memory_summary: Optional[str] = None
    conversations: List[ConversationModel] = Field(default_factory=list)
    langsmith_run_id: Optional[str] = None

    def add_conversation(self, question: str, answer: str) -> None:
        """Add a question-answer pair to the session."""
        self.conversations.append(
            ConversationModel(
                question_number=len(self.conversations) + 1,
                question=question,
                user_answer=answer
            )
        )
        self.updated_at = datetime.now().isoformat()

    def mark_completed(self) -> None:
        """Mark session as completed."""
        self.status = "completed"
        self.updated_at = datetime.now().isoformat()

    def get_conversation_count(self) -> int:
        """Get number of conversations in session."""
        return len(self.conversations)
