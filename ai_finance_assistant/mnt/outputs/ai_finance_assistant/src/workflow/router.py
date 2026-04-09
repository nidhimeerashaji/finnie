"""
LangGraph workflow router: orchestrates the 6 specialized finance agents.

Flow:
  User Query
      │
  [classify_intent]  ← uses Claude to determine which agent to use
      │
  ┌───┴──────────────────────────────────────────────────────┐
  │  finance_qa │ portfolio │ market │ goals │ news │ tax    │
  └───┬──────────────────────────────────────────────────────┘
      │
  [agent_node]  ← runs the selected specialized agent
      │
  [END]
"""
import logging
from typing import Literal, Dict, Any, Optional, List

from langgraph.graph import StateGraph, END

from src.core.state import AgentState, create_initial_state
from src.core.llm import get_claude_client, call_claude
from src.agents import (
    FinanceQAAgent,
    PortfolioAnalysisAgent,
    MarketAnalysisAgent,
    GoalPlanningAgent,
    NewsSynthesizerAgent,
    TaxEducationAgent,
)

logger = logging.getLogger(__name__)

# ─── Agent registry ───────────────────────────────────────────────────────────
AgentType = Literal[
    "finance_qa",
    "portfolio_analysis",
    "market_analysis",
    "goal_planning",
    "news_synthesizer",
    "tax_education",
]

AGENT_DESCRIPTIONS = {
    "finance_qa": "General financial education questions about concepts, products, investing basics",
    "portfolio_analysis": "Analyzing, reviewing, or getting feedback on an investment portfolio",
    "market_analysis": "Stock prices, market performance, market trends, specific stock questions",
    "goal_planning": "Financial goal setting, retirement planning, savings targets, wealth planning",
    "news_synthesizer": "Financial news, economic events, Fed decisions, earnings, market news",
    "tax_education": "Tax questions, 401k, IRA, Roth, HSA, capital gains, tax-loss harvesting",
}

CLASSIFICATION_PROMPT = """You are a query classification system for a financial assistant.
Given a user's query, determine which specialized agent should handle it.

Available agents and their domains:
{agent_descriptions}

Respond with EXACTLY ONE of these agent names (no explanation, just the name):
finance_qa | portfolio_analysis | market_analysis | goal_planning | news_synthesizer | tax_education

User query: {query}

Agent name:"""


# ─── Node functions ───────────────────────────────────────────────────────────

def classify_intent(state: AgentState) -> AgentState:
    """
    Classify the user query and route to the appropriate agent.
    Uses Claude to determine the best agent based on query content.
    """
    query = state["user_query"]

    agent_desc_text = "\n".join(
        f"- {name}: {desc}" for name, desc in AGENT_DESCRIPTIONS.items()
    )

    prompt = CLASSIFICATION_PROMPT.format(
        agent_descriptions=agent_desc_text,
        query=query,
    )

    try:
        client = get_claude_client()
        response = call_claude(
            client=client,
            system_prompt="You classify financial queries to specialized agents. Reply with only the agent name.",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=20,
            temperature=0.0,
        )

        # Parse the agent name from the response
        response_clean = response.strip().lower().replace("-", "_")
        agent_name = "finance_qa"  # default

        for name in AGENT_DESCRIPTIONS:
            if name in response_clean:
                agent_name = name
                break

        logger.info(f"Query classified as: {agent_name}")
        return {**state, "current_agent": agent_name}

    except Exception as e:
        logger.error(f"Classification error: {e}, defaulting to finance_qa")
        return {**state, "current_agent": "finance_qa", "error": str(e)}


def route_to_agent(state: AgentState) -> AgentType:
    """Conditional edge: routes to the appropriate agent node."""
    agent = state.get("current_agent", "finance_qa")
    if agent not in AGENT_DESCRIPTIONS:
        return "finance_qa"
    return agent  # type: ignore


# ─── Agent node functions ──────────────────────────────────────────────────────

def _get_history(state: AgentState) -> List[dict]:
    """Extract conversation history from state, excluding the latest user message."""
    messages = state.get("messages", [])
    return [{"role": m["role"], "content": m["content"]} for m in messages]


def finance_qa_node(state: AgentState) -> AgentState:
    agent = FinanceQAAgent()
    history = _get_history(state)
    response = agent.run(state["user_query"], conversation_history=history)
    return {
        **state,
        "agent_response": response,
        "messages": [{"role": "assistant", "content": response}],
    }


def portfolio_analysis_node(state: AgentState) -> AgentState:
    agent = PortfolioAnalysisAgent()
    history = _get_history(state)
    portfolio_data = state.get("portfolio_data")

    if portfolio_data:
        response = agent.analyze_portfolio(portfolio_data, conversation_history=history)
    else:
        response = agent.run(state["user_query"], conversation_history=history)

    return {
        **state,
        "agent_response": response,
        "messages": [{"role": "assistant", "content": response}],
    }


def market_analysis_node(state: AgentState) -> AgentState:
    agent = MarketAnalysisAgent()
    history = _get_history(state)
    market_cache = state.get("market_data_cache")
    response = agent.analyze_market(
        state["user_query"],
        market_data=market_cache,
        conversation_history=history,
    )
    return {
        **state,
        "agent_response": response,
        "messages": [{"role": "assistant", "content": response}],
    }


def goal_planning_node(state: AgentState) -> AgentState:
    agent = GoalPlanningAgent()
    history = _get_history(state)
    goals = state.get("financial_goals")
    response = agent.plan_goal(
        state["user_query"],
        user_profile=goals,
        conversation_history=history,
    )
    return {
        **state,
        "agent_response": response,
        "messages": [{"role": "assistant", "content": response}],
    }


def news_synthesizer_node(state: AgentState) -> AgentState:
    agent = NewsSynthesizerAgent()
    history = _get_history(state)
    response = agent.synthesize_news(state["user_query"], conversation_history=history)
    return {
        **state,
        "agent_response": response,
        "messages": [{"role": "assistant", "content": response}],
    }


def tax_education_node(state: AgentState) -> AgentState:
    agent = TaxEducationAgent()
    history = _get_history(state)
    response = agent.explain_tax_topic(state["user_query"], conversation_history=history)
    return {
        **state,
        "agent_response": response,
        "messages": [{"role": "assistant", "content": response}],
    }


# ─── Workflow builder ──────────────────────────────────────────────────────────

class FinanceWorkflow:
    """
    Compiled LangGraph workflow for the AI Finance Assistant.
    Provides a simple .run() interface for the Streamlit app.
    """

    def __init__(self):
        self._app = self._build_graph()

    def _build_graph(self):
        """Construct and compile the LangGraph state machine."""
        graph = StateGraph(AgentState)

        # Add nodes
        graph.add_node("classify", classify_intent)
        graph.add_node("finance_qa", finance_qa_node)
        graph.add_node("portfolio_analysis", portfolio_analysis_node)
        graph.add_node("market_analysis", market_analysis_node)
        graph.add_node("goal_planning", goal_planning_node)
        graph.add_node("news_synthesizer", news_synthesizer_node)
        graph.add_node("tax_education", tax_education_node)

        # Set entry point
        graph.set_entry_point("classify")

        # Conditional routing from classifier
        graph.add_conditional_edges(
            "classify",
            route_to_agent,
            {
                "finance_qa": "finance_qa",
                "portfolio_analysis": "portfolio_analysis",
                "market_analysis": "market_analysis",
                "goal_planning": "goal_planning",
                "news_synthesizer": "news_synthesizer",
                "tax_education": "tax_education",
            },
        )

        # All agent nodes go to END
        for agent_name in AGENT_DESCRIPTIONS:
            graph.add_edge(agent_name, END)

        return graph.compile()

    def run(
        self,
        query: str,
        conversation_history: Optional[List[Dict[str, str]]] = None,
        portfolio_data: Optional[Dict[str, float]] = None,
        financial_goals: Optional[Dict[str, Any]] = None,
        market_data_cache: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Run the finance workflow for a user query.

        Args:
            query: User's question or request
            conversation_history: Prior messages in the conversation
            portfolio_data: Optional portfolio holdings {ticker: pct}
            financial_goals: Optional user financial goals/profile
            market_data_cache: Optional pre-fetched market data

        Returns:
            Dict with 'response', 'agent_used', and 'error' keys
        """
        initial_state = create_initial_state(query, conversation_history)
        initial_state["portfolio_data"] = portfolio_data
        initial_state["financial_goals"] = financial_goals
        initial_state["market_data_cache"] = market_data_cache

        try:
            result = self._app.invoke(initial_state)
            return {
                "response": result.get("agent_response", "No response generated."),
                "agent_used": result.get("current_agent", "unknown"),
                "error": result.get("error"),
            }
        except Exception as e:
            logger.error(f"Workflow error: {e}")
            return {
                "response": f"I encountered an error processing your request: {str(e)}",
                "agent_used": "error",
                "error": str(e),
            }

    def classify_query(self, query: str) -> str:
        """Classify a query without running the full workflow. Useful for UI hints."""
        state = create_initial_state(query)
        classified = classify_intent(state)
        return classified.get("current_agent", "finance_qa")
