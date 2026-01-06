"""
OpenAI TTS Engine - Text-to-speech using OpenAI TTS API.
"""

import os
import tempfile
from pathlib import Path
from typing import Optional
from openai import OpenAI
from rich.console import Console
import pygame

console = Console()


class OpenAITTSEngine:
    """OpenAI TTS API wrapper for text-to-speech."""

    def __init__(
        self,
        api_key: str,
        model: str = "tts-1",
        voice: str = "alloy",
        speed: float = 1.0,
        format: str = "mp3"
    ):
        """
        Initialize OpenAI TTS Engine.

        Args:
            api_key: OpenAI API key
            model: TTS model (tts-1 or tts-1-hd)
            voice: Voice selection (alloy, echo, fable, onyx, nova, shimmer)
            speed: Speech speed (0.25 to 4.0)
            format: Audio format (mp3, opus, aac, flac, wav, pcm)
        """
        self.client = OpenAI(api_key=api_key)
        self.model = model
        self.voice = voice
        self.speed = speed
        self.format = format
        self._initialized = False

    def initialize(self) -> bool:
        """
        Initialize TTS engine (pygame mixer for audio playback).

        Returns:
            True if successful, False otherwise
        """
        try:
            pygame.mixer.init()
            self._initialized = True
            console.print(f"[dim]✓ TTS initialized (voice: {self.voice}, speed: {self.speed}x)[/dim]")
            return True
        except Exception as e:
            console.print(f"[yellow]⚠️  TTS audio playback unavailable: {e}[/yellow]")
            self._initialized = False
            return False

    def speak(self, text: str) -> bool:
        """
        Speak text aloud using OpenAI TTS API.

        Args:
            text: Text to speak

        Returns:
            True if successful, False otherwise
        """
        if not self._initialized:
            if not self.initialize():
                return False

        try:
            # Generate speech via OpenAI API
            response = self.client.audio.speech.create(
                model=self.model,
                voice=self.voice,
                input=text,
                speed=self.speed,
                response_format=self.format
            )

            # Save to temporary file
            with tempfile.NamedTemporaryFile(
                delete=False, suffix=f".{self.format}"
            ) as temp_audio:
                temp_audio.write(response.content)
                temp_audio_path = temp_audio.name

            # Play audio using pygame
            pygame.mixer.music.load(temp_audio_path)
            pygame.mixer.music.play()

            # Wait for playback to complete (blocking)
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)

            # Cleanup temp file
            os.unlink(temp_audio_path)

            return True

        except Exception as e:
            console.print(f"[red]Error during TTS: {e}[/red]")
            return False

    def cleanup(self):
        """Clean up TTS resources."""
        if self._initialized:
            try:
                pygame.mixer.quit()
            except:
                pass
            self._initialized = False

    # Properties for compatibility with VoiceManager
    @property
    def rate(self) -> float:
        """Speech rate (for compatibility)."""
        return self.speed

    @property
    def volume(self) -> float:
        """Volume (pygame controls this, return 1.0)."""
        return 1.0

    @property
    def voice_id(self) -> str:
        """Voice ID (OpenAI voice name)."""
        return self.voice
