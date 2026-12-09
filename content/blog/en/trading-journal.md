---
title: "How to keep a trading journal: step by step, with a free template"
description: A trading journal shows whether your trades really make money after fees. What to write down, how to calculate win rate and expectancy, and 3 mistakes.
date: 2026-12-09T15:10:00Z
category: learn
track: trading
step: 16
assets: btc, eth
stat: 97%
stat_label: of Brazilian futures day traders who kept at it for 300+ days lost money; only 0.4% earned more than a bank teller (Chague, De-Losso, Giovannetti, 2019)
---
**What is a trading journal?** It is a simple table where you write down every trade: why you opened it, how much you risked, how it ended and what it cost in fees. After 30–50 trades the numbers show what your memory hides — whether you have an edge (a real advantage that makes money over many trades) or are slowly losing. For most beginners, the honest answer will be «not yet», and the journal is what tells you so before it costs a lot.

> **Key takeaways**
> - Most retail traders lose: the EU regulator ESMA found that 74–89% of retail CFD accounts lost money, and a study of Brazilian day traders found 97% of the persistent ones lost.
> - A high win rate means nothing alone. What matters is expectancy: the average result per trade after fees.
> - Write the plan *before* the trade and the result *after* it — never fill it in from memory a week later.

## Step by step: set up your journal

**Step 1 — Make a table.** A free spreadsheet (Google Sheets, Excel, LibreOffice) is enough. Create these columns:

| Column | What to write |
|---|---|
| Date and time | When you opened the trade |
| Asset and side | For example «BTC, long» ([long and short]({lang}/blog/long-and-short-explained/)) |
| Reason | One sentence: why now? «Bounce from support at the daily low» |
| Entry, stop, target | Your planned prices ([stop-loss and take-profit]({lang}/blog/stop-loss-and-take-profit/)) |
| Risk in $ | What you lose if the stop is hit ([the 1% rule]({lang}/blog/position-size-and-the-1-percent-rule/)) |
| Leverage | 1x if none ([leverage explained]({lang}/blog/leverage-explained/)) |
| Feeling | Calm / bored / FOMO / angry after a loss |
| Exit and result in $ | After fees and funding |
| Result in R | Result ÷ risk. Lost the full risk = −1R; made twice the risk = +2R |
| Lesson | Did you follow your plan? Yes or no |

**Step 2 — Fill in the first half before you press «Buy».** Reason, entry, stop, target and risk go in *before* the order. If you cannot write one clear reason, that is a sign to skip the trade.

**Step 3 — Fill in the second half right after closing.** Take the real exit price and the real fees from the exchange's trade history, not a rounded guess. Add a screenshot of the chart if you can.

**Step 4 — Review every 20–30 trades.** Calculate three numbers: win rate (winning trades ÷ all trades), average win and average loss in R, and expectancy (total R ÷ number of trades). Then sort by the «Reason» and «Feeling» columns: which setups lose, and do you trade worse after a loss?

**Step 5 — Change one thing at a time.** If one setup keeps losing, drop it and collect another 30 trades. If you change everything at once, you will never know what worked.

## A worked example: 60% wins and still losing

Two made-up traders, 10 trades each, risking $20 per trade (1R = $20):

- **Trader A** wins 4 trades at +2R and loses 6 at −1R. Total = 8 − 6 = +2R, expectancy +0.2R per trade (+$4). Fees of about 0.1R per trade cut it to +0.1R — positive, but thin.
- **Trader B** wins 6 trades at +0.8R and loses 4 at −1.5R (moving the stop further away «to give it room»). Total = 4.8 − 6 = −1.2R, expectancy −0.12R per trade, and fees make it worse.

Trader B wins more often and *feels* better — yet loses money. Without a journal, B would probably remember the six wins. Ten trades is also far too few to prove anything; that is why the review comes after dozens.

You can watch how volatile the market is on the [Bitcoin page]({lang}/btc/) (live price {{price:btc}}) — the bigger the swings, the wider a sensible stop and the smaller the position.

> **⚠️ Watch out**
> - **Logging only the good trades.** Skipping the painful ones makes the journal useless. Every trade goes in, including the impulsive ones — those are often the most expensive.
> - **Forgetting fees, spread and funding.** Many small trades with a tiny average win can turn negative after costs. Use the numbers from your trade history; see [order book and spread]({lang}/blog/order-book-and-spread/) and [funding rate]({lang}/blog/funding-rate-explained/).
> - **Judging after 5 trades.** Three wins in a row is luck, not skill. Keep risk small until a large sample says otherwise — and accept it if the journal says you have no edge.

## What it means if you buy regularly

If you are a long-term buyer rather than a trader, a journal still helps: write down each purchase, the reason and how you felt when you bought or wanted to sell. It shows quickly whether you stick to your plan in a falling market. For tracking purchases you do not need a spreadsheet — add them to your free [portfolio]({lang}/me/), and read why [trading and investing are different games]({lang}/blog/trading-vs-investing/).

Next on WhatIfStack: see what the big traders are betting on in our [Hyperliquid whale tracker]({lang}/trading/hyperliquid/) (as context, not as signals), go back to the [Trading hub]({lang}/trading/) and find every lesson on the [Learn page]({lang}/learn/).

## Sources

- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (74–89% of retail accounts lose money)](https://www.esma.europa.eu/node/84933)
- [Chague, De-Losso, Giovannetti (2019): Day trading for a living?](https://ideas.repec.org/p/fgv/eesptd/525.html)
- [Investor.gov (SEC): Day trading — your dollars at risk](https://www.investor.gov/introduction-investing/investing-basics/glossary/day-trading-your-dollars-at-risk)

*Not investment advice.*
