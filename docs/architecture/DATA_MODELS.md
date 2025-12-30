# Data Models Reference

All models use **Pydantic** for validation and serialization.

---

## Core Models

### SessionModel
**File**: `models/session.py`
**Phases**: A, B, C, D

```python
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class ConversationModel(BaseModel):
    question_number: int
    question: str
    user_answer: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())
    
    # Phase B+
    audio_file_path: Optional[str] = None
    input_mode: Optional[str] = "text"  # "text" or "voice"
    transcription_confidence: Optional[float] = None
    langsmith_transcription_run_id: Optional[str] = None
    
    # Phase C+
    langsmith_tts_run_id: Optional[str] = None
    
    # Phase D+
    feedback: Optional['FeedbackModel'] = None
    langsmith_analysis_run_id: Optional[str] = None
    langsmith_feedback_run_id: Optional[str] = None

class SessionModel(BaseModel):
    session_id: str
    created_at: str = Field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = Field(default_factory=lambda: datetime.now().isoformat())
    agent_type: str
    status: str = "in_progress"  # "in_progress", "completed"
    total_questions: int = 5
    
    # Phase A+
    memory_summary: Optional[str] = None
    conversations: List[ConversationModel] = []
    langsmith_run_id: Optional[str] = None
    
    # Phase C+
    voice_mode: bool = False
    tts_settings: Optional[dict] = None
    
    # Phase D+
    graph_state: Optional[dict] = None
    resume_data: Optional['ResumeDataModel'] = None
    langsmith_graph_run_id: Optional[str] = None
```

---

## Phase D Models

### FeedbackModel
**File**: `models/feedback.py`
**Phase**: D only

```python
from pydantic import BaseModel, Field
from typing import List

class FeedbackModel(BaseModel):
    score: int = Field(..., ge=1, le=5, description="Overall score 1-5")
    
    criteria_scores: dict[str, int] = Field(default_factory=dict)
    # Example: {
    #   "situation_clarity": 5,
    #   "action_detail": 3,
    #   "result_impact": 4
    # }
    
    strengths: List[str] = Field(default_factory=list, description="2-3 positive points")
    weaknesses: List[str] = Field(default_factory=list, description="2-3 improvement areas")
    suggestions: List[str] = Field(default_factory=list, description="1-2 actionable tips")
    
    follow_up_needed: List[str] = Field(default_factory=list, description="Questions to probe deeper")
```

### ResumeDataModel
**File**: `models/resume_data.py`
**Phase**: D only

```python
from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional

class PersonalInfoModel(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    location: Optional[str] = None

class ProjectModel(BaseModel):
    name: str
    description: str
    technologies: List[str] = []
    duration: Optional[str] = None
    role: Optional[str] = None

class WorkExperienceModel(BaseModel):
    company: str
    role: str
    duration: str
    description: Optional[str] = None
    technologies: List[str] = []

class EducationModel(BaseModel):
    institution: str
    degree: str
    field_of_study: Optional[str] = None
    graduation_year: Optional[str] = None

class SkillsModel(BaseModel):
    languages: List[str] = []
    frameworks: List[str] = []
    databases: List[str] = []
    tools: List[str] = []
    cloud: List[str] = []

class ResumeDataModel(BaseModel):
    file_path: str
    parsed_text: str  # Full extracted text
    
    personal_info: Optional[PersonalInfoModel] = None
    projects: List[ProjectModel] = []
    work_experience: List[WorkExperienceModel] = []
    education: List[EducationModel] = []
    skills: SkillsModel = Field(default_factory=SkillsModel)
    achievements: List[str] = []
```

---

## LangGraph Models (Phase D)

### InterviewState
**File**: `models/graph_state.py`
**Phase**: D only

```python
from typing import TypedDict, Annotated, Optional
from langchain.schema import BaseMessage

class InterviewState(TypedDict):
    # Conversation
    messages: Annotated[list[BaseMessage], "Conversation history"]
    memory_summary: Annotated[str, "Summary of conversation so far"]
    
    # Progress
    questions_asked: int
    current_question: str
    current_answer: str
    current_feedback: Optional[dict]
    
    # Config
    agent_type: str  # "general_technical", "behavioral", "resume"
    voice_mode: bool
    
    # Resume (if applicable)
    resume_data: Optional[dict]
    
    # LangSmith
    run_ids: dict[str, str]  # Track all LangSmith run IDs
```

---

## JSON Storage Format

### Session File Example
**Location**: `data/sessions/session_1735228800.json`

```json
{
  "session_id": "session_1735228800",
  "created_at": "2025-12-26T14:30:00",
  "updated_at": "2025-12-26T14:45:00",
  "agent_type": "behavioral",
  "status": "completed",
  "total_questions": 5,
  "voice_mode": true,
  "tts_settings": {
    "rate": 150,
    "volume": 0.9,
    "voice": "default"
  },
  "memory_summary": "User demonstrated STAR method understanding...",
  "graph_state": {
    "current_node": "end",
    "questions_asked": 5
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
        "description": "Built scalable e-commerce system",
        "technologies": ["Python", "Django", "React", "AWS"]
      }
    ],
    "skills": {
      "languages": ["Python", "JavaScript"],
      "frameworks": ["Django", "React"],
      "tools": ["Docker", "Kubernetes"]
    }
  },
  "conversations": [
    {
      "question_number": 1,
      "question": "Tell me about a time you faced a difficult challenge.",
      "user_answer": "At TechCorp, we had a scalability issue...",
      "audio_file_path": "data/audio/session_1735228800_q1.wav",
      "input_mode": "voice",
      "transcription_confidence": 0.94,
      "feedback": {
        "score": 4,
        "criteria_scores": {
          "situation_clarity": 5,
          "action_detail": 3,
          "result_impact": 4
        },
        "strengths": ["Clear situation", "Technical details"],
        "weaknesses": ["Need more action detail", "Vague results"],
        "suggestions": ["Use 'I did X'", "Quantify impact"]
      },
      "timestamp": "2025-12-26T14:31:00",
      "langsmith_question_run_id": "qgen_abc",
      "langsmith_tts_run_id": "tts_def",
      "langsmith_transcription_run_id": "trans_ghi",
      "langsmith_analysis_run_id": "analyze_jkl",
      "langsmith_feedback_run_id": "feedback_mno"
    }
  ],
  "langsmith_run_id": "run_xyz789",
  "langsmith_graph_run_id": "graph_pqr123"
}
```

---

## Model Evolution by Phase

| Model | Phase A | Phase B | Phase C | Phase D |
|-------|---------|---------|---------|---------|
| SessionModel | Basic | + audio fields | + voice_mode | + feedback, resume |
| ConversationModel | Basic | + audio, transcription | + TTS run ID | + feedback object |
| FeedbackModel | - | - | - | ✅ New |
| ResumeDataModel | - | - | - | ✅ New |
| InterviewState | - | - | - | ✅ New (LangGraph) |

---

## Related Documentation

- [Architecture Overview](OVERVIEW.md)
- [Tech Stack](TECH_STACK.md)
- [Phase Docs](../phases/)
