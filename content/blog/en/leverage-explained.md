---
title: "Leverage in trading: what it is and why most people lose with it"
description: Leverage lets you trade with borrowed money — 10x turns a 5% move into 50% of your money. How it works, a worked example, regulator loss data and 3 mistakes.
date: 2026-12-06T13:45:00Z
category: learn
track: trading
step: 10
assets: btc, eth, spy
stat: 74–89%
stat_label: of retail CFD accounts lost money in the data ESMA reviewed before limiting leverage in 2018
---
**What is leverage?** Leverage means trading with **borrowed money** on top of your own. With 10x leverage, $100 of your money controls a $1,000 position. Every price move then hits **your** money 10 times harder — gains and losses alike. If the loss eats your deposit, the exchange closes the trade automatically (a **liquidation**) and the money is gone.

> **Key takeaways**
> - Leverage multiplies the result, not your skill: at 10x a 5% move against you costs 50% of your money, a ~10% move can wipe it out.
> - Regulators found that most ordinary traders using leveraged products lose money; Europe capped retail leverage at 2:1 for crypto CFDs for that reason.
> - Fees and funding are charged on the **whole** position, not on your own money — so they grow with leverage too.

## The idea in one minute

Your own money in a leveraged trade is called the **margin** (a deposit that guarantees the loan). The exchange or broker lends the rest. "10x" or "10:1" means the position is 10 times your margin.

- Position **+10%** at 10x → your margin **+100%**.
- Position **−10%** at 10x → your margin **−100%** — liquidated, usually even a bit earlier, because the exchange keeps a small safety buffer.

Leverage appears under different names: **margin trading** (borrowing from a broker to buy more shares), **futures and perpetual contracts** on crypto exchanges, and **CFDs** (contracts for difference — bets on a price, sold by brokers). In the US, a broker can usually lend you at most 50% of a stock purchase (so about 2x), and it can sell your shares without asking if your account falls too low, according to the SEC's investor site. Crypto exchanges often offer 50x, 100x or more.

In 2018 Europe's regulator ESMA limited leverage for retail clients on CFDs: **30:1** for major currency pairs, **20:1** for gold and major indices, **5:1** for single stocks and **2:1** for cryptocurrencies, plus an automatic close-out when your margin falls to half of the required amount and protection from losing more than your deposit.

## Step by step: before you ever use leverage

1. **Step 1 — Find the leverage setting.** On a futures screen it is usually a button such as "10x" or "Cross 20x" next to the order form. Lower it to **1x–2x** before anything else; many apps start at a high default.
2. **Step 2 — Choose "isolated" margin.** Isolated means only the money in this trade can be lost; "cross" can use your whole account balance to keep a losing trade open.
3. **Step 3 — Read the liquidation price.** The order form shows "Liq. price" before you confirm. Ask: how far is it from today's price? If normal daily swings can reach it, the trade is too big.
4. **Step 4 — Size from the stop, not from the leverage.** Decide where you exit (see [stop-loss and take-profit]({lang}/blog/stop-loss-and-take-profit/)) and keep the loss at that stop to about 1% of your account ([the 1% rule]({lang}/blog/position-size-and-the-1-percent-rule/)).
5. **Step 5 — Check the costs.** Look at the trading fee and the funding rate (a regular payment between long and short traders on perpetual contracts). They are charged on the full position.

## A worked example

You have **$1,000** and Bitcoin trades at $100,000 (round number for the maths).

| | No leverage | 10x leverage |
|---|---|---|
| Position size | $1,000 | $10,000 |
| Bitcoin **+5%** | +$50 (+5%) | +$500 (+50%) |
| Bitcoin **−5%** | −$50 (−5%) | −$500 (−50%) |
| Bitcoin **−10%** | −$100 (−10%) | about −$1,000 — **liquidated** |
| Fee 0.05% to open + 0.05% to close | $1 | $10 |

Without leverage, a 10% dip is a bad day and you can wait. With 10x, the same dip ends the trade — even if the price fully recovers the next morning.

How big are real moves? Bitcoin right now: {{price:btc}}, {{fromath:btc}} from its record. Daily swings of 5–10% have happened many times in its history.

What are the biggest traders doing with leverage right now? Whales' long and short positions on BTC, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Watch out**
> - **"100x" advertising.** High maximum leverage is a marketing number. At 100x, a 1% move against you can liquidate the position.
> - **Adding money to save a losing trade.** Topping up margin to avoid liquidation often just makes the final loss bigger.
> - **Copying "signals" and leveraged gurus.** Screenshots of +500% trades hide the liquidated accounts. Nobody can promise you profit.

## What it means if you buy regularly

If you buy a little every month and hold — for example [Bitcoin]({lang}/btc/) or an [S&P 500 fund]({lang}/spy/) — you do not need leverage at all. Without leverage you cannot be liquidated: a crash hurts, but you still own what you bought and can wait. Leverage turns a long-term plan into a race against time. If you want to learn trading, start with a small separate pot and 1x.

Next on WhatIfStack: see how leveraged positions of big traders open and close on the [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), read the [Trading hub]({lang}/trading/), compare [exchanges]({lang}/exchanges/), track your money in [your portfolio]({lang}/me/) and find every lesson on the [Learn page]({lang}/learn/).

## Sources

- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [ESMA: ESMA adopts final product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)
- [Investor.gov (SEC): Investor bulletin — understanding margin accounts](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-understanding-margin-accounts)
- [FINRA: Margin accounts — key topics](https://www.finra.org/rules-guidance/key-topics/margin-accounts)

*Not investment advice.*
