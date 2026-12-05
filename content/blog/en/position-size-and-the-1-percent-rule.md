---
title: "Position size and the 1% rule: how much to risk per trade"
description: The 1% rule: lose at most 1% of your account if a trade goes wrong. How to work out position size in 5 steps, a worked example and the 3 biggest mistakes.
date: 2026-12-05T03:50:00Z
category: learn
track: trading
step: 8
assets: btc, spy
stat: −9.6%
stat_label: account after 10 losing trades in a row risking 1% each — at 10% per trade it would be −65%
---
**How much should you risk per trade?** Many trading guides use the **1% rule**: if the trade goes wrong and your stop-loss is hit, you lose no more than 1% of your whole trading account. Your **position size** (how much you buy) is then worked out from that limit — not from how sure you feel.

> **Key takeaways**
> - **Risk ≠ position size.** Risk is what you lose if your stop-loss is hit; the position can be much bigger than 1% of the account.
> - **Formula:** position size = (account × 1%) ÷ (entry price − stop price).
> - Small risk per trade lets you survive a losing streak: 10 losses in a row at 1% cost about 9.6% of the account; at 10% they cost about 65%.

Be honest with yourself first: most people who trade lose money. Europe's regulator ESMA found that 74–89% of retail CFD accounts (CFDs are leveraged bets on prices) lost money. The 1% rule does not make you profitable — it only keeps one bad idea from wiping you out.

## The idea in one minute

A **stop-loss** (an order that sells automatically if the price falls to a level you choose) decides where you admit you were wrong. The **distance** between your buy price and your stop tells you how much you lose per coin or share. Divide the money you are willing to lose by that distance and you get how many coins or shares to buy.

A wide stop → a smaller position. A tight stop → a bigger position. The money at risk stays the same.

## Step by step: work out your position size

1. **Step 1 — Write down your trading account size.** Only money set aside for trading, not your savings. Example: **$2,000**.
2. **Step 2 — Choose your risk per trade.** 1% is common; beginners often use 0.5%. 1% of $2,000 = **$20**. This is the most you agree to lose on this one trade.
3. **Step 3 — Pick your stop-loss before you buy.** Put it where your idea is clearly wrong, for example just below a [support level]({lang}/blog/support-and-resistance/) you see on the chart — not at a random round number.
4. **Step 4 — Measure the distance** from your entry price to the stop, per coin or per share.
5. **Step 5 — Divide:** risk money ÷ distance = how many units to buy. Then place the order **and the stop-loss at once**, and recalculate the 1% whenever your account grows or shrinks.

## A worked example

You have $2,000 and want to buy a coin trading at **$50**. Your stop goes at **$46**, under a level where the price bounced twice.

| | Amount |
|---|---|
| Risk per trade (1% of $2,000) | $20 |
| Distance to stop ($50 − $46) | $4 per coin |
| Position size ($20 ÷ $4) | **5 coins** |
| Money used (5 × $50) | $250 (12.5% of the account) |

If the price falls to $46, you lose 5 × $4 = $20 — exactly 1% (plus a small trading fee). Someone who put the **whole $2,000** into the same trade with the same stop would lose $160, or 8%, on one idea.

Now the losing streak. Even good traders can lose 10 times in a row:

| Risk per trade | After 10 losses in a row | Gain needed just to get back |
|---|---|---|
| 1% | 0.99¹⁰ ≈ 90.4% left (−9.6%) | about +10.6% |
| 10% | 0.9¹⁰ ≈ 34.9% left (−65%) | about +187% |

That is the whole point of the rule: losses grow harder to win back the deeper they go.

**Leverage** (trading with borrowed money) does not change the maths of risk: with 10× leverage the same 5-coin position needs only $25 of your own money, but if the stop is hit you still lose $20. The danger is that the exchange may close (liquidate) your position **before** your stop if you use too much leverage — see how that looks for real traders on the [Hyperliquid whale tracker]({lang}/trading/hyperliquid/).

> **⚠️ Watch out**
> - **Sizing by feeling.** "I'm very sure, so I'll go big" is how one trade wipes out months of work. The stop distance decides the size, not your confidence.
> - **Moving the stop further away** once the price gets close. Your 1% quietly becomes 3% or 5%. Decide the stop before you buy and leave it.
> - **Believing the stop always fills at your price.** The US regulator's investor site warns that a stop order becomes a market order: in a fast fall or an overnight gap you can be sold well below your stop. Keep some room for that.

## What it means if you buy regularly

If you simply buy a little every month and hold, for example a broad [S&P 500 fund]({lang}/spy/) or [Bitcoin]({lang}/btc/), you are investing, not trading: there is no stop-loss and no position-size formula, and your "risk control" is buying only what you can leave untouched for years. The 1% rule is for the separate pot of money you use for short-term trades. Keep the two apart.

Next on WhatIfStack: see how the biggest traders size and lose positions on the [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), read the [Trading hub]({lang}/trading/), track your positions in [your portfolio]({lang}/me/), and find every lesson on the [Learn page]({lang}/learn/).

## Sources

- [ESMA: product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Investor.gov (SEC): Investor bulletin — stop, stop-limit and trailing stop orders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [FINRA: Frequent intraday trading — understanding the basics](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Not investment advice.*
