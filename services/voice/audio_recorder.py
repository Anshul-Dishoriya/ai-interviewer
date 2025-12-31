"""
Audio recording service using PyAudio.
"""

import pyaudio
import wave
from pathlib import Path
from typing import Optional
import threading


class AudioRecorder:
    """Records audio from microphone using PyAudio."""

    def __init__(self, sample_rate: int = 16000, channels: int = 1, input_device_index: Optional[int] = None):
        """
        Initialize audio recorder.

        Args:
            sample_rate: Sample rate in Hz (16000 works well with Whisper)
            channels: Number of audio channels (1 for mono)
            input_device_index: Specific input device to use (None = default)
        """
        self.sample_rate = sample_rate
        self.channels = channels
        self.chunk_size = 1024
        self.format = pyaudio.paInt16
        self.input_device_index = input_device_index

        self.audio = pyaudio.PyAudio()
        self.frames = []
        self.is_recording = False
        self.stream: Optional[pyaudio.Stream] = None

    def start_recording(self):
        """Start recording audio from microphone."""
        self.frames = []
        self.is_recording = True

        # Prepare stream parameters
        stream_params = {
            'format': self.format,
            'channels': self.channels,
            'rate': self.sample_rate,
            'input': True,
            'frames_per_buffer': self.chunk_size,
        }

        # Add device index if specified
        if self.input_device_index is not None:
            stream_params['input_device_index'] = self.input_device_index

        self.stream = self.audio.open(**stream_params)

        # Record in a separate thread
        def record():
            while self.is_recording:
                data = self.stream.read(self.chunk_size, exception_on_overflow=False)
                self.frames.append(data)

        self.recording_thread = threading.Thread(target=record)
        self.recording_thread.start()

    def stop_recording(self) -> bytes:
        """
        Stop recording and return audio data.

        Returns:
            Raw audio data as bytes
        """
        self.is_recording = False
        if self.recording_thread:
            self.recording_thread.join()

        if self.stream:
            self.stream.stop_stream()
            self.stream.close()

        return b"".join(self.frames)

    def save_to_file(self, audio_data: bytes, file_path: Path):
        """
        Save audio data to WAV file.

        Args:
            audio_data: Raw audio data
            file_path: Path to save WAV file
        """
        file_path.parent.mkdir(parents=True, exist_ok=True)

        with wave.open(str(file_path), "wb") as wf:
            wf.setnchannels(self.channels)
            wf.setsampwidth(self.audio.get_sample_size(self.format))
            wf.setframerate(self.sample_rate)
            wf.writeframes(audio_data)

    def cleanup(self):
        """Clean up PyAudio resources."""
        if self.stream:
            self.stream.close()
        self.audio.terminate()
