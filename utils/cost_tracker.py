"""
Cost tracking for OpenAI API usage.
"""

from typing import Dict, Any
from rich.console import Console
from rich.table import Table

console = Console()


class CostTracker:
    """Track and calculate OpenAI API costs."""

    # Pricing as of January 2025 (per OpenAI pricing page)
    PRICING = {
        "gpt-4o-mini": {
            "input": 0.150 / 1_000_000,   # $0.150 per 1M tokens
            "output": 0.600 / 1_000_000   # $0.600 per 1M tokens
        },
        "whisper-1": 0.006 / 60,  # $0.006 per minute
        "tts-1": 15.00 / 1_000_000,  # $15.00 per 1M characters
        "tts-1-hd": 30.00 / 1_000_000  # $30.00 per 1M characters
    }

    def __init__(self):
        """Initialize cost tracker."""
        self.costs = {
            "llm": {"input_tokens": 0, "output_tokens": 0, "cost": 0.0},
            "stt": {"seconds": 0, "cost": 0.0},
            "tts": {"characters": 0, "cost": 0.0},
            "total": 0.0
        }

    def track_llm(self, model: str, input_tokens: int, output_tokens: int):
        """Track LLM usage."""
        pricing = self.PRICING.get(model, self.PRICING["gpt-4o-mini"])
        cost = (input_tokens * pricing["input"]) + (output_tokens * pricing["output"])

        self.costs["llm"]["input_tokens"] += input_tokens
        self.costs["llm"]["output_tokens"] += output_tokens
        self.costs["llm"]["cost"] += cost
        self.costs["total"] += cost

    def track_stt(self, audio_duration_seconds: float):
        """Track STT usage."""
        minutes = audio_duration_seconds / 60
        cost = minutes * self.PRICING["whisper-1"]

        self.costs["stt"]["seconds"] += audio_duration_seconds
        self.costs["stt"]["cost"] += cost
        self.costs["total"] += cost

    def track_tts(self, model: str, character_count: int):
        """Track TTS usage."""
        pricing = self.PRICING.get(model, self.PRICING["tts-1"])
        cost = character_count * pricing

        self.costs["tts"]["characters"] += character_count
        self.costs["tts"]["cost"] += cost
        self.costs["total"] += cost

    def display_summary(self):
        """Display cost summary."""
        table = Table(title="API Usage Cost Summary")
        table.add_column("Service", style="cyan")
        table.add_column("Usage", style="yellow")
        table.add_column("Cost", style="green")

        # LLM
        llm_usage = f"{self.costs['llm']['input_tokens']:,} in + {self.costs['llm']['output_tokens']:,} out tokens"
        table.add_row("LLM (GPT-4o-mini)", llm_usage, f"${self.costs['llm']['cost']:.4f}")

        # STT
        stt_minutes = self.costs['stt']['seconds'] / 60
        stt_usage = f"{stt_minutes:.2f} minutes"
        table.add_row("STT (Whisper)", stt_usage, f"${self.costs['stt']['cost']:.4f}")

        # TTS
        tts_usage = f"{self.costs['tts']['characters']:,} characters"
        table.add_row("TTS", tts_usage, f"${self.costs['tts']['cost']:.4f}")

        # Total
        table.add_row("[bold]TOTAL", "", f"[bold]${self.costs['total']:.4f}")

        console.print("\n")
        console.print(table)
        console.print(f"\n[dim]Estimated cost for this session: ${self.costs['total']:.4f}[/dim]\n")

    def get_total_cost(self) -> float:
        """Get total cost."""
        return self.costs["total"]
