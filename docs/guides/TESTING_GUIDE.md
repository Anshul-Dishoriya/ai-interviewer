# Testing Guide

How to test each phase of the Interview Prep Assistant.

---

## Testing Philosophy

- **Manual testing first**: Each phase needs hands-on verification
- **Automated tests later**: Add unit/integration tests as project matures
- **Success criteria driven**: Use phase success criteria as test cases

---

## Phase A Testing

### Quick Smoke Test

```bash
python main.py
# [1] Start New Interview
# Answer 5 questions
# Check data/sessions/ for JSON file
```

### Comprehensive Test Suite

**Test 1: Basic Interview Flow**
```bash
1. Start main.py
2. Select [1] Start New Interview
3. Answer all 5 questions with text
4. Verify session saved to data/sessions/
5. Check JSON structure is valid
```

**Expected JSON**:
```json
{
  "session_id": "session_...",
  "agent_type": "general_technical",
  "conversations": [
    {
      "question_number": 1,
      "question": "...",
      "user_answer": "..."
    }
  ]
}
```

**Test 2: LangSmith Integration**
```bash
# With LANGCHAIN_API_KEY set
1. Run interview
2. Go to https://smith.langchain.com
3. Find your project
4. Verify trace shows:
   - Question generation calls
   - Memory summarization calls
```

**Test 3: Session Load/Resume**
```bash
1. Complete an interview
2. Exit and restart main.py
3. Select [2] Load Previous Session
4. Verify conversation history displays
```

**Test 4: Works Without LangSmith**
```bash
# Unset LANGCHAIN_API_KEY
unset LANGCHAIN_API_KEY
python main.py
# Should work without errors
```

**Test 5: Memory Summarization**
```bash
# Modify to ask 8 questions instead of 5
# Verify memory_summary field in JSON
# Check LangSmith for summarization calls
```

---

## Phase B Testing

### Audio Setup Verification

```bash
# Test microphone
python -c "
import pyaudio
p = pyaudio.PyAudio()
print('Microphone devices:')
for i in range(p.get_device_count()):
    info = p.get_device_info_by_index(i)
    if info['maxInputChannels'] > 0:
        print(f'  [{i}] {info[\"name\"]}')
"
```

### Whisper Test

```bash
# Test Whisper separately
python -c "
import whisper
model = whisper.load_model('base')
# Record 5-second audio as test.wav
result = model.transcribe('test.wav')
print('Transcription:', result['text'])
print('Confidence:', result.get('confidence', 'N/A'))
"
```

### Voice Integration Tests

**Test 1: Voice Input**
```bash
1. Start interview
2. Select [V] for voice input
3. Speak a clear answer
4. Verify transcription accuracy >90%
5. Check audio file saved in data/audio/
```

**Test 2: Mixed Input**
```bash
1. Q1: Type answer
2. Q2: Speak answer
3. Q3: Type answer
4. Verify both modes work
5. Check JSON has correct input_mode
```

**Test 3: Re-record**
```bash
1. Speak answer with intentional error
2. Select [N] to re-record
3. Speak again
4. Verify new transcription used
```

**Test 4: LangSmith Voice Tracing**
```bash
1. Run voice interview with LangSmith
2. Check dashboard for:
   - Transcription runs
   - Confidence scores
   - Audio file paths
```

---

## Phase C Testing

### TTS Setup Verification

```bash
# Test pyttsx3
python -c "
import pyttsx3
engine = pyttsx3.init()
engine.say('Testing text to speech')
engine.runAndWait()
print('✅ TTS working')
"
```

### Voice Loop Tests

**Test 1: Full Voice Mode**
```bash
1. Toggle voice mode ON
2. Run interview
3. Verify:
   - Agent speaks questions
   - No timing overlap
   - Can record answers
4. Check TTS settings in JSON
```

**Test 2: Voice Toggle**
```bash
1. Start with voice OFF
2. Toggle to ON mid-menu
3. Verify setting persists
```

**Test 3: Voice Failure Fallback**
```bash
# Kill pyttsx3 or cause TTS error
# Verify app continues with text only
```

---

## Phase D Testing

### Resume Parsing Test

```bash
# Test with sample PDFs
python -c "
from services.resume_parser import ResumeParser
parser = ResumeParser()
data = parser.parse('test_resume.pdf')
print('Projects:', len(data.projects))
print('Skills:', data.skills.languages)
"
```

### LangGraph State Machine Test

```python
# test_graph.py
from core.graph_builder import build_interview_graph

graph = build_interview_graph()
initial_state = {
    "messages": [],
    "questions_asked": 0,
    "agent_type": "behavioral"
}

result = graph.invoke(initial_state)
print("Final state:", result)
```

### Multi-Agent Tests

**Test 1: Behavioral Agent**
```bash
1. Select [2] Behavioral
2. Answer with STAR format
3. Verify feedback mentions:
   - Situation
   - Task
   - Action
   - Result
```

**Test 2: Resume Agent**
```bash
1. Select [3] Resume-based
2. Upload resume PDF
3. Verify questions match resume content
4. Check resume_data in JSON
```

**Test 3: Feedback Quality**
```bash
1. Give partial answer (missing result)
2. Verify feedback identifies gap
3. Give complete answer
4. Verify feedback is positive
```

**Test 4: LangGraph Trace**
```bash
1. Run Phase D interview with LangSmith
2. Check graph visualization shows:
   - All nodes executed
   - Proper state transitions
   - Loop count correct
```

---

## Regression Testing

After each phase, re-run tests from previous phases to ensure nothing broke.

### Phase B Regression (test Phase A)
```bash
# Verify text-only mode still works
python main.py
# [1] Start interview
# Type all answers (no voice)
# Verify works as in Phase A
```

### Phase C Regression (test A & B)
```bash
# Test A: Text only
# Test B: Voice input only (no TTS)
```

### Phase D Regression (test A, B, C)
```bash
# Test General Technical agent (Phase A foundation)
# Test with voice mode OFF
# Test with voice mode ON
```

---

## Performance Benchmarks

Track these metrics across phases:

| Metric | Target | How to Measure |
|--------|--------|----------------|
| LLM latency | <2s per call | LangSmith dashboard |
| Whisper transcription | <5s for 30s audio | Manual timing |
| TTS generation | <1s per question | Manual timing |
| Full Q&A cycle | <10s per turn | Manual timing |
| Session save | <100ms | Manual timing |
| Memory usage | <500MB | `top` / Task Manager |

---

## Automated Testing (Future)

**Unit Tests** (to be implemented):
```bash
pytest tests/test_agents.py
pytest tests/test_session_manager.py
pytest tests/test_resume_parser.py
```

**Integration Tests** (to be implemented):
```bash
pytest tests/integration/test_interview_flow.py
pytest tests/integration/test_voice_pipeline.py
```

---

## Related Documentation

- [Getting Started](GETTING_STARTED.md)
- [Troubleshooting](TROUBLESHOOTING.md)
- [Phase Docs](../phases/)
- [Progress Tracker](../../PROGRESS.md)
