#!/usr/bin/env python3
"""
Interactive microphone configuration tool.
Helps identify and fix microphone recording issues.
"""

import pyaudio
import wave
from pathlib import Path
from rich.console import Console
from rich.prompt import Prompt, IntPrompt
from services.voice import WhisperSTT
import time

console = Console()

def list_input_devices():
    """List all input devices and return them."""
    pa = pyaudio.PyAudio()
    devices = []

    console.print("\n[bold cyan]Available Input Devices:[/bold cyan]\n")

    for i in range(pa.get_device_count()):
        info = pa.get_device_info_by_index(i)
        if info['maxInputChannels'] > 0:
            is_default = i == pa.get_default_input_device_info()['index']
            devices.append((i, info, is_default))

            marker = "[DEFAULT]" if is_default else ""
            console.print(f"[yellow]{i}:[/yellow] {info['name']} {marker}")
            console.print(f"    Channels: {info['maxInputChannels']}, "
                         f"Sample Rate: {int(info['defaultSampleRate'])} Hz")
            console.print()

    pa.terminate()
    return devices

def test_device(device_index, duration=5):
    """Test recording from specific device."""
    console.print(f"\n[bold]Testing Device {device_index}[/bold]")
    console.print(f"Duration: {duration} seconds")
    console.print("[bold red]🎤 Speak now![/bold red]\n")

    SAMPLE_RATE = 16000
    CHUNK = 1024

    pa = pyaudio.PyAudio()
    frames = []

    try:
        stream = pa.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=SAMPLE_RATE,
            input=True,
            input_device_index=device_index,
            frames_per_buffer=CHUNK
        )

        # Record
        for i in range(int(SAMPLE_RATE / CHUNK * duration)):
            data = stream.read(CHUNK, exception_on_overflow=False)
            frames.append(data)

            # Progress indicator
            if i % 10 == 0:
                console.print(".", end="", style="red")

        console.print("\n")

        stream.stop_stream()
        stream.close()

        # Save file
        output_file = Path(f"data/audio/test_device_{device_index}.wav")
        output_file.parent.mkdir(parents=True, exist_ok=True)

        wf = wave.open(str(output_file), 'wb')
        wf.setnchannels(1)
        wf.setsampwidth(pa.get_sample_size(pyaudio.paInt16))
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(b''.join(frames))
        wf.close()

        file_size_kb = output_file.stat().st_size / 1024
        console.print(f"✓ Saved: {output_file} ({file_size_kb:.1f} KB)")

        # Transcribe
        console.print("\n[cyan]Transcribing...[/cyan]")
        whisper = WhisperSTT(model_name="base")
        result = whisper.transcribe_file(output_file)

        console.print(f"\n[bold green]Transcription:[/bold green] {result['text']}")
        console.print(f"[bold yellow]Confidence:[/bold yellow] {result['confidence']:.2%}\n")

        if result['confidence'] > 0.8:
            console.print("[green]✓ Excellent quality![/green]")
            return True
        elif result['confidence'] > 0.6:
            console.print("[yellow]⚠ Moderate quality - might work[/yellow]")
            return True
        else:
            console.print("[red]✗ Poor quality - try another device[/red]")
            return False

    except Exception as e:
        console.print(f"[red]✗ Error: {e}[/red]")
        return False
    finally:
        pa.terminate()

def main():
    console.print("\n[bold]🎤 Microphone Configuration Tool[/bold]\n")

    # List devices
    devices = list_input_devices()

    if not devices:
        console.print("[red]No input devices found![/red]")
        return

    # Find default
    default_idx = None
    for idx, info, is_default in devices:
        if is_default:
            default_idx = idx
            break

    console.print("[bold]Options:[/bold]")
    console.print(f"1. Test default device ({default_idx})")
    console.print("2. Test specific device")
    console.print("3. Test all devices")
    console.print("4. Exit")

    choice = Prompt.ask("\nSelect option", choices=["1", "2", "3", "4"], default="1")

    if choice == "1":
        if default_idx is not None:
            success = test_device(default_idx, duration=5)
            if success:
                console.print(f"\n[green]✓ Use device {default_idx} for recording[/green]")
        else:
            console.print("[red]No default device found[/red]")

    elif choice == "2":
        device_idx = IntPrompt.ask("Enter device number")
        test_device(device_idx, duration=5)

    elif choice == "3":
        console.print("\n[bold]Testing all devices (5 seconds each)[/bold]")
        console.print("[dim]Speak the same phrase for each test[/dim]\n")

        best_device = None
        best_confidence = 0

        for idx, info, is_default in devices:
            console.print(f"\n{'='*60}")
            console.print(f"Device {idx}: {info['name']}")
            console.print('='*60)

            time.sleep(1)  # Brief pause
            success = test_device(idx, duration=5)

            # Track best device
            # You'd need to store confidence from test_device
            time.sleep(1)

        if best_device is not None:
            console.print(f"\n[green]Best device: {best_device}[/green]")

    console.print("\n[dim]Tip: To use a specific device, edit main.py line 89:[/dim]")
    console.print("[dim]  recorder = AudioRecorder(input_device_index=DEVICE_NUMBER)[/dim]\n")

if __name__ == "__main__":
    main()
