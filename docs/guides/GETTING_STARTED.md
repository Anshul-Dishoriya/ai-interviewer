# Getting Started Guide

Complete setup instructions for the Interview Prep Assistant.

---

## Prerequisites

### Required
- **Python 3.10+** (Python 3.11 recommended)
- **Ollama** (for local LLM)
- **Git** (for cloning repo)
- **Microphone** (Phase B+)
- **Speakers** (Phase C+)

### Optional
- **LangSmith account** (for observability)
- **VSCode / Cursor** (recommended IDE)

---

## Step-by-Step Setup

### 1. Install Ollama

```bash
# Download from https://ollama.com
# Or use package manager:

# macOS
brew install ollama

# Linux
curl -fsSL https://ollama.com/install.sh | sh

# Windows
# Download installer from https://ollama.com/download/windows
```

**Test Ollama**:
```bash
ollama serve
# In another terminal:
ollama pull llama3.2:3b
ollama run llama3.2:3b "Hello, test message"
```

### 2. Clone & Setup Project

```bash
# Clone repository
git clone <your-repo-url>
cd interview-prep-assistant

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # Linux/macOS
# OR
venv\Scripts\activate     # Windows

# Upgrade pip
pip install --upgrade pip
```

### 3. Install Python Dependencies

```bash
# Phase A (Text-only)
pip install -r requirements.txt
```

**For Phase B+ (Voice), install system dependencies first**:

```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install portaudio19-dev ffmpeg

# macOS
brew install portaudio ffmpeg

# Windows
# Download ffmpeg from https://ffmpeg.org/download.html
# Add to PATH
```

Then install Python packages:
```bash
pip install openai-whisper pyaudio soundfile pyttsx3
```

### 4. Configure Environment

```bash
# Create .env file
cp .env.example .env

# Edit .env
nano .env  # or use your preferred editor
```

**Minimal .env** (Phase A):
```bash
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b
```

**With LangSmith** (recommended):
```bash
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b

# LangSmith (get API key from https://smith.langchain.com)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=ls__your_key_here
LANGCHAIN_PROJECT=interview-prep-mvp
```

### 5. Create Data Directories

```bash
mkdir -p data/{sessions,audio,resumes,logs}
```

### 6. Test Installation

```python
# test_setup.py
from langchain_community.chat_models import ChatOllama
from langchain.schema import HumanMessage
from dotenv import load_dotenv
import os

load_dotenv()

# Test Ollama
print("Testing Ollama...")
llm = ChatOllama(model="llama3.2:3b", temperature=0.7)
response = llm.invoke([HumanMessage(content="Say hello!")])
print(f"✅ Ollama: {response.content}")

# Test LangSmith
if os.getenv("LANGCHAIN_API_KEY"):
    print("✅ LangSmith: Configured")
else:
    print("⚠️  LangSmith: Not configured (optional)")

print("\n✅ Setup complete!")
```

Run it:
```bash
python test_setup.py
```

---

## Running the Application

### Phase A (Text-Only)

```bash
# Make sure Ollama is running
ollama serve  # In separate terminal

# Run the app
python main.py
```

**Expected output**:
```
Interview Prep Assistant v0.1
┌────────────────────────────────────┐
│ [1] Start New Interview            │
│ [2] Load Previous Session          │
│ [3] Exit                           │
└────────────────────────────────────┘
Select an option:
```

### Phase B+ (With Voice)

```bash
# Download Whisper model (first time only)
python -c "import whisper; whisper.load_model('base')"

# Run with voice support
python main.py
```

---

## Verification Checklist

### Phase A
- [ ] Ollama responds to test message
- [ ] Python 3.10+ installed
- [ ] Virtual environment activated
- [ ] Dependencies installed
- [ ] .env file configured
- [ ] data/ directories created
- [ ] test_setup.py runs successfully
- [ ] main.py starts without errors

### Phase B (Additional)
- [ ] portaudio installed
- [ ] ffmpeg installed
- [ ] Whisper model downloaded
- [ ] Microphone detected
- [ ] Can record audio

### Phase C (Additional)
- [ ] pyttsx3 installed
- [ ] Speakers/headphones working
- [ ] TTS voice works

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'langchain'"
**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### "Connection refused" when running main.py
**Solution**: Start Ollama
```bash
ollama serve
```

### "Model 'llama3.2:3b' not found"
**Solution**: Pull the model
```bash
ollama pull llama3.2:3b
```

### Audio issues (Phase B+)
**Solution**: See [TROUBLESHOOTING.md](TROUBLESHOOTING.md#audio-issues)

---

## Next Steps

1. ✅ Complete setup (this guide)
2. 📖 Read [Phase A documentation](../phases/PHASE_A.md)
3. 🏗️ Implement Phase A files
4. 🧪 Test with [TESTING_GUIDE.md](TESTING_GUIDE.md)
5. 📊 Track progress in [PROGRESS.md](../../PROGRESS.md)

---

## Quick Reference Commands

```bash
# Activate venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Start Ollama
ollama serve

# Run app
python main.py

# Run tests (when available)
pytest tests/

# Update dependencies
pip install --upgrade -r requirements.txt
```

---

## Related Documentation

- [Troubleshooting Guide](TROUBLESHOOTING.md)
- [Testing Guide](TESTING_GUIDE.md)
- [Phase A Details](../phases/PHASE_A.md)
- [Progress Tracker](../../PROGRESS.md)
