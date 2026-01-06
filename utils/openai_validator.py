"""
OpenAI API validation and error handling utilities.
"""

from typing import Optional
from openai import OpenAI, OpenAIError, RateLimitError, APIConnectionError
from rich.console import Console
import time

console = Console()


class OpenAIValidator:
    """Validate OpenAI API configuration and handle errors."""

    @staticmethod
    def validate_api_key(api_key: str) -> bool:
        """
        Validate OpenAI API key by making a test request.

        Args:
            api_key: OpenAI API key to validate

        Returns:
            True if valid, False otherwise
        """
        if not api_key or not api_key.startswith("sk-"):
            console.print("[red]Invalid API key format (must start with 'sk-')[/red]")
            return False

        try:
            client = OpenAI(api_key=api_key)
            # Test with a minimal request
            client.models.list()
            console.print("[green]✓ OpenAI API key validated[/green]")
            return True
        except OpenAIError as e:
            console.print(f"[red]API key validation failed: {e}[/red]")
            return False