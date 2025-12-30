# Phase B: Add Speech Input with LangChain

**Duration**: 1-2 weeks
**Status**: ⏸️ Blocked (Requires Phase A completion)
**Prerequisites**: Phase A completed
**Next Phase**: [Phase C - Speech Output](PHASE_C.md)

---

## 🎯 Goal

Enable users to **speak** their answers while maintaining LangChain's conversation management and tracing capabilities.

**Why**: Voice input makes practice more realistic. LangSmith can now trace both text processing AND voice transcription quality.

---

## 🧩 Features INCLUDED

- ✅ Whisper speech-to-text integration
- ✅ Audio recording from microphone
- ✅ Push-to-talk input mode
- ✅ Transcribed text fed into LangChain conversation memory
- ✅ Audio files saved with sessions
- ✅ LangSmith tracing for transcriptions (log confidence scores)
- ✅ Hybrid mode: type OR speak (user choice per question)

## 🚫 Features EXCLUDED

- ❌ Text-to-Speech (agent questions still text-only) → Phase C
- ❌ Voice Activity Detection (VAD) → Future
- ❌ Auto-stop recording → Future
- ❌ Real-time transcription → Future
- ❌ Answer scoring/feedback → Phase D
- ❌ Multiple agents → Phase D
- ❌ Resume parsing → Phase D

---

## 🗂 Files to Implement

**Add 4 files, modify 2:**

```
services/voice/
├── __init__.py              # NEW
├── whisper_stt.py           # NEW (60 lines)
└── audio_recorder.py        # NEW (40 lines)

utils/
└── langsmith_logger.py      # NEW (30 lines)

main.py                      # MODIFY: Add voice input option
models/session.py            # MODIFY: Add audio_file_path field
```

---

## 🔄 User Flow

```
Question 1/5:
"What's the difference between a list and a tuple?"

[T] Type answer  [V] Speak answer

User presses 'V':
🔴 Recording... Press SPACE to stop

[User speaks answer]
[User presses SPACE]

⏳ Transcribing...

You said: "A list is mutable and uses square brackets..."

Is this correct? [Y] Yes  [N] Re-record

User presses 'Y':
✓ Answer saved
```

---

## 📦 Key Updates

### Session JSON (New Fields)

```json
{
  "conversations": [
    {
      "question": "What's the difference between a list and a tuple?",
      "user_answer": "A list is mutable...",
      "audio_file_path": "data/audio/session_1735228800_q1.wav",
      "input_mode": "voice",
      "transcription_confidence": 0.94,
      "langsmith_transcription_run_id": "trans_abc123"
    }
  ]
}
```

### Dependencies (Add to requirements.txt)

```
openai-whisper==20231117
pyaudio==0.2.14
soundfile==0.12.1
```

### System Dependencies

```bash
# Ubuntu/Debian
sudo apt-get install portaudio19-dev ffmpeg

# macOS
brew install portaudio ffmpeg
```

---

## 🧠 LLM Usage

**Same as Phase A**: ~7 LLM calls per interview

**Note**: Whisper is NOT an LLM call (local model, separate from Ollama)

---

## 🧪 Success Criteria

- [ ] User can choose voice OR text per question
- [ ] Whisper transcribes with >90% accuracy (clear speech)
- [ ] Transcriptions correctly added to LangChain memory
- [ ] Audio files saved with correct naming
- [ ] LangSmith logs transcription runs (if enabled)
- [ ] User can re-record if transcription wrong
- [ ] Mixed voice/text sessions work correctly
- [ ] ConversationSummaryMemory summarizes voice inputs properly

---

## 📚 Related Documentation

- **Previous**: [Phase A - Text Foundation](PHASE_A.md)
- **Next**: [Phase C - Speech Output](PHASE_C.md)
- **Full Details**: [../../MVP_EXECUTION_PLAN.md](../../MVP_EXECUTION_PLAN.md#phase-b-add-speech-input-with-langchain-1-2-weeks)
- **Progress**: [../../PROGRESS.md](../../PROGRESS.md)
