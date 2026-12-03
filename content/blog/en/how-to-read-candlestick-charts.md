---
title: "How to read candlestick charts: one candle, then the whole chart"
description: One candle shows 4 prices — open, high, low, close. How to read the body and wicks, pick a timeframe, and the 3 mistakes beginners make with patterns.
date: 2026-12-03T15:25:00Z
category: learn
track: trading
step: 4
assets: btc, spy
stat: 4
stat_label: prices in every candle — open, high, low and close
---
**How do you read a candlestick chart?** Each "candle" shows what the price did in one period of time — for example one day: where it started (open), its highest and lowest point (high, low) and where it ended (close). Green means it closed higher than it opened, red means lower. Line up many candles and you see the story of the market at a glance.

> **Key takeaways**
> - One candle = 4 prices: open, high, low, close. The thick **body** is open-to-close, the thin **wicks** reach the high and the low.
> - The **timeframe** decides what one candle means: on a "1D" chart one candle is one day, on "1h" one hour. The same market can look calm on one and wild on another.
> - Candles describe the past; they do not predict the future. Patterns with fancy names are no guarantee — most retail traders who trade on short charts lose money.

## Where candles come from

Candlestick charts were developed in 18th-century Japan, where the rice merchant Munehisa Homma studied how traders' mood moved rice prices. The American analyst Steve Nison brought the method to Western markets with his 1991 book *Japanese Candlestick Charting Techniques*. Today almost every exchange, broker and charting site — including the [TradingView charts on WhatIfStack]({lang}/btc/) — shows candles by default.

## One candle, piece by piece

- **Body (the thick part):** from the open price to the close price.
- **Green (or white/hollow) body:** the close was **higher** than the open — the price rose in that period.
- **Red (or black/filled) body:** the close was **lower** than the open — the price fell.
- **Upper wick (also called shadow):** the thin line up to the **highest** price.
- **Lower wick:** the thin line down to the **lowest** price.

Colours are a setting, not a law. In China and South Korea many apps show rising candles in red and falling ones in green or blue. Always check the legend.

## A worked example (illustrative numbers)

Imagine one daily bitcoin candle:

- Open: $90,000 — the price at the start of the day.
- High: $93,000 — the top of the upper wick.
- Low: $88,500 — the bottom of the lower wick.
- Close: $92,000 — the price at the end of the day.

The close ($92,000) is above the open ($90,000), so the candle is **green**. The body is $2,000 tall (+2.2%). During the day the price dipped $1,500 below the open and later touched $93,000, but it did not stay at the top: it closed $1,000 lower. The whole range from low to high was $4,500 — about 5% in one day. That range is a quick measure of how jumpy (volatile) the market was.

Bitcoin's real price now is {{price:btc}}.

## Step by step: read a real chart in 2 minutes

1. **Step 1 — Open an asset page,** for example [Bitcoin]({lang}/btc/) or the S&P 500 fund [SPY]({lang}/spy/), and scroll to the chart.
2. **Step 2 — Switch to candles** if you see a line: in the TradingView chart, press the chart-type button (the small candle icon) and pick "Candles".
3. **Step 3 — Choose the timeframe.** Press "1D" (one candle = one day) to start. "1W" (week) shows the big picture; "1h" or "15m" show noise that changes by the minute.
4. **Step 4 — Hover over one candle.** The chart shows O, H, L, C (open, high, low, close) at the top. Check them against the shape: body = O to C, wicks = H and L.
5. **Step 5 — Read the row, not one candle.** Are most candles green or red over the last few weeks? Are the bodies getting longer (strong moves) or shorter (the market is calming)? Long wicks mean the price went far and came back — buyers or sellers pushed it back.
6. **Step 6 — Look at the volume bars** under the chart: a big candle on big volume means many people traded; on tiny volume it means less.

> **⚠️ Watch out**
> - **Trusting patterns as signals.** Names like "hammer", "doji" or "engulfing" describe a shape, not a promise. A 2006 study in the *Journal of Banking & Finance* tested candlestick patterns on large US stocks (1992–2002) and found they did not create value for investors.
> - **Trading the 1-minute chart.** Short timeframes are mostly noise, and every trade costs fees and the spread (see the lesson on the [order book and spread]({lang}/blog/order-book-and-spread/)). Europe's regulator ESMA found that 74–89% of retail accounts lost money trading CFDs.
> - **Forgetting the timeframe.** A "huge red candle" on a 5-minute chart can be a tiny dip on the daily chart. Always check which timeframe you are looking at before you react.

## What it means if you buy regularly

If you buy a little every month, you do not need to read every candle. A weekly or monthly chart is enough to see where the price is compared with the past year — and a red candle simply means your next regular buy gets a bit more for the same money. Candles are a reading skill, not a reason to trade more often.

Next on WhatIfStack: see what the biggest crypto traders are doing on the [trading hub]({lang}/trading/) and the live [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), add assets to your [watchlist]({lang}/me/), and find all lessons on the [Learn page]({lang}/learn/).

## Sources

- [CME Group Education: chart types — candlestick, line, bar](https://www.cmegroup.com/education/courses/technical-analysis/chart-types-candlestick-line-bar.html)
- [Britannica Money: candlestick charts and patterns](https://britannica.com/money/candlestick-pattern-charts)
- [Marshall, Young & Rose (2006): Candlestick technical trading strategies — can they create value for investors? Journal of Banking & Finance 30(8)](https://ideas.repec.org/a/eee/jbfina/v30y2006i8p2303-2323.html)
- [ESMA: product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Not investment advice.*
