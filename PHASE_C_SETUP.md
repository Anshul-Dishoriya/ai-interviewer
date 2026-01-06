# Phase C Setup Guide - Voice Output (TTS)

This guide helps you set up Phase C voice output functionality.

## Prerequisites

- Phase A & B completed
- Python 3.12+ with virtual environment
- Audio output device (speakers/headphones)

## Installation Steps

### 1. Install System Dependencies

Phase C requires a text-to-speech engine on your system.

#### **Linux (Ubuntu/Debian)**
```bash
sudo apt-get update
sudo apt-get install espeak espeak-ng
```

**Alternative (festival)**:
```bash
sudo apt-get install festival festvox-kallpc16k
```

#### **macOS**
No installation needed - macOS has built-in TTS.

#### **Windows**
No installation needed - Windows has built-in SAPI5 TTS.

#### **Arch Linux**
```bash
sudo pacman -S espeak-ng
```

### 2. Install Python Dependencies

```bash
source .venv/bin/activate  # or: uv sync
pip install pyttsx3==2.90
```

Or install all requirements:
```bash
pip install -r requirements.txt
```

### 3. Test TTS Installation

```bash
python test_tts.py
```

**Expected output**:
```
Testing TTS Engine

Initializing TTS engine...
✓ TTS engine initialized successfully

Available voices on your system:
...

🔊 Speaking...
✓ Speech completed successfully
```

**If you see errors**:
- Linux: Install espeak (see step 1)
- Check audio output is working: `speaker-test -t wav -c 2`

## Running Phase C

### Start an Interview with Voice Mode

```bash
python main.py
```

1. Select `[1] Start New Interview`
2. When prompted: `Enable voice mode? [Y/n]`
   - **Y** = AI speaks questions aloud
   - **n** = Text-only (Phase A/B behavior)

### Voice Mode Experience

**With Voice Mode ON**:
```
Question 1/5

What's the difference between a list and a tuple in Python?

🔊 Agent speaking...
✓ Speech complete

How would you like to answer?
[T] Type  [V] Speak
```

**With Voice Mode OFF**:
```
Question 1/5

What's the difference between a list and a tuple in Python?

How would you like to answer?
[T] Type  [V] Speak
```

## Configuration

### Adjust TTS Settings

Create or edit `.env` file:

```bash
# TTS Configuration
TTS_RATE=150        # Speech speed (100-200 recommended)
TTS_VOLUME=0.9      # Volume (0.0 to 1.0)
TTS_VOICE=          # Specific voice (empty = default)
```

### Find Available Voices

```bash
python test_tts.py
```

The test script lists all voices. To use a specific voice, add its name to `.env`:

```bash
TTS_VOICE=english-us
```

## Troubleshooting

### "TTS not available" Error

**Symptom**:
```
⚠️  TTS not available: libespeak.so.1
Install espeak: sudo apt-get install espeak espeak-ng
Continuing with text-only mode...
```

**Solution**:
```bash
sudo apt-get update
sudo apt-get install espeak espeak-ng
```

Then restart your interview.

### Speech Too Fast/Slow

Edit `.env`:
```bash
TTS_RATE=120  # Slower (default: 150)
TTS_RATE=180  # Faster
```

Restart interview for changes to take effect.

### Speech Too Quiet/Loud

Edit `.env`:
```bash
TTS_VOLUME=0.5  # Quieter (default: 0.9)
TTS_VOLUME=1.0  # Maximum
```

### No Audio Output

1. **Check system audio**:
   ```bash
   speaker-test -t wav -c 2
   ```

2. **Check espeak directly**:
   ```bash
   espeak "Hello world"
   ```

3. **Verify audio device**:
   ```bash
   aplay -l  # List playback devices
   ```

### Different Voice Quality on Linux

Linux TTS (espeak) sounds more robotic than macOS/Windows. This is normal.

**To improve**:
- Install espeak-ng (newer version)
- Try festival: `sudo apt-get install festival`
- Consider using macOS/Windows for better TTS

### Voice Mode Doesn't Save

Voice mode is saved to the session JSON automatically. Check:

```bash
cat data/sessions/session_*.json | grep voice_mode
```

Should show:
```json
"voice_mode": true
```

## Features

### What Works

✅ AI speaks questions aloud
✅ Text + voice simultaneous display
✅ Voice mode choice saved with session
✅ Configurable speech rate and volume
✅ Graceful fallback if TTS unavailable
✅ Works offline (no internet needed)
✅ Cross-platform (Linux, macOS, Windows)

### What Doesn't Work Yet

❌ Cannot change voice mode mid-interview
❌ Cannot adjust speed during interview
❌ No voice selection UI (must edit .env)
❌ No interrupt/stop speaking button

## Testing Checklist

- [ ] Install espeak/TTS engine
- [ ] Run `python test_tts.py` successfully
- [ ] Start interview, enable voice mode
- [ ] Hear question spoken aloud
- [ ] See "🔊 Agent speaking..." indicator
- [ ] Speech completes before answer prompt
- [ ] Voice mode saved in session
- [ ] View session shows voice mode ON

## Combining with Phase B (Voice Input)

You can use **both** voice output and input:

1. Enable voice mode → **Y**
2. AI speaks question (TTS)
3. Choose `[V]` to speak answer (STT)
4. Full voice conversation!

Or mix:
- AI speaks (TTS) + you type (text)
- AI speaks (TTS) + you speak (STT)
- Text-only (no TTS or STT)

## Platform Differences

| Platform | TTS Engine | Quality | Installation |
|----------|------------|---------|--------------|
| Linux | espeak/espeak-ng | Robotic | `apt-get install espeak` |
| macOS | Built-in | Natural | None needed |
| Windows | SAPI5 | Good | None needed |

## Advanced

### List All Voices

```python
from services.voice import TTSEngine

tts = TTSEngine()
tts.initialize()
tts.list_available_voices()
```

### Use Specific Voice

After listing voices, edit `.env`:

```bash
# Example voice IDs
TTS_VOICE=english-us        # Linux espeak
TTS_VOICE=Alex              # macOS
TTS_VOICE=Microsoft David   # Windows
```

### Debug Mode

Add print statements to see TTS initialization:

```bash
python main.py
```

Look for:
```
🎤 Initializing voice services...
✅ Voice mode enabled (TTS + STT)
```

## Support

If you encounter issues:

1. **Check system audio**: Can you play music/videos?
2. **Test espeak directly**: `espeak "test"`
3. **Try the test script**: `python test_tts.py`
4. **Check error messages** in terminal output

## What's Next?

Phase C complete! Next up:
- **Phase D**: Multi-agent system with answer feedback
- **Future**: Real-time TTS, better voices, speed control

---

**Enjoy your fully voice-enabled AI interview practice!** 🎤🔊
