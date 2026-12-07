---
title: "Liquidation: how it happens and how to calculate your liquidation price"
description: Liquidation is when the exchange closes your leveraged trade because your margin is almost gone. The formula, a worked example and the 3 costly mistakes.
date: 2026-12-07T14:20:00Z
category: learn
track: trading
step: 13
assets: btc, eth, hype
stat: $19 billion
stat_label: of leveraged crypto positions force-closed on 10–11 October 2025, from over 1.6 million accounts — the largest liquidation event on record (CoinGlass data via CoinGecko)
---
**What is liquidation?** When you trade with [leverage]({lang}/blog/leverage-explained/), the exchange lends you most of the position. If the price moves against you and your own money (the **margin**) falls to a small minimum, the exchange closes your position by force. That forced close is a **liquidation** — and the money you put up for that trade is usually gone.

> **Key takeaways**
> - Your liquidation price is fixed the moment you open the trade — check it before you press "Buy" or "Sell".
> - The higher the leverage, the closer it is: at 10x a drop of about 9% can wipe out a long.
> - A [stop-loss]({lang}/blog/stop-loss-and-take-profit/) closes you earlier and on your terms; liquidation closes you at the worst moment.

## How liquidation works

Two words to know:

- **Initial margin** — the money you put up to open the trade. At 10x, $1,000 opens a $10,000 position.
- **Maintenance margin** — the small minimum the exchange requires you to keep while the trade is open. On Hyperliquid it is half of the initial margin at the coin's maximum leverage: 1.25% for coins with 40x max leverage. On Binance it is a rate that grows with position size.

When losses eat your margin down to the maintenance level, the exchange steps in. It uses the **mark price** (a fair price built from several exchanges), not the last trade, so one odd trade should not liquidate you. Binance charges a liquidation clearance fee on the amount liquidated; Hyperliquid says it charges none.

## The formula (isolated margin)

For an **isolated** position (only the margin of this trade is at risk), the liquidation price is roughly:

- **Long:** Entry price × (1 − 1/leverage) ÷ (1 − maintenance margin rate)
- **Short:** Entry price × (1 + 1/leverage) ÷ (1 + maintenance margin rate)

Fees and [funding payments]({lang}/blog/funding-rate-explained/) slowly move it closer to the price. In **cross** margin, the exchange uses your whole account balance as backup — the liquidation price is further away, but you can lose everything in the account, not just one trade's margin.

## Step by step: find and protect your liquidation price

1. **Step 1 — Choose isolated margin** in the order window (a "Cross / Isolated" switch near the leverage setting). As a beginner, you want each trade's risk limited.
2. **Step 2 — Set leverage low.** Start at 2–3x, not the maximum the slider allows.
3. **Step 3 — Read "Est. liquidation price"** in the order window before you confirm. Every big exchange shows it.
4. **Step 4 — Compare it with normal price swings.** If the coin often moves 5% in a day and your liquidation is 4% away, the trade can die on an ordinary day.
5. **Step 5 — Put a stop-loss well before it.** Your stop must trigger long before liquidation. Size the trade with [the 1% rule]({lang}/blog/position-size-and-the-1-percent-rule/).
6. **Step 6 — Watch the margin ratio** after opening. Binance advises keeping it below 80%; at 100% liquidation begins. Adding margin moves the liquidation price away; adding to a losing trade usually moves it closer.

## A worked example

Round numbers for the maths. You open a **long** on BTC at **$100,000**, isolated, maintenance margin **1.25%**:

| Leverage | Your margin for a $10,000 position | Liquidation price | Fall that liquidates you |
|---|---|---|---|
| 2x | $5,000 | $50,633 | −49.4% |
| 5x | $2,000 | $81,013 | −19.0% |
| 10x | $1,000 | $91,139 | −8.9% |
| 20x | $500 | $96,203 | −3.8% |
| 40x | $250 | $98,734 | −1.3% |

Now real history: on **10 October 2025**, Bitcoin fell from a high of $122,574 to $104,782 by the next day — about 14.5%. Over those two days more than **$19 billion** of leveraged positions were liquidated across the market, from more than 1.6 million accounts (CoinGlass data reported by CoinGecko). Anyone long at 10x or more near the top was wiped out, even though Bitcoin itself was still above $100,000.

Bitcoin right now: {{price:btc}}. Where are the big traders' liquidation prices? Whales' long and short positions on BTC, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Watch out**
> - **Using cross margin without understanding it.** One bad trade can drain your whole account balance, not just that trade's margin.
> - **"Adding margin to save it."** Topping up a losing trade again and again turns a small loss into a big one. Decide your exit before you enter.
> - **High leverage in a fast market.** Liquidation cascades (forced selling triggering more forced selling) move the price in minutes — faster than you can react.

Most retail traders lose money with leveraged products: when the European regulator ESMA restricted CFDs in 2018, it found 74–89% of retail CFD accounts lost money. Liquidation is how a lot of those losses happen.

## What it means if you buy regularly

If you buy coins or ETFs a little at a time without leverage, there is **no liquidation price**. A 30% drop hurts, but nobody can force-sell what you own — you can wait for a recovery or keep buying. That is the biggest practical difference between investing and leveraged trading.

Next on WhatIfStack: see which whales are close to liquidation on the [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), read the [Trading hub]({lang}/trading/), check [Bitcoin]({lang}/btc/) and [Ethereum]({lang}/eth/), compare [exchanges]({lang}/exchanges/) and find every lesson on the [Learn page]({lang}/learn/).

## Sources

- [Hyperliquid docs: Liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- [Binance: Futures liquidation protocols](https://www.binance.com/en-AE/support/faq/360033525271)
- [CoinGecko: The 10 October crypto crash explained](https://www.coingecko.com/learn/october-10-crypto-crash-explained)
- [ESMA: Product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Not investment advice.*
