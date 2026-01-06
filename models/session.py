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
    # Phase B: Voice input fields
    audio_file_path: Optional[str] = None
    input_mode: str = "text"  # "text" or "voice"
    transcription_confidence: Optional[float] = None
    # Phase C: Voice output fields
    output_mode: str = "text"  # "text" or "voice"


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
    # Phase C: Voice mode settings
    voice_mode: bool = False
    tts_settings: Optional[dict] = None

    def add_conversation(
        self,
        question: str,
        answer: str,
        audio_file_path: Optional[str] = None,
        input_mode: str = "text",
        transcription_confidence: Optional[float] = None,
        output_mode: str = "text",
    ) -> None:
        """
        Add a question-answer pair to the session.

        Args:
            question: The interview question
            answer: The user's answer
            audio_file_path: Optional path to audio recording
            input_mode: "text" or "voice"
            transcription_confidence: Confidence score for voice transcription
            output_mode: "text" or "voice" (for question output)
        """
        self.conversations.append(
            ConversationModel(
                question_number=len(self.conversations) + 1,
                question=question,
                user_answer=answer,
                audio_file_path=audio_file_path,
                input_mode=input_mode,
                transcription_confidence=transcription_confidence,
                output_mode=output_mode,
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
