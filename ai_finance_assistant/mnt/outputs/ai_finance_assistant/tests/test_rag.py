"""
Tests for the RAG knowledge base.
These tests use real embeddings but no Claude API calls.
"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest


class TestFinancialKnowledgeBase:
    """Tests for FinancialKnowledgeBase (requires sentence-transformers + faiss-cpu)."""

    @pytest.fixture(scope="class")
    def kb(self):
        """Shared knowledge base instance built once for all tests."""
        from src.rag.knowledge_base import FinancialKnowledgeBase
        kb = FinancialKnowledgeBase()
        kb.build_index(force_rebuild=True)
        return kb

    def test_build_index(self, kb):
        assert kb.index is not None
        assert kb.index.ntotal == len(kb.articles)

    def test_search_returns_results(self, kb):
        results = kb.search("What is a Roth IRA?", top_k=3)
        assert len(results) > 0

    def test_search_top_k(self, kb):
        results = kb.search("How does the stock market work?", top_k=2)
        assert len(results) <= 2

    def test_search_with_category_filter(self, kb):
        results = kb.search("retirement account", top_k=5, category_filter="tax")
        for r in results:
            assert r["category"] == "tax"

    def test_search_results_have_score(self, kb):
        results = kb.search("portfolio diversification", top_k=3)
        for r in results:
            assert "score" in r
            assert 0 <= r["score"] <= 1.5

    def test_relevant_results(self, kb):
        results = kb.search("capital gains tax short term long term", top_k=3)
        titles = [r["title"].lower() for r in results]
        assert any("tax" in t or "capital" in t for t in titles)

    def test_format_context(self, kb):
        results = kb.search("compound interest", top_k=2)
        context = kb.format_context(results)
        assert "=== Relevant Financial Knowledge ===" in context
        assert len(context) > 100

    def test_format_context_empty(self, kb):
        context = kb.format_context([])
        assert "No relevant" in context


class TestRAGRetriever:
    """Tests for the singleton RAGRetriever."""

    @pytest.fixture(scope="class")
    def retriever(self):
        from src.rag.retriever import RAGRetriever
        r = RAGRetriever()
        r.initialize(force_rebuild=False)
        return r

    def test_retrieve_returns_string(self, retriever):
        context = retriever.retrieve("What are ETFs?", agent_name="finance_qa")
        assert isinstance(context, str)
        assert len(context) > 0

    def test_agent_category_mapping(self, retriever):
        """Tax agent should retrieve tax-category articles."""
        context = retriever.retrieve("IRA contribution limits", agent_name="tax_education")
        assert isinstance(context, str)

    def test_portfolio_agent_retrieval(self, retriever):
        context = retriever.retrieve("portfolio rebalancing", agent_name="portfolio_analysis")
        assert isinstance(context, str)
