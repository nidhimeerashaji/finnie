#!/bin/bash
# ─────────────────────────────────────────────────────────────────────────────
# push_to_github.sh
# Run this script from INSIDE the ai_finance_assistant folder:
#   chmod +x push_to_github.sh && ./push_to_github.sh
# ─────────────────────────────────────────────────────────────────────────────

set -e  # Exit on any error

REMOTE_URL="https://github.com/nidhimeerashaji/finnie.git"
BRANCH="main"

echo "🚀 Setting up Git and pushing to GitHub..."
echo "   Remote: $REMOTE_URL"
echo ""

# 1. Initialize git (safe to run even if already initialized)
git init
git checkout -b $BRANCH 2>/dev/null || git checkout $BRANCH 2>/dev/null || true

# 2. Stage everything
git add .

# 3. Initial commit
git commit -m "feat: initial commit — AI Finance Assistant

- 6 specialized agents (Finance Q&A, Portfolio Analysis, Market Analysis,
  Goal Planning, News Synthesizer, Tax Education)
- LangGraph workflow orchestration with Claude-powered intent routing
- FAISS RAG knowledge base with 20+ financial education articles
- yFinance + Alpha Vantage real-time market data integration
- 4-tab Streamlit web app (Chat, Portfolio, Market, Goals)
- pytest test suite (helpers, RAG, agents with mocks)
- config.yaml, requirements.txt, .gitignore, README"

# 4. Add remote (replace if it already exists)
git remote remove origin 2>/dev/null || true
git remote add origin "$REMOTE_URL"

# 5. Push
echo ""
echo "📤 Pushing to $REMOTE_URL ..."
git push -u origin $BRANCH

echo ""
echo "✅ Done! Your code is live at:"
echo "   https://github.com/nidhimeerashaji/finnie"
