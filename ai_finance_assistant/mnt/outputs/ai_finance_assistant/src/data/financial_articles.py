"""
Curated financial education articles for the RAG knowledge base.
Categories: basics, portfolio, market, goals, tax, news
"""

FINANCIAL_ARTICLES = [
    # ─────────────────────────────────────────────────────────────────────────
    # CATEGORY: basics
    # ─────────────────────────────────────────────────────────────────────────
    {
        "id": "basics_001",
        "category": "basics",
        "title": "What Is Investing and Why Should You Start?",
        "content": (
            "Investing is the act of allocating money with the expectation of generating income or profit over time. "
            "Unlike saving, which preserves capital in low-risk accounts, investing exposes capital to market risk in "
            "exchange for potentially higher returns. The primary reason to invest is to grow wealth faster than inflation, "
            "which historically erodes purchasing power at roughly 2-3% per year. Compound interest—earning returns on "
            "your returns—is the most powerful force in wealth building. A $10,000 investment growing at 8% annually "
            "becomes approximately $46,610 after 20 years without adding a single dollar. Starting early is the single "
            "most impactful decision an investor can make."
        ),
    },
    {
        "id": "basics_002",
        "category": "basics",
        "title": "Stocks vs Bonds: Core Asset Classes Explained",
        "content": (
            "Stocks (equities) represent ownership in a company. When you buy a share of Apple, you own a tiny fraction "
            "of the business and benefit if the company grows. Stocks historically return ~10% annually (before inflation) "
            "but with significant volatility—prices can fall 30-50% in a bear market. Bonds are debt instruments: you lend "
            "money to a government or corporation in exchange for regular interest payments and return of principal at "
            "maturity. U.S. Treasury bonds are considered nearly risk-free; corporate bonds carry varying credit risk. "
            "Bonds return ~4-6% historically with much lower volatility. A common rule of thumb: hold (100 minus your age)% "
            "in stocks, the rest in bonds—so a 30-year-old holds ~70% stocks, 30% bonds."
        ),
    },
    {
        "id": "basics_003",
        "category": "basics",
        "title": "ETFs and Mutual Funds: Diversification Made Easy",
        "content": (
            "An ETF (Exchange-Traded Fund) is a basket of securities—stocks, bonds, or commodities—that trades on an "
            "exchange like a single stock. Index ETFs like SPY (tracks the S&P 500) or VTI (total US market) give you "
            "exposure to hundreds or thousands of companies in one purchase. Expense ratios are typically 0.03–0.20%, "
            "making them extremely cost-efficient. Mutual funds work similarly but are priced once daily after market close "
            "and often have higher minimum investments. Both provide instant diversification, reducing single-stock risk. "
            "For most beginners, a simple three-fund portfolio—US stocks, international stocks, and bonds—covers the globe "
            "with minimal cost."
        ),
    },
    {
        "id": "basics_004",
        "category": "basics",
        "title": "Understanding Risk Tolerance",
        "content": (
            "Risk tolerance is how much market volatility you can emotionally and financially handle. It depends on three "
            "factors: time horizon (longer = more risk capacity), financial situation (emergency fund, stable income = more "
            "risk capacity), and psychological comfort (can you sleep if your portfolio drops 30%?). Aggressive investors "
            "(80-100% stocks) accept large swings for maximum growth. Moderate investors (60/40 stocks/bonds) seek balanced "
            "growth with dampened volatility. Conservative investors (20-40% stocks) prioritize capital preservation. "
            "Risk capacity (what you can afford to lose) and risk tolerance (what you can handle emotionally) often differ—"
            "always plan for the lower of the two. Never invest money you'll need within 1-3 years in equities."
        ),
    },
    {
        "id": "basics_005",
        "category": "basics",
        "title": "Dollar-Cost Averaging: The Power of Consistent Investing",
        "content": (
            "Dollar-cost averaging (DCA) means investing a fixed amount at regular intervals regardless of market conditions. "
            "When prices fall, your fixed amount buys more shares; when prices rise, you buy fewer. Over time this averages "
            "your cost basis and removes the impossible task of timing the market. For example, investing $500/month into "
            "an S&P 500 ETF through bull and bear markets has historically outperformed trying to time the market for most "
            "retail investors. DCA also builds investing discipline and automates the process, reducing emotional decision-making. "
            "Most brokerage platforms support automatic recurring investments with no transaction fees."
        ),
    },
    {
        "id": "basics_006",
        "category": "basics",
        "title": "Compound Interest: The Eighth Wonder of the World",
        "content": (
            "Compound interest means earning returns on your principal AND on your accumulated returns. Einstein reportedly "
            "called it the eighth wonder of the world. The Rule of 72 estimates how long to double your money: divide 72 by "
            "your expected annual return. At 8% returns, money doubles every 9 years. At 10%, every 7.2 years. This is why "
            "starting at 25 vs 35 can mean hundreds of thousands of dollars difference at retirement. A 25-year-old investing "
            "$300/month at 8% annual return will have approximately $1,006,000 by age 65. Starting at 35 yields only ~$440,000—"
            "less than half, despite only 10 fewer years. Time is the most valuable asset in investing."
        ),
    },

    # ─────────────────────────────────────────────────────────────────────────
    # CATEGORY: portfolio
    # ─────────────────────────────────────────────────────────────────────────
    {
        "id": "portfolio_001",
        "category": "portfolio",
        "title": "Portfolio Diversification Principles",
        "content": (
            "Diversification reduces unsystematic (company-specific) risk by spreading investments across many assets. "
            "If one stock loses 50%, its impact is limited if it represents only 2% of your portfolio. True diversification "
            "means spreading across: asset classes (stocks, bonds, real estate, commodities), geographies (US, international "
            "developed, emerging markets), sectors (tech, healthcare, financials, energy), and company sizes (large-cap, "
            "mid-cap, small-cap). Correlation matters: assets that move together provide less diversification benefit. "
            "Gold and bonds often move opposite to stocks, providing real diversification. Modern Portfolio Theory shows "
            "that an optimally diversified portfolio achieves maximum return for a given level of risk."
        ),
    },
    {
        "id": "portfolio_002",
        "category": "portfolio",
        "title": "Asset Allocation Strategies",
        "content": (
            "Asset allocation—the percentage split between asset classes—is the primary driver of portfolio performance and risk. "
            "Common allocations: Aggressive (90/10 stocks/bonds), Moderate-Aggressive (80/20), Moderate (60/40), "
            "Conservative-Moderate (40/60), Conservative (20/80). The 60/40 portfolio has been a benchmark for decades, "
            "historically returning ~8-9% with meaningful downside protection. Target-date funds automatically shift from "
            "aggressive to conservative as you approach retirement. Rebalancing—selling outperformers and buying underperformers—"
            "maintains your target allocation and forces buy-low-sell-high discipline. Rebalance annually or when allocation "
            "drifts more than 5% from target."
        ),
    },
    {
        "id": "portfolio_003",
        "category": "portfolio",
        "title": "Portfolio Performance Metrics",
        "content": (
            "Key metrics for evaluating a portfolio: Total Return (% gain including dividends, the most important metric), "
            "CAGR (Compound Annual Growth Rate, annualized return over multiple years), Volatility/Standard Deviation "
            "(measures return variation; lower = more predictable), Sharpe Ratio (return per unit of risk; above 1.0 is good, "
            "above 2.0 is excellent), Maximum Drawdown (worst peak-to-trough decline; shows worst-case scenario), Beta "
            "(sensitivity to market; beta of 1.0 moves with the market, >1.0 is more volatile), Alpha "
            "(return above benchmark; positive alpha means outperformance). For long-term investors, CAGR and maximum "
            "drawdown are most relevant—high returns mean little if drawdowns cause panic selling."
        ),
    },
    {
        "id": "portfolio_004",
        "category": "portfolio",
        "title": "Rebalancing Your Portfolio",
        "content": (
            "Rebalancing restores your target asset allocation after market movements cause drift. If stocks rally and bonds "
            "fall, your 60/40 portfolio might become 75/25—now riskier than intended. Rebalancing sells the outperformer "
            "(stocks) and buys the underperformer (bonds) to restore 60/40. This enforces disciplined buy-low-sell-high "
            "behavior. Rebalancing strategies: calendar-based (quarterly or annually), threshold-based (when allocation "
            "drifts >5% from target), or hybrid (check quarterly, rebalance only if threshold breached). In taxable accounts, "
            "use new contributions to rebalance before selling to avoid capital gains taxes. In tax-advantaged accounts, "
            "rebalance freely without tax consequences."
        ),
    },
    {
        "id": "portfolio_005",
        "category": "portfolio",
        "title": "Understanding Dividends and Dividend Investing",
        "content": (
            "Dividends are cash payments companies make to shareholders, typically quarterly. Dividend yield = annual "
            "dividend / stock price. A stock at $100 paying $4/year has a 4% yield. Dividend growth investing focuses on "
            "companies with long histories of growing dividends—'Dividend Aristocrats' have raised dividends 25+ consecutive "
            "years. Dividends provide income without selling shares and historically account for 40%+ of total stock market "
            "returns. REITs (Real Estate Investment Trusts) must distribute 90% of taxable income as dividends, often "
            "yielding 3-6%. Caution: very high yields (8%+) often signal financial distress. Dividend reinvestment (DRIP) "
            "automatically compounds returns by buying more shares with each dividend."
        ),
    },

    # ─────────────────────────────────────────────────────────────────────────
    # CATEGORY: market
    # ─────────────────────────────────────────────────────────────────────────
    {
        "id": "market_001",
        "category": "market",
        "title": "How Stock Markets Work",
        "content": (
            "Stock markets are exchanges where buyers and sellers trade ownership stakes in companies. Major US exchanges: "
            "NYSE (New York Stock Exchange, largest by market cap) and NASDAQ (technology-heavy). The S&P 500 tracks 500 "
            "large US companies and is the most widely followed benchmark. Market hours are 9:30 AM - 4:00 PM ET weekdays. "
            "Stock prices are set by supply and demand—when more people want to buy than sell, prices rise. Market makers "
            "provide liquidity by always willing to buy or sell at quoted prices. Market orders execute immediately at "
            "current price; limit orders only execute at your specified price or better. Pre-market and after-hours trading "
            "exist but have lower liquidity and wider bid-ask spreads."
        ),
    },
    {
        "id": "market_002",
        "category": "market",
        "title": "Bull Markets and Bear Markets",
        "content": (
            "A bull market is a sustained period of rising prices (typically 20%+ gain from recent lows). The US has been "
            "in bull markets ~75% of the time historically. A bear market is a decline of 20%+ from recent highs. Bear "
            "markets average about 9.6 months and 36% decline. A correction is a 10-20% decline, often brief. Since 1928, "
            "the S&P 500 has experienced 26 bear markets but has always recovered to new highs. The key insight: time in "
            "the market beats timing the market. Missing just the 10 best trading days in a 20-year period cuts returns "
            "nearly in half—and those days often occur during or just after bear markets when fear is highest."
        ),
    },
    {
        "id": "market_003",
        "category": "market",
        "title": "Market Indicators and Economic Signals",
        "content": (
            "Key market indicators: P/E Ratio (price-to-earnings; S&P 500 historical average ~16, above 25 may signal "
            "overvaluation), Yield Curve (10-year minus 2-year Treasury rate; inversion often precedes recessions), "
            "VIX (Volatility Index, 'fear gauge'; above 30 signals high fear/potential buying opportunity), GDP Growth "
            "(positive = expanding economy, supports stocks), Inflation (moderate inflation ~2% is healthy; high inflation "
            "hurts bonds and growth stocks), Unemployment Rate (low unemployment supports consumer spending and stocks). "
            "No single indicator reliably predicts market direction. Use them collectively to understand the macro environment, "
            "not to time trades."
        ),
    },
    {
        "id": "market_004",
        "category": "market",
        "title": "Sector Investing and Rotation",
        "content": (
            "The S&P 500 is divided into 11 sectors: Technology, Healthcare, Financials, Consumer Discretionary, "
            "Industrials, Communication Services, Consumer Staples, Energy, Utilities, Real Estate, and Materials. "
            "Different sectors outperform at different economic cycle stages. Early cycle: Financials and Consumer "
            "Discretionary. Mid cycle: Technology and Industrials. Late cycle: Energy and Materials. Recession: "
            "Consumer Staples, Healthcare, and Utilities (defensive sectors). Sector ETFs like XLK (tech), XLF (financials), "
            "XLE (energy) allow targeted bets. However, most retail investors are better served by broad index funds "
            "than attempting sector rotation, which requires accurate economic forecasting."
        ),
    },

    # ─────────────────────────────────────────────────────────────────────────
    # CATEGORY: goals
    # ─────────────────────────────────────────────────────────────────────────
    {
        "id": "goals_001",
        "category": "goals",
        "title": "Setting SMART Financial Goals",
        "content": (
            "Financial goals should be Specific, Measurable, Achievable, Relevant, and Time-bound (SMART). "
            "Vague goal: 'Save for retirement.' SMART goal: 'Accumulate $1.5 million by age 65 by investing $800/month "
            "in a 90/10 stock/bond portfolio.' Common financial goals by time horizon: Short-term (0-3 years): emergency "
            "fund (3-6 months expenses), vacation, down payment on car—use high-yield savings or short-term bonds. "
            "Medium-term (3-10 years): home down payment, education fund—balanced portfolio. Long-term (10+ years): "
            "retirement, financial independence—aggressive stock-heavy portfolio. Always prioritize: 1) Emergency fund, "
            "2) High-interest debt payoff, 3) Employer 401k match, 4) HSA, 5) IRA, 6) Taxable investing."
        ),
    },
    {
        "id": "goals_002",
        "category": "goals",
        "title": "Retirement Planning: How Much Do You Need?",
        "content": (
            "The '4% Rule' suggests you can withdraw 4% of your retirement portfolio annually with high probability of "
            "not running out of money over 30 years. To retire on $80,000/year: $80,000 / 0.04 = $2 million needed. "
            "This assumes a diversified portfolio, adjusting withdrawals for inflation. Factors affecting your number: "
            "Expected retirement age, desired lifestyle, Social Security benefits (average ~$18,000/year), pension income, "
            "healthcare costs (often the biggest variable), and longevity. Use the '25x Rule' as a quick check: you need "
            "25 times your annual expenses saved. To reach $2M starting at 30: invest ~$1,000/month at 8% average return. "
            "Delay retirement by 5 years and the number drops dramatically due to more compounding and fewer withdrawal years."
        ),
    },
    {
        "id": "goals_003",
        "category": "goals",
        "title": "Emergency Fund: Your Financial Foundation",
        "content": (
            "An emergency fund is 3-6 months of living expenses kept in liquid, safe accounts. It prevents you from selling "
            "investments at the worst time (market crash during job loss) and avoiding high-interest debt for emergencies. "
            "Where to keep it: High-Yield Savings Account (HYSA)—currently 4-5% APY at online banks like Marcus, Ally, "
            "or SoFi. Money Market accounts offer similar rates with check-writing. Avoid stock market or long-term bonds "
            "for emergency funds. Build your emergency fund before investing aggressively. Start with $1,000 as a starter "
            "emergency fund while paying off high-interest debt, then fully fund 3-6 months before maxing investment accounts."
        ),
    },
    {
        "id": "goals_004",
        "category": "goals",
        "title": "Saving for a Home Down Payment",
        "content": (
            "A conventional mortgage typically requires 20% down to avoid PMI (Private Mortgage Insurance, ~0.5-1.5% of "
            "loan annually). FHA loans require 3.5% down but have mortgage insurance requirements. For a $400,000 home, "
            "20% down = $80,000. Timeline matters for investment choice: less than 2 years—keep in HYSA or CDs; 2-5 years—"
            "short-term bond funds or I-Bonds; 5+ years—conservative stock/bond mix. First-time homebuyers can withdraw "
            "up to $10,000 from a traditional IRA penalty-free (taxes still due). Some states have First-Time Homebuyer "
            "savings accounts with tax deductions. Factor in closing costs (2-5% of purchase price) when calculating your "
            "total savings target."
        ),
    },

    # ─────────────────────────────────────────────────────────────────────────
    # CATEGORY: tax
    # ─────────────────────────────────────────────────────────────────────────
    {
        "id": "tax_001",
        "category": "tax",
        "title": "Tax-Advantaged Accounts: 401(k) and IRA Overview",
        "content": (
            "Tax-advantaged accounts are the cornerstone of tax-efficient investing. 401(k): employer-sponsored plan, "
            "2024 contribution limit $23,000 ($30,500 if 50+). Contributions are pre-tax (Traditional) or after-tax "
            "(Roth). Always contribute at least enough to capture the full employer match—this is an instant 50-100% return. "
            "IRA (Individual Retirement Account): 2024 limit $7,000 ($8,000 if 50+). Traditional IRA contributions may be "
            "tax-deductible depending on income and workplace plan access. Roth IRA: contributions are after-tax but all "
            "growth and qualified withdrawals are tax-free forever. Income limits apply for Roth IRA direct contributions "
            "(phase out $146,000-$161,000 single / $230,000-$240,000 married in 2024)."
        ),
    },
    {
        "id": "tax_002",
        "category": "tax",
        "title": "Traditional vs Roth: Which Is Better?",
        "content": (
            "Traditional accounts give you a tax break today; Roth accounts give you tax-free growth and withdrawals. "
            "Choose Traditional if: you're in a high tax bracket now and expect to be in a lower bracket in retirement; "
            "you need the tax deduction to afford contributions. Choose Roth if: you're young and in a low bracket now; "
            "you expect higher taxes in retirement; you want tax-free withdrawals and no RMDs (Required Minimum Distributions "
            "apply to Traditional, not Roth); you want flexibility—Roth contributions (not earnings) can be withdrawn anytime "
            "penalty-free. The Roth conversion ladder allows converting Traditional to Roth in low-income years. Many advisors "
            "suggest having both types to allow flexible tax management in retirement."
        ),
    },
    {
        "id": "tax_003",
        "category": "tax",
        "title": "HSA: The Triple Tax-Advantaged Account",
        "content": (
            "A Health Savings Account (HSA) is the most tax-efficient account available: contributions are pre-tax, "
            "growth is tax-free, and qualified medical withdrawals are tax-free—triple tax advantage. 2024 limits: "
            "$4,150 individual / $8,300 family. Requires enrollment in a High-Deductible Health Plan (HDHP). Strategy: "
            "pay medical expenses out-of-pocket now, invest HSA funds aggressively for decades, and reimburse yourself "
            "tax-free from HSA in retirement (keep receipts—no time limit on reimbursement). After age 65, HSA funds can "
            "be withdrawn for any purpose penalty-free (just pay ordinary income tax, like a Traditional IRA). Many employers "
            "contribute to HSAs—capture this free money first. Invest HSA in low-cost index funds for maximum growth."
        ),
    },
    {
        "id": "tax_004",
        "category": "tax",
        "title": "Capital Gains Tax: Short-term vs Long-term",
        "content": (
            "When you sell an investment for more than you paid, you owe capital gains tax. Short-term capital gains "
            "(held less than 1 year) are taxed as ordinary income—up to 37% for high earners. Long-term capital gains "
            "(held more than 1 year) are taxed at 0%, 15%, or 20% depending on income—significantly lower. This creates "
            "a powerful incentive to hold investments at least 1 year. Tax-loss harvesting: selling losing investments to "
            "offset capital gains, reducing your tax bill. You can deduct up to $3,000 of net capital losses against "
            "ordinary income annually, with excess carried forward. Avoid wash-sale rule: don't repurchase the same or "
            "substantially identical security within 30 days before/after selling at a loss."
        ),
    },
    {
        "id": "tax_005",
        "category": "tax",
        "title": "Tax-Efficient Investing Strategies",
        "content": (
            "Asset location—where you hold different investments—dramatically impacts after-tax returns. Place in "
            "tax-advantaged accounts (401k, IRA): bonds and bond funds (generate ordinary income), REITs "
            "(high dividends taxed as ordinary income), actively managed funds (high turnover = capital gains). "
            "Place in taxable accounts: index ETFs (low turnover, minimal taxable distributions), buy-and-hold stocks, "
            "tax-managed funds, municipal bonds (interest exempt from federal tax). Tax-efficient funds like Vanguard's "
            "ETFs rarely distribute capital gains. The order of operations for new money: 1) 401k to match, "
            "2) Max HSA, 3) Max Roth/Traditional IRA, 4) Max remaining 401k, 5) Taxable brokerage."
        ),
    },

    # ─────────────────────────────────────────────────────────────────────────
    # CATEGORY: news / macro
    # ─────────────────────────────────────────────────────────────────────────
    {
        "id": "news_001",
        "category": "news",
        "title": "How to Interpret Financial News",
        "content": (
            "Financial news is often sensationalized—fear and greed drive clicks. Key principles: Separate signal from "
            "noise (most daily market moves are random); understand that markets are forward-looking (news is often priced "
            "in before it's published); be skeptical of predictions (professional forecasters consistently fail to predict "
            "market direction). Reliable sources: Federal Reserve communications (FOMC statements, Fed Chair speeches), "
            "Bureau of Labor Statistics reports (jobs, CPI inflation), Bureau of Economic Analysis (GDP), SEC filings "
            "(10-K, 10-Q for company fundamentals). Avoid making investment decisions based on headlines. Warren Buffett's "
            "rule: be fearful when others are greedy, and greedy when others are fearful."
        ),
    },
    {
        "id": "news_002",
        "category": "news",
        "title": "Federal Reserve and Interest Rates",
        "content": (
            "The Federal Reserve (Fed) sets the Federal Funds Rate—the rate banks charge each other for overnight lending. "
            "This rate influences all borrowing costs in the economy. When the Fed raises rates: borrowing costs increase, "
            "slowing consumer and business spending, and reducing inflation; bonds fall in price (inverse relationship); "
            "growth stocks often fall (future earnings worth less when discounted at higher rates). When the Fed cuts rates: "
            "economic activity stimulates; bonds rise; stocks often rally. The Fed has a dual mandate: maximum employment "
            "and stable prices (2% inflation target). FOMC meetings occur 8 times per year—markets move significantly on "
            "Fed announcements and Chairman press conferences. Watch the 'dot plot' for clues about future rate expectations."
        ),
    },
    {
        "id": "news_003",
        "category": "news",
        "title": "Understanding Inflation and Its Impact on Investments",
        "content": (
            "Inflation is the rate at which prices rise over time, eroding purchasing power. The Fed targets 2% annually. "
            "CPI (Consumer Price Index) and PCE (Personal Consumption Expenditures) are the key measures. Impact on assets: "
            "Cash and low-yield savings lose real value during high inflation. Bonds: existing bonds fall in price as new "
            "bonds offer higher yields; TIPS (Treasury Inflation-Protected Securities) adjust principal for inflation. "
            "Stocks: mixed—companies can raise prices (pricing power), but high inflation often precedes rate hikes that "
            "hurt valuations. Real Estate: generally a good inflation hedge, as rents and property values often rise with "
            "inflation. Commodities (oil, gold, agriculture): typically rise with inflation. I-Bonds from the US Treasury "
            "offer guaranteed inflation protection up to $10,000/year per person."
        ),
    },
]
