# WhatIfStack connector — directory listing (Claude + ChatGPT)

Server: `https://whatifstack.com/mcp/` · transport: Streamable HTTP (stateless, JSON) · authentication: none · all tools read-only.
Code: `api/mcp.js`. Human page: `/ai/connect/` (uk, en, ru). Privacy: https://whatifstack.com/en/privacy/ (section «AI assistant connector»).

## Listing text

- **Name:** WhatIfStack
- **Tagline (≤ 80):** Live prices, «what if» calculators and plain-language market analysis
- **Category:** Finance / Data
- **Website:** https://whatifstack.com/en/ · **Support:** support@whatifstack.com · **Privacy:** https://whatifstack.com/en/privacy/
- **Logo:** https://whatifstack.com/assets/icon-512.png
- **Short description:** Ask about crypto, stocks, ETFs and gold in plain language. WhatIfStack gives your assistant live prices, a «what if I had invested» calculator on 25 years of monthly prices, side-by-side comparisons, our written analyses of ≈650 companies and coins, the market mood and Ukrainian bond, deposit and tax data. Every answer links to the full live chart. Not investment advice.
- **Long description:** WhatIfStack (whatifstack.com) is a free markets site in 20 languages: ≈1,000 cryptocurrencies, ≈2,400 stocks from 49 markets, ETFs, gold, silver and commodities. The connector lets Claude or ChatGPT use the same data: current price with 24-hour change, market cap, rank and distance from the record high; what a one-time amount or a monthly amount since any month would be worth today, with the deepest fall on the way; two assets compared over up to 25 years; our plain-language analyses (how a company makes money, key numbers, history, risks); the crypto Fear & Greed index with Bitcoin, Ethereum, S&P 500, Nasdaq-100 and gold; and for Ukraine — OVDP yields, the best bank deposits, NBU rate, inflation and investment tax rules. Read-only, no sign-in, nothing is bought or changed, requests are not stored.

## Tools

| Tool | What it does |
|---|---|
| find_asset | search by name or ticker → asset ids |
| get_price | price now, 24 h change, market cap, rank, record high, 1-year change, link |
| what_if | one-time or monthly investment since YYYY-MM → invested, value, return, deepest fall |
| compare_assets | two assets over N years: total, per year, deepest fall |
| get_analysis | our written analysis (20 languages, fallback en → uk) |
| market_overview | Fear & Greed + BTC, ETH, SPY, QQQ, gold |
| ukraine_savings | OVDP, deposits, NBU rate, inflation, taxes in Ukraine |

All tools: `readOnlyHint: true`, `destructiveHint: false`, `openWorldHint: false`.

## Example prompts

1. What would $100 a month in gold since January 2022 be worth now?
2. Compare gold and the S&P 500 over the last 5 years.
3. What is Nvidia's price now and how far is it from its record?
4. Explain how Apple makes money, using the WhatIfStack analysis.
5. What are OVDP yields and the best deposit rates in Ukraine right now?

## Test cases (expected behaviour)

| Prompt | Tool | Expected |
|---|---|---|
| «$1,000 in Nvidia in January 2015 — worth today?» | what_if(asset=nvda, amount_usd=1000, start=2015-01) | invested $1,000, value and return, deepest fall, link …/nvda/#calc |
| «$100 every month in gold since 2022-01» | what_if(monthly=true) | 60+ months, invested ≈ $6,000, value, return |
| «Bitcoin price» | get_price(btc) | live price, 24 h %, market cap, #1, record, link |
| «Gold vs S&P 500, 5 years» | compare_assets(gold, spy, 5) | two rows with total %, per year, deepest fall |
| «Market mood today» | market_overview | Fear & Greed value + 5 assets |
| «ОВДП і депозити в Україні» | ukraine_savings(topic=overview, lang=uk) | NBU rate, inflation, OVDP yields, top-5 deposits, tax |
| unknown asset «zzzzqq» | get_price | isError with a hint to use find_asset |

## How to submit (the owner presses Submit)

**Claude — Connectors Directory:** claude.ai → developer portal https://claude.ai/directory/manage → Submit new → MCP connector → paste the server URL, the listing text, tools, example prompts and test cases above; confirm the connector was tested as a custom connector (Settings → Connectors → Add custom connector → `https://whatifstack.com/mcp/`).

**ChatGPT — plugin directory:** OpenAI developer platform → Plugins → Upload new → app backed by an MCP server: server URL, no auth, listing text, starter prompts, test cases, country availability (all countries where the content is legal; no transactions), policy attestations. Test first in ChatGPT: chatgpt.com/plugins → + → Add custom MCP server.
