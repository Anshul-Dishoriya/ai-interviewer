#!/usr/bin/env python3
"""
Microphone diagnostic tool - helps identify audio issues.
"""

import pyaudio
import wave
from pathlib import Path
from rich.console import Console

console = Console()

def list_audio_devices():
    """List all available audio input devices."""
    console.print("\n[bold cyan]Available Audio Devices:[/bold cyan]\n")

    pa = pyaudio.PyAudio()

    for i in range(pa.get_device_count()):
        info = pa.get_device_info_by_index(i)
        if info['maxInputChannels'] > 0:  # Only show input devices
            console.print(f"[yellow]Device {i}:[/yellow] {info['name']}")
            console.print(f"  Channels: {info['maxInputChannels']}")
            console.print(f"  Sample Rate: {int(info['defaultSampleRate'])} Hz")
            console.print()

    pa.terminate()

def test_recording():
    """Test recording with current settings."""
    console.print("\n[bold cyan]Testing Recording...[/bold cyan]\n")

    SAMPLE_RATE = 16000
    CHANNELS = 1
    CHUNK = 1024
    RECORD_SECONDS = 5

    console.print(f"Settings:")
    console.print(f"  Sample Rate: {SAMPLE_RATE} Hz")
    console.print(f"  Channels: {CHANNELS} (mono)")
    console.print(f"  Duration: {RECORD_SECONDS} seconds")
    console.print()

    console.print("[bold red]Recording for 5 seconds...[/bold red]")
    console.print("[dim]Speak clearly into your microphone![/dim]\n")

    pa = pyaudio.PyAudio()

    try:
        stream = pa.open(
            format=pyaudio.paInt16,
            channels=CHANNELS,
            rate=SAMPLE_RATE,
            input=True,
            frames_per_buffer=CHUNK
        )

        frames = []
        for i in range(0, int(SAMPLE_RATE / CHUNK * RECORD_SECONDS)):
            data = stream.read(CHUNK, exception_on_overflow=False)
            frames.append(data)

            # Show progress
            if i % 10 == 0:
                console.print(".", end="", style="cyan")

        console.print("\n")
        stream.stop_stream()
        stream.close()

        # Save to file
        output_file = Path("data/audio/diagnostic_test.wav")
        output_file.parent.mkdir(parents=True, exist_ok=True)

        wf = wave.open(str(output_file), 'wb')
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(pa.get_sample_size(pyaudio.paInt16))
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(b''.join(frames))
        wf.close()

        console.print(f"✓ Recording saved to: [green]{output_file}[/green]")
        console.print(f"✓ File size: {output_file.stat().st_size} bytes\n")

        # Now test transcription
        console.print("[bold cyan]Testing Transcription...[/bold cyan]\n")

        from services.voice import WhisperSTT
        whisper = WhisperSTT(model_name="base")

        console.print("Loading Whisper model (may take a moment)...")
        result = whisper.transcribe_file(output_file)

        console.print(f"\n[bold green]Transcription:[/bold green] {result['text']}")
        console.print(f"[bold yellow]Confidence:[/bold yellow] {result['confidence']:.2%}")
        console.print(f"[bold blue]Language:[/bold blue] {result['language']}\n")

        if result['confidence'] < 0.7:
            console.print("[yellow]⚠️  Low confidence detected. Possible issues:[/yellow]")
            console.print("  - Microphone volume too low")
            console.print("  - Background noise")
            console.print("  - Wrong microphone selected")
            console.print("  - Speaking too quietly\n")

        # Play it back info
        console.print("[dim]You can play back the recording with:[/dim]")
        console.print(f"[dim]  aplay {output_file}  (or use any audio player)[/dim]\n")

    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
    finally:
        pa.terminate()

if __name__ == "__main__":
    console.print("\n[bold]Microphone Diagnostic Tool[/bold]\n")

    list_audio_devices()

    if console.input("\nRun recording test? [Y/n]: ").lower() != 'n':
        test_recording()

    console.print("\n[green]Diagnostics complete![/green]\n")
