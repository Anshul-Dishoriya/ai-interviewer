# 🎤 Interview Prep Assistant

An AI-powered interview preparation system with **voice interaction**, **specialized agents**, and **real-time feedback** — built with LangChain, LangGraph, and local LLMs.

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-0.1.20-green.svg)](https://python.langchain.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🌟 Features

- **🎙️ Voice-First Interface**: Speak your answers, hear questions (Whisper + pyttsx3)
- **🤖 Multiple AI Agents**: General Technical, Behavioral (STAR), Resume-based
- **📊 Real-Time Feedback**: Actionable suggestions with scoring
- **🔒 Local & Private**: Ollama for LLM, Whisper for STT — all runs locally
- **📈 Full Observability**: LangSmith integration for debugging and optimization
- **💾 Session Management**: Save, resume, and review past interviews

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.10+**
- **Ollama** (for local LLM)
- **System audio** (microphone + speakers for voice mode)

### Installation

```bash
# 1. Clone and navigate
git clone <your-repo-url>
cd interview-prep-assistant

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Install system dependencies (for audio)
# Ubuntu/Debian:
sudo apt-get install portaudio19-dev ffmpeg

# macOS:
brew install portaudio ffmpeg

# 5. Install and start Ollama
# Download from: https://ollama.com
ollama pull llama3.2:3b
ollama serve

# 6. Configure environment (optional)
cp .env.example .env
# Edit .env with your LangSmith API key (optional)

# 7. Run the application
python main.py
```

---

## 📖 Documentation

### Quick Links

| Document | Description |
|----------|-------------|
| [PROGRESS.md](PROGRESS.md) | ✅ Track which phase you're on |
| [MVP_EXECUTION_PLAN.md](MVP_EXECUTION_PLAN.md) | 📋 Complete development roadmap |
| [.claude/claude.md](.claude/claude.md) | 🤖 Context for Claude Code |

### Detailed Documentation

- **Phases**:
  - [Phase A: Text-Only Foundation](docs/phases/PHASE_A.md) ⬅️ **Start here!**
  - [Phase B: Speech Input](docs/phases/PHASE_B.md)
  - [Phase C: Speech Output](docs/phases/PHASE_C.md)
  - [Phase D: Multi-Agent + Feedback](docs/phases/PHASE_D.md)

- **Architecture**:
  - [System Overview](docs/architecture/OVERVIEW.md)
  - [Tech Stack Details](docs/architecture/TECH_STACK.md)
  - [Data Models](docs/architecture/DATA_MODELS.md)

- **Guides**:
  - [Getting Started](docs/guides/GETTING_STARTED.md)
  - [Testing Guide](docs/guides/TESTING_GUIDE.md)
  - [Troubleshooting](docs/guides/TROUBLESHOOTING.md)

---

## 🏗️ Tech Stack

### Core Framework
- **LangChain** (0.1.20) - LLM abstraction, prompts, memory
- **LangGraph** (0.0.40) - Multi-agent orchestration
- **LangSmith** - Observability & tracing

### LLM & Voice
- **Ollama** (llama3.2:3b) - Local LLM inference
- **Whisper** (base) - Speech-to-text
- **pyttsx3** - Text-to-speech

### Data & CLI
- **Pydantic** - Data validation
- **Click + Rich** - Beautiful CLI

---

## 🎯 Development Phases

This project follows a **safe, iterative MVP strategy**:

| Phase | Focus | Duration | Status |
|-------|-------|----------|--------|
| **Phase A** | Text-only foundation with LangChain | 2-3 weeks | 🔜 Not Started |
| **Phase B** | Add speech input (Whisper STT) | 1-2 weeks | ⏸️ Blocked |
| **Phase C** | Add speech output (TTS) | 1-2 weeks | ⏸️ Blocked |
| **Phase D** | Multi-agent + feedback system | Flexible | ⏸️ Blocked |

**See [PROGRESS.md](PROGRESS.md) for detailed tracking.**

---

## 📁 Project Structure

```
interview-prep-assistant/
├── main.py                     # CLI entry point
├── config/                     # Configuration & prompts
├── core/                       # Session management, orchestration
├── agents/                     # Specialized interview agents
├── services/                   # LLM, voice, resume parsing
├── models/                     # Pydantic data models
├── utils/                      # Helpers & utilities
├── data/                       # Sessions, audio, resumes
└── docs/                       # Documentation
    ├── phases/                 # Phase-specific docs
    ├── architecture/           # System design
    └── guides/                 # How-to guides
```

---

## 🧪 Testing

### Run Your First Interview (Phase A)

```bash
# Make sure Ollama is running
ollama serve

# Start the app
python main.py

# Select: [1] Start New Interview
# Answer 5 technical questions via text
# Session auto-saves to data/sessions/
```

### With LangSmith Tracing (Optional)

```bash
# Set environment variables
export LANGCHAIN_TRACING_V2=true
export LANGCHAIN_API_KEY=ls__your_key_here
export LANGCHAIN_PROJECT=interview-prep-mvp

# Run - traces appear in LangSmith dashboard
python main.py
```

---

## 🎓 Learning Resources

### LangChain Ecosystem
- [LangChain Documentation](https://python.langchain.com/docs)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangSmith Documentation](https://docs.smith.langchain.com/)

### Project-Specific
- [MVP Execution Plan](MVP_EXECUTION_PLAN.md) - Comprehensive roadmap
- [Phase A Guide](docs/phases/PHASE_A.md) - Start here for implementation
- [Claude Context](.claude/claude.md) - Project conventions & patterns

---

## 🤝 Contributing

This is a **solo developer project** following an iterative MVP approach. If you're working on this:

1. **Read** [.claude/claude.md](.claude/claude.md) for coding conventions
2. **Check** [PROGRESS.md](PROGRESS.md) to see current phase
3. **Follow** the phase boundaries strictly (no feature leakage!)
4. **Test** each phase completely before moving forward

---

## 📝 License

MIT License - see [LICENSE](LICENSE) file for details

---

## 🙏 Acknowledgments

Built with:
- [LangChain](https://github.com/langchain-ai/langchain) - LLM framework
- [Ollama](https://ollama.com/) - Local LLM inference
- [Whisper](https://github.com/openai/whisper) - Speech recognition
- [LangSmith](https://smith.langchain.com/) - LLM observability

---

## 📞 Support

- **Issues**: Check [docs/guides/TROUBLESHOOTING.md](docs/guides/TROUBLESHOOTING.md)
- **Questions**: Review [MVP_EXECUTION_PLAN.md](MVP_EXECUTION_PLAN.md)
- **Progress**: Track in [PROGRESS.md](PROGRESS.md)

---

**Ready to start?** → Check [PROGRESS.md](PROGRESS.md) to see where you are, then dive into [Phase A](docs/phases/PHASE_A.md)! 🚀
