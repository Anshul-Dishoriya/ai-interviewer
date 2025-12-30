"""
Base agent class for interview agents.
All specialized agents inherit from this class.
"""

from abc import ABC, abstractmethod
from langchain_community.chat_models import ChatOllama
from langchain.memory import ConversationSummaryMemory


class BaseAgent(ABC):
    """Abstract base class for interview agents."""

    def __init__(
        self,
        llm: ChatOllama,
        memory: ConversationSummaryMemory,
        agent_type: str
    ):
        """
        Initialize the base agent.

        Args:
            llm: LangChain ChatOllama instance
            memory: ConversationSummaryMemory for context management
            agent_type: Type of agent (e.g., "general_technical")
        """
        self.llm = llm
        self.memory = memory
        self.agent_type = agent_type

    @abstractmethod
    def generate_question(self, question_number: int) -> str:
        """
        Generate the next interview question.

        Args:
            question_number: The question number (1-5)

        Returns:
            The generated question as a string
        """
        pass

    def save_interaction(self, question: str, answer: str) -> None:
        """
        Save a question-answer pair to memory.

        Args:
            question: The question that was asked
            answer: The user's answer
        """
        self.memory.save_context(
            {"input": question},
            {"output": answer}
        )

    def get_memory_summary(self) -> str:
        """
        Get the current conversation summary.

        Returns:
            Summary of the conversation so far
        """
        try:
            # Load memory variables to get the summary
            memory_vars = self.memory.load_memory_variables({})
            return memory_vars.get("history", "No conversation yet.")
        except Exception:
            return "No conversation yet."
