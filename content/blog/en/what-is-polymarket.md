---
title: "What is Polymarket? How prediction markets work, in 6 plain steps"
description: What Polymarket is and how prediction markets work: shares from 1¢ to $1, how prices show odds, fees, how markets resolve and where it is blocked.
date: 2026-12-12 10:45
category: guides
tags: polymarket, prediction-markets, crypto
assets: btc
stat: $1
stat_label: payout of one winning share
---
Polymarket is the largest crypto prediction market: a site where people buy and sell «Yes» and «No» shares on real-world questions — an election, a Fed rate decision, the price of Bitcoin on a date. Each share trades between 1¢ and $1, pays exactly $1 if its answer turns out right and $0 if wrong, so the price works as the crowd's estimate of the probability.

> **Key takeaways**
> - A Yes share at 40¢ means the market puts the chance at about 40%. If Yes happens, every share pays $1; if not, the 40¢ is lost.
> - Makers pay no fees; takers pay a fee that depends on the category and is largest near 50¢. Geopolitics markets are fee-free (Polymarket fee page, checked 12.12.2026).
> - Polymarket limits about 40 countries to «close-only» (including the US, UK, Germany, France, Italy, Poland, Brazil, Australia), and regulators in Spain, Portugal, Ukraine, Turkey, India and others have blocked the site themselves.

## How a prediction market works

Every market is one question with a fixed end date and written rules: what counts as «Yes», which source decides, and what happens if the event is cancelled. For each question there are two kinds of shares. One Yes plus one No is always worth $1 together, because exactly one of them will pay out.

Prices move because people trade with each other, not against the house. If more people think Yes is likely, they bid Yes up — say from 40¢ to 55¢ — and No falls to about 45¢. You can sell your shares at any time before the end at the current price, so you don't have to wait for the result.

A simple example:

| | You buy 100 Yes at 40¢ | Cost |
|---|---|---|
| Yes happens | 100 × $1 = $100 paid out | profit $60 |
| No happens | shares worth $0 | loss $40 |
| You sell early at 55¢ | 100 × 55¢ = $55 | profit $15 before fees |

That is the whole mechanism. It looks like investing, but legally many countries treat it as betting — which is why the rules differ so much from place to place.

## Fees: makers free, takers pay most near 50¢

According to Polymarket's own fee page (checked 12.12.2026), makers — people whose limit orders wait in the order book — pay nothing. Takers — people whose orders fill immediately — pay `shares × fee rate × price × (1 − price)`. The rate depends on the category: on the current page it is 0.05 for elections, sports, finance, tech and the 5- and 15-minute Bitcoin markets, 0.01 for most other crypto, economics, culture and weather markets, and 0 for geopolitics.

For 100 shares at 50¢ with a 0.05 rate the fee is $1.25 on a $50 trade — 2.5%. At 0.01 it is $0.25. The fee shrinks towards the edges: at 10¢ or 90¢ it is about a third of that. Polymarket says it charges nothing for deposits and withdrawals; card or exchange services you use to get there may charge their own fees. The rates changed several times in 2026, so check the fee page before a big trade.

## How the result is decided

Most markets are settled through UMA, a separate «optimistic oracle». Polymarket's documentation describes it like this: after the event, anyone can propose the result by posting a bond (typically $750). If nobody disputes it within 2 hours, the market resolves. If someone disputes, a second round starts, and a second dispute goes to a vote of UMA token holders — about 4–6 days in total. Winning shares are then redeemed for $1, losing ones for $0, and an «unknown / 50-50» outcome pays 50¢ per share.

Read the rules of a market before you buy. Many arguments on Polymarket come from wording: what exactly counts as «announced», which time zone, which source.

## Where Polymarket is (and isn't) available

Polymarket's help page on geographic restrictions (updated in the week of 11.12.2026) lists three groups:

- **Fully blocked:** Cuba, Iran, North Korea, Syria and the occupied Crimea, Donetsk and Luhansk regions of Ukraine.
- **Close-only (you can only close existing positions):** about 40 places, including the United States, the United Kingdom, Germany, France, Italy, Poland, Belgium, Slovakia, Slovenia, Russia, Belarus, Australia, New Zealand, Singapore, Taiwan, Thailand, Brazil, Argentina, Venezuela, and the Canadian provinces of Ontario, Quebec, British Columbia and Alberta.
- **Close-only on the website:** Ireland, Japan, the Netherlands, South Korea, and Malta for sports.

On top of that, governments have blocked the site themselves. Spain's gambling regulator ordered a nationwide block of Polymarket and Kalshi on 26 May 2026 for operating without a Spanish licence; Portugal did so in January 2026; Ukraine, Switzerland, Romania, Colombia, Hungary, Czechia, Turkey, India, Indonesia, the Philippines, Denmark and Lithuania have also acted against it, according to a tracker of national blocks (dates in the sources). For Americans there is a separate, CFTC-regulated exchange, Polymarket US, with full identity checks and state-by-state eligibility.

Using a VPN to get around these rules breaks Polymarket's terms (it says so on its restrictions page), can get the account frozen with money inside, and in some countries is an offence. Don't.

## How to start, if it's legal where you live

1. **Check your country** on Polymarket's geographic restrictions page and your national gambling or financial regulator. You must be 18+ (or the legal age where you live).
2. **Open [Polymarket](/go/polymarket?from=guide-what-is-polymarket&l=en)** and sign up with e-mail or a crypto wallet. Our partner link checks your country and sends visitors from restricted places to this explainer instead.
3. **Deposit a small amount.** Trading uses pUSD, a dollar token on the Polygon network backed 1:1 by USDC. You can deposit USDC or other crypto from an exchange; the bridge converts it automatically. If you need USDC first, compare exchanges on our [exchanges page]({lang}/exchanges/).
4. **Pick a market you understand** and read its rules and end date.
5. **Use a limit order** at the price you want: as a maker you pay no fee.
6. **Decide your exit in advance** — hold to the result or sell at a set price — and never add money to «win back» a loss.

## Watch out

- **You can lose the whole stake.** A share is not a savings product; if the answer is No, your Yes shares are worth zero.
- **Prices are not truth.** A 90% market can still lose, and thin markets can be moved by one big trader.
- **Security.** On 29 October 2026 Polymarket briefly switched its international exchange to cancel-only after malicious code loaded through a third-party script drained some users' funds; Polymarket said affected users would be made whole. Keep only what you use on the platform and turn on every security option.
- **Fake airdrops.** There is still no official POLY token or claim date — see [what is known about the POLY airdrop]({lang}/blog/polymarket-airdrop-poly/). Any «claim POLY» link is a scam until polymarket.com says otherwise.
- **Taxes.** Winnings can be taxable as gambling income or capital gains depending on your country — check our [tax pages]({lang}/taxes/).

## What it means if you buy regularly

A prediction market rewards being right about one event by one date; regular buying rewards patience over years. They are different games. If you try Polymarket, use entertainment money, not your monthly investment budget. For scale: $10 a day in Bitcoin over the last year turned {{dcainv:1}} into {{dca:btc:1}} ({{dcaroi:btc:1}}), and over 5 years {{dcainv:5}} became {{dca:btc:5}} — with drops of more than 50% along the way that a regular buyer had to sit through. Try your own numbers in the [Bitcoin calculator]({lang}/btc/#calc).

## FAQ

### Is Polymarket legal?

It depends on the country. Polymarket itself blocks or limits about 40 countries, and others (Spain, Portugal, Ukraine, Turkey, India…) block it by law. In the US, only the separate CFTC-regulated Polymarket US is open, and not in every state.

### Is Polymarket gambling or investing?

Technically you trade shares with other users, but many regulators — Spain, Portugal, Belgium, France and others — classify it as gambling. Treat it as a bet with a known maximum loss: what you paid.

### How does Polymarket make money?

From taker fees, which depend on the market category and are highest when the price is near 50¢. Part of the fees goes back to market makers as rebates.

### Can I lose more than I put in?

No. There is no leverage on ordinary Yes/No shares: the most you can lose on a position is what you paid for it, plus fees.

## Sources

- [Polymarket Help — Geographic restrictions (checked 12.12.2026)](https://help.polymarket.com/en/articles/13364163-geographic-restrictions)
- [Polymarket Docs — Fees (checked 12.12.2026)](https://docs.polymarket.com/programs/fee-and-rebate-changes-november-2026)
- [Polymarket Docs — Resolution (checked 12.12.2026)](https://docs.polymarket.com/concepts/resolution)
- [Polymarket Docs — pUSD (checked 12.12.2026)](https://docs.polymarket.com/concepts/pusd)
- [The Block — Spain blocks Polymarket and Kalshi (26.05.2026)](https://www.theblock.co/post/402620/spain-blocks-polymarket-kalshi-for-operating-without-licenses-amid-widening-global-crackdown-on-prediction-markets)
- [Coinperps — national blocks of Polymarket (checked 12.12.2026)](https://www.coinperps.com/learn/polymarket-restricted-countries)

Bookmark WhatIfStack for plain-language guides and follow [our Telegram channel](https://t.me/WhatIfStack) for market news.

*Not investment or betting advice. Prediction markets are for adults (18+) and carry a risk of losing your whole stake. The Polymarket link is a partner link; it does not change prices or fees. Rules and availability change — check them in your country before you sign up.*
