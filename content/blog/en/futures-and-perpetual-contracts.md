---
title: "Futures and perpetual contracts explained simply"
description: A future is a contract on a price, not the coin itself. Perpetuals never expire and use a funding rate. How both work, a worked example and 3 big mistakes.
date: 2026-12-06T13:55:00Z
category: learn
track: trading
step: 11
assets: btc, eth, hype
stat: $6.4 trillion
stat_label: monthly volume of crypto perpetual contracts in May 2025, up from $35 billion in January 2018 (CoinDesk Data via FIA)
---
**What are futures and perpetuals?** A **futures contract** is an agreement to buy or sell something at a set price on a set future date. You trade the **contract**, not the asset itself. A **perpetual contract** ("perp") is a crypto-style future with **no end date**: you can hold it as long as you like, and a small regular payment called the **funding rate** keeps its price close to the real (spot) price.

> **Key takeaways**
> - With futures and perps you never own the coin or the barrel of oil — you only win or lose money on the price change.
> - Both are almost always traded with [leverage]({lang}/blog/leverage-explained/), so a small move can wipe out your money (liquidation).
> - Perps charge or pay funding every few hours; on a crowded side this cost adds up quickly.

## Futures in one minute

Futures were invented for farmers and factories. A farmer agrees in spring to sell wheat in September at today's price; a bakery agrees to buy. Both remove uncertainty. Today traders also use futures to bet on prices of oil, gold, stock indices and Bitcoin.

- A future has an **expiry date** (for example the end of a month or a quarter). On that day the contract is settled, usually in cash.
- To keep a position after expiry you have to **"roll"**: close the old contract and open the next one — with fees each time.
- You deposit only **margin** (a safety deposit), not the full value. That is where leverage comes from.

## Perpetuals in one minute

Perpetual contracts were first launched in 2016 by the crypto exchange BitMEX. The US derivatives regulator, the CFTC, calls them the dominant form of crypto derivatives trading worldwide.

- **No expiry.** You hold until you close — or until you are liquidated.
- **Funding rate.** Every few hours, traders on one side pay traders on the other. If the perp trades **above** the spot price (too many buyers, "longs"), longs pay shorts. If it trades **below**, shorts pay longs. This pulls the price back towards spot.
- **How often.** Offshore exchanges often pay funding every 8 hours; Hyperliquid pays every hour. Funding is calculated on the **whole position**, not just your margin.
- **24/7.** Perps trade around the clock, including weekends, when liquidity can be thin.

## Step by step: reading a perp screen before you press anything

1. **Step 1 — Find the contract name.** Something like "BTC-USDT Perpetual" or "BTC-PERP". "Perpetual" means no expiry; a date (e.g. "BTC 0327") means a dated future.
2. **Step 2 — Compare two prices.** "Mark price" (used for liquidations) and "Index" or "Spot". A big gap means the market is one-sided.
3. **Step 3 — Read the funding line.** For example "Funding 0.01% / 8h, next in 02:14". Positive = longs pay. Multiply by the size of the position to see your cost.
4. **Step 4 — Set leverage and margin mode.** Lower leverage to 1x–2x and choose "isolated", so only this trade's money is at risk.
5. **Step 5 — Check the liquidation price** shown in the order form and your exit (see [stop-loss and take-profit]({lang}/blog/stop-loss-and-take-profit/)). Size the trade with [the 1% rule]({lang}/blog/position-size-and-the-1-percent-rule/).

## A worked example

You open a **long** BTC perpetual worth **$5,000** with **$1,000** margin (5x). Funding is **+0.01% every 8 hours** (round numbers for the maths).

| | Amount |
|---|---|
| Funding per payment: $5,000 × 0.01% | $0.50 |
| Per day (3 payments) | $1.50 |
| Per 30 days | about $45 = **4.5% of your $1,000 margin** |
| Trading fees, 0.05% to open + 0.05% to close | $5 |
| Bitcoin −10% | −$500 = **−50% of your margin** |
| Bitcoin about −20% | margin gone — **liquidated** |

Notice: even if the price goes nowhere for a month, you are down about 5% just from funding and fees. When the market is very excited, funding can be several times higher.

Bitcoin right now: {{price:btc}}, {{fromath:btc}} from its record. What are the biggest traders doing on perps? Whales' long and short positions on BTC, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Watch out**
> - **Forgetting funding.** Holding a perp for weeks can cost more than the trading fees. It is a rent you pay every few hours.
> - **High default leverage.** Many apps open the futures screen at 10x–20x. Lower it before the first order.
> - **"Perps are just like buying the coin".** They are not: you own nothing, can be liquidated on a short spike, and cannot withdraw the coin to your [own wallet]({lang}/blog/how-to-withdraw-crypto-to-your-own-wallet/).

## What it means if you buy regularly

If you buy a little every month and hold — for example [Bitcoin]({lang}/btc/) on the spot market — you do not need futures or perps. Spot buying has no funding, no expiry and no liquidation. Regulators repeatedly warn that most retail traders using leveraged products lose money; if you want to learn, use a tiny separate pot and 1x.

Next on WhatIfStack: watch how big traders open and close perp positions on the [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), read the [Trading hub]({lang}/trading/), compare [exchanges]({lang}/exchanges/), track your money in [your portfolio]({lang}/me/) and find every lesson on the [Learn page]({lang}/learn/).

## Sources

- [CFTC: Crypto asset perpetual contracts — one-pager (Office of Customer Education and Outreach)](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [FIA MarketVoice: Explainer — perpetual futures contracts (24 September 2025)](https://www.fia.org/marketvoice/articles/explainer-perpetual-futures-contracts)
- [Hyperliquid docs: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [ESMA: Product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Not investment advice.*
