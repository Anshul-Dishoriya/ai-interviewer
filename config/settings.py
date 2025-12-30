"""
Configuration settings for Interview Prep Assistant.
Loads from .env file with Pydantic validation.
"""

from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings with environment variable support."""

    # Ollama Configuration
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.2:3b"

    # LangSmith Configuration (OPTIONAL)
    langchain_tracing_v2: bool = False
    langchain_api_key: Optional[str] = None
    langchain_project: str = "interview-prep-mvp"
    langchain_endpoint: str = "https://api.smith.langchain.com"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False

    def is_langsmith_enabled(self) -> bool:
        """
        Check if LangSmith is properly configured.

        Returns True only if:
        - Tracing is enabled
        - API key is set
        - API key is not the placeholder value
        - API key looks valid (length > 10)
        """
        return (
            self.langchain_tracing_v2
            and self.langchain_api_key is not None
            and self.langchain_api_key != "your_api_key_here"
            and len(self.langchain_api_key) > 10
        )


# Global settings instance
settings = Settings()
