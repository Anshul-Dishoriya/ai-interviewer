"""
OpenAI Whisper STT - Speech-to-text using OpenAI Whisper API.
"""

from pathlib import Path
from typing import Dict, Optional
from openai import OpenAI
from rich.console import Console

console = Console()


class OpenAIWhisperSTT:
    """OpenAI Whisper API wrapper for speech-to-text."""

    def __init__(self, api_key: str, model_name: str = "whisper-1", language: str = "en"):
        """
        Initialize OpenAI Whisper STT.

        Args:
            api_key: OpenAI API key
            model_name: Whisper model to use (default: whisper-1)
            language: Language code (default: en)
        """
        self.client = OpenAI(api_key=api_key)
        self.model_name = model_name
        self.language = language

    def transcribe_file(self, audio_file_path: Path) -> Dict[str, any]:
        """
        Transcribe audio file using OpenAI Whisper API.

        Args:
            audio_file_path: Path to audio file (25MB max)

        Returns:
            Dict with keys: text, confidence, language
        """
        audio_file_path = Path(audio_file_path)

        # Check file exists
        if not audio_file_path.exists():
            raise FileNotFoundError(f"Audio file not found: {audio_file_path}")

        # Check file size (OpenAI limit: 25MB)
        file_size_mb = audio_file_path.stat().st_size / (1024 * 1024)
        if file_size_mb > 25:
            raise ValueError(f"Audio file too large: {file_size_mb:.1f}MB (max 25MB)")

        try:
            with open(audio_file_path, "rb") as audio_file:
                transcript = self.client.audio.transcriptions.create(
                    model=self.model_name,
                    file=audio_file,
                    language=self.language,
                    response_format="verbose_json"  # Get detailed response
                )

            # OpenAI doesn't provide confidence scores, estimate as high
            # (Whisper API is generally very accurate)
            confidence = 0.95

            return {
                "text": transcript.text,
                "confidence": confidence,
                "language": transcript.language or self.language
            }

        except Exception as e:
            console.print(f"[red]Error transcribing with OpenAI: {e}[/red]")
            raise
