"""
LangGraph state definitions for the AI Finance Assistant workflow.
"""
from typing import TypedDict, List, Optional, Annotated, Dict, Any
import operator


class Message(TypedDict):
    """A single conversation message."""
    role: str       # 'user' or 'assistant'
    content: str


class AgentState(TypedDict):
    """
    Central state object passed through the LangGraph workflow.

    Fields:
        messages: Full conversation history (appended to via operator.add)
        user_query: The current user question
        current_agent: Name of the agent handling this query
        retrieved_context: RAG-retrieved knowledge relevant to the query
        agent_response: Final response from the selected agent
        portfolio_data: Optional user portfolio (ticker -> allocation %)
        financial_goals: Optional user financial goals
        market_data_cache: Cached market data to avoid redundant API calls
        error: Any error message from agent execution
    """
    messages: Annotated[List[Message], operator.add]
    user_query: str
    current_agent: str
    retrieved_context: str
    agent_response: str
    portfolio_data: Optional[Dict[str, Any]]
    financial_goals: Optional[Dict[str, Any]]
    market_data_cache: Optional[Dict[str, Any]]
    error: Optional[str]


def create_initial_state(user_query: str, history: Optional[List[Message]] = None) -> AgentState:
    """Create a fresh agent state for a new query."""
    return AgentState(
        messages=history or [],
        user_query=user_query,
        current_agent="",
        retrieved_context="",
        agent_response="",
        portfolio_data=None,
        financial_goals=None,
        market_data_cache=None,
        error=None,
    )
