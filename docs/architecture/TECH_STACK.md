# Technology Stack Details

---

## LangChain Ecosystem

### LangChain Core (0.1.20)
**Purpose**: LLM abstraction and workflow management

**Key Components Used**:
- `ChatOllama`: Ollama integration for local LLM inference
- `ConversationSummaryMemory`: Auto-summarizing conversation context
- `ChatPromptTemplate`: Structured prompt engineering
- `PydanticOutputParser`: Structured output validation (Phase D)

### LangGraph (0.0.40) - Phase D Only
**Purpose**: Multi-agent state machine orchestration

**Usage**:
- Define interview flow as a graph
- Manage state transitions between nodes
- Handle conditional routing (loop vs end)

### LangSmith
**Purpose**: Observability and debugging

**Features**:
- Trace all LLM calls
- Monitor latency and token usage
- Debug prompt quality
- Compare runs

---

## LLM & Voice

### Ollama
**Model**: llama3.2:3b (default, configurable)
**Why**: Free, local, private, good quality for interviews

**Alternatives**:
- llama3.2:1b (faster, lower quality)
- llama3.1:8b (slower, higher quality)
- mistral:7b (alternative model)

### Whisper (base model)
**Why**: Best open-source STT, good accuracy, runs locally

**Model Sizes**:
- tiny (39MB) - fastest, lowest accuracy
- **base (74MB)** - balanced (default)
- small (244MB) - better accuracy
- medium (769MB) - high accuracy
- large (1550MB) - best accuracy

### pyttsx3
**Why**: Simple, cross-platform, offline TTS

**Alternatives Considered**:
- Coqui TTS (better quality, complex setup)
- Google Cloud TTS (requires API, costs money)

---

## Data & Validation

### Pydantic (2.7.1)
**Purpose**: Data validation and structured outputs

**Models**:
- `SessionModel`: Session data structure
- `FeedbackModel`: Feedback structure (Phase D)
- `ResumeDataModel`: Resume data (Phase D)

### Python-dotenv
**Purpose**: Environment variable management

### Click + Rich
**CLI Framework**: User interface
- Click: Command structure
- Rich: Beautiful formatting

---

## Dependencies Summary

See `requirements.txt` for exact versions.

**Full Stack**:
```
# Core Framework
langchain==0.1.20
langchain-community==0.0.38
langchain-core==0.1.52
langgraph==0.0.40          # Phase D only
langsmith==0.1.55          # Optional

# LLM & Voice
ollama==0.1.6
openai-whisper==20231117   # Phase B+
pyttsx3==2.90              # Phase C+
pyaudio==0.2.14            # Phase B+
soundfile==0.12.1          # Phase B+

# Document Processing
pypdf2==3.0.1              # Phase D
pdfplumber==0.10.3         # Phase D

# Data & Utils
python-dotenv==1.0.0
pydantic==2.7.1
pydantic-settings==2.2.1
click==8.1.7
rich==13.7.1
```

---

## System Dependencies

### Audio (Phase B+)
```bash
# Ubuntu/Debian
sudo apt-get install portaudio19-dev ffmpeg

# macOS
brew install portaudio ffmpeg

# Windows
# Download ffmpeg from https://ffmpeg.org/
```

### Python
**Required**: Python 3.10+
**Recommended**: Python 3.11

---

## Development Tools

### Recommended
- **VS Code / Cursor**: IDE with Claude integration
- **Ollama Desktop**: Easy model management
- **LangSmith Web**: Trace visualization
- **pytest**: Testing (future)

---

## Related Documentation

- [Architecture Overview](OVERVIEW.md)
- [Data Models](DATA_MODELS.md)
