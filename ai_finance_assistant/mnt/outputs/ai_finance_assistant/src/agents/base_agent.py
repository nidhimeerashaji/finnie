"""
Base agent class: all specialized agents inherit from this.
"""
import logging
from abc import ABC, abstractmethod
from typing import List, Optional
import anthropic

from src.core.llm import get_claude_client, call_claude, load_config
from src.rag.retriever import RAGRetriever

logger = logging.getLogger(__name__)


class BaseFinanceAgent(ABC):
    """
    Abstract base class for all finance agents.

    Each subclass defines:
    - agent_name: identifier used for logging and RAG retrieval
    - system_prompt: the role/persona for this specialized agent
    """

    agent_name: str = "base_agent"
    system_prompt: str = "You are a helpful financial assistant."

    def __init__(self):
        self._client: Optional[anthropic.Anthropic] = None
        self._retriever: Optional[RAGRetriever] = None
        self._config = load_config()

    @property
    def client(self) -> anthropic.Anthropic:
        if self._client is None:
            self._client = get_claude_client()
        return self._client

    @property
    def retriever(self) -> RAGRetriever:
        if self._retriever is None:
            self._retriever = RAGRetriever()
            self._retriever.initialize()
        return self._retriever

    def _build_system_prompt(self, retrieved_context: str) -> str:
        """Inject retrieved context into the system prompt."""
        disclaimer = (
            "\n\n⚠️ IMPORTANT DISCLAIMER: This is educational content only, not personalized "
            "financial advice. Always consult a qualified financial advisor before making "
            "investment decisions."
        )
        if retrieved_context and "No relevant" not in retrieved_context:
            return f"{self.system_prompt}\n\n{retrieved_context}{disclaimer}"
        return f"{self.system_prompt}{disclaimer}"

    def run(
        self,
        query: str,
        conversation_history: Optional[List[dict]] = None,
        extra_context: Optional[str] = None,
        top_k: int = 3,
    ) -> str:
        """
        Execute the agent on a user query.

        Args:
            query: The user's question or request
            conversation_history: Prior messages in the conversation
            extra_context: Additional context (e.g., portfolio data, market data)
            top_k: Number of RAG results to retrieve

        Returns:
            Agent's response as a string
        """
        logger.info(f"[{self.agent_name}] Processing query: {query[:80]}...")

        # RAG retrieval
        retrieved_context = self.retriever.retrieve(
            query=query,
            agent_name=self.agent_name,
            top_k=top_k,
        )

        # Build system prompt with context
        full_system = self._build_system_prompt(retrieved_context)
        if extra_context:
            full_system += f"\n\n=== Additional Context ===\n{extra_context}"

        # Build messages
        messages = list(conversation_history or [])
        messages.append({"role": "user", "content": query})

        # Call Claude
        llm_config = self._config.get("llm", {})
        response = call_claude(
            client=self.client,
            system_prompt=full_system,
            messages=messages,
            max_tokens=llm_config.get("max_tokens", 2000),
            temperature=llm_config.get("temperature", 0.7),
        )

        logger.info(f"[{self.agent_name}] Response generated ({len(response)} chars)")
        return response

    @abstractmethod
    def get_capabilities(self) -> str:
        """Return a short description of this agent's capabilities."""
        pass
