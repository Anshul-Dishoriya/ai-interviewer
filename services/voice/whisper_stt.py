"""
Speech-to-Text service using OpenAI Whisper.
"""

import whisper
from pathlib import Path
from typing import Dict, Optional


class WhisperSTT:
    """Speech-to-text transcription using Whisper model."""

    def __init__(self, model_name: str = "base"):
        """
        Initialize Whisper model.

        Args:
            model_name: Whisper model size (tiny, base, small, medium, large)
                       'base' is a good balance of speed and accuracy
        """
        self.model_name = model_name
        self.model = None

    def load_model(self):
        """Load the Whisper model (lazy loading to save memory)."""
        if self.model is None:
            self.model = whisper.load_model(self.model_name)

    def transcribe_file(self, audio_file_path: Path) -> Dict[str, any]:
        """
        Transcribe audio file to text.

        Args:
            audio_file_path: Path to audio file (WAV, MP3, etc.)

        Returns:
            Dictionary with:
                - text: Transcribed text
                - confidence: Average confidence score (0-1)
                - language: Detected language
        """
        self.load_model()

        # Transcribe using Whisper
        result = self.model.transcribe(
            str(audio_file_path),
            fp16=False,  # Use FP32 for better CPU compatibility
            language="en",  # Force English for interview context
        )

        # Calculate average confidence from segments
        confidence = self._calculate_confidence(result)

        return {
            "text": result["text"].strip(),
            "confidence": confidence,
            "language": result.get("language", "en"),
        }

    def transcribe_audio_data(
        self, audio_data: bytes, temp_file_path: Optional[Path] = None
    ) -> Dict[str, any]:
        """
        Transcribe raw audio data to text.

        Args:
            audio_data: Raw audio bytes
            temp_file_path: Optional temporary file path to save audio

        Returns:
            Dictionary with transcription results
        """
        # Save to temporary file
        if temp_file_path is None:
            temp_file_path = Path("temp_audio.wav")

        # In practice, you'd save the audio_data to temp_file_path here
        # then call transcribe_file on it
        return self.transcribe_file(temp_file_path)

    def _calculate_confidence(self, result: Dict) -> float:
        """
        Calculate average confidence score from Whisper result.

        Args:
            result: Whisper transcription result

        Returns:
            Average confidence score (0-1)
        """
        segments = result.get("segments", [])
        if not segments:
            return 0.0

        # Whisper doesn't directly provide confidence, but we can use
        # no_speech_prob as a proxy (lower is better)
        total_confidence = 0.0
        for segment in segments:
            # Convert no_speech_prob to confidence
            no_speech_prob = segment.get("no_speech_probability", 0.5)
            confidence = 1.0 - no_speech_prob
            total_confidence += confidence

        return total_confidence / len(segments)
