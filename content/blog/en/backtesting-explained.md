---
title: "Backtesting in plain words: how to test a trading idea on history, step by step"
description: A backtest checks how a trading rule would have done in the past. How to run a simple one, a real S&P 500 example, and the 3 traps that make backtests lie.
date: 2026-12-10T09:20:00Z
category: learn
track: trading
step: 18
assets: spy, btc
stat: ×2.13 → ×3.19
stat_label: one simple S&P 500 rule beat buy-and-hold in 2001–2012 (×2.13 vs ×1.30), then lagged it in 2013–2025 (×3.19 vs ×5.71) — WhatIfStack calculation on monthly SPY prices
---
**What is backtesting?** It means taking a trading rule — for example «buy when the price is above its average, sell when it drops below» — and checking how it would have done on past prices, before you risk real money. A good backtest can stop you from using a bad idea. But a backtest is hypothetical (it never really happened), and it is very easy to fool yourself with one, so treat a great result as a question, not a proof.

> **Key takeaways**
> - A backtest is a cheap way to reject ideas: if a rule failed on history, it will rarely work with your money.
> - A rule that worked in one period can fail in the next — our example below beat the market for 12 years and lagged it for the next 13.
> - The SEC reminds investors that backtested performance is hypothetical and «does not reflect actual results»; always ask for real results.

## Step by step: your first simple backtest

**Step 1 — Write the rule in one sentence, with no wiggle room.** «At the end of every month, if the S&P 500 is above its average of the last 10 monthly closes, hold it; if below, hold cash.» If two people could read your rule differently, it is not a rule yet.

**Step 2 — Get honest price data.** Use prices adjusted for dividends and stock splits (otherwise the index looks worse than it was). For a first try, monthly closing prices in a spreadsheet are enough. You can see long price history on any asset page, for example the [S&P 500]({lang}/spy/).

**Step 3 — Go through history one row at a time, using only what was known then.** For each month, decide using data up to that day only — never «tomorrow's» price. Mark: in or out.

**Step 4 — Count costs.** Every switch costs a fee, the [spread]({lang}/blog/order-book-and-spread/) and sometimes tax. Subtract them. Rules that trade often are hit hardest ([fees]({lang}/blog/crypto-fees-explained/) are where many «winning» ideas die).

**Step 5 — Compare with simply holding.** Record three numbers for the rule and for buy-and-hold: the final result, the worst fall from a peak (drawdown) and the number of trades. A rule is only interesting if it beats doing nothing after costs — or gives a similar result with much smaller falls.

**Step 6 — Test it on a period you did not look at.** Split history: design on one part, check on the other. If it only works on the part you designed it on, it is probably luck.

## A worked example: the 10-month average on the S&P 500

We ran the rule from Step 1 on the dividend-adjusted monthly prices of the S&P 500 fund SPY stored on WhatIfStack (no fees, cash earned nothing, checked on month-end prices). This kind of rule became famous through Meb Faber's 2007 paper on trend following.

| Period | $10,000 buy-and-hold became | $10,000 with the rule became | Worst fall: hold / rule | Trades |
|---|---|---|---|---|
| Jan 2001 – Dec 2012 | $13,040 | $21,260 | −51% / −17% | 13 |
| Jan 2013 – Dec 2025 | $57,060 | $31,860 | −24% / −23% | 23 |

In 2001–2012 the rule looked brilliant: it stepped aside during most of the 2008 crash. In 2013–2025 it kept getting shaken out by short dips (2015–16, 2018–19, 2020, 2022, 2023, 2025) and bought back higher, ending with about half of what simply holding made. If we also charge 1% per trade for costs, the rule's result falls to $18,650 and $25,280.

The lesson is not «this rule is good» or «bad». It is: **one period proves little, and costs matter.**

> **⚠️ Watch out**
> - **Overfitting (curve-fitting).** If you try 200 variations and keep the best, you have found the rule that fit the past noise best. Researchers Bailey, Borwein, López de Prado and Zhu showed that the more variations you try, the more likely the «best» backtest is a fluke.
> - **Looking into the future by accident.** Using the day's close to decide a trade at that day's open, or a list of today's top 100 coins to test 2018 (many coins from 2018 died — survivorship bias), makes results look far better than reality.
> - **Trusting someone else's screenshot.** Courses, bots and «signal» channels show backtests, not real accounts. Ask for audited live results. EU regulator ESMA found that 74–89% of retail CFD accounts lose money — real trading is much harder than a chart from the past.

## What it means if you buy regularly

For people who simply buy a little every month, backtesting is a good reality check: compare any clever rule with plain regular buying, which needs no switches at all. $10 a day in the S&P 500 for 5 years ({{dcainv:5}} invested) is worth {{dca:spy:5}} today ({{dcaroi:spy:5}}); in bitcoin, {{dca:btc:5}} ({{dcaroi:btc:5}}). Past results do not promise future ones.

Next on WhatIfStack: test «what if» ideas with the calculator on any asset page (for example [bitcoin]({lang}/btc/)), compare assets side by side on the [compare page]({lang}/compare/), see how the biggest traders are positioned on the [trading hub]({lang}/trading/), and find all lessons on the [Learn page]({lang}/learn/).

## Sources

- [Investor.gov (SEC): Investor Bulletin — Performance Claims (back-tested performance)](https://www.investor.gov/news-alerts/investor-bulletins/investor-bulletin-performance-claims)
- [Bailey, Borwein, López de Prado, Zhu: The Probability of Backtest Overfitting (Journal of Computational Finance, 2015)](https://papers.ssrn.com/abstract=2326253)
- [Faber: A Quantitative Approach to Tactical Asset Allocation (2007) — summary on Quantpedia](https://quantpedia.com/strategies/asset-class-trend-following)
- [ESMA: restrictions on CFDs to protect retail investors (74–89% of retail accounts lose money)](https://www.esma.europa.eu/node/84933)
- WhatIfStack calculation: SPY monthly closing prices adjusted for dividends, January 2001 – December 2025.

*Not investment advice.*
