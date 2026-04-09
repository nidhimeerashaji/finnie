# 💰 AI Finance Assistant

> **Democratizing Financial Literacy Through Intelligent Conversational AI**
> Capstone Project — Applied Agentic AI for SWEs (Interview Kickstart)

---

## Overview

The AI Finance Assistant is a production-ready multi-agent system that makes financial education accessible to everyone. It uses **Claude (Anthropic)** as its LLM, **LangGraph** for agent orchestration, **FAISS** for RAG-powered knowledge retrieval, **yFinance** for real-time market data, and **Streamlit** for the web interface.

---

## Architecture

```
User Query
    │
[LangGraph Router] ─ classifies intent with Claude
    │
    ├─ Finance Q&A Agent       → general financial education
    ├─ Portfolio Analysis Agent → portfolio review & metrics
    ├─ Market Analysis Agent    → real-time stock & market data
    ├─ Goal Planning Agent      → retirement, savings, goal math
    ├─ News Synthesizer Agent   → news context & interpretation
    └─ Tax Education Agent      → 401k, IRA, HSA, capital gains
         │
    [FAISS RAG] ─ retrieves relevant knowledge from 20+ articles
         │
    [Claude claude-sonnet-4-6] ─ generates educational response
         │
    [Streamlit UI] ─ displays response with agent attribution
```

### Project Structure

```
ai_finance_assistant/
├── src/
│   ├── agents/              # 6 specialized agent implementations
│   │   ├── base_agent.py    # Abstract base with RAG + Claude integration
│   │   ├── finance_qa_agent.py
│   │   ├── portfolio_analysis_agent.py
│   │   ├── market_analysis_agent.py
│   │   ├── goal_planning_agent.py
│   │   ├── news_synthesizer_agent.py
│   │   └── tax_education_agent.py
│   ├── core/                # LLM client and LangGraph state
│   │   ├── llm.py           # Claude client + call_claude()
│   │   └── state.py         # AgentState TypedDict
│   ├── data/                # Curated financial education articles
│   │   └── financial_articles.py  # 20+ articles across 6 categories
│   ├── rag/                 # FAISS vector store and retriever
│   │   ├── knowledge_base.py      # FAISS index + sentence-transformers
│   │   └── retriever.py           # Agent-aware RAG retriever
│   ├── utils/               # Helpers and market data
│   │   ├── market_data.py   # yFinance + Alpha Vantage service
│   │   └── helpers.py       # Financial math utilities
│   ├── web_app/             # Streamlit application
│   │   └── app.py           # 4-tab UI: Chat, Portfolio, Market, Goals
│   └── workflow/            # LangGraph orchestration
│       └── router.py        # StateGraph + intent classifier + agent nodes
├── tests/                   # Test suite
├── config.yaml              # Model and app configuration
├── requirements.txt
├── .env.example
└── README.md
```

---

## Quick Start

### 1. Clone and Set Up Environment

```bash
git clone <your-repo-url>
cd ai_finance_assistant

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure API Keys

```bash
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
# Optionally add ALPHA_VANTAGE_API_KEY for enhanced news data
```

Get your Anthropic API key at: https://console.anthropic.com/
Get a free Alpha Vantage key at: https://www.alphavantage.co/support/#api-key

### 3. Run the Application

```bash
streamlit run src/web_app/app.py
```

Open your browser to `http://localhost:8501`

---

## Features

### 💬 Chat Tab
- Multi-turn conversation with automatic agent routing
- Each response shows which agent handled it
- 6 example questions to get started

### 📊 Portfolio Analysis Tab
- Enter holdings (ticker + percentage)
- Interactive donut chart visualization
- AI-powered educational analysis
- Live price data for all holdings

### 📈 Market Overview Tab
- Real-time major index data (S&P 500, NASDAQ, Dow, VIX)
- Sector performance bar chart
- Individual stock lookup with 6-month price history
- AI analysis for any stock

### 🎯 Goal Planning Tab
- Input age, income, savings, and goal details
- Risk tolerance slider with automatic profile classification
- Three-scenario growth projection chart (optimistic/base/conservative)
- Monthly savings calculation
- AI-generated detailed financial plan

---

## The 6 Agents

| Agent | Triggers | Capabilities |
|-------|----------|-------------|
| Finance Q&A | General concepts, "what is...", "explain..." | Stocks, bonds, ETFs, compound interest, risk |
| Portfolio Analysis | "analyze my portfolio", "review my holdings" | Diversification, concentration risk, suggestions |
| Market Analysis | Stock tickers, "market today", "sector performance" | Real-time data interpretation, trends |
| Goal Planning | "retire at 55", "save for house", "how much do I need" | SMART goals, required savings, scenarios |
| News Synthesizer | Fed, earnings, economic news, "what does X mean" | Context, historical comparison, investor guidance |
| Tax Education | 401k, IRA, Roth, capital gains, HSA | Account types, strategies, tax efficiency |

---

## RAG Knowledge Base

The FAISS knowledge base is built from 20+ curated financial education articles across 6 categories:

- **basics**: Investing fundamentals, stocks vs bonds, ETFs, compound interest, dollar-cost averaging
- **portfolio**: Diversification, asset allocation, rebalancing, dividends, metrics
- **market**: How markets work, bull/bear markets, indicators, sector rotation
- **goals**: SMART goals, retirement planning, emergency funds, home buying
- **tax**: 401k/IRA/HSA/Roth, capital gains, tax-efficient investing, asset location
- **news**: How to interpret news, Fed policy, inflation impact

The FAISS index is built on first run (using `all-MiniLM-L6-v2` embeddings, 384 dimensions) and cached to disk at `data/faiss_index.pkl`.

---

## Configuration

Edit `config.yaml` to adjust:

```yaml
llm:
  model: claude-sonnet-4-6   # Claude model
  max_tokens: 2000
  temperature: 0.7

rag:
  embedding_model: all-MiniLM-L6-v2
  top_k: 3                   # Articles retrieved per query

market_data:
  cache_ttl: 300             # Cache duration in seconds
```

---

## Running Tests

```bash
pytest tests/ -v
```

---

## Evaluation Criteria Coverage

| Criterion | Implementation |
|-----------|----------------|
| Multi-Agent Architecture (10%) | 6 agents with clean separation via `base_agent.py` |
| LangGraph Workflow (10%) | `StateGraph` with conditional routing and state management |
| RAG Implementation (8%) | FAISS + sentence-transformers, category-aware retrieval |
| Real-time Data Integration (7%) | yFinance + Alpha Vantage with 5-min cache |
| Streamlit Application (10%) | 4-tab multi-page app with responsive design |
| Conversational Flow (8%) | Conversation history preserved across turns |
| Data Visualization (7%) | Plotly charts: portfolio pie, sector bars, price history, growth projections |
| Educational Content (8%) | 20+ articles, accurate financial information, disclaimers |
| Portfolio Analysis (7%) | Metrics, diversification analysis, live prices |
| Market Intelligence (5%) | Real-time indices, sector performance, stock lookup |
| Code Organization (5%) | Modular architecture, clean separation of concerns |
| Documentation (5%) | This README + inline docstrings |
| Testing (5%) | pytest test suite in `tests/` |

---

## Disclaimer

This application provides **financial education only**. It is not personalized investment advice. Always consult a qualified financial advisor before making investment decisions.
