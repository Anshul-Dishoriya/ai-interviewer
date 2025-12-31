# Phase B Setup Guide - Voice Input

This guide will help you set up and test the Phase B voice input functionality.

## Prerequisites

- Python 3.12+
- Ollama installed and running
- System audio support (microphone)

## Installation Steps

### 1. Install System Dependencies

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install portaudio19-dev ffmpeg python3-dev
```

**macOS:**
```bash
brew install portaudio ffmpeg
```

**Arch Linux:**
```bash
sudo pacman -S portaudio ffmpeg
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `openai-whisper` - Speech-to-text model
- `pyaudio` - Audio recording library
- `soundfile` - Audio file handling
- `pynput` - Keyboard input handling

**Note:** The first time you run voice input, Whisper will download the "base" model (~140MB). This happens automatically.

### 3. Test Microphone Access

```bash
python -c "import pyaudio; pa = pyaudio.PyAudio(); print(f'Audio devices: {pa.get_device_count()}'); pa.terminate()"
```

You should see the number of audio devices detected.

## Running Phase B

### Start an Interview with Voice Input

```bash
python main.py
```

1. Select `[1] Start New Interview`
2. Wait for systems to initialize (including voice services)
3. When a question appears, choose:
   - `[T]` for text input (keyboard)
   - `[V]` for voice input (microphone)

### Voice Input Flow

When you select `[V]` for voice:

1. **Recording starts**: You'll see `🔴 Recording... Press SPACE to stop`
2. **Speak your answer**: Talk normally into your microphone
3. **Press SPACE**: Stop recording when done
4. **Transcription**: Wait while Whisper processes (~2-5 seconds)
5. **Review**: You'll see the transcribed text
6. **Confirm**: Answer `Is this correct? [Y/n]`
   - Press `Y` to accept
   - Press `N` to re-record

## Features

### Hybrid Mode
You can mix text and voice answers in the same interview:
- Question 1: Type answer
- Question 2: Speak answer
- Question 3: Type answer
- etc.

### Audio Files
All voice recordings are saved to:
```
data/audio/{session_id}_q{question_number}.wav
```

Example: `data/audio/session_1735228800_q1.wav`

### Session Data
Voice answers include additional metadata in the JSON:
```json
{
  "question": "What's the difference between a list and a tuple?",
  "user_answer": "A list is mutable...",
  "input_mode": "voice",
  "audio_file_path": "data/audio/session_1735228800_q1.wav",
  "transcription_confidence": 0.94
}
```

### LangSmith Tracing (Optional)
If LangSmith is enabled, transcriptions are logged with:
- Audio file path
- Transcribed text
- Confidence score
- Whisper model used

## Troubleshooting

### PyAudio Installation Fails

**Ubuntu/Debian:**
```bash
sudo apt-get install portaudio19-dev python3-dev
pip install pyaudio
```

**macOS:**
```bash
brew install portaudio
pip install pyaudio
```

**Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```

### Microphone Not Detected

1. Check microphone permissions:
   - Linux: Check PulseAudio/ALSA settings
   - macOS: System Preferences → Security & Privacy → Microphone
   - Windows: Settings → Privacy → Microphone

2. List available devices:
```python
import pyaudio
pa = pyaudio.PyAudio()
for i in range(pa.get_device_count()):
    info = pa.get_device_info_by_index(i)
    print(f"{i}: {info['name']} (inputs: {info['maxInputChannels']})")
pa.terminate()
```

### Whisper Model Download Slow

The first run downloads the Whisper "base" model (~140MB). This is one-time only.

To use a different model size:
1. Edit `main.py` line 154
2. Change `whisper_stt = WhisperSTT(model_name="base")` to:
   - `"tiny"` - Fastest, least accurate (~40MB)
   - `"base"` - Good balance (~140MB) **[default]**
   - `"small"` - Better accuracy (~470MB)
   - `"medium"` - High accuracy (~1.5GB)

### Low Transcription Accuracy

1. **Speak clearly** and at a normal pace
2. **Reduce background noise**
3. **Use a better microphone**
4. **Try a larger model** (small or medium)
5. Check confidence score - if consistently <70%, consider text input

### Spacebar Not Stopping Recording

This might happen in some terminal environments. Alternatives:
- Run from a native terminal (not IDE terminal)
- Check keyboard permissions
- Use text input as fallback

## Testing Checklist

- [ ] Install system dependencies (portaudio, ffmpeg)
- [ ] Install Python dependencies
- [ ] Start interview with voice option
- [ ] Record first answer with voice
- [ ] Verify transcription accuracy
- [ ] Re-record if needed
- [ ] Mix voice and text answers in one session
- [ ] Check audio files saved correctly
- [ ] View session to see voice metadata
- [ ] Verify LangSmith logging (if enabled)

## What's Next?

Phase B is complete! Next up:

- **Phase C**: Add speech output (AI speaks questions)
- **Phase D**: Multi-agent system with answer feedback

## Support

If you encounter issues:
1. Check Python version: `python --version` (should be 3.12+)
2. Check Ollama status: `ollama list`
3. Test microphone access (see above)
4. Review error messages in terminal

## Architecture Changes

### New Files Added
```
services/
├── __init__.py
└── voice/
    ├── __init__.py
    ├── audio_recorder.py    # PyAudio recording
    └── whisper_stt.py       # Whisper transcription

utils/
├── __init__.py
└── langsmith_logger.py      # LangSmith integration
```

### Modified Files
- `main.py` - Added voice input flow
- `models/session.py` - Added voice fields to ConversationModel
- `requirements.txt` - Added voice dependencies

### Data Structure
- `data/audio/` - Voice recordings (WAV format, 16kHz mono)
