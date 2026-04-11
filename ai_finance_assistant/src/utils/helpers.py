"""
Utility helper functions for financial calculations and formatting.
"""
from typing import Optional


def format_currency(amount: float, symbol: str = "$", decimals: int = 2) -> str:
    """Format a number as currency string."""
    if amount >= 1_000_000_000:
        return f"{symbol}{amount / 1_000_000_000:.2f}B"
    elif amount >= 1_000_000:
        return f"{symbol}{amount / 1_000_000:.2f}M"
    elif amount >= 1_000:
        return f"{symbol}{amount:,.{decimals}f}"
    return f"{symbol}{amount:.{decimals}f}"


def format_percentage(value: float, decimals: int = 2, include_sign: bool = True) -> str:
    """Format a float as a percentage string."""
    sign = "+" if value > 0 and include_sign else ""
    return f"{sign}{value:.{decimals}f}%"


def calculate_future_value(
    present_value: float,
    monthly_contribution: float,
    annual_rate: float,
    years: int,
) -> float:
    """
    Calculate the future value of an investment with regular monthly contributions.

    Args:
        present_value: Current portfolio value ($)
        monthly_contribution: Monthly contribution amount ($)
        annual_rate: Expected annual return rate (e.g., 0.08 for 8%)
        years: Investment horizon in years

    Returns:
        Projected future portfolio value ($)
    """
    monthly_rate = annual_rate / 12
    n_months = years * 12

    # Future value of existing lump sum
    fv_lump = present_value * (1 + monthly_rate) ** n_months

    # Future value of monthly contributions (annuity)
    if monthly_rate > 0:
        fv_contributions = monthly_contribution * (
            ((1 + monthly_rate) ** n_months - 1) / monthly_rate
        )
    else:
        fv_contributions = monthly_contribution * n_months

    return fv_lump + fv_contributions


def calculate_monthly_savings_needed(
    target_amount: float,
    current_savings: float,
    annual_rate: float,
    years: int,
) -> float:
    """
    Calculate the monthly savings needed to reach a target amount.

    Args:
        target_amount: Goal amount ($)
        current_savings: Current savings toward this goal ($)
        annual_rate: Expected annual return rate (e.g., 0.08 for 8%)
        years: Time horizon in years

    Returns:
        Required monthly contribution ($)
    """
    monthly_rate = annual_rate / 12
    n_months = years * 12

    # Future value of current savings
    fv_current = current_savings * (1 + monthly_rate) ** n_months

    # Remaining amount to fund through contributions
    remaining = target_amount - fv_current

    if remaining <= 0:
        return 0.0

    if monthly_rate > 0:
        monthly_needed = remaining * monthly_rate / ((1 + monthly_rate) ** n_months - 1)
    else:
        monthly_needed = remaining / n_months

    return max(0.0, monthly_needed)


def calculate_portfolio_metrics(holdings: dict) -> dict:
    """
    Calculate basic portfolio metrics from holdings dict.

    Args:
        holdings: {ticker: allocation_pct} e.g., {"VTI": 60, "BND": 40}

    Returns:
        Dict with metrics: total_allocation, largest_position, num_holdings,
                           concentration_risk
    """
    if not holdings:
        return {}

    total = sum(holdings.values())
    sorted_holdings = sorted(holdings.items(), key=lambda x: -x[1])

    top_holding_pct = sorted_holdings[0][1] if sorted_holdings else 0
    concentration_risk = "High" if top_holding_pct > 25 else "Moderate" if top_holding_pct > 15 else "Low"

    return {
        "total_allocation": total,
        "num_holdings": len(holdings),
        "largest_position": {"ticker": sorted_holdings[0][0], "pct": sorted_holdings[0][1]} if sorted_holdings else {},
        "smallest_position": {"ticker": sorted_holdings[-1][0], "pct": sorted_holdings[-1][1]} if sorted_holdings else {},
        "concentration_risk": concentration_risk,
        "is_fully_invested": abs(total - 100) < 1.0,
    }


def classify_risk_profile(risk_score: int) -> dict:
    """
    Classify investor risk profile.

    Args:
        risk_score: 1-10 where 1=very conservative, 10=very aggressive

    Returns:
        Dict with profile name, recommended_allocation, description
    """
    if risk_score <= 2:
        return {
            "profile": "Very Conservative",
            "stocks": 20, "bonds": 70, "cash": 10,
            "description": "Capital preservation is the top priority. Minimal volatility.",
        }
    elif risk_score <= 4:
        return {
            "profile": "Conservative",
            "stocks": 40, "bonds": 55, "cash": 5,
            "description": "Income-oriented with modest growth potential.",
        }
    elif risk_score <= 6:
        return {
            "profile": "Moderate",
            "stocks": 60, "bonds": 35, "cash": 5,
            "description": "Balanced approach balancing growth and stability.",
        }
    elif risk_score <= 8:
        return {
            "profile": "Moderately Aggressive",
            "stocks": 80, "bonds": 18, "cash": 2,
            "description": "Growth-focused with meaningful volatility accepted.",
        }
    else:
        return {
            "profile": "Aggressive",
            "stocks": 95, "bonds": 5, "cash": 0,
            "description": "Maximum growth potential with high volatility tolerance.",
        }




def get_env(key: str) -> str:
    """Retrieve a secret from Streamlit `st.secrets` first, then fall back to environment variables.

    Returns an empty string if the key is not found.
    This helper is intentionally lightweight and has no Streamlit import side-effects.
    """
    try:
        # Import here to avoid requiring Streamlit at module import time for CLI/tests
        import streamlit as _st
        if hasattr(_st, "secrets") and key in _st.secrets:
            return _st.secrets[key]
    except Exception:
        pass
    import os as _os
    return _os.getenv(key, "")
