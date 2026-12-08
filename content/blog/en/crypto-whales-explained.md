---
title: "Who are crypto whales, and how to watch them on Hyperliquid: step by step"
description: A whale is a holder or trader big enough to move a price. Who they are, why you can see their bets on Hyperliquid, how to read them in 4 steps and 3 traps.
date: 2026-12-08T15:20:00Z
category: learn
track: trading
step: 15
assets: btc, eth, hype
stat: $4M
stat_label: what Hyperliquid's own HLP vault lost on 12 March 2025 when it had to take over a single whale's roughly $300 million ETH long (The Block)
---
**Who are the whales?** In crypto, a «whale» is a wallet or trader so big that their buying or selling can move the price. On most exchanges you can't see their bets, but on Hyperliquid — an exchange that runs on its own public blockchain — every open position is visible, so anyone can watch what the biggest traders hold. That is interesting context; it is not a signal to copy, because whales lose too, sometimes spectacularly.

> **Key takeaways**
> - «Whale» has no single official definition: analysts such as Glassnode call bitcoin holders with about 1,000 BTC or more whales; on a trading screen it means traders with positions of many millions of dollars.
> - On Hyperliquid you can see each big trader's coin, side (long or short), size, leverage and liquidation price — for free, in near real time.
> - Big does not mean right: in May 2025 a famous Hyperliquid whale lost over $100 million on one leveraged Bitcoin long (The Block).

## Who the whales are

Not every whale is a person with a lot of luck. The big wallets usually belong to:

- **Early holders** — people who bought bitcoin or other coins years ago, very cheaply.
- **Companies and funds** — Glassnode notes that its «whale» groups also include funds and corporate holders such as Strategy (formerly MicroStrategy).
- **Exchanges and market makers** (firms paid to always offer buy and sell prices) — they hold large amounts for their clients and for trading.
- **Big traders** — people or firms making large leveraged bets on futures; these are the ones you see on Hyperliquid.

Why they matter: a large sell order can push the price down for everyone, and a large leveraged position that gets [liquidated]({lang}/blog/liquidation-explained/) (closed by force when the margin runs out) can set off a chain of forced selling or buying.

## How to watch them: 4 steps

**Step 1 — Open the tracker.** Go to our [Hyperliquid whale tracker]({lang}/trading/hyperliquid/). No sign-up is needed: the data comes from Hyperliquid's free public API and refreshes every couple of minutes.

**Step 2 — Read the long/short balance.** At the top you see what share of the tracked whales' money bets on a rise ([long]({lang}/blog/long-and-short-explained/)) versus a fall (short) for each coin. Always check the number of positions next to the dollars: «$400 million long · 3» is three traders, not a crowd.

**Step 3 — Read one big position.** In «Biggest open positions» look at four columns: size (including borrowed money), [leverage]({lang}/blog/leverage-explained/), liquidation price and «to liquidation» (how far the price must move against them before they are closed by force). A 40x position that is 2% from liquidation is living on the edge.

**Step 4 — Read «Whale moves», then stop.** This feed shows new big positions, big closes and estimated liquidations. Note it, then go back to the coin's price chart — for example [Bitcoin]({lang}/btc/) — where the same whale box sits next to the chart. Don't open a trade just because a whale did.

Here is the live box for Bitcoin:

{{whales:BTC}}

What are the biggest traders doing? Whales' long and short positions on BTC, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/). For every column explained in detail, read [the whale tracker guide]({lang}/blog/hyperliquid-whale-tracker-explained/).

## A worked example: two whales who lost

**12 March 2025.** A trader deposited about $15 million and built an Ether long that grew to about 160,000 ETH — roughly $307 million. When the price moved against it, the position was too big for the market to absorb, so Hyperliquid's community vault (HLP) took it over and lost about $4 million, while the trader withdrew about $1.8 million of profit (The Block). Afterwards Hyperliquid cut maximum leverage to 40x on BTC and 25x on ETH.

**30 May 2025.** Trader James Wynn had built a Bitcoin long of about $1.25 billion at 40x leverage. A fall in the price triggered partial liquidations, and he ended up more than $100 million down (The Block).

The lesson for a beginner: whales use money, leverage and risk levels you cannot see in full. Following them means taking their risk without their information or their exit plan.

> **⚠️ Watch out**
> - **Copy-trading a whale.** A whale short on Hyperliquid may be a hedge (protection) for coins they hold elsewhere. You see one side of their book, a few minutes late.
> - **«Whale signal» channels and bots.** Paid groups promising to «follow smart money» for guaranteed profit are a common scam. Real whale data is free and public.
> - **Using big leverage because whales do.** Most retail traders who use leverage lose money: in the data ESMA reviewed in 2018, 74–89% of retail CFD accounts lost money. Start with no leverage, or not at all.

## What it means if you buy regularly

If you buy a little every month, whales are something to watch, not to follow. Their bets change by the hour; regular buying works because it ignores the hour. Someone who put $10 a day into Bitcoin for 5 years invested {{dcainv:5}} and has {{dca:btc:5}} today ({{dcaroi:btc:5}}) — without any leverage, though bitcoin has fallen more than 70% from a peak before and can do it again.

Next on WhatIfStack: open the [Trading hub]({lang}/trading/) to see whales, sharks and dolphins side by side, watch the [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), check [Ethereum]({lang}/eth/) and [HYPE]({lang}/hype/) and find every lesson on the [Learn page]({lang}/learn/).

## Sources

- [Glassnode: The ultimate guide to Bitcoin whales (September 2023)](https://research.glassnode.com/content/the-ultimate-guide-to-bitcoin-whales-2/)
- [The Block: HYPE drops amid $4 million HLP vault loss after whale liquidation (12 March 2025)](https://www.theblock.co/news/markets/2025-03-12-hype-drop-hlp-vault-loss-hyperliquid-whale-liquidation-345866)
- [The Block: James Wynn hit with over $100 million loss (30 May 2025)](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [Hyperliquid Docs: info endpoint (perpetuals)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Not investment advice.*
