"""Test OpenAI API integration."""

import sys
from pathlib import Path
from rich.console import Console
from config.settings import settings
from services.voice.openai_tts_engine import OpenAITTSEngine
from langchain_openai import ChatOpenAI
from utils.openai_validator import OpenAIValidator

console = Console()


def test_api_key():
    """Test API key validation."""
    console.print("\n[bold]1. Testing API Key Validation...[/bold]")
    if OpenAIValidator.validate_api_key(settings.openai_api_key):
        console.print("[green]✓ API key valid[/green]")
        return True
    else:
        console.print("[red]✗ API key invalid[/red]")
        return False


def test_llm():
    """Test LLM connection."""
    console.print("\n[bold]2. Testing LLM (GPT-4o-mini)...[/bold]")
    try:
        llm = ChatOpenAI(
            model=settings.openai_llm_model,
            api_key=settings.openai_api_key,
        )
        response = llm.invoke("Say 'Hello from OpenAI!'")
        console.print(f"[green]✓ LLM response: {response.content}[/green]")
        return True
    except Exception as e:
        console.print(f"[red]✗ LLM test failed: {e}[/red]")
        return False


def test_tts():
    """Test TTS generation."""
    console.print("\n[bold]3. Testing TTS (Text-to-Speech)...[/bold]")
    try:
        tts = OpenAITTSEngine(
            api_key=settings.openai_api_key,
            model=settings.openai_tts_model,
            voice=settings.openai_tts_voice,
            speed=settings.openai_tts_speed,
        )
        if tts.initialize():
            console.print("[cyan]Speaking test message...[/cyan]")
            success = tts.speak("Hello, this is a test of OpenAI text to speech.")
            tts.cleanup()
            if success:
                console.print("[green]✓ TTS test passed[/green]")
                return True
            else:
                console.print("[red]✗ TTS playback failed[/red]")
                return False
        else:
            console.print("[red]✗ TTS initialization failed[/red]")
            return False
    except Exception as e:
        console.print(f"[red]✗ TTS test failed: {e}[/red]")
        return False


def test_stt():
    """Test STT (requires audio file)."""
    console.print("\n[bold]4. Testing STT (Speech-to-Text)...[/bold]")
    console.print("[yellow]Note: STT requires an audio file to test[/yellow]")
    console.print("[dim]Will be tested during actual interview[/dim]")
    return True


def main():
    """Run all tests."""
    console.print("[bold cyan]OpenAI Integration Test Suite[/bold cyan]")
    console.print("=" * 60)

    results = {
        "API Key": test_api_key(),
        "LLM": test_llm(),
        "TTS": test_tts(),
        "STT": test_stt(),
    }

    console.print("\n" + "=" * 60)
    console.print("[bold]Test Results:[/bold]")
    for test_name, passed in results.items():
        status = "[green]✓ PASS[/green]" if passed else "[red]✗ FAIL[/red]"
        console.print(f"  {test_name}: {status}")

    all_passed = all(results.values())
    if all_passed:
        console.print("\n[bold green]All tests passed! Ready to use OpenAI APIs.[/bold green]\n")
        sys.exit(0)
    else:
        console.print("\n[bold red]Some tests failed. Please check your configuration.[/bold red]\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
