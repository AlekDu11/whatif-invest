---
title: "Funding rate: why you pay or get paid for holding a perpetual"
description: The funding rate is a small payment between longs and shorts every few hours. How it works, where to see it, a worked example and the 3 mistakes that cost the most.
date: 2026-12-07T02:25:00Z
category: learn
track: trading
step: 12
assets: btc, eth, hype
stat: 10.95%
stat_label: a year — what Binance's default funding rate of 0.01% every 8 hours adds up to if paid on every payment for 365 days (Binance funding rules)
---
**What is the funding rate?** It is a small payment that traders of a [perpetual contract]({lang}/blog/futures-and-perpetual-contracts/) make to each other every few hours. When it is **positive**, people betting on a rise (**longs**) pay people betting on a fall (**shorts**); when it is **negative**, shorts pay longs. The exchange uses it to keep the perp's price close to the real (spot) price.

> **Key takeaways**
> - Funding is charged on the **whole position**, not on your deposit — with [leverage]({lang}/blog/leverage-explained/) it can eat your margin fast.
> - You pay or receive it only if you hold the position at the exact funding time.
> - A very high funding rate means one side is crowded — a warning, not a signal to trade.

## Why funding exists

A normal futures contract has an end date, so its price must meet the real price on that day. A perpetual never ends, so it needs another "magnet". That magnet is funding:

- Too many buyers → the perp trades **above** spot → funding turns positive → longs pay shorts → holding a long gets more expensive, and the price is pulled back down.
- Too many sellers → the perp trades **below** spot → funding turns negative → shorts pay longs.

## How the numbers work

On Binance futures, funding is paid by default every **8 hours** (00:00, 08:00 and 16:00 UTC). The rate has two parts: a fixed **interest part** of 0.03% a day (0.01% per 8 hours) and a **premium** — how far the perp price is from the index price. In calm markets the rate often sits at exactly 0.01%. Binance can shorten the interval to 1 hour when the rate hits its cap. On Hyperliquid, funding is paid **every hour**.

The formula you actually need is simple:

**Funding payment = position size × funding rate**

The exchange takes no fee from funding — the money goes from one group of traders to the other.

## Step by step: checking funding before you open a trade

1. **Step 1 — Find the funding line** on the perp screen, near the price: for example "Funding / Countdown 0.0100% 03:12:45". The countdown shows the time to the next payment.
2. **Step 2 — Read the sign.** Plus = longs pay. Minus = shorts pay. If you plan a long and funding is +, you are the one paying.
3. **Step 3 — Check the interval.** 8 hours, 4 hours or 1 hour? Many apps show it under "Contract details". 0.01% per hour is eight times more than 0.01% per 8 hours.
4. **Step 4 — Do the maths for your plan.** Position size × rate × number of payments while you hold. Compare the result with your margin, not with the position.
5. **Step 5 — Look at the history.** Most exchanges show a funding history chart. If funding has jumped far above normal, the market is crowded on one side and sharp moves against that side (and liquidations) are more likely.

## A worked example

You open a **long** BTC perp worth **$10,000** with **$1,000** margin (10x). Round numbers for the maths.

| Funding rate (every 8 hours) | Per payment | Per day (3 payments) | 30 days | Share of your $1,000 margin |
|---|---|---|---|---|
| +0.01% (calm market) | $1 | $3 | $90 | **9%** |
| +0.05% (excited market) | $5 | $15 | $450 | **45%** |
| −0.01% (shorts pay) | +$1 to you | +$3 | +$90 | +9% |

Even in a calm market, a 10x long held for a month costs about 9% of your deposit in funding alone — before trading fees and before the price moves at all. Over a year, 0.01% every 8 hours adds up to 10.95% of the whole position.

Bitcoin right now: {{price:btc}}. What are the biggest traders doing on perps? Whales' long and short positions on BTC, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Watch out**
> - **Forgetting the multiplier.** 0.01% sounds tiny, but it is charged on the full position. At 10x leverage it is 0.1% of your money every payment.
> - **"Farming" negative funding blindly.** Collecting funding as a short means nothing if the price jumps 10% against you. The price risk is much bigger than the payment.
> - **Treating high funding as a trading signal.** It shows crowding, not direction. Crowded markets can stay crowded longer than your margin lasts. Size every trade with [the 1% rule]({lang}/blog/position-size-and-the-1-percent-rule/) and set a [stop-loss]({lang}/blog/stop-loss-and-take-profit/).

Most retail traders lose money with leveraged products — the European regulator ESMA found 74–89% of retail CFD accounts lost money when it restricted those products in 2018. Funding is one more cost on top of that.

## What it means if you buy regularly

If you buy a coin on the spot market a little every month, you never pay funding: there is no contract, no expiry and no liquidation. Funding is only a cost for people who trade perpetuals. If you want to understand the market mood, funding is still useful to look at — just as information.

Next on WhatIfStack: see whether whales are mostly long or short on the [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), read the [Trading hub]({lang}/trading/), compare [exchanges]({lang}/exchanges/), check [Bitcoin]({lang}/btc/) and find every lesson on the [Learn page]({lang}/learn/).

## Sources

- [Binance: Introduction to Binance Futures funding rates](https://www.binance.com/en/support/faq/360033525031)
- [Hyperliquid docs: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [CFTC: Crypto asset perpetual contracts — one-pager](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [ESMA: Product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Not investment advice.*
