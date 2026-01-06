"""
Configuration settings for Interview Prep Assistant.
Loads from .env file with Pydantic validation.
"""

from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings with environment variable support."""

    # OpenAI API Configuration
    openai_api_key: str

    # LLM Configuration
    openai_llm_model: str = "gpt-4o-mini"
    openai_llm_temperature: float = 0.7
    openai_llm_max_tokens: Optional[int] = None

    # STT Configuration
    openai_stt_model: str = "whisper-1"
    openai_stt_language: str = "en"

    # TTS Configuration
    openai_tts_enabled: bool = True
    openai_tts_model: str = "tts-1"
    openai_tts_voice: str = "alloy"  # alloy, echo, fable, onyx, nova, shimmer
    openai_tts_speed: float = 1.0  # 0.25 to 4.0
    openai_tts_format: str = "mp3"  # mp3, opus, aac, flac, wav, pcm

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False

    def validate_openai_api_key(self) -> bool:
        """
        Validate OpenAI API key format.

        Returns True if API key appears valid.
        """
        return (
            self.openai_api_key is not None
            and self.openai_api_key != ""
            and self.openai_api_key.startswith("sk-")
            and len(self.openai_api_key) > 20
        )


# Global settings instance
settings = Settings()
