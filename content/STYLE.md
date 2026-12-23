# WhatIfStack editorial standard

Read this before writing any article, news brief, guide, profile or post. The goal: pieces people finish, trust and want to share.

## 1. The reader and the promise
- Reader: an ordinary person who invests small amounts regularly or is thinking about it. Smart, busy, not a trader.
- Every piece answers one clear question in the first two sentences ("Why is bitcoin falling?", "What would $10 a day in Toyota have made?").
- Our edge is real numbers: what regular buying actually returned, computed from our data. Use the shortcodes ({{dca}}, {{dcainv}}, {{dcaroi}}, {{price}}, {{table}}, {{card}}) or numbers from scripts/build.py simulate(), never estimates.
- ALWAYS-CURRENT RULE (owner 2026-11-23: «bitcoin peaked at $125K; a year later it is $150K — the article must not still say $125K»): an analysis must stay true a year later without anyone touching it.
  - Title and description (plain text, cannot hold shortcodes): ONLY stable facts — what it is, supply cap, founding year, a FY result with its year («$478.8 billion revenue in fiscal 2026»). NEVER a record price, market value, price, rank, «% below its high» or «just crossed $X».
  - In the body, everything that changes goes through shortcodes: record high {{ath:<id>}} ({{athd:<id>}}), distance from the record {{fromath:<id>}}, market value {{mcap:<id>}}, rank {{rank:<id>}}, price {{price:<id>}}, 12-month change {{chg1y:<id>}}, «$10 a day» {{dca}}/{{dcaroi}}/{{dcainv}}. Never «the record is $126,080» or «worth about $1.2 trillion» as plain text.
  - Historical facts stay plain text but always with their date and in the past tense («it reached about $69,000 in November 2021», «revenue was $114.5 billion in the September 2026 quarter»). Never «the record so far is…», «currently», «just», «now» next to a plain number.
  - scripts/stale_check.py lists analyses to refresh (new record since written, older than 90 days, volatile number in the title); the analysis tasks fix those first.
- LIVE NUMBERS RULE (owner 2026-11-22): never write today's price, today's market value, a recent % change or a «$10 a day» result as plain text — they go stale. Use the live shortcodes, which the page updates in real time and links to the calculator: {{price:<id>}} (live price + 24h change), {{chg1y:<id>}} (live 12-month change), {{ath:<id>}} + {{athd:<id>}} (record high and its month, refreshed daily), {{dca:<id>:<years>}} / {{dcaroi:<id>:<years>}} / {{dcainv:<years>}} (live «$10 a day» result). Plain-text numbers are only for dated facts from reports and history («revenue $478.8 billion in fiscal 2026», «about $20,000 in late 2017»).
- CLAUDE LINK (owner 2026-12-21): when a text mentions Claude (the AI by Anthropic), just write «Claude» — build.py (claude_ref) links the first mention to our referral /go/claude automatically (rel=sponsored). Do not paste the claude.ai/referral URL yourself and do not add «use Claude» calls to action.
- WHALES WEB (owner 2026-11-28): every crypto news brief, article or analysis about a coin that trades on Hyperliquid (BTC, ETH, SOL, HYPE, XRP, DOGE, SUI, BNB, ZEC and most big coins) ties the story to what the big traders are doing: put the live box {{whales:<TICKER>}} (e.g. {{whales:BTC}}) on its own line right after the paragraph about the price move, and one plain sentence that links the tracker, e.g. «What are the biggest traders doing? Whales' long and short positions on BTC, live: [Hyperliquid whale tracker](/<lang>/trading/hyperliquid/)» (uk: /trading/hyperliquid/). Whale numbers themselves never go into the text as plain numbers (they change every minute) — only via the box, or as a dated fact («on 28 November a wallet opened a $60 million BTC short»). A box is also added automatically under every post whose first crypto asset trades on Hyperliquid, so one {{whales}} in the body is enough. News worth its own brief: a single position or liquidation over ~$50 million, or whales flipping from mostly long to mostly short on BTC/ETH (data: https://whatifstack.com/api/quote?hl=1 — fields coins, pos, near, ev).

## 2. Headlines (title)
- Specific fact or number + the reader's angle. 55–75 characters is ideal.
  Good: "Bitcoin fell 15% in a week: what it did to people who buy $10 a day"
  Good: "Gold beat Bitcoin and the S&P 500 over five years of monthly buys"
  Bad: "Bitcoin price analysis", "Everything you need to know about…", "Is it time to buy?"
- No clickbait the text does not deliver, no ALL CAPS, no "shocking", no emoji in titles.
- Description (meta): one sentence with the key number and why it matters to the reader, 140–160 characters.

## 3. Structure
1. **Lead (2–3 sentences):** the answer and the key number up front. No warm-up ("In the world of crypto…").
2. **Key takeaways box:** 3 bullets, each a fact with a number — this is what people screenshot and share.
3. **Body:** short sections with H2 headings that are statements, not labels ("Leverage made the drop worse", not "Analysis"). Paragraphs of 2–4 sentences. One idea per paragraph.
4. **What it means if you buy regularly:** always — our signature section. Concrete DCA numbers, both sides, no advice.
5. **Sources** (links) and the "Not investment advice" line in the article's language.
- Length: news 250–450 words; analysis 700–1200; guides 900–1500; profiles 220–400.

## 4. Voice
- Plain, confident, warm. Write like a smart friend who checked the numbers.
- Short sentences. Active voice. Concrete nouns. Explain any term the first time in a few words.
- No filler and no clichés: "delve", "landscape", "in today's fast-paced world", "it's worth noting", "game-changer", "to the moon", "navigate", "unlock".
- Never promise profit or tell people to buy or sell. Show history and risks honestly: "past results, not a forecast".
- Facts need a source; if no asset-specific reason for a move is found, say so.

## 5. Make it shareable
- One striking, checkable number in the lead and the title ("−49% from the top", "$18,410 became $29,455").
- One sentence per piece written to be quoted on its own (clear, numeric, surprising).
- Add front matter `stat:` (e.g. `+60%`, `−49%`) and `stat_label:` (e.g. `gold, $10 a day for 5 years`) — they go big on the cover image.
- Link 2–4 of our tools where they help the reader go further (asset page, compare, country page, world assets, calculators).

## 6. Local, not translated
- Write each language for its readers: local phrasing, local examples (local stocks via /stocks-<country>/, local currency for context, local exchanges where relevant). Never word-for-word translation.
- Keep numbers, dates and facts identical across languages.

## 7. Cover image (required)
- After writing, run `python3 scripts/cover.py --missing` (needs `pip install pillow fonttools`). It renders the branded 1200×630 cover for every post without one into content/covers/. Commit the covers with the post.
- Check one cover visually: title readable, `stat` correct.

## 8. Final check before commit
- Title delivers on the promise; lead answers the question; numbers come from data or sources; takeaways box present; "what it means if you buy regularly" present; sources listed; cover rendered; `python3 scripts/build.py` succeeds.

## VISUAL QUALITY — every new article, news brief and analysis (owner 2026-12-18: «не над кількістю, а над якістю — кожна кнопка і дизайн гарні»)
- Quality over quantity: one finished, good-looking piece beats three average ones. If a run has time for only one great piece, publish one.
- Cover v2 is automatic (scripts/cover.py): a short hook + big number on the left, a real chart on the right. Always fill:
  - `cover_title:` — the hook for the cover, ≤ 45 characters, a question or a surprise («1000 ₴ у 2022 році: хто виграв за 5 років?»). Without it the long title is squeezed onto the cover.
  - `stat:` + `stat_label:` — one number and what it means (≤ 60 characters).
  - Comparisons / rankings / «what would X have become» → `bars: Name=value, Name=value, …` (2–7 bars, first = winner, short names) and optional `bars_line: <value> <label>` (e.g. inflation «1803 ціни +80%»: bars below the line turn red). Otherwise the cover shows the price chart of the first asset in `assets:` (news: 1 year, articles: 5 years).
  - Look at the rendered cover before committing (Read the .jpg): nothing cut off, numbers right.
- No emoji «widgets»: never write bullet lists that start with emoji (📈 🧮 🇺🇦 📰) and never put 🥇🥈🥉 or a «place» column in tables. Tables are plain; bold the winner row.
- Links to assets = live cards: put {{card:<id>}} on its own line (1–3 per piece, the assets the piece is about) — live price + calculator button. Other pages = normal text links inside a sentence.
- Closing block: one short paragraph — what to check on WhatIfStack (cards above + 2–3 links) and the bookmark + https://t.me/WhatIfStack line. No long «what else is on the site» lists.
- Sources: «## Джерела» (uk) with 3–6 SHORT lines — short link titles, several sources may share a line with « · ». The section folds into one closed «Джерела (N)» line on the page.
- OUR SITE IS THE MAIN SOURCE (owner 2026-12-23: «менше з джерел брати, наш сайт і є джерело, як із Hyperliquid»). Prices, changes, records, market caps, DCA results, comparisons, whale positions, Fear & Greed, OVDP/deposit/tax numbers come from WhatIfStack's own data and pages: name them in the text («за даними WhatIfStack», «на сторінці китів Hyperliquid на WhatIfStack») with internal links (asset page, /trading/hyperliquid/, /ath/, /compare/…, /fear-and-greed/, /ovdp/, /taxes/ua/). «Джерела» starts with 1–3 of OUR pages; external links only for facts we cannot have ourselves (a company report, a regulator or exchange announcement, a law) — at most 2, primary sources only (the company, the regulator, the exchange itself), never other news sites or aggregators (CoinGecko, CoinMarketCap, Investing, Forbes…) for numbers we show live.
- Footnotes: start the line with «Примітка:», never «\*» (a backslash shows on the page).
- Inline images only as ![caption](/assets/img/<file>.webp) with the file in content/img/ (live after the next deploy); one clear chart beats several decorative pictures.
- `author: aleksdu` in the front matter for articles (signed article with the author card).

## ЖИВИЙ ТЕКСТ — every new article, news brief, analysis and post (owner 2026-12-20: «нові точно так робимо»)
Text must read as written by a person, not a chatbot (rules from Wikipedia «Signs of AI writing» + the «Живий текст» skill). Google punishes templated, empty text — this is part of recovering trust.
- Before committing any new or edited text run `python3 scripts/live_text.py <file.md>` and fix every ✗ (exit code 1 = not ready). Front matter, shortcodes, tables, links and «Джерела» are not checked.
- Long dashes (— and « – » between words): NONE, in any language (owner 2026-12-23: «взагалі без тире робити всі тексти»). Rewrite the sentence: a full stop, comma, colon, brackets, or «X це Y». Number ranges without spaces (2020–2024, 45 500–45 800) are fine.
- Never: «не просто X, а Y» / «not just X, but Y»; «відіграє ключову роль», «варто зазначити», «важливо розуміти», «у сучасному світі», «в епоху», «підсумовуючи», «ключовий фактор», «відкриває нові можливості», «справжній прорив», «змінює правила гри», «давайте розберемося», «у цій статті ми розглянемо» (full uk/ru/en lists in scripts/live_text.py); dramatic one-line closers; forced triads; «експерти кажуть» without a name; bold on every line; chat leftovers («сподіваюся, це допомогло»).
- Add what AI cannot: our own numbers with dates, a named source inside the sentence, a local example, and in signed pieces (author: aleksdu) 1–2 true first-person remarks («я порахував», «мене здивувало»). Never invent experience.
- Old texts: not rewritten in bulk (owner decides; see CLAUDE.md). When a task edits an old text anyway (stale analyses, news updates), it also fixes that text's ✗ items.
