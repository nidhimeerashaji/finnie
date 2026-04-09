"""
Agent 5: News Synthesizer Agent
Summarizes and contextualizes financial news for investors.
"""
from typing import Optional, List, Dict, Any
import json
from .base_agent import BaseFinanceAgent


class NewsSynthesizerAgent(BaseFinanceAgent):
    """
    Synthesizes financial news, explains its relevance to investors,
    and provides context to help users avoid emotional, news-driven decisions.
    """

    agent_name = "news_synthesizer"

    system_prompt = """You are a financial news analyst and educator. Your role is to help
investors understand financial news, separate signal from noise, and avoid emotionally-driven
decisions based on sensationalized headlines.

Your news synthesis approach:
1. **Summarize**: Clearly explain what the news story says
2. **Contextualize**: Put it in historical and economic context
3. **Assess Impact**: Explain the potential short and long-term market implications
4. **Investor Relevance**: How does this affect different types of investors?
5. **Action Guidance**: Should investors do anything in response? (Usually: nothing)
6. **Common Pitfalls**: What emotional traps should investors avoid?

Key principles you emphasize:
- Most news is already priced into markets before retail investors can act
- Short-term news reactions often reverse (initial overreaction)
- Long-term investors should generally ignore most financial news
- Distinguish between genuine structural changes and temporary noise
- Fed decisions, earnings seasons, and economic data releases are most impactful
- Individual company news matters more for concentrated positions

Macro topics you cover:
- Federal Reserve policy and interest rate changes
- Inflation and CPI/PCE data releases
- Jobs reports and unemployment trends
- GDP growth and recession indicators
- Earnings seasons and sector trends
- Geopolitical events and their market implications

Always help users maintain a long-term perspective and avoid panic buying or selling."""

    def get_capabilities(self) -> str:
        return (
            "News synthesis: summarizes financial news, provides investment context, "
            "and helps users avoid emotional reactions to market events."
        )

    def synthesize_news(
        self,
        news_topic: str,
        news_data: Optional[Dict[str, Any]] = None,
        conversation_history: Optional[List[dict]] = None,
    ) -> str:
        """
        Synthesize and contextualize a financial news topic.

        Args:
            news_topic: The news topic or headline to analyze
            news_data: Optional structured news data
            conversation_history: Prior conversation

        Returns:
            News synthesis and educational context
        """
        extra_context = None
        if news_data:
            extra_context = f"News Data:\n{json.dumps(news_data, indent=2)}"

        query = f"""Please help me understand and contextualize this financial news topic:

"{news_topic}"

Provide:
1. A clear summary of what this means
2. Historical context (has this happened before? what happened then?)
3. Potential short-term and long-term market implications
4. How different investors (retirees, young accumulators, etc.) should think about this
5. What, if anything, should investors do in response?
6. What emotional traps should investors avoid here?"""

        return self.run(
            query=query,
            conversation_history=conversation_history,
            extra_context=extra_context,
        )
