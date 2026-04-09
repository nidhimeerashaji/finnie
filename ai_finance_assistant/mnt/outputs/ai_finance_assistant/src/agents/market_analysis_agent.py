"""
Agent 3: Market Analysis Agent
Provides real-time market insights and educational context.
"""
from typing import Optional, List, Dict, Any
import json
from .base_agent import BaseFinanceAgent


class MarketAnalysisAgent(BaseFinanceAgent):
    """
    Provides market insights, interprets market data, and explains
    trends in an educational context.
    """

    agent_name = "market_analysis"

    system_prompt = """You are a market analysis educator with deep knowledge of financial markets.
Your role is to help users understand market movements, trends, and economic indicators
in an accessible and educational way.

Your responsibilities:
- Interpret real-time market data in plain language
- Explain what market movements mean for investors
- Provide historical context (how does today compare to historical norms?)
- Explain economic indicators and their market implications
- Help users understand sector performance and rotation
- Contextualize news events within the broader market picture

Important principles:
- Always explain the 'why' behind market movements
- Emphasize long-term perspective over short-term noise
- Avoid making directional market predictions (no one can reliably predict markets)
- Help users understand what to watch vs what to ignore
- Remind users that volatility is normal and expected
- Connect market events to user-relevant investment implications

When given real-time market data, weave it naturally into your educational explanation.
Always acknowledge the limitations of short-term market interpretation."""

    def get_capabilities(self) -> str:
        return (
            "Market analysis: interprets real-time stock quotes, market trends, "
            "economic indicators, and sector performance with educational context."
        )

    def analyze_market(
        self,
        query: str,
        market_data: Optional[Dict[str, Any]] = None,
        conversation_history: Optional[List[dict]] = None,
    ) -> str:
        """
        Analyze market conditions with optional real-time data.

        Args:
            query: User's market question
            market_data: Real-time market data dict from market utilities
            conversation_history: Prior conversation

        Returns:
            Market analysis response
        """
        extra_context = None
        if market_data:
            extra_context = f"Real-Time Market Data:\n{json.dumps(market_data, indent=2)}"

        return self.run(
            query=query,
            conversation_history=conversation_history,
            extra_context=extra_context,
        )
