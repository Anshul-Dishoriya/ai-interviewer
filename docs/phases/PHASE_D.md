# Phase D: Multi-Agent + Feedback with LangGraph

**Duration**: Flexible
**Status**: ⏸️ Blocked (Requires Phase C completion)
**Prerequisites**: Phase A + B + C completed
**Next Phase**: None (Final MVP phase)

---

## 🎯 Goal

Introduce **LangGraph** for multi-agent orchestration, add specialized agents (Behavioral, Resume), and implement answer scoring/feedback using LangChain output parsers.

**Why**: Different interview types need different strategies. LangGraph provides clean state management and routing between agents. LangSmith gives full observability across the agent graph.

---

## 🧩 Features INCLUDED

- ✅ **LangGraph state machine** for agent orchestration
- ✅ **3 specialized agents** as graph nodes:
  - General Technical Agent (from Phase C)
  - Behavioral Agent (STAR method)
  - Resume Agent (resume-driven questions)
- ✅ Agent selection menu
- ✅ Basic resume PDF parsing (pypdf + regex)
- ✅ **Answer scoring** using LangChain output parsers (Pydantic models)
- ✅ **Feedback generation** with structured output
- ✅ Feedback spoken via TTS (voice mode)
- ✅ **Agent routing logic** in LangGraph
- ✅ LangSmith tracing across entire graph

## 🚫 Features EXCLUDED

- ❌ DSA Agent (requires code execution - too complex) → Future
- ❌ System Design Agent (requires diagrams - too complex) → Future
- ❌ Advanced resume parsing (LLM-based extraction) → Future
- ❌ Multi-criteria scoring (keep simple 1-5 scale) → Future
- ❌ Resource recommendations → Future
- ❌ Difficulty adaptation → Future
- ❌ Mid-session agent switching → Future

---

## 🗂 Files to Implement

**Add 11 files, modify 3:**

```
core/
├── graph_builder.py         # NEW (120 lines) - LangGraph state machine
├── graph_state.py           # NEW (60 lines) - State definition
└── agent_router.py          # NEW (50 lines) - Routing logic

agents/
├── base_agent.py            # MODIFY: Update for LangGraph nodes
├── behavioral_agent.py      # NEW (100 lines) - STAR method
└── resume_agent.py          # NEW (120 lines) - Resume-based

services/
├── resume_parser.py         # NEW (130 lines) - PDF parsing
├── answer_analyzer.py       # NEW (80 lines) - LLM scoring
└── feedback_generator.py    # NEW (90 lines) - Structured feedback

models/
├── session.py               # MODIFY: Add feedback, resume_data
├── resume_data.py           # NEW (Pydantic) - Resume structure
├── feedback.py              # NEW (Pydantic) - Feedback structure
└── graph_state.py           # NEW - LangGraph state schema

main.py                      # MODIFY: Agent selection menu
```

---

## 🔄 User Flow

### Agent Selection

```
Select Interview Type:
[1] General Technical
[2] Behavioral (STAR method)
[3] Resume-based
[4] Load Previous Session
[5] Settings
[6] Exit

User selects [2] Behavioral:
```

### Behavioral Interview with Feedback

```
🔊 "Tell me about a time you faced a difficult technical challenge."

[User speaks answer]

⏳ Analyzing answer...

📊 Score: 4/5

💬 Feedback:
✓ Strengths:
  • Clear situation description
  • Specific technical details about the problem

⚠ Improvements Needed:
  • Need more detail on YOUR specific actions (not "we")
  • Result metrics could be more concrete

💡 Suggestions:
  • Use "I did X" instead of "We did X"
  • Quantify the impact: "50% improvement" vs "better performance"

[Next question...]
```

### Resume-based Interview

```
📄 Please upload your resume (PDF path):
> /home/user/resume.pdf

✓ Resume parsed successfully
  Found: 3 projects, 8 skills, 2 work experiences

🔊 "I see you worked on 'E-commerce Platform'. Tell me about
     the technical challenges you faced in that project."

[User answers...]
```

---

## 📦 Key Updates

### LangGraph State Machine

```
┌─────────────────────────────────┐
│   LangGraph State Machine       │
├─────────────────────────────────┤
│  ┌──────────────────────┐      │
│  │  Generate Question   │      │
│  └──────────┬───────────┘      │
│  ┌──────────▼───────────┐      │
│  │  TTS Speak Question  │      │
│  └──────────┬───────────┘      │
│  ┌──────────▼───────────┐      │
│  │  Record Answer (STT) │      │
│  └──────────┬───────────┘      │
│  ┌──────────▼───────────┐      │
│  │  Analyze Answer ◄──NEW│      │
│  └──────────┬───────────┘      │
│  ┌──────────▼───────────┐      │
│  │  Generate Feedback◄─NEW│      │
│  └──────────┬───────────┘      │
│  ┌──────────▼───────────┐      │
│  │  Update Memory       │      │
│  └──────────┬───────────┘      │
│         Loop or End             │
└─────────────────────────────────┘
```

### Session JSON (with Feedback)

```json
{
  "agent_type": "behavioral",
  "graph_state": {
    "current_node": "end",
    "questions_asked": 5
  },
  "resume_data": {
    "projects": [...],
    "skills": [...]
  },
  "conversations": [
    {
      "feedback": {
        "score": 4,
        "strengths": ["Clear situation", "Specific details"],
        "weaknesses": ["Need more action detail", "Vague results"],
        "suggestions": ["Use 'I did X'", "Quantify impact"]
      },
      "langsmith_analysis_run_id": "analyze_def",
      "langsmith_feedback_run_id": "feedback_ghi"
    }
  ],
  "langsmith_graph_run_id": "graph_xyz789"
}
```

### Dependencies (Add to requirements.txt)

```
langgraph==0.0.40
pypdf2==3.0.1
pdfplumber==0.10.3
```

---

## 🧠 LLM Usage

**Increased to 3 LLM calls per Q&A turn:**

1. **Generate Question** (1 call, temp=0.7)
2. **Analyze Answer** (1 call, temp=0.3) **← NEW**
3. **Generate Feedback** (1 call, temp=0.5) **← NEW**
4. **Summarize Memory** (1 call every 4-5 turns)

**Total per 5-question interview**: ~17 LLM calls (vs 7 in Phase C)

**Optimization**: Can combine analysis + feedback into 1 call (reduce to ~12 total)

---

## 🧪 Success Criteria

- [ ] LangGraph state machine runs successfully
- [ ] User can select from 3 agent types
- [ ] Behavioral agent asks STAR questions with follow-ups
- [ ] Resume parser extracts projects/skills/experience from PDF
- [ ] Resume agent asks questions matching resume content
- [ ] Every answer receives structured feedback (score + analysis)
- [ ] Feedback includes strengths, weaknesses, suggestions
- [ ] Feedback is spoken via TTS in voice mode
- [ ] LangSmith shows full graph execution with all nodes
- [ ] Sessions save complete graph state and feedback
- [ ] Resume parsing works with 3+ different resume formats
- [ ] All 3 agents provide quality, relevant questions

---

## 📚 Related Documentation

- **Previous**: [Phase C - Speech Output](PHASE_C.md)
- **Full Details**: [../../MVP_EXECUTION_PLAN.md](../../MVP_EXECUTION_PLAN.md#phase-d-multiple-agents--feedback-with-langgraph-flexible)
- **Progress**: [../../PROGRESS.md](../../PROGRESS.md)
- **Architecture**: [../architecture/OVERVIEW.md](../architecture/OVERVIEW.md)

---

**🎉 Final MVP Phase!** After completing Phase D, you'll have a fully functional, multi-agent interview preparation system.
