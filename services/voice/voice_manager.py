"""
Voice Manager - Orchestrates TTS and STT operations.
"""

from typing import Optional, Dict, Any
from services.voice.openai_tts_engine import OpenAITTSEngine
from rich.console import Console

console = Console()


class VoiceManager:
    """Manages voice input/output operations for interviews."""

    def __init__(
        self,
        api_key: str,
        tts_model: str = "tts-1",
        tts_voice: str = "alloy",
        tts_speed: float = 1.0,
        tts_format: str = "mp3"
    ):
        """
        Initialize Voice Manager.

        Args:
            api_key: OpenAI API key
            tts_model: TTS model (tts-1 or tts-1-hd)
            tts_voice: Voice selection (alloy, echo, fable, onyx, nova, shimmer)
            tts_speed: Speech speed (0.25 to 4.0)
            tts_format: Audio format (mp3, opus, aac, flac, wav, pcm)
        """
        self.tts_engine = OpenAITTSEngine(
            api_key=api_key,
            model=tts_model,
            voice=tts_voice,
            speed=tts_speed,
            format=tts_format
        )
        self.tts_enabled = False

    def enable_tts(self) -> bool:
        """
        Enable text-to-speech output.

        Returns:
            True if TTS enabled successfully, False otherwise
        """
        if self.tts_engine.initialize():
            self.tts_enabled = True
            return True
        else:
            console.print("[yellow]TTS initialization failed, falling back to text-only mode[/yellow]")
            self.tts_enabled = False
            return False

    def disable_tts(self):
        """Disable text-to-speech output."""
        self.tts_enabled = False
        self.tts_engine.cleanup()

    def speak_question(
        self,
        question: str,
        session_id: Optional[str] = None
    ) -> None:
        """
        Speak a question aloud using TTS.

        Args:
            question: The question text to speak
            session_id: Optional session ID (unused, kept for compatibility)
        """
        if not self.tts_enabled:
            return

        # Show visual indicator
        console.print("\n[bold cyan]🔊 Agent speaking...[/bold cyan]")

        # Speak the question
        success = self.tts_engine.speak(question)

        if not success:
            console.print("[yellow]TTS failed, displaying text only[/yellow]")
            return

        console.print("[dim]✓ Speech complete[/dim]\n")

    def get_tts_settings(self) -> Dict[str, Any]:
        """
        Get current TTS settings.

        Returns:
            Dictionary with TTS configuration
        """
        return {
            "model": self.tts_engine.model,
            "voice": self.tts_engine.voice,
            "speed": self.tts_engine.speed,
            "format": self.tts_engine.format,
            "enabled": self.tts_enabled
        }

    def cleanup(self):
        """Clean up voice resources."""
        self.tts_engine.cleanup()
