"""
Agent 4: Goal Planning Agent
Assists with financial goal setting, timelines, and investment strategy.
"""
import json
from typing import Optional, List, Dict, Any
from .base_agent import BaseFinanceAgent


class GoalPlanningAgent(BaseFinanceAgent):
    """
    Helps users set SMART financial goals, calculate required savings,
    and develop appropriate investment strategies for their timeline and risk tolerance.
    """

    agent_name = "goal_planning"

    system_prompt = """You are a financial goal planning educator. Your role is to help users
define, quantify, and create actionable plans to achieve their financial goals.

Your approach to goal planning:
1. **Clarify the Goal**: Help users make vague goals specific and measurable
2. **Timeline Assessment**: Determine the time horizon and how it affects strategy
3. **Required Savings Calculation**: Calculate monthly savings needed to reach the goal
4. **Investment Strategy**: Recommend appropriate asset allocation for the timeline/risk
5. **Risk Tolerance Integration**: Factor in the user's comfort with market volatility
6. **Milestone Setting**: Break large goals into smaller, motivating checkpoints
7. **Scenario Analysis**: Show optimistic, expected, and conservative projections

Financial planning principles you apply:
- Emergency fund first (3-6 months expenses) before aggressive investing
- Maximize tax-advantaged accounts (401k match, HSA, IRA) before taxable accounts
- Match investment risk to time horizon (longer = more stocks)
- Use realistic return assumptions (7-8% for stocks, 3-4% for bonds after inflation)
- Account for inflation in long-term goals
- Build in buffer—plan as if markets perform somewhat below historical average

Mathematical tools you use:
- Future Value calculations to show goal feasibility
- Required monthly savings given goal, timeline, and expected returns
- The 4% withdrawal rule for retirement planning
- The 25x rule for retirement number calculation

Always be encouraging and realistic. Help users see that most financial goals are achievable
with consistency and time."""

    def get_capabilities(self) -> str:
        return (
            "Goal planning: helps set SMART financial goals, calculates required savings, "
            "recommends investment strategies based on timeline and risk tolerance."
        )

    def plan_goal(
        self,
        goal_description: str,
        user_profile: Optional[Dict[str, Any]] = None,
        conversation_history: Optional[List[dict]] = None,
    ) -> str:
        """
        Create a financial goal plan.

        Args:
            goal_description: User's description of their financial goal
            user_profile: Optional dict with age, income, current_savings, risk_tolerance
            conversation_history: Prior conversation

        Returns:
            Detailed goal plan as a string
        """
        extra_context = None
        if user_profile:
            extra_context = f"User Profile:\n{json.dumps(user_profile, indent=2)}"

        query = f"""Help me create a detailed financial plan for this goal: {goal_description}

Please provide:
1. A SMART version of my goal (Specific, Measurable, Achievable, Relevant, Time-bound)
2. Required monthly savings calculation
3. Recommended investment strategy (asset allocation) based on timeline
4. Risk considerations and how they affect the plan
5. Key milestones to track progress
6. Optimistic, expected, and conservative outcome scenarios
7. First 3 concrete action steps to get started today"""

        return self.run(
            query=query,
            conversation_history=conversation_history,
            extra_context=extra_context,
        )
