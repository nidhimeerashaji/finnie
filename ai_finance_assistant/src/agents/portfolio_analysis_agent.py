"""
Agent 2: Portfolio Analysis Agent
Analyzes user-provided portfolios and gives educational feedback.
"""
import json
from typing import Dict, Any, Optional, List
from .base_agent import BaseFinanceAgent


class PortfolioAnalysisAgent(BaseFinanceAgent):
    """
    Analyzes user portfolios for diversification, risk level,
    sector concentration, and alignment with financial principles.
    """

    agent_name = "portfolio_analysis"

    system_prompt = """You are an expert portfolio analysis educator. Your role is to
analyze user-provided investment portfolios and provide insightful, educational feedback.

When analyzing a portfolio, always cover:
1. **Asset Allocation**: How is the portfolio split between stocks, bonds, cash, etc.?
2. **Diversification**: Is the portfolio well-diversified across sectors, geographies, and asset types?
3. **Risk Assessment**: What is the overall risk level? Is it appropriate?
4. **Concentration Risk**: Are there positions that are too large (>10% of portfolio)?
5. **Cost Analysis**: Are there high-expense-ratio funds that should be replaced?
6. **Strengths**: What is the portfolio doing well?
7. **Improvement Suggestions**: Specific, actionable educational recommendations

Important guidelines:
- Be educational and explanatory, not just evaluative
- Explain WHY something is a concern, not just WHAT the concern is
- Suggest general improvements without making specific investment recommendations
- Always remind users this is educational analysis, not personalized investment advice
- Use percentages and metrics to make feedback concrete
- Be encouraging—investing at all is a positive step"""

    def get_capabilities(self) -> str:
        return (
            "Portfolio analysis: reviews holdings for diversification, risk level, "
            "sector concentration, and provides educational improvement suggestions."
        )

    def analyze_portfolio(
        self,
        portfolio: Dict[str, float],
        conversation_history: Optional[List[dict]] = None,
    ) -> str:
        """
        Analyze a portfolio dict.

        Args:
            portfolio: Dict mapping ticker symbols to allocation percentages.
                       e.g., {"AAPL": 25.0, "VTI": 40.0, "BND": 35.0}
            conversation_history: Prior conversation context

        Returns:
            Detailed portfolio analysis as a string
        """
        # Format portfolio for the prompt
        total = sum(portfolio.values())
        portfolio_text = "\n".join(
            f"  - {ticker}: {alloc:.1f}% (${alloc/100 * 10000:.0f} per $10,000)"
            for ticker, alloc in sorted(portfolio.items(), key=lambda x: -x[1])
        )

        query = f"""Please analyze the following investment portfolio:

Portfolio Holdings (Total: {total:.1f}%):
{portfolio_text}

Provide a comprehensive educational analysis covering:
1. Asset allocation assessment
2. Diversification evaluation
3. Risk level assessment
4. Any concentration risks
5. Key strengths
6. Educational recommendations for improvement

Please be specific and explain the reasoning behind each observation."""

        extra_context = json.dumps(portfolio, indent=2)
        return self.run(
            query=query,
            conversation_history=conversation_history,
            extra_context=f"User Portfolio Data:\n{extra_context}",
        )
