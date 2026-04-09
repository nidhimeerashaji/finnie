"""
RAG Retriever: wraps the knowledge base with agent-specific retrieval logic.
"""
import logging
from typing import Optional
from .knowledge_base import FinancialKnowledgeBase

logger = logging.getLogger(__name__)

# Category-to-agent mapping for targeted retrieval
AGENT_CATEGORY_MAP = {
    "finance_qa": None,          # Search all categories
    "portfolio_analysis": "portfolio",
    "market_analysis": "market",
    "goal_planning": "goals",
    "news_synthesizer": "news",
    "tax_education": "tax",
}


class RAGRetriever:
    """
    Singleton-pattern retriever that initializes the knowledge base once
    and provides agent-specific retrieval methods.
    """

    _instance: Optional["RAGRetriever"] = None
    _kb: Optional[FinancialKnowledgeBase] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def initialize(self, force_rebuild: bool = False) -> None:
        """Build or load the FAISS index. Call once at app startup."""
        if self._kb is None:
            self._kb = FinancialKnowledgeBase()
        self._kb.build_index(force_rebuild=force_rebuild)

    def retrieve(
        self,
        query: str,
        agent_name: str = "finance_qa",
        top_k: int = 3,
    ) -> str:
        """
        Retrieve relevant context for a given query and agent.

        Args:
            query: User's question
            agent_name: Name of the requesting agent (used for category filtering)
            top_k: Number of articles to retrieve

        Returns:
            Formatted context string ready to inject into the LLM prompt
        """
        if self._kb is None:
            self.initialize()

        category = AGENT_CATEGORY_MAP.get(agent_name, None)
        results = self._kb.search(query, top_k=top_k, category_filter=category)

        if not results:
            # Fallback: search without category filter
            results = self._kb.search(query, top_k=top_k)

        return self._kb.format_context(results)
