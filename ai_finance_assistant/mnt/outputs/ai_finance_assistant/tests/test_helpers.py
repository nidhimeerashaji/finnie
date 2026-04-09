"""
Unit tests for utility helper functions.
These tests have no external dependencies and run without API keys.
"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from src.utils.helpers import (
    format_currency,
    format_percentage,
    calculate_future_value,
    calculate_monthly_savings_needed,
    classify_risk_profile,
)


class TestFormatCurrency:
    def test_small_amount(self):
        assert format_currency(500) == "$500.00"

    def test_thousands(self):
        assert format_currency(1_500) == "$1,500.00"

    def test_millions(self):
        result = format_currency(2_500_000)
        assert "2.50M" in result

    def test_billions(self):
        result = format_currency(1_500_000_000)
        assert "1.50B" in result

    def test_zero(self):
        assert format_currency(0) == "$0.00"


class TestFormatPercentage:
    def test_positive(self):
        result = format_percentage(5.25)
        assert "+5.25%" == result

    def test_negative(self):
        result = format_percentage(-3.14)
        assert "-3.14%" == result

    def test_no_sign(self):
        result = format_percentage(5.0, include_sign=False)
        assert "+" not in result

    def test_zero(self):
        result = format_percentage(0.0)
        assert "0.00%" in result


class TestCalculateFutureValue:
    def test_zero_contribution(self):
        # $10,000 at 8% for 10 years, no contributions
        fv = calculate_future_value(10_000, 0, 0.08, 10)
        assert abs(fv - 21_589.25) < 1.0  # ~$21,589

    def test_zero_principal(self):
        # $0 start, $500/month at 8% for 10 years
        fv = calculate_future_value(0, 500, 0.08, 10)
        assert fv > 90_000  # Should grow significantly

    def test_zero_rate(self):
        # No returns, just contributions
        fv = calculate_future_value(1_000, 100, 0.0, 10)
        assert fv == pytest.approx(1_000 + 100 * 120, rel=0.01)

    def test_long_horizon(self):
        # The power of compounding over 30 years
        fv = calculate_future_value(10_000, 500, 0.08, 30)
        assert fv > 700_000  # Should be well over $700k

    def test_positive_values(self):
        fv = calculate_future_value(5_000, 200, 0.07, 20)
        assert fv > 0


class TestCalculateMonthlySavingsNeeded:
    def test_already_have_enough(self):
        # Already have more than the goal
        needed = calculate_monthly_savings_needed(100_000, 200_000, 0.08, 10)
        assert needed == 0.0

    def test_basic_goal(self):
        # Need $100k in 10 years, have $0, 8% return
        needed = calculate_monthly_savings_needed(100_000, 0, 0.08, 10)
        assert 500 < needed < 700  # Should be around $545/month

    def test_zero_rate(self):
        # No returns: $100k in 100 months = $1,000/month
        needed = calculate_monthly_savings_needed(100_000, 0, 0.0, round(100/12))
        assert needed > 0

    def test_partial_savings(self):
        # Have some savings, need less per month
        needed_no_savings = calculate_monthly_savings_needed(500_000, 0, 0.08, 20)
        needed_with_savings = calculate_monthly_savings_needed(500_000, 50_000, 0.08, 20)
        assert needed_with_savings < needed_no_savings


class TestClassifyRiskProfile:
    def test_very_conservative(self):
        profile = classify_risk_profile(1)
        assert profile["profile"] == "Very Conservative"
        assert profile["stocks"] == 20
        assert profile["bonds"] == 70

    def test_conservative(self):
        profile = classify_risk_profile(3)
        assert profile["profile"] == "Conservative"
        assert profile["stocks"] == 40

    def test_moderate(self):
        profile = classify_risk_profile(5)
        assert profile["profile"] == "Moderate"
        assert profile["stocks"] == 60

    def test_moderately_aggressive(self):
        profile = classify_risk_profile(7)
        assert profile["profile"] == "Moderately Aggressive"
        assert profile["stocks"] == 80

    def test_aggressive(self):
        profile = classify_risk_profile(10)
        assert profile["profile"] == "Aggressive"
        assert profile["stocks"] == 95

    def test_allocations_sum_to_100(self):
        for score in range(1, 11):
            profile = classify_risk_profile(score)
            total = profile["stocks"] + profile["bonds"] + profile["cash"]
            assert total == 100, f"Profile for score {score} allocations sum to {total}"

    def test_description_present(self):
        profile = classify_risk_profile(6)
        assert "description" in profile
        assert len(profile["description"]) > 10


class TestFinancialArticles:
    def test_articles_loaded(self):
        from src.data.financial_articles import FINANCIAL_ARTICLES
        assert len(FINANCIAL_ARTICLES) >= 20

    def test_required_fields(self):
        from src.data.financial_articles import FINANCIAL_ARTICLES
        for article in FINANCIAL_ARTICLES:
            assert "id" in article
            assert "category" in article
            assert "title" in article
            assert "content" in article

    def test_categories_present(self):
        from src.data.financial_articles import FINANCIAL_ARTICLES
        categories = {a["category"] for a in FINANCIAL_ARTICLES}
        expected = {"basics", "portfolio", "market", "goals", "tax", "news"}
        assert expected.issubset(categories)

    def test_content_not_empty(self):
        from src.data.financial_articles import FINANCIAL_ARTICLES
        for article in FINANCIAL_ARTICLES:
            assert len(article["content"]) > 100, f"Article {article['id']} has very short content"


class TestAgentState:
    def test_create_initial_state(self):
        from src.core.state import create_initial_state
        state = create_initial_state("What is a Roth IRA?")
        assert state["user_query"] == "What is a Roth IRA?"
        assert state["messages"] == []
        assert state["current_agent"] == ""
        assert state["error"] is None

    def test_create_state_with_history(self):
        from src.core.state import create_initial_state, Message
        history = [
            Message(role="user", content="Hello"),
            Message(role="assistant", content="Hi there!"),
        ]
        state = create_initial_state("Follow-up question", history)
        assert len(state["messages"]) == 2
        assert state["messages"][0]["role"] == "user"
