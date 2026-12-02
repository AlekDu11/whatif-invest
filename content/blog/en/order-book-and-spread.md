---
title: "The order book and the spread: how to read them, step by step"
description: What the green and red lists on a trade screen mean, how the spread and a thin order book cost you money, with a worked example and 3 mistakes.
date: 2026-12-02T15:25:00Z
category: learn
track: trading
step: 3
assets: btc, aapl
stat: 5%
stat_label: lost instantly on a $100 round trip when a small coin's spread is 0.095 / 0.100
---
**What is an order book?** It is the live list of everyone waiting to buy (bids, usually green) and everyone waiting to sell (asks, usually red) at each price. The **spread** is the gap between the best bid and the best ask — a hidden cost you pay every time you buy or sell at the market price.

> **Key takeaways**
> - The best ask is the cheapest price you can buy at right now; the best bid is the highest price you can sell at right now.
> - The spread is a cost: on a big coin or stock it is tiny, on a small coin it can be 5% or more.
> - A large market order "eats" several price levels of the book, so the average price ends up worse than the price on the screen (slippage).

## The screen, in plain words

Open any exchange or broker trade screen and you will see two columns of numbers:

- **Asks (red, top):** sellers' prices and amounts. The lowest one is the **best ask**.
- **Bids (green, bottom):** buyers' prices and amounts. The highest one is the **best bid**.
- **The middle line:** the last trade price, which is what most apps show as "the price".
- **Depth** (how much is waiting at each level): long bars mean lots of orders, short bars mean few. Many apps also draw a **depth chart** — two "hills" with the gap between them being the spread.

Every **limit order** (see the previous lesson on order types) sits in this book until someone accepts it. A **market order** takes the best orders already waiting.

## A worked example (illustrative numbers)

Imagine a coin's order book looks like this:

| Side | Price | Amount |
|---|---|---|
| Ask | $100,050 | 0.5 |
| Ask | $100,010 | 0.2 |
| Ask (best) | $100,000 | 0.1 |
| Bid (best) | $99,990 | 0.3 |
| Bid | $99,950 | 0.6 |

- **Spread:** $100,000 − $99,990 = **$10**, about 0.01%. That is a deep, liquid market.
- **You press Market buy 0.5.** The order takes 0.1 at $100,000 ($10,000), 0.2 at $100,010 ($20,002) and the remaining 0.2 at $100,050 ($20,010). Total **$50,012**, average **$100,024** — $24 above the "price" you saw, before any fee. That is **slippage**.
- **A small coin instead:** best bid $0.095, best ask $0.100. Buy $100 → 1,000 tokens. Sell them straight back → $95. You lost **5%** to the spread alone, and the price did not even move.

For real assets, always look at the live book: Bitcoin trades at {{price:btc}} right now, and on a big exchange its spread is usually a tiny fraction of a percent; a large share like [Apple]({lang}/aapl/) during normal trading hours is similar. Small coins and small companies can be very different.

## Step by step: read a book before you trade

1. **Step 1 — Open the trade screen** and find the "Order book" tab (on phones it is often hidden behind a small "Book" or list icon).
2. **Step 2 — Find the best bid and best ask** — the two numbers closest to the middle line.
3. **Step 3 — Work out the spread as a %:** (ask − bid) ÷ ask × 100. Under 0.1% is fine for a beginner; over 1% is expensive; over 3% — think twice.
4. **Step 4 — Check the depth** on the side you will hit: if you buy, add up the amounts on the ask side until they cover your order. If your order needs many levels, the average price gets worse.
5. **Step 5 — Use a limit order** in thin books: put your price at or just above the best ask, so you never pay more than you planned.
6. **Step 6 — Look again at busy times.** Spreads widen at night, at weekends for some markets, outside stock market hours and during big news.

> **⚠️ Watch out**
> - **Market orders on small coins.** A thin book plus a wide spread can cost you 5–20% on one click. Use limit orders.
> - **Trusting a "wall".** A huge order in the book can be cancelled in a second (some traders place fake walls, called spoofing, which is illegal in regulated markets). The book shows intentions, not promises.
> - **Forgetting the spread in your sums.** Fees + spread + slippage are paid on every buy and every sell. Frequent trading multiplies them — one reason regulators such as ESMA found that most retail accounts trading leveraged CFDs lose money.

## What it means if you buy regularly

If you buy a little every month and hold, the spread on large assets is a tiny one-off cost — far smaller than for someone trading in and out every day. Stick to liquid assets, avoid market orders in thin markets, and the spread barely matters. For example, $10 a day into Bitcoin over 3 years would now be worth {{dca:btc:3}} for {{dcainv:3}} put in — past results, not a forecast.

Next on WhatIfStack: watch how the biggest traders position themselves on the [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), browse the [trading hub]({lang}/trading/), compare [exchanges]({lang}/exchanges/) by fees and volume, and find all lessons on the [Learn page]({lang}/learn/).

## Sources

- [Investor.gov (SEC): Bid-ask spread](https://www.investor.gov/introduction-investing/investing-basics/glossary/bid-ask-spread)
- [Binance Support: Understanding order book and market depth](https://www.binance.com/en/support/faq/detail/da311403b10347f09ff783a2525c8aa6)
- [Coinbase Learn: What is an order book?](https://www.coinbase.com/learn/advanced-trading/what-is-an-order-book)
- [ESMA: Agreement to prohibit binary options and restrict CFDs (2018)](https://www.esma.europa.eu/node/84933)

*Not investment advice.*
