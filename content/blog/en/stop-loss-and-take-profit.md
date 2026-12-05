---
title: "Stop-loss and take-profit: how to set them, step by step"
description: A stop-loss sells automatically to cap your loss, a take-profit sells to lock in a gain. How to place both in 5 steps, a worked example and the 3 biggest mistakes.
date: 2026-12-05T13:45:00Z
category: learn
track: trading
step: 9
assets: btc, spy
stat: "1 : 2"
stat_label: risk-to-reward example — risk $20 to aim for $40; then you can be wrong 2 trades out of 3 and still break even (before fees)
---
**What are stop-loss and take-profit?** A **stop-loss** is an order that sells automatically if the price falls to a level you chose, so a bad trade costs only what you planned. A **take-profit** is an order that sells automatically when the price rises to your target, so a gain is locked in without you watching the screen. Set both **at the moment you open the trade**, not later.

> **Key takeaways**
> - Put the stop where your idea is clearly wrong (for example just under a support level), not at a random round number or a "pain" amount.
> - A stop-loss guarantees a **sale**, not a **price**: in a gap or crash it can fill well below your level.
> - Compare the distance to the take-profit with the distance to the stop. At 1 : 2 you risk $1 to aim for $2.

First, the honest part: most people who trade lose money. Europe's regulator ESMA found that 74–89% of retail accounts trading CFDs (leveraged bets on prices) lost money. Stops and targets do not make you profitable — they keep losses small and decisions planned.

## The idea in one minute

When you buy, three prices matter:

- **Entry** — where you buy.
- **Stop-loss** — below the entry. "If the price gets here, my idea was wrong; sell."
- **Take-profit** — above the entry. "If the price gets here, I'm happy; sell."

The US regulator's investor site explains that a stop order becomes a **market order** once the stop price is reached — it sells at the next available price. A **stop-limit** order becomes a limit order instead: it never sells below your limit, but in a fast fall it may not sell at all. A **trailing stop** moves up as the price rises (for example always 10% under the highest price) and never moves down.

The **risk-to-reward ratio** compares the two distances. Stop $2 away and target $4 away = 1 : 2.

## Step by step: set a stop-loss and take-profit

1. **Step 1 — Decide before you buy.** Write down entry, stop and target. If you cannot say where you would be wrong, do not open the trade.
2. **Step 2 — Place the stop at a logical level:** a bit below a recent low or a [support level]({lang}/blog/support-and-resistance/) where the price bounced before. Leave a small gap so normal wiggles do not hit it.
3. **Step 3 — Size the position from the stop.** Use the [1% rule]({lang}/blog/position-size-and-the-1-percent-rule/): money you agree to lose ÷ distance to the stop = how much to buy.
4. **Step 4 — Set the target.** Pick a level at least twice as far as the stop (1 : 2), ideally near a resistance level where sellers appeared before. If the nearest resistance is closer than that, the trade may simply not be worth it.
5. **Step 5 — Enter both orders in the app.** On most exchanges and brokers, open the order form and look for "TP/SL", "Stop-loss / Take-profit" or "bracket order"; fill in the trigger prices, then check the open orders list to see that both are really there. On Hyperliquid, for example, TP/SL triggers on the **mark price** (a fair reference price), and market TP/SL orders accept up to 10% slippage, according to its docs.

## A worked example

You have a $2,000 trading account and risk 1% = **$20** per trade. A coin trades at **$50**; it bounced twice near $47.

| | Price | Distance | Result for 5 coins |
|---|---|---|---|
| Entry | $50 | — | $250 used |
| Stop-loss | $46 | $4 below | **−$20** (1% of the account) |
| Take-profit | $58 | $8 above | **+$40** (2% of the account) |

Risk $4, reward $8 → **1 : 2**. Now the maths that makes this useful: with 1 : 2 you lose $20 when wrong and win $40 when right. Out of 3 trades, 2 losses (−$40) and 1 win (+$40) = break even before fees. You do not have to be right most of the time — but fees and slippage (getting a worse price than planned) push the break-even point higher.

And the warning in numbers: if bad news hits overnight and the coin opens at **$42**, a plain stop at $46 sells near $42. Your loss is then 5 × $8 = $40, twice the plan. That is why you keep position size small and avoid leverage while learning.

For comparison, Bitcoin right now: {{price:btc}}, {{fromath:btc}} from its record — moves of that size are exactly why the stop must be set before, not after.

> **⚠️ Watch out**
> - **Moving the stop lower** when the price comes close ("it will bounce"). This turns a planned 1% loss into 5% or more. Moving a stop is only allowed **up** (towards profit), never down.
> - **Stops too tight.** A stop 0.5% away on a coin that swings 5% a day gets hit by normal noise. Look at how much the price usually moves before choosing.
> - **No stop with leverage.** With borrowed money the exchange can close (liquidate) your position before you react. See how that happens to real traders on the [Hyperliquid whale tracker]({lang}/trading/hyperliquid/).

## What it means if you buy regularly

If you buy a little every month and hold for years — a broad [S&P 500 fund]({lang}/spy/) or [Bitcoin]({lang}/btc/) — you usually do **not** need stop-losses: a stop would sell you out of a long-term plan in every normal dip. Stops and targets are tools for the separate, small pot of money you use for short-term trades. Keep the two pots apart.

Next on WhatIfStack: watch how big traders' positions get closed on the [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), read the [Trading hub]({lang}/trading/), track your positions in [your portfolio]({lang}/me/), and find every lesson on the [Learn page]({lang}/learn/).

## Sources

- [Investor.gov (SEC): Investor bulletin — stop, stop-limit and trailing stop orders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [ESMA: product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Hyperliquid Docs: take profit and stop loss orders (TP/SL)](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/take-profit-and-stop-loss-orders-tp-sl)
- [FINRA: Frequent intraday trading — understanding the basics](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Not investment advice.*
