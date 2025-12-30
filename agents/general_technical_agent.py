"""
General Technical Agent for Python, programming, and framework questions.
"""

from typing import List
from langchain_community.chat_models import ChatOllama
from langchain.memory import ConversationSummaryMemory
from agents.base_agent import BaseAgent
from config.prompts import general_technical_prompt


class GeneralTechnicalAgent(BaseAgent):
    """Agent for general technical programming interviews."""

    # Fallback questions in case LLM fails
    FALLBACK_QUESTIONS = [
        "What's the difference between a list and a tuple in Python?",
        "Can you explain how Python's garbage collection works?",
        "What are Python decorators and when would you use them?",
        "Explain the difference between deep copy and shallow copy.",
        "What is the Global Interpreter Lock (GIL) in Python?"
    ]

    def __init__(self, llm: ChatOllama, memory: ConversationSummaryMemory):
        """
        Initialize the General Technical Agent.

        Args:
            llm: LangChain ChatOllama instance
            memory: ConversationSummaryMemory for context management
        """
        super().__init__(llm, memory, agent_type="general_technical")
        self.prompt = general_technical_prompt

    def generate_question(self, question_number: int) -> str:
        """
        Generate a technical interview question.

        Args:
            question_number: The question number (1-5)

        Returns:
            The generated question as a string
        """
        try:
            # Build the chain using LCEL (LangChain Expression Language)
            chain = self.prompt | self.llm

            # Get memory summary for context
            memory_summary = self.get_memory_summary()

            # Generate question
            response = chain.invoke({
                "question_number": question_number,
                "total_questions": 5,
                "memory_summary": memory_summary
            })

            # Extract content from response
            if hasattr(response, 'content'):
                question = response.content.strip()
            else:
                question = str(response).strip()

            # Ensure we got a valid question
            if len(question) > 10:
                return question
            else:
                # Fallback if question is too short
                return self._get_fallback_question(question_number)

        except Exception as e:
            # If LLM fails, use fallback question
            print(f"Warning: LLM failed ({e}), using fallback question")
            return self._get_fallback_question(question_number)

    def _get_fallback_question(self, question_number: int) -> str:
        """
        Get a fallback question if LLM fails.

        Args:
            question_number: The question number (1-5)

        Returns:
            A fallback question
        """
        index = (question_number - 1) % len(self.FALLBACK_QUESTIONS)
        return self.FALLBACK_QUESTIONS[index]
