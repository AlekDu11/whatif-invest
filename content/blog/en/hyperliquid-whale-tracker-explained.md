---
title: "Hyperliquid whale tracker explained: how to read whale longs and shorts in 5 steps"
description: How to read a Hyperliquid whale tracker: longs vs shorts, position size, leverage, liquidation price, whale moves — and what whale bets do not tell you.
date: 2026-12-06 10:45
category: guides
tags: hyperliquid, trading
assets: btc, hype
stat: $10M+
stat_label: account size our tracker calls a «whale» (sharks $1–10M, dolphins $100K–1M)
---
A Hyperliquid whale tracker shows the open positions of the biggest wallets on Hyperliquid — which coin, long or short, how big, at what leverage and how far from liquidation — because every position on that exchange is public on its blockchain. It is useful for seeing where big money and big risk sit right now; it is not a signal to copy, because a whale's bet can be a hedge, a gamble or simply wrong.

> **Key takeaways**
> - Our tracker reads Hyperliquid's free public API for roughly 200 of its most active big wallets and refreshes every couple of minutes.
> - «Whale moves» lists new positions of $1 million or more and closes of $500,000 or more; a liquidation is our estimate (the position vanished at its liquidation price).
> - On 30 May 2025 a famous Hyperliquid whale lost over $100 million when a 40x Bitcoin long was partly liquidated — being big did not mean being right.

## Why you can see whales' positions at all

On a normal exchange, nobody outside sees your positions. Hyperliquid is a decentralised exchange running on its own chain, and anyone can ask its public «info» endpoint for a wallet's open positions, margin and liquidation prices — no login needed. Hyperliquid also publishes a leaderboard of accounts with their profit for the day, week, month and all time.

Our [Hyperliquid whale tracker]({lang}/trading/hyperliquid/) picks the active big wallets from that leaderboard (the largest accounts that traded this week, the busiest by volume and the best of the month and day), reads their positions and shows them in plain tables. Names are whatever the traders chose themselves; most are just addresses like 0xb317…

{{whales:BTC}}

## Step 1: read «What whales hold» — the long/short balance

The ring at the top shows what share of all tracked whale positions are longs (bets that the price rises) versus shorts (bets that it falls), in dollars. Below it, each coin card shows the dollar value and the number of positions on each side, plus the coin's price and 24-hour change.

How to read it: 70% longs on BTC means the tracked big wallets hold more dollars betting on a rise than on a fall. That is all it means. One $300 million position can tilt the whole bar, so always look at the count of positions next to the dollar value: «$400M longs · 3» is three people, «$400M longs · 45» is a crowd.

## Step 2: read «Biggest open positions» — size, entry, leverage, liquidation

Each row is one position. The columns that matter:

- **Position** — the full size in dollars, including borrowed money. A $50M position at 10x needs about $5M of the trader's own margin.
- **Entry** and **Profit / loss** — where they got in and how much the position is up or down right now (unrealised, not yet cashed).
- **Leverage** — how many times the position is bigger than the margin behind it.
- **Liquidation** and **To liquidation** — the price at which Hyperliquid starts closing the position by force, and how far the current price is from it. 3% to liquidation on a coin that moves 5% a day is a position living on the edge.

Click a trader to open their page: all their open positions and their latest trades. It helps to see whether a big BTC short is alone or sits next to a big BTC long elsewhere in the same account.

## Step 3: read «Whale moves» — what changed

This feed compares each snapshot with the previous one. It lists positions of $1M or more that were opened, positions that grew by more than half (and by over $1M), and positions of $500K or more that were closed. If a position disappeared while the price was within about 1.5% of its liquidation price, we mark it «was liquidated» — that is our estimate from public data, not an official notice.

## Step 4: read «Top traders» and «Biggest accounts» — who is winning

The top-traders table switches between day, week, month and all time, and between those who earned and those who lost the most. The accounts table ranks wallets by account value and shows how much exposure each holds relative to it. On our [trading hub]({lang}/trading/) the same wallets are grouped by size: whales (account of $10M or more), sharks ($1M–10M), dolphins ($100K–1M) and fish (below $100K), each with its own long/short bar. If whales lean short while dolphins lean long, the two groups disagree — which happens often.

## Step 5: put it next to the price chart — and stop there

Open the coin's page (for example [Bitcoin]({lang}/btc/)) and look at the whale box next to the chart: the long/short bar, the biggest position and how many big positions are near liquidation (within 15%). This is context: where large forced selling or buying could happen if the price moves fast. It is not a forecast.

## What whale positions do not tell you

- **You only see one exchange.** A whale short on Hyperliquid can be a hedge for Bitcoin held on another exchange or in cold storage. The tracker cannot see that.
- **Big is not the same as right.** James Wynn built a BTC long of about $1.25 billion in May 2025; on 30 May, with leverage at 40x, partial liquidations left him more than $100 million down, The Block reported.
- **Lucky timing is not a strategy.** On 10 October 2025 a wallet opened BTC and ETH shorts minutes before a US tariff announcement and reportedly made over $150 million; over $19 billion of leveraged positions were liquidated across the market on 10–11 October (CoinGlass via CoinGecko). By May 2026 the same wallet was reported to be about $128 million down overall after big ETH longs went wrong.
- **You see it after it happens.** Positions are snapshots a few minutes old. By the time a move shows up, the price has often already moved.
- **Near-liquidation clusters are not targets to trade.** Prices do sometimes run towards them, but a liquidation cascade hits followers first.

If you want to try trading yourself, read our step-by-step guide [how to trade on Hyperliquid]({lang}/blog/how-to-trade-on-hyperliquid/) first, start with 1x–3x leverage and isolated margin, and only with money you can lose. The exchange itself is [here](/go/hyperliquid?from=guide-hyperliquid-whale-tracker-explained&l=en).

## What it means if you buy regularly

For someone who buys a fixed sum every month, the whale tracker is a window, not a steering wheel. Whales' bets change by the hour; regular buying works because it ignores the hour. Someone who put $10 a day into Bitcoin for 5 years invested {{dcainv:5}} and has {{dca:btc:5}} today ({{dcaroi:btc:5}}) without ever opening a leveraged position — though Bitcoin has fallen more than 70% from a peak in the past and can do it again. Check the numbers for other periods in the [Bitcoin calculator]({lang}/btc/#calc).

## FAQ

**Is it legal to look at other traders' positions?** Yes. Hyperliquid itself publishes them; the tracker only reads public blockchain data. Traders' real identities are not known unless they reveal them.

**Do whales usually win?** No. The top-traders table has a «lost the most» switch for a reason: every day some of the biggest accounts post the biggest losses.

**What does «To liquidation 5%» mean?** The price only has to move 5% against that position before Hyperliquid starts closing it by force and the trader loses the margin.

**Should I copy a whale's trade?** We do not recommend copying anyone. You do not know their other positions, their exit plan or their risk limit — and their liquidation price is not yours.

## Sources

- [Hyperliquid Docs: info endpoint (perpetuals, clearinghouseState)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals) (checked 6.12.2026)
- [Hyperliquid Docs: liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- [The Block: James Wynn hit with over $100 million loss, 30 May 2025](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [The Block: Hyperliquid whale who made $150 million with short bet, 12 October 2025](https://www.theblock.co/post/374290/hyperliquid-whale-who-made-150-million-with-short-bet-opens-new-160-million-short)
- [crypto.news: trader linked to whale now down $128 million, 25 May 2026](https://crypto.news/trader-linked-to-whale-now-down-128-million-after-eth-wipeout/)
- [CoinGecko: the 10 October crypto crash explained](https://www.coingecko.com/learn/october-10-crypto-crash-explained)

Bookmark WhatIfStack to watch the whales live, and join [our Telegram channel](https://t.me/WhatIfStack).

*Not investment advice. Leveraged trading can lose your whole deposit quickly, and whale positions are not signals. The Hyperliquid link is a partner link and doesn't change your fees.*
