# Phase C: Add Speech Output with LangChain

**Duration**: 1-2 weeks
**Status**: ⏸️ Blocked (Requires Phase B completion)
**Prerequisites**: Phase A + Phase B completed
**Next Phase**: [Phase D - Multi-Agent + Feedback](PHASE_D.md)

---

## 🎯 Goal

Complete the voice loop: agent speaks questions aloud while LangChain manages the conversation flow and LangSmith traces the full voice interaction pipeline.

**Why**: Full voice interaction creates realistic interview practice. LangSmith provides end-to-end observability from question generation → TTS → STT → memory.

---

## 🧩 Features INCLUDED

- ✅ Text-to-Speech (pyttsx3) integration
- ✅ Agent questions spoken aloud
- ✅ Questions displayed as text + voice simultaneously
- ✅ Sequential interaction (TTS → STT → LangChain memory)
- ✅ Push-to-talk input (from Phase B)
- ✅ TTS configuration (rate, volume, voice)
- ✅ LangSmith tracing for TTS operations
- ✅ Voice mode toggle (ON/OFF)

## 🚫 Features EXCLUDED

- ❌ Voice Activity Detection (still push-to-talk) → Future
- ❌ Interruptions (can't cut off agent) → Future
- ❌ Concurrent speech → Future
- ❌ Multiple agents → Phase D
- ❌ Answer scoring/feedback → Phase D
- ❌ Resume parsing → Phase D

---

## 🗂 Files to Implement

**Add 2 files, modify 2:**

```
services/voice/
├── tts_engine.py            # NEW (70 lines)
└── voice_manager.py         # NEW (80 lines)

config/settings.py           # MODIFY: Add TTS settings
main.py                      # MODIFY: Add TTS to question display
```

---

## 🔄 User Flow

```
Settings: [V] Voice Mode: ON  (press 'S' to toggle)

[Starting interview...]

🔊 Agent speaking...
"What's the difference between a list and a tuple in Python?"

[TTS completes]

🎤 Your turn! [Press SPACE to record]

[User speaks, presses SPACE]
⏳ Transcribing...

You said: "A list is mutable..."
✓ Answer saved

[Next question...]
```

---

## 📦 Key Updates

### Session JSON (New Fields)

```json
{
  "voice_mode": true,
  "tts_settings": {
    "rate": 150,
    "volume": 0.9,
    "voice": "default"
  },
  "conversations": [
    {
      "langsmith_tts_run_id": "tts_def"
    }
  ]
}
```

### Dependencies (Add to requirements.txt)

```
pyttsx3==2.90
```

---

## 🧠 LLM Usage

**Same as Phase B**: ~7 LLM calls per interview

**Note**: TTS is NOT an LLM call (pyttsx3 is rule-based synthesis)

---

## 🧪 Success Criteria

- [ ] Agent speaks questions aloud via TTS
- [ ] Text and speech are synchronized
- [ ] TTS completes before recording starts (no overlap)
- [ ] User can toggle voice mode ON/OFF
- [ ] Full voice interview works smoothly (5 questions)
- [ ] LangSmith shows complete trace: Gen → TTS → STT → Memory
- [ ] Voice mode preference saved with session
- [ ] TTS voice is clear and understandable
- [ ] Works without LangSmith (graceful fallback)

---

## 📚 Related Documentation

- **Previous**: [Phase B - Speech Input](PHASE_B.md)
- **Next**: [Phase D - Multi-Agent + Feedback](PHASE_D.md)
- **Full Details**: [../../MVP_EXECUTION_PLAN.md](../../MVP_EXECUTION_PLAN.md#phase-c-add-speech-output-with-langchain-1-2-weeks)
- **Progress**: [../../PROGRESS.md](../../PROGRESS.md)
