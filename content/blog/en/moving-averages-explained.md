---
title: "Moving averages (MA 50 and MA 200) explained without jargon"
description: A moving average is the average price of the last N days, drawn as a line. How to add MA 50/200 in 4 steps, golden and death crosses, a real example, 3 mistakes.
date: 2026-12-04T03:50:00Z
category: learn
track: trading
step: 6
assets: btc, spy
stat: 14 April 2025
stat_label: the S&P 500's "death cross" — by late June 2025 the index was at a record again
---
**What is a moving average?** It is the average closing price of the last N days (for example 50 or 200), recalculated every day and drawn as a smooth line over the chart. It hides day-to-day noise so you can see the direction of the trend — but because it is built from past prices, it always reacts late.

> **Key takeaways**
> - **MA 50** = average of the last 50 daily closes (the shorter trend). **MA 200** = average of the last 200 (the long trend).
> - Price **above** a rising MA 200 is usually called an uptrend; price **below** a falling one, a downtrend.
> - A **golden cross** (MA 50 crosses above MA 200) and a **death cross** (crosses below) are famous signals — but they come late and often fail. They are not buy or sell orders.

## How it works, in one minute

Take the last 5 closing prices: 10, 11, 12, 11, 13. Add them up (57) and divide by 5: the 5-day average is 11.4. Tomorrow you drop the oldest price, add the newest and calculate again — the average "moves". Draw one dot per day and you get a line.

That is a **simple moving average (SMA)**. There is also an **exponential moving average (EMA)**, which gives recent days more weight, so it turns a bit faster. Fidelity describes both and notes that the 50-day follows recent moves more closely, while the 200-day smooths out the long-term trend.

## Step by step: add MA 50 and MA 200 to a chart

1. **Step 1 — Open a chart,** for example [Bitcoin]({lang}/btc/) or the S&P 500 fund [SPY]({lang}/spy/), and choose the **daily** timeframe ("1D").
2. **Step 2 — Press "Indicators"** at the top of the TradingView chart, type "Moving Average" and pick "Moving Average" (simple). Do it twice.
3. **Step 3 — Set the length.** Click the gear next to each line's name: set one to **50** and the other to **200**. Give them different colours.
4. **Step 4 — Read three things:**
   - Is the price **above or below** the MA 200?
   - Is the MA 200 **pointing up, flat or down**?
   - Where are the lines **relative to each other**? MA 50 above MA 200 usually means the recent trend is stronger than the long one.
5. **Step 5 — Treat the lines as zones, not walls.** Prices often pause near a big moving average (it can act like [support or resistance]({lang}/blog/support-and-resistance/)), but they also cut straight through it.

## A real example: the S&P 500 in 2025

In early April 2025 US stocks fell sharply after new tariffs were announced. On **14 April 2025** the S&P 500's 50-day average crossed below its 200-day average — a "death cross". Anyone who sold on that signal sold after most of the fall had already happened: by late June 2025 the index was back at a record high, with the 50-day line about to cross back above the 200-day.

History cuts both ways. Death crosses also appeared before the 2000 and 2007–2008 bear markets, and in March 2022 one took about 11 months to turn back into a golden cross. A single crossing tells you what *has* happened to the trend, not what *will* happen.

Bitcoin's price now: {{price:btc}}. Add the two lines to its chart and see where they are today.

What are the biggest traders doing on BTC right now? Whales' long and short positions, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/).

{{whales:BTC}}

> **⚠️ Watch out**
> - **Trading every cross.** In a sideways market the price crosses the averages again and again, each time a small loss plus fees. Moving averages work best in clear trends; in choppy markets they send many false signals.
> - **Forgetting they lag.** A 200-day line reacts to things that happened months ago. By the time it turns, a big part of the move is often over.
> - **Adding leverage because "the trend is up".** Borrowed money turns a normal dip back to the average into a liquidation. Europe's regulator ESMA found that 74–89% of retail CFD accounts lost money — most of them using leverage.

## What it means if you buy regularly

If you invest a fixed sum every month, you do not need crossovers at all. The MA 200 can still be a calm reality check: a price far above it means you are buying after a strong run, a price below it means you are buying in a weak period — which, for a long-term regular buyer, simply means more units for the same money. Stick to the plan.

Next on WhatIfStack: explore the [trading hub]({lang}/trading/), watch live positions on the [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), add assets to your [watchlist]({lang}/me/) and find every lesson on the [Learn page]({lang}/learn/).

## Sources

- [Fidelity: How to use moving averages](https://www.fidelity.com/viewpoints/active-investor/moving-averages)
- [Nasdaq / MarketBeat: S&P 500 and Nasdaq-100 flashed death crosses (April 2025)](https://www.nasdaq.com/articles/sp-500-and-nasdaq-100-flashed-death-crosses-should-you-worry)
- [ESMA: product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Not investment advice.*
