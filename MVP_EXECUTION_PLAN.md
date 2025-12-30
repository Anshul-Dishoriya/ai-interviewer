# Interview Prep Assistant - MVP Execution Plan
## Safe Iterative Development Strategy with LangChain, LangGraph, and LangSmith

**Last Updated**: 2025-12-27

---

## Table of Contents
- [Overview](#overview)
- [Technology Stack](#technology-stack)
- [Phase A: Text-Only Foundation](#phase-a-text-only-foundation-with-langchain-2-3-weeks)
- [Phase B: Add Speech Input](#phase-b-add-speech-input-with-langchain-1-2-weeks)
- [Phase C: Add Speech Output](#phase-c-add-speech-output-with-langchain-1-2-weeks)
- [Phase D: Multiple Agents + Feedback](#phase-d-multiple-agents--feedback-with-langgraph-flexible)
- [Implementation Roadmap](#implementation-roadmap-summary)
- [Getting Started](#getting-started-checklist)
- [Resources](#essential-resources)

---

## Overview

This document outlines a **safe, iterative MVP development strategy** for building an AI-powered interview preparation assistant. The plan is designed for a **single developer** building solo, with each phase resulting in a **fully working, testable system**.

### Key Principles
- Each phase MUST be shippable and fully functional
- No feature leakage between phases
- Favor clarity, simplicity, and delivery over completeness
- Build on production-ready tools (LangChain/LangGraph/LangSmith)
- Avoid over-engineering

### Critical Constraints
- Start simple, add complexity incrementally
- Defer voice complexity until Phase B/C
- Defer resume parsing until Phase D
- Defer advanced scoring until Phase D
- Use LangGraph only when needed (Phase D)

---

## Technology Stack

### Core Framework
- **LangChain**: LLM abstraction, prompt management, conversation memory
- **LangGraph**: Multi-agent orchestration (Phase D only)
- **LangSmith**: Observability, tracing, prompt evaluation (optional but recommended)

### LLM & Voice
- **Ollama**: Local LLM inference (llama3.2:3b or similar)
- **Whisper**: Speech-to-text (local, offline)
- **pyttsx3**: Text-to-speech (local, offline)

### Data & Utilities
- **Pydantic**: Data validation and structured outputs
- **Python-dotenv**: Configuration management
- **Click**: CLI interface
- **Rich**: Terminal formatting

---

## Phase A: Text-Only Foundation with LangChain (2–3 weeks)

### 🎯 Goal of the Phase
Create a minimal working interview system using **LangChain** for LLM abstraction, prompt management, and conversation memory. Prove the core concept with proper observability via **LangSmith** (optional).

**Why it exists**: Validate the fundamental interaction loop with production-ready tools (LangChain) rather than custom code. Build on solid foundations from day one.

---

### 🧩 Features INCLUDED
- CLI entry point with basic menu
- **LangChain ChatOllama** integration (replaces raw HTTP client)
- **LangChain PromptTemplates** for agent system prompts
- **ConversationSummaryMemory** for context management (auto-summarizes old messages)
- **Output parsers** for structured agent responses
- **LangSmith tracing** (optional - via environment variable)
- One agent: General Technical Agent built with LangChain
- Text-based Q&A loop
- Session persistence to JSON (with LangChain memory integration)
- List and load previous sessions

---

### 🚫 Features EXCLUDED
- ❌ Voice (STT, TTS, audio)
- ❌ All other agents (DSA, Behavioral, System Design, Resume)
- ❌ Resume parsing
- ❌ Answer scoring/evaluation
- ❌ Feedback generation
- ❌ **LangGraph** (deferred to Phase D)
- ❌ Agent switching/routing
- ❌ Rich UI formatting
- ❌ Difficulty adaptation

---

### 🗂 Files & Modules to Implement

**Minimal file structure (9 files):**

```
interview-prep-assistant/
├── main.py                          # CLI entry (60-90 lines)
├── requirements.txt                 # langchain, langchain-community, langsmith
├── .env.example                     # LangSmith API key template
├── config/
│   ├── settings.py                 # Ollama config + LangSmith settings
│   └── prompts.py                  # LangChain PromptTemplate definitions
├── core/
│   └── session_manager.py          # Save/load with LangChain memory
├── agents/
│   ├── base_agent.py               # Base class using LangChain
│   └── general_technical_agent.py  # LangChain-based agent
└── models/
    └── session.py                  # Session data class
```

**Key changes from original plan:**
- ❌ Removed `services/llm_client.py` → Use LangChain ChatOllama directly
- ❌ Removed `core/context_manager.py` → Use LangChain ConversationSummaryMemory
- ✅ Added `config/prompts.py` → Centralized LangChain PromptTemplates
- ✅ Added `.env.example` → LangSmith configuration

---

### 🔄 User Flow

```
1. User runs: python main.py
   - LangSmith tracing initializes (if LANGCHAIN_API_KEY set)
   - Connects to Ollama via ChatOllama

2. CLI displays:
   [1] Start New Interview (General Technical)
   [2] Load Previous Session
   [3] Exit

3. User selects [1]
4. LangChain creates ConversationSummaryMemory
5. Agent uses PromptTemplate to generate first question:
   "Hi! I'll ask you some technical questions. What's the difference
   between a list and a tuple in Python?"

6. User types answer (press Enter)
7. Answer added to ConversationSummaryMemory
8. If conversation > 4 messages, LangChain auto-summarizes older context
9. Agent uses updated memory + PromptTemplate for next question:
   "Good! Can you give an example of when you'd prefer a tuple?"

10. ... continues for 5 questions
11. Session saved to JSON (including memory summary)
12. LangSmith shows full trace with latency, tokens, prompts (if enabled)
```

**LangSmith view (if enabled):**
- See all LLM calls in timeline
- View exact prompts sent to Ollama
- Track token usage per question
- Debug conversation memory state
- Compare runs across sessions

---

### 🧠 LLM Usage

**LLM calls per turn:**

1. **Call 1**: Generate next question
   - Input: PromptTemplate + ConversationSummaryMemory context
   - Output: Next question text
   - Temperature: 0.7
   - Tracked in LangSmith

2. **Call 2** (automatic, every 4-5 messages): Summarize conversation
   - Input: Recent conversation history
   - Output: Summary of key points
   - Temperature: 0.3
   - Triggered by ConversationSummaryMemory

**Total per 5-question interview**:
- 5 question generation calls
- ~2 summarization calls
- **Total: ~7 LLM calls** (vs 5 in original plan)

**LangSmith tracking:**
- Each call logged with input/output
- Latency metrics
- Token usage
- Cost estimation (if using paid API)

---

### 📦 Data Persistence

**Session JSON structure (with LangChain memory):**

```json
{
  "session_id": "session_1735228800",
  "created_at": "2025-12-26T14:30:00",
  "agent_type": "general_technical",
  "status": "completed",
  "memory_summary": "User demonstrated understanding of Python data structures, explaining mutability differences and use cases for tuples vs lists.",
  "conversations": [
    {
      "question": "What's the difference between a list and a tuple?",
      "user_answer": "A list is mutable and uses square brackets...",
      "timestamp": "2025-12-26T14:31:00"
    },
    {
      "question": "Can you give an example...",
      "user_answer": "I'd use a tuple for coordinate pairs...",
      "timestamp": "2025-12-26T14:32:00"
    }
  ],
  "langsmith_run_id": "a1b2c3d4-5678-90ab-cdef"
}
```

**New fields:**
- `memory_summary`: Generated by ConversationSummaryMemory
- `langsmith_run_id`: Link to LangSmith trace (optional)

**Storage**: `data/sessions/session_<timestamp>.json`

---

### 🧪 Success Criteria

**Phase A is complete when:**

1. ✅ ChatOllama successfully connects to local Ollama instance
2. ✅ LangChain PromptTemplates generate relevant technical questions
3. ✅ ConversationSummaryMemory maintains context across 5+ questions
4. ✅ User can complete full interview with coherent follow-ups
5. ✅ Sessions save with memory summary
6. ✅ Sessions load and restore LangChain memory state
7. ✅ LangSmith tracing works when API key provided (shows all calls)
8. ✅ System works WITHOUT LangSmith (graceful fallback)
9. ✅ No crashes during normal operation

**Test scenario**:
- Run interview with LangSmith enabled → verify trace in dashboard
- Run interview WITHOUT LangSmith → verify it still works
- Load previous session → verify memory is restored
- Compare prompt quality with/without conversation summary

---

### ⚠️ Risks & Simplifications

**Risks:**
- **Over-configuring LangChain**: Don't customize every parameter. Use defaults where possible.
- **Complex prompt engineering**: Start with simple PromptTemplates, iterate later.
- **Memory state confusion**: ConversationSummaryMemory adds LLM calls - monitor token usage.
- **LangSmith dependency**: Make it truly optional - don't break without it.

**Deliberate simplifications:**
- Use default ChatOllama parameters (temperature controlled per-call only)
- Simple PromptTemplate (no few-shot examples, no complex chains)
- ConversationSummaryMemory with default settings (no custom summarization prompt)
- Basic output parsing (structured text, not Pydantic models yet)
- No retry logic beyond LangChain defaults
- No custom callbacks (use LangSmith for observability)
- No streaming responses (wait for full completion)

**LangChain setup example:**
```python
from langchain_community.chat_models import ChatOllama
from langchain.memory import ConversationSummaryMemory
from langchain.prompts import ChatPromptTemplate

# Initialize LLM
llm = ChatOllama(model="llama3.2:3b", temperature=0.7)

# Initialize memory (auto-summarizes)
memory = ConversationSummaryMemory(llm=llm)

# Create prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a technical interviewer..."),
    ("human", "{input}")
])

# Simple chain
chain = prompt | llm
```

**Environment setup:**
```bash
# .env file (optional)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=ls__xxx...
LANGCHAIN_PROJECT=interview-prep-mvp
```

---

### 📋 Dependencies

```txt
# requirements.txt for Phase A

# LangChain Core
langchain==0.1.20
langchain-community==0.0.38
langchain-core==0.1.52

# Ollama Integration
ollama==0.1.6

# LangSmith (optional)
langsmith==0.1.55

# Utilities
python-dotenv==1.0.0
pydantic==2.7.1
pydantic-settings==2.2.1

# CLI
click==8.1.7
rich==13.7.1
```

---

## Phase B: Add Speech Input with LangChain (1–2 weeks)

### 🎯 Goal of the Phase
Enable users to **speak** their answers while maintaining LangChain's conversation management and tracing capabilities.

**Why it exists**: Voice input makes practice more realistic. LangSmith can now trace both text processing AND voice transcription quality.

---

### 🧩 Features INCLUDED
- Whisper speech-to-text integration
- Audio recording from microphone
- Push-to-talk input mode
- Transcribed text fed into LangChain conversation memory
- Audio files saved with sessions
- **LangSmith tracing for transcriptions** (log confidence scores)
- Hybrid mode: type OR speak (user choice per question)

---

### 🚫 Features EXCLUDED
- ❌ Text-to-Speech (agent questions still text-only)
- ❌ Voice Activity Detection (VAD)
- ❌ Auto-stop recording
- ❌ Real-time transcription
- ❌ Answer scoring/feedback
- ❌ Multiple agents
- ❌ Resume parsing
- ❌ Waveform visualization
- ❌ LangChain audio chains (not needed yet)

---

### 🗂 Files & Modules to Implement

**Add 4 files, modify 2:**

```
interview-prep-assistant/
├── main.py                          # MODIFY: Add voice input option
├── requirements.txt                 # ADD: openai-whisper, pyaudio, soundfile
├── services/
│   └── voice/
│       ├── __init__.py              # NEW: Empty init
│       ├── whisper_stt.py           # NEW: Whisper + LangSmith logging (60 lines)
│       └── audio_recorder.py        # NEW: Simple recorder (40 lines)
├── utils/
│   └── langsmith_logger.py          # NEW: Custom LangSmith logging utilities (30 lines)
└── models/
    └── session.py                   # MODIFY: Add audio_file_path field
```

**Key integration:**
- `whisper_stt.py` logs transcription runs to LangSmith
- Confidence scores tracked as metadata
- Audio file paths linked to LangSmith traces

---

### 🔄 User Flow

```
1. User runs: python main.py
2. CLI displays main menu
3. User starts new interview
4. Agent displays question via LangChain:

   Question: "What's the difference between a list and a tuple?"

   [T] Type answer  [V] Speak answer

5a. IF user presses 'T':
   - Type text → Add to ConversationSummaryMemory

5b. IF user presses 'V':
   - CLI: "🔴 Recording... Press SPACE to stop"
   - User speaks → Audio saved
   - Whisper transcribes → Text output
   - LangSmith logs: transcription run with confidence score
   - CLI displays: "You said: A list is mutable..."
   - Ask: "Is this correct? [Y/N]"
   - If Yes: Add to ConversationSummaryMemory

6. LangChain generates next question (uses memory context)
7. Repeat for 5 questions
8. Session saves with audio paths + LangSmith run IDs
```

**LangSmith dashboard now shows:**
- Question generation runs (from Phase A)
- **NEW: Transcription runs** with:
  - Audio file path
  - Transcription text
  - Confidence score
  - Processing time
- Conversation summarization runs
- Full trace linking questions → transcriptions → memory updates

---

### 🧠 LLM Usage

**Per turn:**
1. Generate question via LangChain (1 call)
2. User speaks → **Whisper transcribes** (NOT an LLM call, local model)
3. Add to ConversationSummaryMemory
4. Periodic summarization (1 call every 4-5 messages)

**Total per 5-question interview**: Still ~7 LLM calls
- **Whisper is separate**: Local model, no Ollama/LangChain LLM usage
- LangSmith tracks Whisper as separate "transcription runs"

---

### 📦 Data Persistence

**Updated JSON with audio metadata:**

```json
{
  "session_id": "session_1735228800",
  "created_at": "2025-12-26T14:30:00",
  "agent_type": "general_technical",
  "status": "completed",
  "memory_summary": "User explained Python data structures...",
  "conversations": [
    {
      "question": "What's the difference between a list and a tuple?",
      "user_answer": "A list is mutable and uses square brackets...",
      "audio_file_path": "data/audio/session_1735228800_q1.wav",
      "input_mode": "voice",
      "transcription_confidence": 0.94,
      "langsmith_transcription_run_id": "trans_abc123",
      "timestamp": "2025-12-26T14:31:00"
    },
    {
      "question": "Can you give an example...",
      "user_answer": "I'd use a tuple for coordinate pairs...",
      "audio_file_path": null,
      "input_mode": "text",
      "transcription_confidence": null,
      "langsmith_transcription_run_id": null,
      "timestamp": "2025-12-26T14:32:00"
    }
  ],
  "langsmith_run_id": "run_xyz789"
}
```

**New fields:**
- `audio_file_path`: Path to WAV file (null if typed)
- `input_mode`: "voice" or "text"
- `transcription_confidence`: Whisper confidence (0.0-1.0)
- `langsmith_transcription_run_id`: Link to LangSmith transcription trace

---

### 🧪 Success Criteria

**Phase B is complete when:**

1. ✅ User can choose voice or text input per question
2. ✅ Whisper transcribes with >90% accuracy (clear speech)
3. ✅ Transcriptions correctly added to LangChain memory
4. ✅ Audio files saved with correct naming
5. ✅ LangSmith logs transcription runs (if enabled)
6. ✅ Transcription confidence scores displayed
7. ✅ User can re-record if transcription wrong
8. ✅ Mixed voice/text sessions work correctly
9. ✅ ConversationSummaryMemory summarizes voice inputs properly

**Test scenario**:
- Complete interview with voice only → Check LangSmith trace
- Complete interview mixing voice/text → Verify memory coherence
- Verify transcription quality in LangSmith dashboard
- Test without LangSmith → Ensure voice still works

---

### ⚠️ Risks & Simplifications

**Risks:**
- **Whisper latency**: Transcription may take 2-5 seconds for 30-second clips (acceptable for MVP)
- **LangSmith integration complexity**: Keep logging simple, don't over-instrument
- **Memory context quality**: Ensure voice transcriptions summarize well

**Deliberate simplifications:**
- Use Whisper "base" model (fastest, good enough)
- No custom Whisper prompts or fine-tuning
- No audio preprocessing (noise reduction, normalization)
- Push-to-talk only (no VAD)
- No streaming transcription (transcribe after recording finishes)
- Simple LangSmith logging (just text + confidence, no audio upload)
- No microphone selection UI (system default)

**LangSmith logging example:**
```python
from langsmith import traceable

@traceable(name="whisper_transcription", run_type="tool")
def transcribe_audio(audio_path: str) -> dict:
    # Transcribe with Whisper
    result = whisper_model.transcribe(audio_path)

    return {
        "text": result["text"],
        "confidence": result.get("confidence", 0.0),
        "duration": result.get("duration", 0.0),
        "audio_path": audio_path
    }
```

---

### 📋 Updated Dependencies

```txt
# Add to requirements.txt

# Voice Processing
openai-whisper==20231117
pyaudio==0.2.14
soundfile==0.12.1

# System dependencies needed:
# Ubuntu: sudo apt-get install portaudio19-dev ffmpeg
# macOS: brew install portaudio ffmpeg
```

---

## Phase C: Add Speech Output with LangChain (1–2 weeks)

### 🎯 Goal of the Phase
Complete the voice loop: agent speaks questions aloud while LangChain manages the conversation flow and LangSmith traces the full voice interaction pipeline.

**Why it exists**: Full voice interaction creates realistic interview practice. LangSmith provides end-to-end observability from question generation → TTS → STT → memory.

---

### 🧩 Features INCLUDED
- Text-to-Speech (pyttsx3) integration
- Agent questions spoken aloud (generated by LangChain, spoken by TTS)
- Questions displayed as text + voice simultaneously
- Sequential interaction (TTS → STT → LangChain memory)
- Push-to-talk input (from Phase B)
- TTS configuration (rate, volume, voice)
- **LangSmith tracing for TTS operations**
- Voice mode toggle (ON/OFF)

---

### 🚫 Features EXCLUDED
- ❌ Voice Activity Detection (still push-to-talk)
- ❌ Interruptions (can't cut off agent)
- ❌ Concurrent speech
- ❌ Multiple agents (still General Technical only)
- ❌ Answer scoring/feedback
- ❌ Resume parsing
- ❌ SSML or advanced voice controls
- ❌ Saving question audio files (TTS regenerates)
- ❌ LangChain audio output parsers (not needed)

---

### 🗂 Files & Modules to Implement

**Add 3 files, modify 2:**

```
interview-prep-assistant/
├── main.py                          # MODIFY: Add TTS to question display
├── requirements.txt                 # ADD: pyttsx3
├── config/
│   └── settings.py                 # MODIFY: Add TTS settings
├── services/
│   └── voice/
│       ├── tts_engine.py            # NEW: pyttsx3 + LangSmith (70 lines)
│       └── voice_manager.py         # NEW: Coordinate LangChain + Voice (80 lines)
└── utils/
    └── langsmith_logger.py          # MODIFY: Add TTS logging
```

---

### 🔄 User Flow

```
1. User runs: python main.py
2. Main menu shows:

   Settings: [V] Voice Mode: ON  (press 'S' to toggle)

3. User starts interview with voice mode ON

4. LangChain generates question via ChatOllama:
   - LangSmith logs: Question generation run

5. TTS speaks the question aloud:
   - pyttsx3 converts text to speech
   - LangSmith logs: TTS run (text, duration, voice settings)

6. CLI displays question text:
   🔊 Agent: "What's the difference between a list and a tuple?"

7. Wait for TTS to finish (non-blocking UI)

8. CLI prompts:
   🎤 Your turn! [Press SPACE to record]

9. User records answer → Whisper transcribes:
   - LangSmith logs: Transcription run

10. Add to ConversationSummaryMemory:
    - LangSmith logs: Memory update

11. LangChain generates next question (goto step 4)

**Full cycle in LangSmith:**
Question Gen → TTS → User Recording → STT → Memory → Question Gen → ...
```

---

### 🧠 LLM Usage

**Per turn:**
1. Generate question via LangChain ChatOllama (1 LLM call)
2. **TTS speaks question** (NOT an LLM call - pyttsx3 is rule-based)
3. User speaks → Whisper transcribes (NOT an LLM call)
4. Add to ConversationSummaryMemory
5. Periodic summarization (1 LLM call every 4-5 messages)

**Total per 5-question interview**: Still ~7 LLM calls
- TTS and STT are **not LLM-based**
- LangSmith tracks them as separate operations

---

### 📦 Data Persistence

**Minimal change from Phase B:**

```json
{
  "session_id": "session_1735228800",
  "created_at": "2025-12-26T14:30:00",
  "agent_type": "general_technical",
  "voice_mode": true,
  "tts_settings": {
    "rate": 150,
    "volume": 0.9,
    "voice": "default"
  },
  "memory_summary": "User explained Python data structures...",
  "conversations": [
    {
      "question": "What's the difference between a list and a tuple?",
      "user_answer": "A list is mutable...",
      "audio_file_path": "data/audio/session_1735228800_q1.wav",
      "input_mode": "voice",
      "transcription_confidence": 0.94,
      "langsmith_question_run_id": "qgen_abc",
      "langsmith_tts_run_id": "tts_def",
      "langsmith_transcription_run_id": "trans_ghi",
      "timestamp": "2025-12-26T14:31:00"
    }
  ],
  "langsmith_run_id": "run_xyz789"
}
```

**New fields:**
- `voice_mode`: Boolean for TTS enabled
- `tts_settings`: Configuration snapshot
- `langsmith_tts_run_id`: Link to TTS trace

---

### 🧪 Success Criteria

**Phase C is complete when:**

1. ✅ Agent speaks questions aloud via TTS
2. ✅ Text and speech are synchronized
3. ✅ TTS completes before recording starts (no overlap)
4. ✅ User can toggle voice mode ON/OFF
5. ✅ Full voice interview works smoothly (5 questions)
6. ✅ LangSmith shows complete trace: Gen → TTS → STT → Memory
7. ✅ Voice mode preference saved with session
8. ✅ TTS voice is clear and understandable
9. ✅ ConversationSummaryMemory works with voice interactions
10. ✅ System works without LangSmith (graceful fallback)

**Test scenario**:
- Complete interview with voice mode ON → Check LangSmith full trace
- Complete interview with voice mode OFF → Verify text-only works
- Toggle voice mode between sessions → Verify settings persist
- Check LangSmith: Verify TTS timing and duration logs

---

### ⚠️ Risks & Simplifications

**Risks:**
- **TTS/STT coordination**: Keep strictly sequential (no overlap)
- **LangSmith overhead**: Don't log too much (just key metrics)
- **Voice quality**: pyttsx3 can sound robotic (acceptable for MVP)

**Deliberate simplifications:**
- No interruption handling (agent always finishes speaking)
- No voice selection UI (hard-code one voice)
- No rate/pitch/volume UI (use config file)
- No SSML or emotion
- No question audio saving (regenerate with TTS)
- No streaming TTS (generate full audio, then play)
- Simple LangSmith logging (duration, text, settings only)

**voice_manager.py pattern:**
```python
from langchain_community.chat_models import ChatOllama
from langchain.memory import ConversationSummaryMemory
from langsmith import traceable

class VoiceManager:
    def __init__(self, llm, memory, tts_engine, stt_engine):
        self.llm = llm
        self.memory = memory
        self.tts = tts_engine
        self.stt = stt_engine

    @traceable(name="voice_qa_cycle")
    def run_question_answer_cycle(self):
        # 1. Generate question (LangChain)
        question = self.generate_question()

        # 2. Speak question (TTS)
        self.speak_question(question)

        # 3. Record answer (Whisper)
        answer = self.record_and_transcribe()

        # 4. Update memory (LangChain)
        self.memory.save_context(
            {"input": question},
            {"output": answer}
        )

        return question, answer

    @traceable(name="tts_speak", run_type="tool")
    def speak_question(self, text):
        self.tts.say(text)
        self.tts.runAndWait()
```

---

### 📋 Updated Dependencies

```txt
# Add to requirements.txt

# Text-to-Speech
pyttsx3==2.90
```

---

## Phase D: Multiple Agents + Feedback with LangGraph (Flexible)

### 🎯 Goal of the Phase
Introduce **LangGraph** for multi-agent orchestration, add specialized agents (Behavioral, Resume), and implement answer scoring/feedback using LangChain output parsers.

**Why it exists**: Different interview types need different strategies. LangGraph provides clean state management and routing between agents. LangSmith gives full observability across the agent graph.

---

### 🧩 Features INCLUDED
- **LangGraph state machine** for agent orchestration
- **3 specialized agents** as graph nodes:
  - General Technical Agent (from Phase C)
  - Behavioral Agent (STAR method)
  - Resume Agent (resume-driven questions)
- Agent selection menu
- Basic resume PDF parsing (pypdf + regex)
- **Answer scoring** using LangChain output parsers (Pydantic models)
- **Feedback generation** with structured output
- Feedback spoken via TTS (voice mode)
- **Agent routing logic** in LangGraph
- LangSmith tracing across entire graph

---

### 🚫 Features EXCLUDED
- ❌ DSA Agent (requires code execution - too complex)
- ❌ System Design Agent (requires diagrams - too complex)
- ❌ Advanced resume parsing (LLM-based extraction)
- ❌ Multi-criteria scoring (keep simple 1-5 scale)
- ❌ Resource recommendations
- ❌ Difficulty adaptation
- ❌ Answer comparison to ideal responses
- ❌ Progress tracking across sessions
- ❌ Mid-session agent switching (one agent per session)

---

### 🗂 Files & Modules to Implement

**Add 11 files, modify 3:**

```
interview-prep-assistant/
├── main.py                          # MODIFY: Add agent selection menu
├── requirements.txt                 # ADD: langgraph, pypdf2, pydantic
├── core/
│   ├── graph_builder.py             # NEW: LangGraph state machine (120 lines)
│   ├── graph_state.py               # NEW: State definition (60 lines)
│   └── agent_router.py              # NEW: Routing logic (50 lines)
├── agents/
│   ├── base_agent.py                # MODIFY: Update for LangGraph nodes
│   ├── behavioral_agent.py          # NEW: STAR method agent (100 lines)
│   └── resume_agent.py              # NEW: Resume-based agent (120 lines)
├── services/
│   ├── resume_parser.py             # NEW: PDF parsing (130 lines)
│   ├── answer_analyzer.py           # NEW: LangChain scoring (80 lines)
│   └── feedback_generator.py        # NEW: Structured feedback (90 lines)
├── models/
│   ├── session.py                   # MODIFY: Add feedback, resume_data
│   ├── resume_data.py               # NEW: Resume structure (Pydantic)
│   ├── feedback.py                  # NEW: Feedback structure (Pydantic)
│   └── graph_state.py               # NEW: LangGraph state schema
└── data/
    └── resumes/                     # NEW: Resume storage
```

---

### 🔄 User Flow with LangGraph

**Main menu with agent selection:**
```
1. User runs: python main.py
2. CLI displays:

   Select Interview Type:
   [1] General Technical
   [2] Behavioral (STAR method)
   [3] Resume-based
   [4] Load Previous Session
   [5] Settings
   [6] Exit

3. User selects agent type

4. LangGraph initializes:
   - Creates state object
   - Loads selected agent node
   - Initializes ConversationSummaryMemory
   - LangSmith starts graph trace

5. Graph executes interview loop:
   ┌─────────────────────────────────┐
   │   LangGraph State Machine       │
   ├─────────────────────────────────┤
   │                                 │
   │  ┌──────────────────────┐      │
   │  │  Generate Question   │      │
   │  │  (Agent Node)        │      │
   │  └──────────┬───────────┘      │
   │             │                   │
   │  ┌──────────▼───────────┐      │
   │  │  TTS Speak Question  │      │
   │  │  (Voice Node)        │      │
   │  └──────────┬───────────┘      │
   │             │                   │
   │  ┌──────────▼───────────┐      │
   │  │  Record Answer       │      │
   │  │  (STT Node)          │      │
   │  └──────────┬───────────┘      │
   │             │                   │
   │  ┌──────────▼───────────┐      │
   │  │  Analyze Answer      │      │
   │  │  (Scoring Node)      │◄─NEW │
   │  └──────────┬───────────┘      │
   │             │                   │
   │  ┌──────────▼───────────┐      │
   │  │  Generate Feedback   │      │
   │  │  (Feedback Node)     │◄─NEW │
   │  └──────────┬───────────┘      │
   │             │                   │
   │  ┌──────────▼───────────┐      │
   │  │  Update Memory       │      │
   │  │  (Memory Node)       │      │
   │  └──────────┬───────────┘      │
   │             │                   │
   │        [Loop or End?]           │
   │             │                   │
   │    ┌────────┴────────┐         │
   │    │                 │         │
   │  Loop (5x)         End         │
   │                                 │
   └─────────────────────────────────┘

6. Each node execution logged in LangSmith

7. After 5 questions, graph terminates
   - Session saved with full state
   - LangSmith shows complete graph execution
```

---

### 🧠 LLM Usage

**Per Q&A turn:**

1. **Generate Question** (1 LLM call)
   - Agent-specific prompt + memory context
   - Temperature: 0.7

2. **Analyze Answer** (1 LLM call) **NEW**
   - Structured output parser (Pydantic)
   - Returns: score (1-5), strengths list, weaknesses list
   - Temperature: 0.3

3. **Generate Feedback** (1 LLM call) **NEW**
   - Based on analysis + question
   - Structured output: FeedbackModel
   - Temperature: 0.5

4. **Summarize Memory** (1 LLM call every 4-5 turns)
   - ConversationSummaryMemory auto-triggers

**Total per 5-question interview**:
- 5 questions × 3 calls = 15 calls
- 2 summarization calls
- **Total: ~17 LLM calls** (vs 7 in Phase C)

**Optimization opportunity**: Combine analysis + feedback into 1 call (reduce to ~12 total)

---

### 📦 Data Persistence

**Session JSON with full graph state:**

```json
{
  "session_id": "session_1735228800",
  "created_at": "2025-12-26T14:30:00",
  "agent_type": "behavioral",
  "voice_mode": true,
  "graph_state": {
    "current_node": "end",
    "questions_asked": 5,
    "agent_context": {}
  },
  "resume_data": {
    "file_path": "/home/user/resume.pdf",
    "personal_info": {
      "name": "John Doe",
      "email": "john@example.com"
    },
    "projects": [
      {
        "name": "E-commerce Platform",
        "technologies": ["Python", "Django", "React", "AWS"],
        "description": "Built scalable e-commerce system..."
      }
    ],
    "skills": {
      "languages": ["Python", "JavaScript", "C#"],
      "frameworks": ["Django", "React", "ASP.NET"],
      "tools": ["Docker", "Kubernetes", "AWS"]
    },
    "experience": []
  },
  "memory_summary": "User demonstrated STAR method...",
  "conversations": [
    {
      "question": "Tell me about a time you faced a difficult challenge.",
      "user_answer": "At TechCorp, we had a scalability issue...",
      "audio_file_path": "data/audio/session_1735228800_q1.wav",
      "input_mode": "voice",
      "feedback": {
        "score": 4,
        "criteria_scores": {
          "situation_clarity": 5,
          "action_detail": 3,
          "result_impact": 4
        },
        "strengths": [
          "Clear situation description",
          "Specific technical details about the problem"
        ],
        "weaknesses": [
          "Need more detail on YOUR specific actions",
          "Result metrics could be more concrete"
        ],
        "suggestions": [
          "Use 'I did X' instead of 'We did X'",
          "Quantify the impact: '50% improvement' vs 'better performance'"
        ],
        "follow_up_needed": ["What specifically did YOU implement?"]
      },
      "langsmith_question_run_id": "qgen_abc",
      "langsmith_analysis_run_id": "analyze_def",
      "langsmith_feedback_run_id": "feedback_ghi",
      "langsmith_tts_run_id": "tts_jkl",
      "langsmith_transcription_run_id": "trans_mno",
      "timestamp": "2025-12-26T14:31:00"
    }
  ],
  "langsmith_graph_run_id": "graph_xyz789"
}
```

---

### 🧪 Success Criteria

**Phase D is complete when:**

1. ✅ LangGraph state machine runs successfully
2. ✅ User can select from 3 agent types
3. ✅ Behavioral agent asks STAR questions with follow-ups
4. ✅ Resume parser extracts projects/skills/experience from PDF
5. ✅ Resume agent asks questions matching resume content
6. ✅ Every answer receives structured feedback (score + analysis)
7. ✅ Feedback includes strengths, weaknesses, suggestions
8. ✅ Feedback is spoken via TTS in voice mode
9. ✅ LangSmith shows full graph execution with all nodes
10. ✅ Sessions save complete graph state and feedback
11. ✅ Resume parsing works with 3+ different resume formats
12. ✅ All 3 agents provide quality, relevant questions

**Test scenario**:
- Complete Behavioral interview → Verify STAR follow-ups in LangSmith
- Upload resume → Verify questions match projects/skills
- Check LangSmith graph view → See all nodes executed in order
- Load previous session → Verify graph state restored
- Test without LangSmith → Ensure graph still works

---

### ⚠️ Risks & Simplifications

**Deliberate simplifications:**

**LangGraph architecture:**
- Linear graph (no branching/conditionals beyond loop)
- One agent per session (no mid-session switching)
- Simple state (just conversation history + agent context)
- No sub-graphs or parallel nodes
- Synchronous execution only

**Resume parsing:**
- Text extraction only (no tables, images, charts)
- Simple regex for sections (Education, Experience, Projects, Skills)
- Best-effort parsing (missing sections = empty lists)
- No LLM-based extraction (too slow/expensive)
- Manual fallback (ask user to input key info if parse fails)

**Answer scoring:**
- Single overall score 1-5
- Simple criteria (3-4 max per agent type)
- No comparison to "ideal" answers
- No percentile ranking

**Feedback:**
- Text-based, structured via Pydantic
- 2-3 strengths max, 2-3 weaknesses max, 1-2 suggestions
- No resource links (just text suggestions)
- Agent-specific criteria (STAR for behavioral, depth for resume)

**LangGraph state example:**
```python
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
from langchain.schema import HumanMessage, AIMessage

class InterviewState(TypedDict):
    messages: Annotated[list, "Conversation history"]
    questions_asked: int
    current_question: str
    current_answer: str
    current_feedback: dict
    agent_type: str
    resume_data: dict | None
    voice_mode: bool

# Build graph
workflow = StateGraph(InterviewState)

# Add nodes
workflow.add_node("generate_question", generate_question_node)
workflow.add_node("speak_question", tts_node)
workflow.add_node("record_answer", stt_node)
workflow.add_node("analyze_answer", analysis_node)
workflow.add_node("generate_feedback", feedback_node)
workflow.add_node("update_memory", memory_node)

# Add edges
workflow.set_entry_point("generate_question")
workflow.add_edge("generate_question", "speak_question")
workflow.add_edge("speak_question", "record_answer")
workflow.add_edge("record_answer", "analyze_answer")
workflow.add_edge("analyze_answer", "generate_feedback")
workflow.add_edge("generate_feedback", "update_memory")

# Conditional edge: loop or end
workflow.add_conditional_edges(
    "update_memory",
    should_continue,
    {
        "continue": "generate_question",
        "end": END
    }
)

graph = workflow.compile()
```

**Pydantic output parser example:**
```python
from pydantic import BaseModel, Field
from langchain.output_parsers import PydanticOutputParser

class FeedbackModel(BaseModel):
    score: int = Field(description="Overall score 1-5")
    strengths: list[str] = Field(description="2-3 positive points")
    weaknesses: list[str] = Field(description="2-3 improvement areas")
    suggestions: list[str] = Field(description="1-2 actionable tips")

parser = PydanticOutputParser(pydantic_object=FeedbackModel)

# Use in LangChain chain
feedback_chain = prompt | llm | parser
feedback = feedback_chain.invoke({"question": q, "answer": a})
```

---

### 📋 Updated Dependencies

```txt
# Add to requirements.txt

# LangGraph
langgraph==0.0.40

# Resume Parsing
pypdf2==3.0.1
pdfplumber==0.10.3

# Structured Output (already included in Phase A)
pydantic==2.7.1
```

---

## Implementation Roadmap Summary

### 📊 Phase Comparison

| Aspect | Phase A | Phase B | Phase C | Phase D |
|--------|---------|---------|---------|---------|
| **Duration** | 2-3 weeks | 1-2 weeks | 1-2 weeks | Flexible |
| **Agents** | 1 (General) | 1 | 1 | 3 (+ Behavioral, Resume) |
| **Input** | Text | Text + Voice (STT) | Text + Voice | Text + Voice |
| **Output** | Text | Text | Text + Voice (TTS) | Text + Voice |
| **Feedback** | None | None | None | Score + structured feedback |
| **LLM calls/turn** | 1 + summarization | 1 + summarization | 1 + summarization | 3 + summarization |
| **Total LLM calls** | ~7 per interview | ~7 | ~7 | ~17 |
| **LangChain** | ✅ ChatOllama, Memory, Prompts | ✅ Same | ✅ Same | ✅ + Output Parsers |
| **LangGraph** | ❌ | ❌ | ❌ | ✅ State machine |
| **LangSmith** | ✅ Optional tracing | ✅ + STT logs | ✅ + TTS logs | ✅ Full graph trace |
| **Files** | 9 | 13 (+4) | 16 (+3) | 27 (+11) |
| **Complexity** | ⭐⭐ Medium | ⭐⭐ Medium | ⭐⭐⭐ Medium-High | ⭐⭐⭐⭐ High |

---

### 🎯 Key Principles Across All Phases

1. **LangChain-first architecture**: Use built-in features over custom code
2. **Observable by default**: LangSmith tracing in all phases (optional but recommended)
3. **Each phase is shippable**: Full working system at each milestone
4. **Gradual complexity**: LangGraph only when needed (Phase D)
5. **Structured outputs**: Pydantic models for clean data flow
6. **Solo developer pace**: Realistic for one person

---

## Getting Started Checklist

### Environment Setup

```bash
# 1. Create project directory
mkdir interview-prep-assistant
cd interview-prep-assistant

# 2. Set up virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install Ollama and test
# Download from: https://ollama.com
ollama pull llama3.2:3b
ollama run llama3.2:3b "Test message"

# 4. Create LangSmith account (optional but recommended)
# Visit: https://smith.langchain.com
# Get API key from settings

# 5. Create .env file
cat > .env << EOF
# Ollama Configuration
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b

# LangSmith Configuration (optional)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=ls__your_key_here
LANGCHAIN_PROJECT=interview-prep-mvp
LANGCHAIN_ENDPOINT=https://api.smith.langchain.com
EOF

# 6. Create project structure
mkdir -p config core agents services/voice models utils data/{sessions,audio,resumes,logs}

# 7. Create initial files
touch main.py requirements.txt .env.example
touch config/{settings.py,prompts.py}
touch core/session_manager.py
touch agents/{base_agent.py,general_technical_agent.py}
touch models/session.py
```

### Test LangChain + Ollama

```python
# test_langchain.py
from langchain_community.chat_models import ChatOllama
from langchain.schema import HumanMessage
from dotenv import load_dotenv
import os

load_dotenv()

# Test connection
llm = ChatOllama(model="llama3.2:3b", temperature=0.7)
response = llm.invoke([HumanMessage(content="Say hello!")])
print(f"✅ LangChain + Ollama working: {response.content}")

# Test LangSmith (if configured)
if os.getenv("LANGCHAIN_API_KEY"):
    print("✅ LangSmith tracing enabled")
else:
    print("⚠️ LangSmith not configured (optional)")
```

---

### Phase Transition Checklist

**Before moving from Phase A → B:**
- [ ] LangChain ChatOllama stable (no random failures)
- [ ] ConversationSummaryMemory working correctly
- [ ] LangSmith traces show complete conversation flow
- [ ] Sessions save/load with memory state
- [ ] Code structured to add voice without major refactor

**Before moving from Phase B → C:**
- [ ] Whisper transcription >90% accuracy
- [ ] Transcriptions integrate with LangChain memory
- [ ] LangSmith shows STT runs with confidence scores
- [ ] Audio files save correctly
- [ ] Mixed text/voice inputs work

**Before moving from Phase C → D:**
- [ ] Full voice loop smooth (no timing issues)
- [ ] TTS quality acceptable
- [ ] LangSmith shows complete TTS → STT flow
- [ ] Voice mode toggleable
- [ ] Ready to refactor for LangGraph

**Before considering Phase D complete:**
- [ ] LangGraph state machine executes correctly
- [ ] All 3 agents work independently
- [ ] Resume parser handles common formats
- [ ] Feedback is helpful and consistent
- [ ] LangSmith graph view shows all nodes
- [ ] System feels production-ready

---

## Essential Resources

### Documentation
- **LangChain**: https://python.langchain.com/docs
- **LangGraph**: https://langchain-ai.github.io/langgraph/
- **LangSmith**: https://docs.smith.langchain.com/
- **Ollama**: https://github.com/ollama/ollama

### Key Guides
- [LangChain Memory](https://python.langchain.com/docs/modules/memory/)
- [LangGraph Quick Start](https://langchain-ai.github.io/langgraph/tutorials/introduction/)
- [Pydantic Output Parsers](https://python.langchain.com/docs/modules/model_io/output_parsers/pydantic)

### Community
- LangChain Discord: https://discord.gg/langchain
- LangChain GitHub Discussions

---

## Decision Framework

**When to use what:**

| Need | Tool | Why |
|------|------|-----|
| Single LLM call | LangChain LCEL | Simple, traceable |
| Multi-turn conversation | ConversationMemory | Built-in context management |
| Structured output | Pydantic + OutputParser | Type-safe, validated |
| Complex workflows | LangGraph | State management, routing |
| Debugging | LangSmith | Observability, prompt iteration |
| Multiple agents | LangGraph nodes | Clean separation, coordinated |

---

## Success Metrics Per Phase

**Phase A:**
- ✅ 5-question interview completes without errors
- ✅ LangSmith shows all LLM calls with <2s avg latency
- ✅ Memory summary is coherent after 5 Q&As
- ✅ Can load previous session and continue

**Phase B:**
- ✅ Voice input >90% transcription accuracy
- ✅ LangSmith shows STT runs with confidence >0.85
- ✅ No audio device errors on target platform

**Phase C:**
- ✅ Full voice interview feels smooth (no awkward pauses)
- ✅ TTS quality is understandable (even if robotic)
- ✅ LangSmith trace shows complete voice loop <5s per turn

**Phase D:**
- ✅ LangGraph executes 5 iterations without errors
- ✅ Feedback quality is helpful (user testing confirms)
- ✅ Resume parser works with 80%+ of test resumes
- ✅ LangSmith graph view is readable and useful

---

## Risk Mitigation Strategies

### LangChain Version Compatibility
- **Risk**: Frequent breaking changes in LangChain ecosystem
- **Solution**: Pin exact versions in requirements.txt, test before upgrading

### ConversationSummaryMemory Token Usage
- **Risk**: Summarization adds LLM calls (costs/latency)
- **Solution**: Monitor in LangSmith, tune summary frequency

### LangGraph State Complexity
- **Risk**: Over-engineering state schema leads to bugs
- **Solution**: Keep state minimal, use TypedDict, validate with tests

### LangSmith Quota Limits
- **Risk**: Free tier has trace limits
- **Solution**: Make LangSmith optional, works without it

### Pydantic Parsing Failures
- **Risk**: LLM doesn't return valid JSON for output parsers
- **Solution**: Use OutputFixingParser with retry, fallback to unstructured

---

## Immediate Next Steps

1. **Today**: Set up environment
   - Install Ollama, test it
   - Create LangSmith account
   - Set up project structure

2. **Day 2-3**: Test foundations
   - Run test_langchain.py
   - Verify LangSmith tracing works
   - Test ConversationSummaryMemory

3. **Week 1**: Build Phase A
   - Implement base agent with LangChain
   - Create simple prompt templates
   - Test full Q&A loop
   - Verify session persistence

4. **Week 2**: Polish Phase A
   - Refine prompts using LangSmith
   - Add error handling
   - Test edge cases
   - Ship Phase A!

---

**The plan is solid. The tools are powerful. Start with Phase A and build from there. Good luck!** 🚀
