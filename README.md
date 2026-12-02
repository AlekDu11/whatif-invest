# WhatIfStack — [whatifstack.com](https://whatifstack.com/en/)

**Markets in plain language, for the whole world.** [WhatIfStack](https://whatifstack.com/en/) is a free markets site in 20 languages: live prices, charts and plain-language news for 1,100+ cryptocurrencies, 2,300+ stocks from 49 markets, ETFs, gold and commodities. No sign-up, no ad clutter, source and date next to every number.

**What you can do there**

- [Markets today](https://whatifstack.com/en/) — live prices, gainers and losers, news, and a «what if I invested $10 a day» calculator
- [Bitcoin](https://whatifstack.com/en/btc/) · [Nvidia](https://whatifstack.com/en/nvda/) — price, live chart, plain-language analysis, where it trades, record high, calculators
- [How far below the record?](https://whatifstack.com/en/ath/) — every asset vs its all-time high (stocks: daily highs, splits included) and what is at its record right now
- [Price at the market cap of…](https://whatifstack.com/en/market-cap-of/) — what a coin or stock would cost if it were as big as another one
- [Hyperliquid whale tracker](https://whatifstack.com/en/trading/hyperliquid/) — what the biggest traders hold, longs vs shorts, live
- [Memecoins](https://whatifstack.com/en/memes/) — trending DEX tokens with a safety check, plus memecoins listed on big exchanges
- [Famous investors](https://whatifstack.com/en/investors/) — Warren Buffett, Ray Dalio, Cathie Wood and others from SEC 13F filings
- [Largest companies](https://whatifstack.com/en/largest-companies/) · [Crypto exchanges](https://whatifstack.com/en/crypto-exchanges/) · [Earnings calendar](https://whatifstack.com/en/earnings-calendar/) · [Converter](https://whatifstack.com/en/converter/) · [Calculators](https://whatifstack.com/en/calculators/)
- [Portfolio and watchlists](https://whatifstack.com/en/me/) (free, stored in your browser) · [Learn](https://whatifstack.com/en/learn/) — step-by-step lessons for beginners
- [News](https://whatifstack.com/en/news/) · [Guide to every tool](https://whatifstack.com/en/guide/) · [X @WhatIfStack](https://x.com/WhatIfStack) · [Telegram](https://t.me/WhatIfStack)

Not investment advice: history and data, not forecasts.

Ukrainian is at the root, other languages at /en/, /es/, /de/, /ja/ … (20 in total).

## How it works

```
data/market.json         prices and history — refreshed daily by GitHub Actions (scripts/fetch_data.py:
                         Binance, Gate, MEXC, OKX, Kraken, Yahoo Finance, CoinGecko, alternative.me)
data/*.json              key stats, exchanges, investors (SEC 13F), record highs, taxes, bonuses …
scripts/build.py         generates the static site into dist/ (Python stdlib only); Vercel runs it on deploy
scripts/i18n*.py         every UI/SEO string in 20 languages
api/*.js, api/page.py    Vercel functions: live quotes, charts, Hyperliquid data, Telegram bot, on-demand pages
src/app.js, style.css    front-end: live prices, tables, calculators, pickers, portfolio
content/                 news, articles, lessons and analyses (Markdown, 20 languages)
```

Locally: `python3 scripts/build.py && cd dist && python3 -m http.server` → http://localhost:8000/

Calculations use monthly closes and ignore fees and taxes; ETF and stock prices include reinvested dividends.

## Blog

Posts live in `content/blog/<lang>/<slug>.md` (use the same English slug in every language so they link to each other).

```
---
title: $10 a day in Bitcoin for 5 years is now worth {{dca:btc:5}}
description: One-line summary for Google
date: 2026-11-15
assets: btc, spy, gold
---
Markdown text: ## headings, - lists, **bold**, [links]({lang}/btc/), > quotes.
```

Numbers stay current — shortcodes are recalculated on every build:
`{{dca:btc:5}}` value of $10/day over 5 years · `{{dcaroi:btc:5}}` its return · `{{dcainv:5}}` amount invested ·
`{{lump:btc:5}}` $1,000 invested 5 years ago · `{{lumproi:btc:5}}` · `{{price:btc}}` (live) · `{{chg1y:btc}}` · `{{ath:btc}}` `{{athd:btc}}` `{{fromath:btc}}` · `{{mcap:btc}}` `{{rank:btc}}` · `{{date}}`.
On their own line: `{{card:btc}}` asset card, `{{table:btc,eth,spy,gold:5}}` comparison table, `{{whales:BTC}}` live Hyperliquid whale box.


## Own news briefs
content/news/<lang>/<slug>.md → /news/<slug>/ (NewsArticle). Front matter: title, description, date `YYYY-MM-DD HH:MM` (UTC), tags (bitcoin, ethereum, etf, regulation, defi, stablecoins, solana, xrp, markets, hacks), assets. Body in our own words + `## Sources` list; the same shortcodes as the blog work. Same English slug in every language.
