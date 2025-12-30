# System Architecture Overview

**Last Updated**: 2025-12-27

---

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    CLI Interface                        │
│                    (main.py + Click)                    │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│              Interview Orchestrator                     │
│        (LangGraph State Machine - Phase D)              │
│                                                          │
│  ┌────────────┐  ┌────────────┐  ┌─────────────┐      │
│  │  Session   │  │  Voice     │  │  Agent      │      │
│  │  Manager   │  │  Manager   │  │  Router     │      │
│  └────────────┘  └────────────┘  └─────────────┘      │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│               Specialized Agents                        │
│  ┌──────────┐  ┌──────────┐  ┌──────────────────┐     │
│  │ General  │  │Behavioral│  │    Resume        │     │
│  │Technical │  │  (STAR)  │  │  (PDF-driven)    │     │
│  └──────────┘  └──────────┘  └──────────────────┘     │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│                 Shared Services                         │
│                                                          │
│  ┌──────────────────┐  ┌───────────────────────┐       │
│  │ LangChain        │  │ Voice Services        │       │
│  │ - ChatOllama     │  │ - Whisper STT         │       │
│  │ - Memory         │  │ - pyttsx3 TTS         │       │
│  │ - Prompts        │  │ - Audio Recorder      │       │
│  │ - Output Parsers │  └───────────────────────┘       │
│  └──────────────────┘                                   │
│                                                          │
│  ┌──────────────────┐  ┌───────────────────────┐       │
│  │ Analysis         │  │ Resume Parser         │       │
│  │ - Answer Scoring │  │ - PDF Text Extraction │       │
│  │ - Feedback Gen   │  │ - Section Parsing     │       │
│  └──────────────────┘  └───────────────────────┘       │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│              External Dependencies                      │
│                                                          │
│  ┌─────────┐  ┌──────────┐  ┌────────────────────┐    │
│  │ Ollama  │  │LangSmith │  │  Local File System │    │
│  │ (LLM)   │  │(Optional)│  │  (Sessions, Audio) │    │
│  └─────────┘  └──────────┘  └────────────────────┘    │
└─────────────────────────────────────────────────────────┘
```

---

## Component Responsibilities

### CLI Interface (`main.py`)
- Entry point for user interaction
- Display menus, questions, feedback
- Handle user input (text, voice toggle, file paths)
- Minimal business logic (delegate to core/)

### Interview Orchestrator (`core/`)
**Phase A-C**: Simple coordination
**Phase D**: LangGraph state machine

Responsibilities:
- Manage interview flow (question → answer → feedback loop)
- Route between agents (Phase D)
- Coordinate voice interaction (Phase C)
- Handle session lifecycle (start, save, resume)

### Specialized Agents (`agents/`)
Each agent inherits from `BaseAgent` and implements:
- `generate_question()`: Create interview questions
- `get_system_prompt()`: Return agent-specific prompt template
- Agent-specific logic (e.g., STAR validation for Behavioral)

### Shared Services (`services/`)
**LLM Client**: Abstracted via LangChain ChatOllama
**Voice Services** (Phase B, C):
  - Whisper STT: Audio → Text
  - pyttsx3 TTS: Text → Audio
  - Audio Recorder: Capture microphone input

**Analysis** (Phase D):
  - Answer Analyzer: Score answers 1-5
  - Feedback Generator: Create structured feedback

**Resume Parser** (Phase D):
  - Extract text from PDF
  - Parse sections (projects, skills, experience)

### Data Persistence
- **Sessions**: JSON files in `data/sessions/`
- **Audio**: WAV files in `data/audio/`
- **Resumes**: PDF files in `data/resumes/`
- **Logs**: Application logs in `data/logs/`

---

## Data Flow

### Question Generation Flow

```
1. User selects "Start Interview"
2. Orchestrator → Agent.generate_question()
3. Agent → LangChain ChatOllama
   - Input: PromptTemplate + ConversationSummaryMemory
   - Output: Question text
4. (Phase C) Question → TTS → Speak aloud
5. Display question in CLI
```

### Answer Processing Flow

```
1. User answers (text or voice)
2. (Phase B) If voice: Audio → Whisper → Text
3. Text answer → ConversationSummaryMemory
4. (Phase D) Answer → Analyzer → Score + Analysis
5. (Phase D) Analysis → Feedback Generator → Structured Feedback
6. Display feedback in CLI
7. (Phase C) Feedback → TTS → Speak aloud
8. Save to session JSON
```

### Session Persistence Flow

```
1. Interview completes (5 questions answered)
2. SessionModel (Pydantic) populated
3. Serialize to JSON
4. Write to data/sessions/session_<timestamp>.json
5. (Phase B+) Audio files already saved during interview
6. Return to main menu
```

---

## LangChain Integration Points

### Phase A-C: Basic LangChain

```python
# LLM
llm = ChatOllama(model="llama3.2:3b")

# Memory
memory = ConversationSummaryMemory(llm=llm)

# Prompts
prompt = ChatPromptTemplate.from_messages([...])

# Chain
chain = prompt | llm
response = chain.invoke({"input": "..."})
```

### Phase D: LangGraph State Machine

```python
from langgraph.graph import StateGraph

# Define state
class InterviewState(TypedDict):
    messages: list
    questions_asked: int
    current_feedback: dict
    ...

# Build graph
workflow = StateGraph(InterviewState)
workflow.add_node("generate_question", ...)
workflow.add_node("analyze_answer", ...)
workflow.add_edge("generate_question", "analyze_answer")
...
graph = workflow.compile()

# Execute
result = graph.invoke(initial_state)
```

---

## LangSmith Observability

**Traced Operations**:
- LLM calls (question generation, analysis, feedback)
- Memory summarization
- Whisper transcriptions (Phase B)
- TTS operations (Phase C)
- Full LangGraph execution (Phase D)

**Dashboard View**:
```
Run: session_1735228800
├── Question Gen (200ms, 150 tokens)
├── TTS Speak (500ms)
├── STT Transcribe (2.1s, confidence: 0.94)
├── Answer Analysis (300ms, 180 tokens)
├── Feedback Gen (250ms, 120 tokens)
└── Memory Update (150ms, 100 tokens)

Total: 3.5s, 550 tokens
```

---

## Scalability & Future Considerations

### Current Limitations (MVP)
- Single-user (no concurrent sessions)
- Local-only (no cloud deployment)
- File-based storage (no database)
- Limited to 5 questions per session
- No historical analytics

### Future Enhancements
- **Multi-user**: Add authentication, user profiles
- **Database**: PostgreSQL for sessions, analytics
- **API**: LangServe for REST API
- **Web UI**: React frontend
- **Analytics**: Track improvement over time
- **Advanced Agents**: DSA (code execution), System Design (diagrams)

---

## Security & Privacy

### Data Handling
- **Local-first**: All LLM inference via Ollama (no cloud API calls)
- **Audio Storage**: WAV files stored locally
- **Resume Data**: PDFs stored locally, parsed text in JSON
- **No External Services**: Except optional LangSmith (for dev only)

### Environment Variables
Sensitive data in `.env` (never committed):
- `LANGCHAIN_API_KEY` (LangSmith, optional)
- Any future API keys

---

## Error Handling Strategy

### Graceful Degradation
- **LangSmith unavailable**: Continue without tracing
- **Whisper fails**: Fallback to text input
- **TTS fails**: Display text only
- **Resume parse fails**: Ask user to manually input info
- **LLM timeout**: Retry once, then show error

### User Experience
- Never crash the CLI
- Show clear error messages
- Offer alternatives (e.g., "Voice failed, switch to text?")
- Save progress before exiting

---

## Testing Strategy

### Unit Tests
- Agent question generation
- Session save/load
- Resume parsing
- Feedback generation

### Integration Tests
- End-to-end interview flow
- Voice pipeline (STT → TTS)
- LangGraph state machine
- Session persistence

### Manual Testing
- See [PROGRESS.md](../../PROGRESS.md) for per-phase success criteria
- Test with real Ollama/Whisper/LangSmith
- Test on target platforms (Linux, macOS)

---

## Related Documentation

- **Tech Stack Details**: [TECH_STACK.md](TECH_STACK.md)
- **Data Models**: [DATA_MODELS.md](DATA_MODELS.md)
- **Phase Plans**: [../phases/](../phases/)
- **Getting Started**: [../guides/GETTING_STARTED.md](../guides/GETTING_STARTED.md)
