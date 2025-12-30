# Troubleshooting Guide

Common issues and solutions for the Interview Prep Assistant.

---

## Ollama Issues

### "Connection refused" / "Cannot connect to Ollama"

**Symptoms**: Error when starting interview
**Cause**: Ollama server not running

**Solution**:
```bash
# Start Ollama server
ollama serve

# In another terminal, test:
ollama list  # Should show models
ollama run llama3.2:3b "test"
```

### "Model not found"

**Symptoms**: Error: "model 'llama3.2:3b' not found"

**Solution**:
```bash
# Pull the model
ollama pull llama3.2:3b

# Verify
ollama list
```

### Slow LLM responses

**Cause**: Model too large for hardware

**Solution**:
```bash
# Try smaller model
ollama pull llama3.2:1b

# Update .env
OLLAMA_MODEL=llama3.2:1b
```

---

## LangChain Issues

### "ModuleNotFoundError: No module named 'langchain'"

**Solution**:
```bash
# Ensure venv activated
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### LangSmith not tracing

**Symptoms**: No traces in LangSmith dashboard

**Check**:
```bash
# Verify env vars set
echo $LANGCHAIN_API_KEY
echo $LANGCHAIN_TRACING_V2

# Should output your key and "true"
```

**Solution**:
```bash
# Set in .env
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=ls__your_actual_key

# Reload
source .env  # Or restart terminal
```

### Memory not summarizing

**Symptoms**: memory_summary is null in JSON

**Cause**: Not enough messages yet (needs 4-5)

**Solution**: Answer more questions or lower summarization threshold in code

---

## Audio Issues (Phase B+)

### "No module named 'pyaudio'"

**Solution**:
```bash
# Install system dependencies first
# Ubuntu/Debian:
sudo apt-get install portaudio19-dev

# macOS:
brew install portaudio

# Then install Python package:
pip install pyaudio
```

### Microphone not detected

**Test**:
```python
import pyaudio
p = pyaudio.PyAudio()
for i in range(p.get_device_count()):
    info = p.get_device_info_by_index(i)
    if info['maxInputChannels'] > 0:
        print(f"[{i}] {info['name']}")
```

**Solution**:
- Grant microphone permissions (System Preferences on macOS)
- Check audio device is connected
- Try different USB port

### Whisper transcription fails

**Error**: "RuntimeError: Failed to load model"

**Solution**:
```bash
# Download model explicitly
python -c "import whisper; whisper.load_model('base')"

# Try smaller model if memory issue
python -c "import whisper; whisper.load_model('tiny')"
```

### Poor transcription quality

**Symptoms**: Accuracy <80%

**Solutions**:
1. **Use larger model**:
   ```python
   # In whisper_stt.py, change:
   model = whisper.load_model("small")  # or "medium"
   ```

2. **Improve audio quality**:
   - Use external microphone
   - Reduce background noise
   - Speak clearly and closer to mic

3. **Adjust Whisper settings**:
   ```python
   result = model.transcribe(
       audio_path,
       language="en",  # Specify language
       initial_prompt="Technical interview about Python"  # Context
   )
   ```

### Audio files not saving

**Check**:
```bash
ls -la data/audio/
# Should show .wav files
```

**Solution**:
```bash
# Ensure directory exists
mkdir -p data/audio

# Check permissions
chmod 755 data/audio
```

---

## TTS Issues (Phase C+)

### "No module named 'pyttsx3'"

**Solution**:
```bash
pip install pyttsx3
```

### TTS not speaking

**Test**:
```python
import pyttsx3
engine = pyttsx3.init()
engine.say("Test")
engine.runAndWait()
```

**If fails**:
- **macOS**: Ensure System Integrity Protection allows pyttsx3
- **Linux**: Install espeak: `sudo apt-get install espeak`
- **Windows**: Should work out of the box

### Voice sounds robotic/unclear

**Solution**: Adjust TTS settings
```python
# In config/settings.py or tts_engine.py
engine.setProperty('rate', 150)     # Speed (lower = slower)
engine.setProperty('volume', 0.9)   # Volume (0.0 to 1.0)

# Try different voice
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Try different index
```

---

## Resume Parsing Issues (Phase D)

### PDF parsing fails

**Error**: "Cannot extract text from PDF"

**Solutions**:
1. **Check PDF is text-based** (not scanned image):
   ```bash
   pdftotext test_resume.pdf -
   # If empty, PDF is image-based
   ```

2. **Use both parsers**:
   ```python
   # Try pdfplumber first, fall back to pypdf2
   try:
       text = extract_with_pdfplumber(pdf_path)
   except:
       text = extract_with_pypdf2(pdf_path)
   ```

### Resume sections not detected

**Cause**: Non-standard resume format

**Solution**: Improve regex patterns
```python
# In resume_parser.py, add more patterns:
SECTION_PATTERNS = {
    "experience": [
        r"work\s+experience",
        r"professional\s+experience",
        r"employment\s+history",
        r"experience"  # More general
    ],
    # ... add more
}
```

---

## LangGraph Issues (Phase D)

### "Graph execution failed"

**Debug**:
```python
# Add debug logging
import logging
logging.basicConfig(level=logging.DEBUG)

# Run graph
result = graph.invoke(initial_state)
```

**Check**:
- State schema matches TypedDict
- All nodes return valid state
- Edges are properly defined

### State not persisting

**Solution**: Save state explicitly
```python
# After graph.invoke()
session_model.graph_state = result
session_manager.save(session_model)
```

---

## Performance Issues

### Slow question generation

**Symptoms**: >5s per question

**Solutions**:
1. **Use smaller model**:
   ```bash
   ollama pull llama3.2:1b
   ```

2. **Reduce context**:
   ```python
   # Use BufferWindowMemory instead of SummaryMemory
   from langchain.memory import ConversationBufferWindowMemory
   memory = ConversationBufferWindowMemory(k=3)  # Keep last 3 messages
   ```

### High memory usage

**Solution**: Unload unused models
```bash
# Check Ollama models loaded
ollama ps

# Unload if needed
ollama stop llama3.2:3b
```

---

## Session Save/Load Issues

### Sessions not saving

**Check**:
```bash
ls -la data/sessions/
# Should show JSON files
```

**Solution**:
```bash
mkdir -p data/sessions
chmod 755 data/sessions
```

### JSON parsing error

**Error**: "JSONDecodeError"

**Cause**: Corrupted JSON

**Solution**:
```bash
# Validate JSON
python -m json.tool data/sessions/session_XXX.json

# If corrupted, restore from backup or delete
rm data/sessions/session_XXX.json
```

---

## Environment Issues

### ".env file not found"

**Solution**:
```bash
cp .env.example .env
# Edit .env with your values
```

### Virtual environment not activated

**Symptoms**: "Command not found" or wrong Python version

**Solution**:
```bash
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

# Verify
which python  # Should show venv path
```

---

## Getting Help

If issue persists:

1. **Check logs**: `data/logs/app.log` (if logging implemented)
2. **Enable debug mode**: Set `DEBUG=true` in .env
3. **Check LangSmith**: Review traces for errors
4. **Search issues**: [GitHub Issues](https://github.com/your-repo/issues)
5. **Create issue**: Include:
   - Phase you're on
   - Error message
   - Steps to reproduce
   - System info (OS, Python version)

---

## Related Documentation

- [Getting Started](GETTING_STARTED.md)
- [Testing Guide](TESTING_GUIDE.md)
- [Phase Docs](../phases/)
