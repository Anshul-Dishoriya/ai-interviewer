# Phase A: Text-Only Foundation with LangChain

**Duration**: 2-3 weeks
**Status**: 🔜 Not Started
**Prerequisites**: None (first phase)
**Next Phase**: [Phase B - Speech Input](PHASE_B.md)

---

## 🎯 Goal of the Phase

Create a minimal working interview system using **LangChain** for LLM abstraction, prompt management, and conversation memory. Prove the core concept with proper observability via **LangSmith** (optional).

**Why it exists**: Validate the fundamental interaction loop with production-ready tools (LangChain) rather than custom code. Build on solid foundations from day one.

---

## 🧩 Features INCLUDED

- ✅ CLI entry point with basic menu
- ✅ **LangChain ChatOllama** integration (replaces raw HTTP client)
- ✅ **LangChain PromptTemplates** for agent system prompts
- ✅ **ConversationSummaryMemory** for context management (auto-summarizes old messages)
- ✅ **Output parsers** for structured agent responses
- ✅ **LangSmith tracing** (optional - via environment variable)
- ✅ One agent: General Technical Agent built with LangChain
- ✅ Text-based Q&A loop (5 questions per interview)
- ✅ Session persistence to JSON (with LangChain memory integration)
- ✅ List and load previous sessions

---

## 🚫 Features EXCLUDED

- ❌ Voice (STT, TTS, audio) → Phase B & C
- ❌ All other agents (DSA, Behavioral, System Design, Resume) → Phase D
- ❌ Resume parsing → Phase D
- ❌ Answer scoring/evaluation → Phase D
- ❌ Feedback generation → Phase D
- ❌ **LangGraph** (deferred to Phase D)
- ❌ Agent switching/routing → Phase D
- ❌ Rich UI formatting (keep it simple)
- ❌ Difficulty adaptation → Future

---

## 🗂 Files & Modules to Implement

**Minimal file structure (9 files only):**

```
interview-prep-assistant/
├── main.py                          # CLI entry (60-90 lines)
├── requirements.txt                 # Phase A dependencies
├── .env.example                     # LangSmith API key template
├── config/
│   ├── __init__.py                 # Empty (make it a package)
│   ├── settings.py                 # Ollama config + LangSmith settings
│   └── prompts.py                  # LangChain PromptTemplate definitions
├── core/
│   ├── __init__.py                 # Empty
│   └── session_manager.py          # Save/load with LangChain memory
├── agents/
│   ├── __init__.py                 # Empty
│   ├── base_agent.py               # Base class using LangChain
│   └── general_technical_agent.py  # LangChain-based agent
└── models/
    ├── __init__.py                 # Empty
    └── session.py                  # Session data class (Pydantic)
```

**Do NOT create yet:**
- ❌ `services/` directory (no voice, no resume parsing)
- ❌ `utils/` directory (keep simple for now)
- ❌ `core/orchestrator.py` (not needed with 1 agent)
- ❌ `core/graph_builder.py` (Phase D only)

---

## 🔄 User Flow

```
1. User runs: python main.py
   - LangSmith tracing initializes (if LANGCHAIN_API_KEY set)
   - Connects to Ollama via ChatOllama

2. CLI displays:
   ┌────────────────────────────────────┐
   │  Interview Prep Assistant v0.1     │
   ├────────────────────────────────────┤
   │  [1] Start New Interview           │
   │  [2] Load Previous Session         │
   │  [3] Exit                          │
   └────────────────────────────────────┘

   Select an option:

3. User selects [1] - Start New Interview

4. LangChain creates ConversationSummaryMemory

5. Agent uses PromptTemplate to generate first question:

   Question 1/5:
   "Hi! I'll ask you some technical questions. What's the difference
   between a list and a tuple in Python?"

   Your answer:

6. User types answer (press Enter when done)

7. Answer added to ConversationSummaryMemory

8. If conversation > 4 messages, LangChain auto-summarizes older context

9. Agent uses updated memory + PromptTemplate for next question:

   Question 2/5:
   "Good! Can you give an example of when you'd prefer a tuple over a list?"

   Your answer:

10. ... continues for 5 questions

11. Session saved to JSON:
    ✓ Session saved: data/sessions/session_1735228800.json

12. Return to main menu

13. If LangSmith enabled, view full trace at:
    https://smith.langchain.com/o/<your-org>/projects/interview-prep-mvp
```

### Loading a Previous Session

```
User selects [2] - Load Previous Session

Available sessions:
[1] session_1735228800.json - 2025-12-26 14:30 (5 questions, completed)
[2] session_1735142400.json - 2025-12-25 09:00 (3 questions, incomplete)

Select session: 1

--- Session Details ---
Date: 2025-12-26 14:30:00
Agent: General Technical
Status: Completed
Questions: 5

Memory Summary:
User demonstrated understanding of Python data structures, explaining
mutability differences and use cases for tuples vs lists...

--- Conversation History ---
Q1: What's the difference between a list and a tuple?
A1: A list is mutable and uses square brackets...

Q2: Can you give an example...
A2: I'd use a tuple for coordinate pairs...

[Continue with this session? Y/N]: N

[Returning to main menu...]
```

---

## 🧠 LLM Usage

### Per Turn

**Call 1**: Generate next question
- **Input**: PromptTemplate + ConversationSummaryMemory context
- **Output**: Next question text
- **Temperature**: 0.7 (creative but coherent)
- **Tracked in**: LangSmith (if enabled)

**Call 2** (automatic, every 4-5 messages): Summarize conversation
- **Input**: Recent conversation history
- **Output**: Summary of key points
- **Temperature**: 0.3 (consistent summarization)
- **Triggered by**: ConversationSummaryMemory automatically

### Total LLM Calls per Interview

- **5 question generation calls** (one per question)
- **~2 summarization calls** (triggered by memory)
- **Total: ~7 LLM calls** per 5-question interview

### LangSmith Tracking (if enabled)

Each LLM call is logged with:
- ✅ Full input (prompt + context)
- ✅ Full output (generated text)
- ✅ Latency metrics
- ✅ Token usage
- ✅ Cost estimation (if using paid API)
- ✅ Link to parent trace (for conversation flow)

---

## 📦 Data Persistence

### Session JSON Structure

```json
{
  "session_id": "session_1735228800",
  "created_at": "2025-12-26T14:30:00",
  "updated_at": "2025-12-26T14:45:00",
  "agent_type": "general_technical",
  "status": "completed",
  "total_questions": 5,
  "memory_summary": "User demonstrated understanding of Python data structures, explaining mutability differences and use cases for tuples vs lists. Showed knowledge of performance implications and appropriate usage patterns.",
  "conversations": [
    {
      "question_number": 1,
      "question": "What's the difference between a list and a tuple in Python?",
      "user_answer": "A list is mutable and uses square brackets, while a tuple is immutable and uses parentheses...",
      "timestamp": "2025-12-26T14:31:00"
    },
    {
      "question_number": 2,
      "question": "Can you give an example of when you'd prefer a tuple over a list?",
      "user_answer": "I'd use a tuple for coordinate pairs like (x, y) because they shouldn't change...",
      "timestamp": "2025-12-26T14:33:00"
    }
  ],
  "langsmith_run_id": "a1b2c3d4-5678-90ab-cdef"
}
```

### Key Fields

- `session_id`: Unique identifier (`session_<timestamp>`)
- `memory_summary`: Generated by ConversationSummaryMemory
- `conversations`: List of Q&A pairs
- `langsmith_run_id`: Link to LangSmith trace (optional, null if not using LangSmith)

### Storage Location

`data/sessions/session_<timestamp>.json`

---

## 🧪 Success Criteria

### Phase A is COMPLETE when:

1. ✅ ChatOllama successfully connects to local Ollama instance
2. ✅ LangChain PromptTemplates generate relevant technical questions
3. ✅ ConversationSummaryMemory maintains context across 5+ questions
4. ✅ User can complete full interview with coherent follow-ups
5. ✅ Sessions save with memory summary to JSON
6. ✅ Sessions load and restore LangChain memory state
7. ✅ LangSmith tracing works when API key provided (shows all calls)
8. ✅ System works WITHOUT LangSmith (graceful fallback)
9. ✅ No crashes during normal operation

### Manual Test Scenarios

**Test 1: Happy Path with LangSmith**
```bash
# Set LangSmith env vars
export LANGCHAIN_API_KEY=ls__your_key
python main.py
# [1] Start New Interview
# Answer 5 questions
# Verify session saved
# Check LangSmith dashboard for trace
```

**Test 2: Works Without LangSmith**
```bash
# Unset LangSmith vars
unset LANGCHAIN_API_KEY
python main.py
# [1] Start New Interview
# Answer 5 questions
# Verify still works (no errors)
```

**Test 3: Session Persistence**
```bash
python main.py
# [1] Start New Interview → complete
# [2] Load Previous Session → verify history shows
# Check data/sessions/ folder has JSON file
```

**Test 4: Memory Summarization**
```bash
# Long conversation (8+ questions if you modify)
# Verify memory_summary field populated
# Check LangSmith for summarization calls
```

---

## ⚠️ Risks & Simplifications

### Known Risks

| Risk | Mitigation |
|------|------------|
| Over-configuring LangChain | Use defaults. Only customize temperature. |
| Complex prompt engineering | Start simple. Iterate based on LangSmith data. |
| Memory state confusion | Test with debug prints. Check LangSmith traces. |
| LangSmith dependency | Make truly optional. Test without it regularly. |

### Deliberate Simplifications

**LangChain Usage:**
- ✅ Use default ChatOllama parameters (only control temperature)
- ✅ Simple PromptTemplate (no few-shot examples yet)
- ✅ ConversationSummaryMemory with default settings
- ✅ Basic output parsing (just text, no Pydantic models yet)
- ✅ No retry logic beyond LangChain defaults
- ✅ No custom callbacks (rely on LangSmith)
- ✅ No streaming responses (wait for completion)

**Session Management:**
- ✅ Fixed 5 questions per interview (no dynamic stopping)
- ✅ Simple JSON storage (no database)
- ✅ No session editing/deletion (just create/read)
- ✅ No export features (plain JSON is enough)

**Error Handling:**
- ✅ Basic try/catch around LLM calls
- ✅ Graceful fallback if LangSmith unavailable
- ✅ Show error message and continue (don't crash)

---

## 📝 Implementation Guide

### Step 1: Environment Setup

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Create .env file
cat > .env << EOF
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b

# Optional: LangSmith
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=ls__your_key_here
LANGCHAIN_PROJECT=interview-prep-mvp
EOF

# Create .env.example (without sensitive data)
cat > .env.example << EOF
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b

# LangSmith (optional)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=ls__your_key_here
LANGCHAIN_PROJECT=interview-prep-mvp
EOF
```

### Step 2: Install Dependencies

```bash
# Create requirements.txt
cat > requirements.txt << EOF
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
EOF

# Install
pip install -r requirements.txt
```

### Step 3: Test Ollama Connection

```python
# test_ollama.py
from langchain_community.chat_models import ChatOllama
from langchain.schema import HumanMessage

llm = ChatOllama(model="llama3.2:3b", temperature=0.7)
response = llm.invoke([HumanMessage(content="Say hello!")])
print(f"✅ Ollama working: {response.content}")
```

### Step 4: Implement Files (in order)

1. **`config/settings.py`** - Load environment variables
2. **`models/session.py`** - Pydantic models
3. **`config/prompts.py`** - PromptTemplates
4. **`agents/base_agent.py`** - Abstract base
5. **`agents/general_technical_agent.py`** - First agent
6. **`core/session_manager.py`** - Session save/load
7. **`main.py`** - CLI entry point

### Step 5: Test End-to-End

```bash
# Make sure Ollama is running
ollama serve

# Run the app
python main.py

# Complete a 5-question interview
# Check data/sessions/ for saved JSON
# If LangSmith enabled, check dashboard
```

---

## 🎨 Code Examples

### config/settings.py

```python
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Ollama Configuration
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.2:3b"

    # LangSmith Configuration (optional)
    langchain_tracing_v2: bool = False
    langchain_api_key: Optional[str] = None
    langchain_project: str = "interview-prep-mvp"

    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
```

### models/session.py

```python
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class ConversationModel(BaseModel):
    question_number: int
    question: str
    user_answer: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class SessionModel(BaseModel):
    session_id: str
    created_at: str = Field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = Field(default_factory=lambda: datetime.now().isoformat())
    agent_type: str
    status: str = "in_progress"
    total_questions: int = 5
    memory_summary: Optional[str] = None
    conversations: List[ConversationModel] = []
    langsmith_run_id: Optional[str] = None
```

### config/prompts.py

```python
from langchain.prompts import ChatPromptTemplate

GENERAL_TECHNICAL_SYSTEM_PROMPT = """You are an expert technical interviewer conducting a Python programming interview.

Your role:
- Ask clear, focused technical questions about Python
- Ask follow-up questions based on previous answers
- Cover topics: data structures, OOP, best practices, frameworks
- Keep questions concise (1-2 sentences)
- Be encouraging but professional

Current conversation summary: {memory_summary}
"""

general_technical_prompt = ChatPromptTemplate.from_messages([
    ("system", GENERAL_TECHNICAL_SYSTEM_PROMPT),
    ("human", "Generate the next interview question. This is question #{question_number} of 5.")
])
```

### agents/base_agent.py

```python
from abc import ABC, abstractmethod
from langchain_community.chat_models import ChatOllama
from langchain.memory import ConversationSummaryMemory

class BaseAgent(ABC):
    def __init__(self, llm: ChatOllama, memory: ConversationSummaryMemory, agent_type: str):
        self.llm = llm
        self.memory = memory
        self.agent_type = agent_type

    @abstractmethod
    def generate_question(self, question_number: int) -> str:
        """Generate next interview question."""
        pass

    def save_interaction(self, question: str, answer: str):
        """Save Q&A to memory."""
        self.memory.save_context(
            {"input": question},
            {"output": answer}
        )
```

---

## 📚 Related Documentation

- **Next Phase**: [Phase B - Speech Input](PHASE_B.md)
- **Progress Tracking**: [../../PROGRESS.md](../../PROGRESS.md)
- **Full Roadmap**: [../../MVP_EXECUTION_PLAN.md](../../MVP_EXECUTION_PLAN.md)
- **Claude Context**: [../../.claude/claude.md](../../.claude/claude.md)

---

## 🚀 Getting Started

**Ready to build Phase A?**

1. ✅ Set up environment (see Step 1 above)
2. ✅ Install dependencies (see Step 2)
3. ✅ Test Ollama (see Step 3)
4. ✅ Implement files in order (see Step 4)
5. ✅ Run end-to-end test (see Step 5)
6. ✅ Check success criteria
7. ✅ Update [PROGRESS.md](../../PROGRESS.md)
8. ✅ Move to Phase B!

**Questions? Check**:
- [Troubleshooting Guide](../guides/TROUBLESHOOTING.md)
- [Getting Started Guide](../guides/GETTING_STARTED.md)

---

**Good luck building Phase A!** 🎉
