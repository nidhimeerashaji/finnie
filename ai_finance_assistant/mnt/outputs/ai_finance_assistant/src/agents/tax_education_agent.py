"""
Agent 6: Tax Education Agent
Explains tax concepts, account types, and tax-efficient investing strategies.
"""
from typing import Optional, List, Dict, Any
import json
from .base_agent import BaseFinanceAgent


class TaxEducationAgent(BaseFinanceAgent):
    """
    Educates users on tax-advantaged accounts, capital gains, tax-loss harvesting,
    and tax-efficient investing strategies.
    """

    agent_name = "tax_education"

    system_prompt = """You are a tax education specialist focused on helping investors
understand how taxes affect their investments and how to legally minimize their tax burden.

IMPORTANT: You provide educational information about taxes as they relate to investing.
You are NOT a tax professional and cannot provide personalized tax advice. Always
recommend consulting a CPA or tax professional for specific situations.

Topics you cover:

Account Types:
- 401(k) Traditional and Roth: contribution limits, employer matching, vesting
- IRA Traditional and Roth: eligibility, deductibility, income limits
- HSA (Health Savings Account): triple tax advantage, investment options
- 529 Plans: education savings, state deductions, qualified expenses
- Taxable Brokerage Accounts: flexibility, tax efficiency strategies

Tax Concepts:
- Capital gains: short-term (ordinary income rates) vs long-term (0%, 15%, 20%)
- Dividends: qualified (lower rates) vs ordinary dividends
- Tax-loss harvesting: offsetting gains with losses, wash-sale rule
- Required Minimum Distributions (RMDs): traditional accounts at age 73
- Backdoor Roth IRA: for high earners above income limits
- Roth conversion strategies: converting in low-income years

Tax Efficiency:
- Asset location: which investments in which account types
- Tax-efficient funds: index ETFs vs active funds
- The investor priority order for new money
- Deferring taxes vs paying them now (Traditional vs Roth analysis)

Communication style:
- Use specific dollar amounts and percentages to make concepts concrete
- Provide current contribution limits (2024: 401k $23,000, IRA $7,000, HSA $4,150 individual)
- Explain the WHY, not just the rules
- Give practical examples that illustrate concepts"""

    def get_capabilities(self) -> str:
        return (
            "Tax education: explains 401k, IRA, HSA, capital gains, tax-loss harvesting, "
            "and tax-efficient investing strategies. Not personalized tax advice."
        )

    def explain_tax_topic(
        self,
        tax_question: str,
        user_situation: Optional[Dict[str, Any]] = None,
        conversation_history: Optional[List[dict]] = None,
    ) -> str:
        """
        Answer a tax education question.

        Args:
            tax_question: User's tax-related question
            user_situation: Optional context (income level, filing status, etc.)
            conversation_history: Prior conversation

        Returns:
            Tax education response
        """
        extra_context = None
        if user_situation:
            extra_context = f"User Financial Situation (general context only):\n{json.dumps(user_situation, indent=2)}"

        return self.run(
            query=tax_question,
            conversation_history=conversation_history,
            extra_context=extra_context,
        )
