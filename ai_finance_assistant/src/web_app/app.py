"""
AI Finance Assistant - Streamlit Web Application
Multi-tab interface: Chat | Portfolio Analysis | Market Overview | Goal Planning
"""
import os
import sys
import logging

# Add project root to path so src imports work
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dotenv import load_dotenv

load_dotenv()
from src.workflow.router import FinanceWorkflow
from src.utils.market_data import MarketDataService
from src.utils.helpers import (
    format_currency,
    format_percentage,
    calculate_future_value,
    calculate_monthly_savings_needed,
    classify_risk_profile,
    get_env,
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ─── Page configuration ────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Finance Assistant",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        padding: 2rem;
        border-radius: 12px;
        margin-bottom: 1.5rem;
        text-align: center;
    }
    .main-header h1 { color: #e94560; margin: 0; font-size: 2.5rem; }
    .main-header p { color: #a8b2d8; margin: 0.5rem 0 0; font-size: 1.1rem; }

    .metric-card {
        background: #1e2a3a;
        border: 1px solid #2d3f55;
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
    }
    .agent-badge {
        display: inline-block;
        background: #0f3460;
        color: #e94560;
        padding: 2px 10px;
        border-radius: 12px;
        font-size: 0.8rem;
        margin-bottom: 0.5rem;
    }
    .stChatMessage { border-radius: 10px; }
    .disclaimer {
        background: #1a1a2e;
        border-left: 4px solid #e94560;
        padding: 0.8rem 1rem;
        border-radius: 0 8px 8px 0;
        font-size: 0.85rem;
        color: #a8b2d8;
        margin-top: 1rem;
    }
</style>
""", unsafe_allow_html=True)


# ─── Session state initialization ─────────────────────────────────────────────
def init_session():
    if "conversation_history" not in st.session_state:
        st.session_state.conversation_history = []
    if "workflow" not in st.session_state:
        st.session_state.workflow = None
    if "market_service" not in st.session_state:
        st.session_state.market_service = MarketDataService()
    if "portfolio" not in st.session_state:
        st.session_state.portfolio = {}
    if "last_agent" not in st.session_state:
        st.session_state.last_agent = ""


def get_workflow() -> FinanceWorkflow:
    """Lazily initialize the workflow (heavy—only once per session)."""
    if st.session_state.workflow is None:
        with st.spinner("🔧 Initializing AI agents and knowledge base..."):
            st.session_state.workflow = FinanceWorkflow()
    return st.session_state.workflow


# ─── Sidebar ──────────────────────────────────────────────────────────────────
def render_sidebar():
    with st.sidebar:
        st.markdown("## 💰 AI Finance Assistant")
        st.markdown("*Democratizing Financial Literacy*")
        st.divider()

        # API key status (prefers Streamlit secrets, then environment)
        api_key = get_env("ANTHROPIC_API_KEY")
        if api_key:
            st.success("✅ Claude API Connected")
        else:
            st.error("❌ ANTHROPIC_API_KEY not set")
            st.info("Set your API key in the .env file or Streamlit secrets (secrets.toml)")

        av_key = get_env("ALPHA_VANTAGE_API_KEY")
        if av_key:
            st.success("✅ Alpha Vantage Connected")
        else:
            st.warning("⚠️ Alpha Vantage key optional")

        st.divider()

        # Agent descriptions
        st.markdown("### 🤖 Specialized Agents")
        agents = {
            "💬 Finance Q&A": "General financial education",
            "📊 Portfolio Analysis": "Portfolio review & feedback",
            "📈 Market Analysis": "Real-time market insights",
            "🎯 Goal Planning": "Financial goal setting",
            "📰 News Synthesizer": "Market news context",
            "🏦 Tax Education": "Tax strategy education",
        }
        for name, desc in agents.items():
            st.markdown(f"**{name}**  \n{desc}")

        st.divider()

        if st.button("🗑️ Clear Conversation", use_container_width=True):
            st.session_state.conversation_history = []
            st.rerun()

        st.markdown("""
<div class="disclaimer">
⚠️ <b>Disclaimer:</b> This tool provides financial <i>education only</i>, not personalized
investment advice. Always consult a qualified financial advisor.
</div>
""", unsafe_allow_html=True)


# ─── Tab 1: Chat Interface ─────────────────────────────────────────────────────
def render_chat_tab():
    st.markdown("""
<div class="main-header">
    <h1>💰 AI Finance Assistant</h1>
    <p>Ask me anything about investing, markets, taxes, or financial planning</p>
</div>
""", unsafe_allow_html=True)

    # Display conversation history
    for msg in st.session_state.conversation_history:
        with st.chat_message(msg["role"]):
            if msg["role"] == "assistant" and "agent" in msg:
                st.markdown(f'<span class="agent-badge">🤖 {msg["agent"].replace("_", " ").title()}</span>',
                           unsafe_allow_html=True)
            st.markdown(msg["content"])

    # Example questions
    if not st.session_state.conversation_history:
        st.markdown("### 💡 Try asking:")
        cols = st.columns(2)
        example_questions = [
            "What's the difference between a Roth IRA and Traditional IRA?",
            "How much do I need to save for retirement?",
            "What is dollar-cost averaging and should I use it?",
            "How does the Federal Reserve affect stock prices?",
            "What is a good asset allocation for a 30-year-old?",
            "Explain capital gains tax and how to minimize it",
        ]
        for i, q in enumerate(example_questions):
            col = cols[i % 2]
            if col.button(f"❓ {q}", key=f"example_{i}", use_container_width=True):
                st.session_state._pending_query = q
                st.rerun()

    # Handle pending query from example buttons
    if hasattr(st.session_state, "_pending_query"):
        query = st.session_state._pending_query
        del st.session_state._pending_query
        process_chat_query(query)

    # Chat input
    if prompt := st.chat_input("Ask a financial question..."):
        process_chat_query(prompt)


def process_chat_query(query: str):
    """Process a chat query through the workflow and update UI."""
    # Add user message to history
    st.session_state.conversation_history.append({
        "role": "user",
        "content": query,
    })

    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        with st.spinner("🤔 Thinking..."):
            try:
                workflow = get_workflow()

                # Build history for workflow (exclude last user message, it's the current query)
                history = [
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.conversation_history[:-1]
                ]

                result = workflow.run(
                    query=query,
                    conversation_history=history,
                )

                response = result["response"]
                agent_used = result["agent_used"]
                st.session_state.last_agent = agent_used

                # Display agent badge and response
                st.markdown(
                    f'<span class="agent-badge">🤖 {agent_used.replace("_", " ").title()}</span>',
                    unsafe_allow_html=True
                )
                st.markdown(response)

                # Save to history
                st.session_state.conversation_history.append({
                    "role": "assistant",
                    "content": response,
                    "agent": agent_used,
                })

            except Exception as e:
                error_msg = f"Sorry, I encountered an error: {str(e)}"
                st.error(error_msg)
                logger.error(f"Chat error: {e}")


# ─── Tab 2: Portfolio Analysis ─────────────────────────────────────────────────
def render_portfolio_tab():
    st.header("📊 Portfolio Analysis Dashboard")
    st.markdown("Enter your portfolio holdings to get an AI-powered educational analysis.")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("📥 Enter Your Portfolio")
        st.markdown("Add your holdings below (ticker symbol and percentage):")

        # Dynamic portfolio input
        if "portfolio_rows" not in st.session_state:
            st.session_state.portfolio_rows = [
                {"ticker": "VTI", "pct": 40.0},
                {"ticker": "VXUS", "pct": 20.0},
                {"ticker": "BND", "pct": 30.0},
                {"ticker": "AAPL", "pct": 10.0},
            ]

        portfolio = {}
        rows_to_delete = []

        for i, row in enumerate(st.session_state.portfolio_rows):
            c1, c2, c3 = st.columns([2, 2, 1])
            ticker = c1.text_input("Ticker", value=row["ticker"], key=f"ticker_{i}").upper().strip()
            pct = c2.number_input("Allocation %", 0.0, 100.0, row["pct"], 0.5, key=f"pct_{i}")
            if c3.button("❌", key=f"del_{i}"):
                rows_to_delete.append(i)
            if ticker:
                portfolio[ticker] = pct

        # Remove deleted rows
        for idx in sorted(rows_to_delete, reverse=True):
            st.session_state.portfolio_rows.pop(idx)

        if st.button("➕ Add Holding"):
            st.session_state.portfolio_rows.append({"ticker": "", "pct": 5.0})
            st.rerun()

        total_pct = sum(portfolio.values())
        if abs(total_pct - 100) > 1:
            st.warning(f"⚠️ Total allocation: {total_pct:.1f}% (should be 100%)")
        else:
            st.success(f"✅ Total allocation: {total_pct:.1f}%")

        analyze_btn = st.button("🔍 Analyze Portfolio", type="primary", use_container_width=True)

    with col2:
        if portfolio:
            st.subheader("📊 Allocation Chart")
            df = pd.DataFrame(
                [(t, p) for t, p in portfolio.items() if p > 0],
                columns=["Ticker", "Allocation %"]
            )
            if not df.empty:
                fig = px.pie(
                    df, values="Allocation %", names="Ticker",
                    color_discrete_sequence=px.colors.sequential.Plasma_r,
                    hole=0.4,
                )
                fig.update_layout(
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    legend=dict(font=dict(color="white")),
                    margin=dict(t=20, b=20, l=20, r=20),
                )
                st.plotly_chart(fig, use_container_width=True)

                # Summary metrics
                m1, m2, m3 = st.columns(3)
                m1.metric("Holdings", len([t for t, p in portfolio.items() if p > 0]))
                m2.metric("Total", f"{total_pct:.1f}%")
                largest = max(portfolio.items(), key=lambda x: x[1]) if portfolio else ("—", 0)
                m3.metric("Largest Position", f"{largest[0]}: {largest[1]:.1f}%")

    # Analysis results
    if analyze_btn and portfolio:
        st.divider()
        st.subheader("🤖 AI Portfolio Analysis")
        valid_portfolio = {t: p for t, p in portfolio.items() if p > 0}

        with st.spinner("📊 Analyzing your portfolio..."):
            from src.agents.portfolio_analysis_agent import PortfolioAnalysisAgent
            agent = PortfolioAnalysisAgent()
            analysis = agent.analyze_portfolio(valid_portfolio)

        st.markdown(analysis)

        # Fetch live prices for portfolio tickers
        st.divider()
        st.subheader("💹 Live Portfolio Prices")
        with st.spinner("Fetching live prices..."):
            market_svc = st.session_state.market_service
            quotes = market_svc.get_multiple_quotes(list(valid_portfolio.keys()))

        price_data = []
        for ticker, quote in quotes.items():
            if "error" not in quote:
                price_data.append({
                    "Ticker": ticker,
                    "Company": quote.get("company_name", ticker)[:25],
                    "Price": f"${quote.get('price', 0):,.2f}",
                    "Change %": format_percentage(quote.get("change_pct", 0)),
                    "Allocation": f"{valid_portfolio.get(ticker, 0):.1f}%",
                    "Sector": quote.get("sector", "N/A"),
                })

        if price_data:
            df_prices = pd.DataFrame(price_data)
            st.dataframe(df_prices, use_container_width=True, hide_index=True)


# ─── Tab 3: Market Overview ────────────────────────────────────────────────────
def render_market_tab():
    st.header("📈 Market Overview")

    col_refresh, col_info = st.columns([1, 3])
    with col_refresh:
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.rerun()
    with col_info:
        st.caption("Data provided by Yahoo Finance via yFinance. Cached for 5 minutes.")

    market_svc = st.session_state.market_service

    # Major indices
    st.subheader("🌍 Major Indices")
    with st.spinner("Fetching market data..."):
        overview = market_svc.get_market_overview()

    index_cols = st.columns(4)
    index_names = ["S&P 500", "NASDAQ", "Dow Jones", "VIX (Fear Index)"]

    for i, name in enumerate(index_names):
        data = overview.get(name, {})
        if "error" not in data and data.get("price", 0) > 0:
            price = data["price"]
            change_pct = data["change_pct"]
            direction = data["direction"]
            color = "normal" if change_pct >= 0 else "inverse"
            index_cols[i].metric(
                label=name,
                value=f"{price:,.2f}",
                delta=f"{direction} {abs(change_pct):.2f}%",
                delta_color=color,
            )
        else:
            index_cols[i].metric(name, "N/A", delta="Unavailable")

    # Other assets
    other_cols = st.columns(3)
    other_names = ["10-Year Treasury", "Gold", "Crude Oil"]
    for i, name in enumerate(other_names):
        data = overview.get(name, {})
        if "error" not in data and data.get("price", 0) > 0:
            price = data["price"]
            change_pct = data["change_pct"]
            other_cols[i].metric(
                label=name,
                value=f"{price:,.2f}",
                delta=f"{change_pct:+.2f}%",
            )

    st.divider()

    # Sector performance
    st.subheader("🏭 Sector Performance (Today)")
    with st.spinner("Fetching sector data..."):
        sectors = market_svc.get_sector_performance()

    sector_items = [(k, v) for k, v in sectors.items() if k != "timestamp" and "error" not in v]
    if sector_items:
        sector_df = pd.DataFrame([
            {
                "Sector": name,
                "ETF": data.get("etf", ""),
                "Price": data.get("price", 0),
                "Change %": data.get("change_pct", 0),
            }
            for name, data in sector_items
        ]).sort_values("Change %", ascending=False)

        colors = ["#00ff88" if c >= 0 else "#ff4444" for c in sector_df["Change %"]]

        fig = go.Figure(go.Bar(
            x=sector_df["Sector"],
            y=sector_df["Change %"],
            marker_color=colors,
            text=[f"{c:+.2f}%" for c in sector_df["Change %"]],
            textposition="outside",
        ))
        fig.update_layout(
            title="Sector ETF Daily Performance",
            xaxis_title="",
            yaxis_title="Change %",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(14,17,23,0.9)",
            font=dict(color="white"),
            xaxis=dict(tickangle=-30, gridcolor="#2d3f55"),
            yaxis=dict(gridcolor="#2d3f55"),
            height=400,
        )
        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Individual stock lookup
    st.subheader("🔍 Stock Lookup")
    lookup_col, _ = st.columns([1, 2])
    with lookup_col:
        ticker_input = st.text_input("Enter ticker symbol (e.g., AAPL, TSLA, SPY)", "").upper().strip()
        lookup_btn = st.button("🔍 Look Up", type="primary")

    if lookup_btn and ticker_input:
        with st.spinner(f"Fetching data for {ticker_input}..."):
            quote = market_svc.get_stock_quote(ticker_input)
            hist = market_svc.get_historical_data(ticker_input, period="6mo")

        if "error" in quote:
            st.error(f"Could not fetch data for {ticker_input}: {quote['error']}")
        else:
            st.markdown(f"### {quote['company_name']} ({ticker_input})")

            m1, m2, m3, m4, m5 = st.columns(5)
            m1.metric("Price", f"${quote['price']:,.2f}",
                      delta=f"{quote['change_pct']:+.2f}%")
            m2.metric("52W High", f"${quote['52w_high']:,.2f}")
            m3.metric("52W Low", f"${quote['52w_low']:,.2f}")
            m4.metric("P/E Ratio", f"{quote['pe_ratio']:.1f}" if quote.get('pe_ratio') else "N/A")
            m5.metric("Div. Yield", f"{quote['dividend_yield']:.2f}%" if quote.get('dividend_yield') else "N/A")

            info_cols = st.columns(3)
            info_cols[0].markdown(f"**Sector:** {quote.get('sector', 'N/A')}")
            info_cols[1].markdown(f"**Industry:** {quote.get('industry', 'N/A')}")
            info_cols[2].markdown(f"**Beta:** {quote.get('beta', 'N/A')}")

            if hist is not None and not hist.empty:
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=hist.index,
                    y=hist["Close"],
                    mode="lines",
                    name=ticker_input,
                    line=dict(color="#e94560", width=2),
                    fill="tozeroy",
                    fillcolor="rgba(233,69,96,0.1)",
                ))
                fig.update_layout(
                    title=f"{ticker_input} - 6 Month Price History",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(14,17,23,0.9)",
                    font=dict(color="white"),
                    xaxis=dict(gridcolor="#2d3f55"),
                    yaxis=dict(gridcolor="#2d3f55", title="Price ($)"),
                    height=350,
                )
                st.plotly_chart(fig, use_container_width=True)

            # Ask market agent
            if st.button(f"🤖 Get AI Analysis for {ticker_input}"):
                with st.spinner("Getting AI market analysis..."):
                    workflow = get_workflow()
                    result = workflow.run(
                        query=f"Provide an educational analysis of {ticker_input} ({quote['company_name']}) "
                              f"as an investment. Current price: ${quote['price']:.2f}, "
                              f"P/E: {quote.get('pe_ratio', 'N/A')}, Sector: {quote.get('sector', 'N/A')}.",
                        market_data_cache=quote,
                    )
                st.markdown(result["response"])


# ─── Tab 4: Goal Planning ──────────────────────────────────────────────────────
def render_goal_tab():
    st.header("🎯 Financial Goal Planner")
    st.markdown("Define your financial goals and get a personalized educational plan.")

    with st.form("goal_form"):
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("👤 Your Profile")
            age = st.slider("Your Age", 18, 70, 30)
            annual_income = st.number_input("Annual Income ($)", 20_000, 500_000, 75_000, 5_000)
            current_savings = st.number_input("Current Savings/Investments ($)", 0, 2_000_000, 10_000, 1_000)
            monthly_savings = st.number_input("Monthly Amount You Can Save ($)", 0, 20_000, 500, 50)

        with col2:
            st.subheader("🎯 Your Goal")
            goal_type = st.selectbox(
                "Goal Type",
                ["Retirement", "Home Down Payment", "Emergency Fund", "Education Fund",
                 "Financial Independence", "Vacation/Travel", "Business Start-up", "Custom"]
            )
            goal_amount = st.number_input("Target Amount ($)", 1_000, 5_000_000, 500_000, 10_000)
            years_to_goal = st.slider("Time Horizon (Years)", 1, 40, 20)
            risk_score = st.slider(
                "Risk Tolerance (1=Very Conservative → 10=Very Aggressive)",
                1, 10, 6
            )
            goal_description = st.text_area(
                "Describe your goal in detail (optional):",
                placeholder="e.g., I want to retire at 55 with enough to travel and cover healthcare...",
                height=80,
            )

        submitted = st.form_submit_button("📊 Generate My Plan", type="primary", use_container_width=True)

    if submitted:
        risk_profile = classify_risk_profile(risk_score)

        # Calculate projections
        annual_return_optimistic = 0.10  # 10%
        annual_return_base = 0.08        # 8%
        annual_return_conservative = 0.05  # 5%

        fv_optimistic = calculate_future_value(current_savings, monthly_savings, annual_return_optimistic, years_to_goal)
        fv_base = calculate_future_value(current_savings, monthly_savings, annual_return_base, years_to_goal)
        fv_conservative = calculate_future_value(current_savings, monthly_savings, annual_return_conservative, years_to_goal)

        monthly_needed = calculate_monthly_savings_needed(goal_amount, current_savings, annual_return_base, years_to_goal)

        # Display projections
        st.divider()
        st.subheader("📊 Your Projection Summary")

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Risk Profile", risk_profile["profile"])
        m2.metric("Projected Value (Base 8%)", format_currency(fv_base))
        m3.metric("Monthly Savings Needed", format_currency(monthly_needed))
        m4.metric("Your Goal", format_currency(goal_amount))

        # Recommended allocation
        st.markdown(f"""
**Recommended Portfolio Allocation for {risk_profile['profile']} Profile:**
- 📈 Stocks: **{risk_profile['stocks']}%**
- 🏦 Bonds: **{risk_profile['bonds']}%**
- 💵 Cash/Other: **{risk_profile['cash']}%**

*{risk_profile['description']}*
""")

        # Growth chart
        years_range = list(range(0, years_to_goal + 1))

        fig = go.Figure()
        for label, rate, color in [
            ("Optimistic (10%)", annual_return_optimistic, "#00ff88"),
            ("Base Case (8%)", annual_return_base, "#e94560"),
            ("Conservative (5%)", annual_return_conservative, "#ffa500"),
        ]:
            values = [
                calculate_future_value(current_savings, monthly_savings, rate, y)
                for y in years_range
            ]
            fig.add_trace(go.Scatter(
                x=years_range, y=values,
                name=label, line=dict(color=color, width=2),
            ))

        fig.add_hline(
            y=goal_amount, line_dash="dash",
            line_color="white", annotation_text=f"Goal: {format_currency(goal_amount)}",
        )
        fig.update_layout(
            title=f"Portfolio Growth Projection - {goal_type}",
            xaxis_title="Years",
            yaxis_title="Portfolio Value ($)",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(14,17,23,0.9)",
            font=dict(color="white"),
            xaxis=dict(gridcolor="#2d3f55"),
            yaxis=dict(gridcolor="#2d3f55"),
            legend=dict(bgcolor="rgba(0,0,0,0.5)"),
            height=400,
        )
        st.plotly_chart(fig, use_container_width=True)

        # AI Goal Plan
        st.divider()
        st.subheader("🤖 AI-Generated Financial Plan")

        full_goal = (
            f"{goal_type} goal of {format_currency(goal_amount)} in {years_to_goal} years. "
            f"Age: {age}, Annual Income: {format_currency(annual_income)}, "
            f"Current Savings: {format_currency(current_savings)}, "
            f"Monthly Savings: {format_currency(monthly_savings)}, "
            f"Risk Tolerance: {risk_score}/10 ({risk_profile['profile']}). "
            + (goal_description if goal_description else "")
        )

        with st.spinner("📋 Creating your personalized plan..."):
            workflow = get_workflow()
            result = workflow.run(
                query=full_goal,
                financial_goals={
                    "age": age,
                    "annual_income": annual_income,
                    "current_savings": current_savings,
                    "monthly_savings": monthly_savings,
                    "risk_tolerance": risk_score,
                    "risk_profile": risk_profile["profile"],
                    "goal_type": goal_type,
                    "goal_amount": goal_amount,
                    "years_to_goal": years_to_goal,
                },
            )

        st.markdown(result["response"])


# ─── Main App ──────────────────────────────────────────────────────────────────
def main():
    init_session()
    render_sidebar()

    tab1, tab2, tab3, tab4 = st.tabs([
        "💬 Chat",
        "📊 Portfolio Analysis",
        "📈 Market Overview",
        "🎯 Goal Planning",
    ])

    with tab1:
        render_chat_tab()
    with tab2:
        render_portfolio_tab()
    with tab3:
        render_market_tab()
    with tab4:
        render_goal_tab()


if __name__ == "__main__":
    main()
