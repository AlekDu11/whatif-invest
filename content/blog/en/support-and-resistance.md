---
title: "Support and resistance: the simplest chart idea, step by step"
description: Support is a price zone where falls often pause, resistance one where rises often stall. How to draw them in 3 steps, a worked example and 3 mistakes.
date: 2026-12-03T16:15:00Z
category: learn
track: trading
step: 5
assets: btc, spy
stat: 74–89%
stat_label: of retail CFD accounts lost money (ESMA, 2018) — levels are no guarantee
---
**What are support and resistance?** Support is a price area where a falling price has often stopped and turned up before; resistance is an area where a rising price has often stalled and turned down. They are zones on a chart, not exact numbers — and they are a way to read the past, not a promise about tomorrow.

> **Key takeaways**
> - **Support** = a "floor" below the price where buyers showed up before. **Resistance** = a "ceiling" above the price where sellers showed up before.
> - They are **zones**, not lines to the cent. The more times the price turned at the same area, the more people watch it.
> - Levels break all the time. A broken floor often becomes the new ceiling (and the other way round). Never trade without a plan for being wrong — most retail traders lose money.

## Why these zones exist

Prices are made by people. If many traders bought bitcoin around one price and it then rose, some of them will buy again if the price comes back there — that creates a floor. If many people bought at a top and then sat on a loss, some will sell as soon as the price gets back to "break even" — that creates a ceiling. Round numbers (like $100 for a stock or $100,000 for bitcoin) work the same way, because lots of people place orders there.

CME Group's trading course puts it simply: these levels are better seen as zones than as precise prices, and they will not always hold. A Federal Reserve Bank of New York study (Carol Osler, 2000) looked at the support and resistance levels that six firms gave their currency-trading clients in 1996–98. The levels did help predict where intraday trends paused — but a pause is not a reversal, and some firms did much better than others.

## Step by step: draw your first zone

1. **Step 1 — Open a chart,** for example [Bitcoin]({lang}/btc/) or the S&P 500 fund [SPY]({lang}/spy/). Switch to candles and pick the **daily** timeframe ("1D") — short charts are mostly noise. New to candles? See [How to read candlestick charts]({lang}/blog/how-to-read-candlestick-charts/).
2. **Step 2 — Zoom out** to 6–12 months. Look for places where the price turned **at least 2–3 times** at roughly the same height.
3. **Step 3 — Draw a horizontal line.** In the TradingView chart press the "Horizontal line" tool (in the drawing toolbar on the left) and click on the turning points. Below the current price it is support; above it, resistance.
4. **Step 4 — Make it a zone.** Wicks rarely stop at the same cent. Think of a band a few percent wide, for example "$58–60", not "$59.37".
5. **Step 5 — Watch what happens at the zone,** not before it. Does the price bounce, stall, or cut through on big volume (the bars under the chart)? A break on high volume means more than one on tiny volume.
6. **Step 6 — Write down the plan before any trade:** where you would get out if you are wrong (a stop-loss just beyond the zone) and how much money that would cost. If the loss is too big, the trade is too big.

## A worked example (illustrative numbers)

Imagine a stock that fell to around $50 in March, again in June and again in September, and each time bounced. $49–51 is now a **support zone**. It also rose to about $65 three times and fell back: $64–66 is **resistance**.

- In November the price drops to $50.50. A trader who expects the floor to hold could buy, with a stop-loss at $47.90 (a bit under the zone). Risk per share: $2.60. If the price later reaches $64, the gain per share is $13.50 — but nothing guarantees it gets there.
- Now imagine the price instead falls to $46 on heavy volume. The floor is broken, the stop-loss is hit, the loss is $2.60 per share (plus fees). Later the price climbs back to $50 and stalls: the old floor has become a **ceiling**. This "role reversal" is one of the most common things you will see on charts.

Bitcoin's real price now is {{price:btc}}; its record high was {{ath:btc}} ({{athd:btc}}). Record highs are a classic resistance zone — many buyers there wait to "get their money back".

> **⚠️ Watch out**
> - **Drawing a line on every wiggle.** Ten lines on one chart mean you can "explain" anything and predict nothing. Keep 2–3 zones that the price clearly respected several times.
> - **Treating a level as a guarantee.** Levels break, especially after big news. Without a stop-loss, a "safe" bounce trade can turn into a large loss. Europe's regulator ESMA found that 74–89% of retail CFD accounts lost money.
> - **Adding leverage at a "strong" level.** Borrowed money magnifies losses; a small dip through the zone can wipe out the position (liquidation). See the live big-trader positions on the [Hyperliquid whale tracker]({lang}/trading/hyperliquid/) to see how fast leveraged traders get liquidated.

{{whales:BTC}}

## What it means if you buy regularly

If you invest a fixed amount every month, you do not need to trade these zones. They are still useful as a calm way to read a chart: a fall to an old support area is not a reason to panic, and a run to an old high is not a reason to buy everything at once. Your plan stays the plan.

Next on WhatIfStack: explore the [trading hub]({lang}/trading/), see what the largest traders hold on the [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), add assets to your [watchlist]({lang}/me/), and find every lesson on the [Learn page]({lang}/learn/).

## Sources

- [CME Group Education: support and resistance](https://www.cmegroup.com/education/courses/technical-analysis/support-and-resistance.html)
- [Federal Reserve Bank of New York: Osler (2000), Support for resistance — technical analysis and intraday exchange rates](https://www.newyorkfed.org/research/epr/00v06n2/0007osle.html)
- [ESMA: product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Not investment advice.*
