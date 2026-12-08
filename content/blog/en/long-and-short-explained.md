---
title: "Long and short: how betting on a fall works and its extra risks"
description: Going long means you win if the price rises; going short means you win if it falls — but your loss has no ceiling. How shorting works, an example and 3 traps.
date: 2026-12-08T14:20:00Z
category: learn
track: trading
step: 14
assets: btc, eth, gme
stat: 53%
stat_label: what hedge fund Melvin Capital lost in January 2021, hurt by its short bet against GameStop during the retail short squeeze (Bloomberg)
---
**What do "long" and "short" mean?** Going **long** is the normal way: you buy, and you make money if the price goes up. Going **short** is the reverse: you borrow and sell first, hoping to buy back cheaper later — you make money if the price falls. It sounds symmetrical, but it isn't: a long can lose at most what you put in, while a short can lose more than you put in, because a price can keep rising.

> **Key takeaways**
> - Long = profit if the price rises, maximum loss = your money. Short = profit if the price falls, the loss has no upper limit.
> - Shorting costs extra every day you hold it: interest or borrowing fees for stocks, [funding]({lang}/blog/funding-rate-explained/) for crypto perpetuals.
> - A "short squeeze" — buyers rushing in while shorts are forced to buy back — can push prices up fast, as GameStop showed in January 2021.

## How a short works, step by step

**On stocks** (through a broker's margin account):

1. **Step 1 — Borrow.** Your broker lends you shares it holds or borrows from other clients.
2. **Step 2 — Sell.** You sell the borrowed shares at today's price. The cash stays in your account as security.
3. **Step 3 — Wait and pay.** While the short is open you pay interest on the loan, and if the company pays a dividend, you must pay it to the lender (SEC).
4. **Step 4 — Buy back.** Later you buy the same number of shares and return them. Price lower than you sold → profit. Higher → loss.

**On crypto** you usually don't borrow anything yourself. You open a short on a [perpetual contract]({lang}/blog/futures-and-perpetual-contracts/): on the trading screen choose the contract (for example BTC-USDT perpetual), set the [leverage]({lang}/blog/leverage-explained/), type the size and press **Sell / Short** instead of **Buy / Long**. Check two things before you press: the **liquidation price** shown in the order window (see [liquidation]({lang}/blog/liquidation-explained/)) and the current funding rate.

## A worked example

Round numbers, for the maths only.

**Stock short.** You short 10 shares at **$60** ($600).
- Price falls to $40 → you buy back for $400 → profit **$200** (before interest and fees). This is the SEC's own example.
- Price rises to $120 → you buy back for $1,200 → loss **$600** — as much as the whole position. At $180 the loss is $1,200, double what you sold for. There is no ceiling.

**Crypto short with 5x leverage.** You put $1,000 of margin into a $5,000 BTC short.
- BTC falls 10% → about **+$500** (+50% on your margin).
- BTC rises 10% → about **−$500** (−50%).
- BTC rises roughly 18–20% → your margin is almost gone and the exchange **liquidates** the short. Big upward jumps happen in crypto within a day.

Compare: a plain long without leverage at $1,000 can lose $1,000 at most, and only if the price goes to zero.

## The short squeeze: when shorts pile up

When many traders are short, any rise forces some of them to buy back to stop losses. Their buying pushes the price higher, which forces more shorts to buy — a loop. In January 2021 GameStop shares, heavily shorted by hedge funds, jumped from under $20 at the start of the month to an intraday high of about $483 on 28 January as retail buyers piled in. Melvin Capital, one of the best-known short sellers, lost about 53% that month.

Crypto has the same pattern: when most leveraged traders are short, a quick rise can trigger a wave of short liquidations. You can see whether the biggest traders lean long or short right now:

{{whales:BTC}}

What are the biggest traders doing? Whales' long and short positions on BTC, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/).

> **⚠️ Watch out**
> - **Shorting something "too high".** A price that looks crazy can get crazier. Being right too early still means liquidation.
> - **Forgetting the holding cost.** Interest, borrowing fees or funding are paid every day; a short that goes sideways for months slowly loses money.
> - **No stop-loss on a short.** Because losses have no ceiling, a short without a [stop-loss]({lang}/blog/stop-loss-and-take-profit/) is the fastest way to lose an account. Most retail traders who use leverage lose money: in the data ESMA reviewed in 2018, 74–89% of retail CFD accounts lost money.

## What it means if you buy regularly

If you buy a little every month and hold, you are simply long — with no borrowing, no funding and no liquidation price. Shorting is a trader's tool, not a step a beginner needs. If prices fall, a regular buyer just gets more units for the same money. Current price: Bitcoin {{price:btc}}.

Next on WhatIfStack: watch long and short positions of the biggest traders on the [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), read the [Trading hub]({lang}/trading/), check [Bitcoin]({lang}/btc/) and [Ethereum]({lang}/eth/) and find every lesson on the [Learn page]({lang}/learn/).

## Sources

- [SEC / Investor.gov: Investor Bulletin — An Introduction to Short Sales](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-introduction-short-sales)
- [Investor.gov glossary: Short squeeze](https://www.investor.gov/introduction-investing/investing-basics/glossary/short-squeeze)
- [Bloomberg: Melvin lost 53% in January, hurt by GameStop, other bets (31 January 2021)](https://www.bloomberg.com/news/articles/2021-01-31/melvin-lost-53-in-january-hurt-by-gamestop-other-bets-dj)
- [Wikipedia: GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Not investment advice.*
