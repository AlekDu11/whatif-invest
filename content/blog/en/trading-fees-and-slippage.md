---
title: "Trading fees and slippage: how small costs eat a trading account"
description: Every trade pays a fee, the spread and often slippage. How to find each cost before you press Buy, a worked example with $1,000, and the 3 costliest mistakes.
date: 2026-12-10T14:20:00Z
category: learn
track: trading
step: 19
assets: btc, eth
stat: $1,000 → $740
stat_label: what $1,000 becomes after 100 break-even trades that each cost 0.3% in fees, spread and slippage (WhatIfStack calculation)
---
**How much does a trade really cost?** More than the fee you see. Every trade pays three things: the exchange's fee, the spread (the gap between the best buy and best sell price) and slippage (when your order fills at a worse price than you saw). Each looks tiny — 0.1% here, 0.05% there — but a trader who trades often pays them hundreds of times, so they can eat the account even when the trades themselves break even.

> **Key takeaways**
> - Cost of one round trip (buy + sell) ≈ 2 × fee + spread + slippage. On a big exchange's spot market that is often 0.2–0.3%; on small coins it can be several percent.
> - With leverage, fees are charged on the whole position, not on your own money: 10× leverage means 10× the fee as a share of your account.
> - Frequent trading has a long record of hurting results: in a study of about 60,000 US households (1991–1996), the 20% who traded most earned 10.0% a year vs 17.1% for the market.

## The three costs in plain words

- **Fee.** What the exchange or broker charges per trade. Binance's regular spot fee is 0.1% per trade (25% less when paid in BNB, per Binance's help center). On Hyperliquid's base tier, perpetual futures cost 0.045% for a «taker» (an order that fills instantly) and 0.015% for a «maker» (an order that waits in the book).
- **Spread.** You buy at the lowest ask and sell at the highest bid; the gap is a cost you pay every round trip. See our lesson on the [order book and spread]({lang}/blog/order-book-and-spread/).
- **Slippage.** A market order takes whatever is in the book. If the book is thin or the price is moving fast, part of your order fills at worse prices. The SEC's Investor.gov warns that the last-traded price is not necessarily the price a market order gets, and a large order may fill at several prices.

## Step by step: check the cost before you press Buy

**Step 1 — Open the exchange's fee page.** Find your tier and note two numbers: maker fee and taker fee. If you only use market orders, you always pay the taker fee.

**Step 2 — Look at the spread.** Open the order book. Take the best ask minus the best bid, divide by the price. For bitcoin on a big exchange this is usually a tiny fraction of a percent; for a small coin it can be 1% or more.

**Step 3 — Check the depth for your order size.** In the order book, add up the amounts at the first few price levels. If your order is bigger than what sits at the best price, you will «walk the book» and get slippage. Many apps show the expected average price or a «price impact» line — read it.

**Step 4 — Prefer limit orders.** A limit order fixes your worst price (see [order types]({lang}/blog/order-types-market-limit-stop/)). On swaps (DEX), set a slippage tolerance (the maximum price change you accept) — small, like 0.5–1% for big coins.

**Step 5 — Add it up for a round trip.** Example on spot: 0.1% fee to buy + 0.1% to sell + spread and slippage, say 0.1% → about 0.3%. Your idea must earn more than that just to break even.

**Step 6 — Multiply by how often you trade.** Write the yearly total into your [trading journal]({lang}/blog/trading-journal/). Seeing «costs this month: $57» changes behaviour fast.

## A worked example: $1,000 and 100 trades

Ana has $1,000 and makes 5 round trips a day on spot for 20 trading days — 100 round trips. Assume her trades break even (no wins or losses) and each round trip costs 0.3% as in Step 5. After 100 trades she has about **$740**. Costs alone took 26%.

Now Ben uses 10× leverage on a perpetual (a futures contract with no end date, see [perpetuals]({lang}/blog/futures-and-perpetual-contracts/)): $1,000 of his own money controls a $10,000 position. At a 0.045% taker fee, opening and closing costs about $9 — **0.9% of his account per round trip**, before spread, slippage and [funding]({lang}/blog/funding-rate-explained/). After 100 such round trips, even with break-even trades, he would be left with roughly $405. (Our calculation; real fees depend on the exchange and your tier.)

> **⚠️ Watch out**
> - **«Zero commission» is not zero cost.** The cost can hide in a wider spread or a worse exchange rate. Compare the price you get with the market price.
> - **Market orders in fast markets or thin coins.** News spikes and small coins are where slippage hits hardest — a 3% surprise on entry and exit is common on low-liquidity tokens.
> - **Overtrading.** Most retail traders lose: EU regulator ESMA found that 74–89% of retail CFD accounts lost money. Costs are one big reason — every extra trade raises the bar your strategy has to clear.

## What it means if you buy regularly

Costs are why buying regularly and holding is cheap: one buy a month pays the fee once, and you rarely sell. $10 a day in bitcoin for 5 years ({{dcainv:5}} invested) would be worth {{dca:btc:5}} today ({{dcaroi:btc:5}}); in ether, {{dca:eth:5}} ({{dcaroi:eth:5}}). Past results do not promise future ones.

Next on WhatIfStack: compare fees on our [exchanges page]({lang}/exchanges/), read [crypto fees explained]({lang}/blog/crypto-fees-explained/), see how the big traders are positioned on the [trading hub]({lang}/trading/) and the [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), and find every lesson on the [Learn page]({lang}/learn/).

## Sources

- [Binance: How to calculate spot trading fees (0.1% regular rate, 25% BNB discount)](https://www.binance.com/en/support/faq/detail/e85d6e703b874674840122196b89780a)
- [Hyperliquid docs: Fees (base tier perps taker 0.045%, maker 0.015%)](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees)
- [Investor.gov (SEC): Investor Bulletin — market orders and execution prices](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14)
- [Barber & Odean: The Common Stock Investment Performance of Individual Investors / «Trading Is Hazardous to Your Wealth» (Journal of Finance, 2000)](https://faculty.haas.berkeley.edu/odean/papers/returns/Returns.html)
- [ESMA: restrictions on CFDs to protect retail investors (74–89% of retail accounts lose money)](https://www.esma.europa.eu/node/84933)
- WhatIfStack calculation: $1,000 × (1 − 0.3%)^100 ≈ $740; $1,000 × (1 − 0.9%)^100 ≈ $405.

*Not investment advice.*
