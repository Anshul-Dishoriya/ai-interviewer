"""
LangSmith logging utilities for tracking transcriptions.
"""

from typing import Dict, Optional
from langsmith import Client
from config.settings import settings


class TranscriptionLogger:
    """Logs transcription events to LangSmith for monitoring."""

    def __init__(self):
        """Initialize LangSmith client if tracing is enabled."""
        self.client = None
        if settings.is_langsmith_enabled():
            try:
                self.client = Client()
            except Exception:
                # Silently fail if LangSmith not configured
                pass

    def log_transcription(
        self,
        audio_file_path: str,
        transcribed_text: str,
        confidence: float,
        model_name: str,
        session_id: Optional[str] = None,
    ) -> Optional[str]:
        """
        Log a transcription event to LangSmith.

        Args:
            audio_file_path: Path to the audio file
            transcribed_text: The transcribed text
            confidence: Confidence score (0-1)
            model_name: Whisper model used (e.g., "base")
            session_id: Optional session ID for grouping

        Returns:
            Run ID if logged successfully, None otherwise
        """
        if not self.client:
            return None

        try:
            # Create a run for this transcription
            run = self.client.create_run(
                name="whisper_transcription",
                run_type="llm",  # Using 'llm' type for consistency
                inputs={
                    "audio_file": audio_file_path,
                    "model": model_name,
                },
                outputs={
                    "transcribed_text": transcribed_text,
                    "confidence": confidence,
                },
                extra={
                    "session_id": session_id,
                    "metadata": {
                        "model_name": model_name,
                        "confidence_score": confidence,
                    },
                },
            )
            return str(run.id) if run else None
        except Exception:
            # Silently fail - LangSmith is optional
            return None
