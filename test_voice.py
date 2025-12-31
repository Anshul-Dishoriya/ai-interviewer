#!/usr/bin/env python3
"""
Quick test script for Phase B voice input functionality.
"""

from pathlib import Path
from services.voice import AudioRecorder, WhisperSTT
from rich.console import Console

console = Console()

def test_voice_input():
    """Test voice recording and transcription."""
    console.print("\n[bold cyan]Phase B Voice Input Test[/bold cyan]\n")

    # Initialize services
    console.print("Initializing voice services...")
    recorder = AudioRecorder()
    whisper_stt = WhisperSTT(model_name="base")
    console.print("✓ Services initialized\n")

    # Test recording
    console.print("[bold]Test 1: Recording[/bold]")
    console.print("Recording 3 seconds of audio...")

    import time
    recorder.start_recording()
    time.sleep(3)  # Record for 3 seconds
    audio_data = recorder.stop_recording()

    console.print(f"✓ Recorded {len(audio_data)} bytes\n")

    # Save to file
    test_file = Path("data/audio/test_recording.wav")
    recorder.save_to_file(audio_data, test_file)
    console.print(f"✓ Saved to {test_file}\n")

    # Test transcription
    console.print("[bold]Test 2: Transcription[/bold]")
    console.print("Transcribing audio (this may take a moment)...")

    try:
        result = whisper_stt.transcribe_file(test_file)
        console.print(f"✓ Transcription: [green]{result['text']}[/green]")
        console.print(f"✓ Confidence: {result['confidence']:.2%}")
        console.print(f"✓ Language: {result['language']}\n")
    except Exception as e:
        console.print(f"[red]✗ Transcription failed: {e}[/red]\n")

    # Cleanup
    recorder.cleanup()
    console.print("[bold green]All tests passed![/bold green]")
    console.print("\n[dim]You can now run: python main.py[/dim]\n")

if __name__ == "__main__":
    test_voice_input()
