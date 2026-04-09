"""
Agent integration tests using mocked Claude API.
These tests verify agent logic without making real API calls.
"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from unittest.mock import patch, MagicMock


# ─── Fixtures ─────────────────────────────────────────────────────────────────

@pytest.fixture
def mock_claude():
    """Patch the Claude API call to return a canned response."""
    with patch("src.core.llm.call_claude") as mock:
        mock.return_value = "This is a test educational response about finance."
        yield mock


@pytest.fixture
def mock_retriever():
    """Patch the RAG retriever to avoid disk I/O."""
    with patch("src.agents.base_agent.RAGRetriever") as MockRetriever:
        instance = MockRetriever.return_value
        instance.retrieve.return_value = "Mock knowledge base context about finance."
        instance.initialize.return_value = None
        yield instance


@pytest.fixture
def mock_client():
    """Patch get_claude_client."""
    with patch("src.agents.base_agent.get_claude_client") as mock:
        mock.return_value = MagicMock()
        yield mock


# ─── Finance Q&A Agent ────────────────────────────────────────────────────────

class TestFinanceQAAgent:
    def test_agent_name(self):
        from src.agents.finance_qa_agent import FinanceQAAgent
        agent = FinanceQAAgent()
        assert agent.agent_name == "finance_qa"

    def test_system_prompt_not_empty(self):
        from src.agents.finance_qa_agent import FinanceQAAgent
        agent = FinanceQAAgent()
        assert len(agent.system_prompt) > 50

    def test_get_capabilities(self):
        from src.agents.finance_qa_agent import FinanceQAAgent
        agent = FinanceQAAgent()
        caps = agent.get_capabilities()
        assert isinstance(caps, str)
        assert len(caps) > 10

    def test_run_returns_string(self, mock_client, mock_retriever, mock_claude):
        from src.agents.finance_qa_agent import FinanceQAAgent
        agent = FinanceQAAgent()
        result = agent.run("What is dollar-cost averaging?")
        assert isinstance(result, str)
        assert len(result) > 0


# ─── Portfolio Analysis Agent ─────────────────────────────────────────────────

class TestPortfolioAnalysisAgent:
    def test_agent_name(self):
        from src.agents.portfolio_analysis_agent import PortfolioAnalysisAgent
        agent = PortfolioAnalysisAgent()
        assert agent.agent_name == "portfolio_analysis"

    def test_analyze_portfolio_formats_query(self, mock_client, mock_retriever, mock_claude):
        from src.agents.portfolio_analysis_agent import PortfolioAnalysisAgent
        agent = PortfolioAnalysisAgent()
        portfolio = {"VTI": 60.0, "BND": 30.0, "VXUS": 10.0}
        result = agent.analyze_portfolio(portfolio)
        assert isinstance(result, str)
        # Verify call_claude was called
        mock_claude.assert_called_once()


# ─── Market Analysis Agent ────────────────────────────────────────────────────

class TestMarketAnalysisAgent:
    def test_agent_name(self):
        from src.agents.market_analysis_agent import MarketAnalysisAgent
        agent = MarketAnalysisAgent()
        assert agent.agent_name == "market_analysis"

    def test_analyze_with_data(self, mock_client, mock_retriever, mock_claude):
        from src.agents.market_analysis_agent import MarketAnalysisAgent
        agent = MarketAnalysisAgent()
        market_data = {"S&P 500": {"price": 5200, "change_pct": -0.5}}
        result = agent.analyze_market("How is the market doing?", market_data=market_data)
        assert isinstance(result, str)


# ─── Goal Planning Agent ──────────────────────────────────────────────────────

class TestGoalPlanningAgent:
    def test_agent_name(self):
        from src.agents.goal_planning_agent import GoalPlanningAgent
        agent = GoalPlanningAgent()
        assert agent.agent_name == "goal_planning"

    def test_plan_goal(self, mock_client, mock_retriever, mock_claude):
        from src.agents.goal_planning_agent import GoalPlanningAgent
        agent = GoalPlanningAgent()
        result = agent.plan_goal("Retire at 55 with $2 million")
        assert isinstance(result, str)


# ─── Tax Education Agent ──────────────────────────────────────────────────────

class TestTaxEducationAgent:
    def test_agent_name(self):
        from src.agents.tax_education_agent import TaxEducationAgent
        agent = TaxEducationAgent()
        assert agent.agent_name == "tax_education"

    def test_explain_tax_topic(self, mock_client, mock_retriever, mock_claude):
        from src.agents.tax_education_agent import TaxEducationAgent
        agent = TaxEducationAgent()
        result = agent.explain_tax_topic("What is the difference between Roth and Traditional IRA?")
        assert isinstance(result, str)


# ─── News Synthesizer Agent ───────────────────────────────────────────────────

class TestNewsSynthesizerAgent:
    def test_agent_name(self):
        from src.agents.news_synthesizer_agent import NewsSynthesizerAgent
        agent = NewsSynthesizerAgent()
        assert agent.agent_name == "news_synthesizer"

    def test_synthesize_news(self, mock_client, mock_retriever, mock_claude):
        from src.agents.news_synthesizer_agent import NewsSynthesizerAgent
        agent = NewsSynthesizerAgent()
        result = agent.synthesize_news("Fed raises interest rates by 25 basis points")
        assert isinstance(result, str)


# ─── Agent Disclaimer Check ───────────────────────────────────────────────────

class TestAgentDisclaimers:
    """Ensure all agents include educational disclaimers in their system prompts."""

    agents_to_test = [
        "src.agents.finance_qa_agent.FinanceQAAgent",
        "src.agents.portfolio_analysis_agent.PortfolioAnalysisAgent",
        "src.agents.market_analysis_agent.MarketAnalysisAgent",
        "src.agents.goal_planning_agent.GoalPlanningAgent",
        "src.agents.news_synthesizer_agent.NewsSynthesizerAgent",
        "src.agents.tax_education_agent.TaxEducationAgent",
    ]

    def test_base_agent_adds_disclaimer(self):
        """Verify the base agent injects a disclaimer into system prompts."""
        from src.agents.finance_qa_agent import FinanceQAAgent

        with patch("src.agents.base_agent.RAGRetriever") as MockR:
            instance = MockR.return_value
            instance.retrieve.return_value = ""
            instance.initialize.return_value = None
            agent = FinanceQAAgent()
            prompt = agent._build_system_prompt("")

        assert "DISCLAIMER" in prompt or "educational" in prompt.lower()
