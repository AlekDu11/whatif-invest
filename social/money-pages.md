# Money pages — «how to buy X in <country>»

Owner 2026-11-25: one page per country, in the country's language + English, with local banks, payment methods, regulator, taxes and our partner exchanges where they legally serve that country. Sample: content/blog/uk/how-to-buy-bitcoin-in-ukraine.md (+ en).
Written by the scheduled task «Money pages» (2–3 countries per run). Slug: how-to-buy-bitcoin-in-<country> (same slug in every language of that country).

Phase 1 — Bitcoin, queue (top to bottom; country: languages):
- [x] Ukraine: uk, en — 2026-11-25 (sample)
- [x] Poland: pl, en — 2026-11-26
- [x] Turkey: tr, en — 2026-11-26
- [x] India: hi, en — 2026-11-27
- [x] Japan: ja, en — 2026-11-27
- [x] Germany: de, en — 2026-11-29
- [x] Spain: es, en — 2026-11-29
- [x] Mexico: es, en — 2026-12-03
- [x] Brazil: pt, en — 2026-12-03
- [ ] Indonesia: id, en
- [ ] Vietnam: vi, en
- [ ] Philippines: fil, en
- [ ] Nigeria: en
- [ ] United States: en, es
- [ ] United Kingdom: en
- [ ] France: fr, en
- [ ] Italy: it, en
- [ ] Netherlands: nl, en
- [ ] South Korea: ko, en
- [ ] Thailand: th, en
- [ ] United Arab Emirates: ar, en
- [ ] Kazakhstan: ru, en
- [ ] Argentina: es, en
- [ ] Canada: en, fr
- [ ] Australia: en

Phase 2 (after phase 1): «how to buy USDT in <country>» → «best crypto exchange in <country>» → «how to buy Apple/Tesla stock from <country>» → «best broker in <country>».

## Offer guides (owner 2026-11-27: «articles on our partner offers that rank in Google — that is where the first money comes from»)
Written by the same task on EVEN days of the month (odd days = country pages above). One guide per run, in the languages listed. Honest how-to that answers the search query first; the partner is one clear option, never the only one; {{offer:<bonus item id>}} box where the offer is in data/bonuses.json; real fees/limits from official pages with the date checked.
- [x] TransferGo — how to send money from Poland to Ukraine (uk, ru): slug send-money-from-poland-to-ukraine — compare TransferGo, Wise, bank transfer, Western Union (fees + rate on a checked date), {{offer:transfergo}}, promo WhatIfStack1
- [ ] FIRST (owner 2026-11-28: «advertise Hyperliquid more — a DEX open in almost every country; weave the web»): How to trade on Hyperliquid step by step — ALL 20 languages: how-to-trade-on-hyperliquid — what Hyperliquid is (DEX for perpetuals, own chain), check and state which countries its app/terms restrict (official terms page, dated), wallet set-up, depositing USDC (Arbitrum bridge / supported routes from the official docs), first trade with LOW leverage, how liquidation works, fees from the official fee page (dated), withdrawal; link {lang}/trading/hyperliquid/ (watch the whales) and the {{whales:BTC}} box; the partner button only as [Hyperliquid](/go/hyperliquid?from=guide-hl&l=<lang>); honest risk box (most leveraged traders lose; ESMA-style warning), never «easy money». If the run cannot finish 20 languages, do en/uk/ru/es/pt/de/tr/ja first and the rest in the next run. — 2026-12-02: en uk ru es pt de tr ja DONE; NEXT RUN: fr it pl nl ko zh id vi th hi ar fil (same slug, same facts checked 2.12.2026; partner link only where legal — no link in tr/ja).
- [ ] Hyperliquid — how to read the whale tracker and what whales' longs/shorts do (and do not) tell you (en, uk, ru, es, tr, ja): hyperliquid-whale-tracker-explained — screenshots-free, plain steps on our /trading/hyperliquid/ page
- [ ] TransferGo — how to send money from Germany to Ukraine (uk, ru): send-money-from-germany-to-ukraine
- [ ] Crypto exchange sign-up bonuses explained honestly (uk, ru, en): crypto-exchange-sign-up-bonuses — what «up to 10,000 USDT» really means, tasks, risks; links /bonuses/ and our partner exchanges
- [ ] Polymarket explained: how prediction markets work (en first, then es, pt, de… ONLY languages/countries where Polymarket is legally available — check its restricted-countries list and local regulators; where blocked, no partner link and say so): what-is-polymarket — 18+, risk of loss, not betting advice
- [ ] Telegram Wallet: how to buy crypto inside Telegram (uk, ru, en): buy-crypto-in-telegram-wallet — {{offer:tgwallet}}
- [ ] TransferGo — Czechia/Italy/Spain → Ukraine (uk, ru), one per run
- [ ] Freedom24 — how to buy US stocks from Europe (uk, ru, en)

## Log
| date | country | languages | slugs | notes |
|---|---|---|---|---|
| 2026-11-25 | Ukraine | uk, en | how-to-buy-bitcoin-in-ukraine | sample; law 10225-d passed 25 Nov — update tax section when signed |
| 2026-11-26 | Poland | pl, en | how-to-buy-bitcoin-in-poland | partners: OKX (OKX Europe, MiCA MFSA) + Kraken (MiCA CBI), both list PL, BLIK; Binance NOT linked (no new PL users since 1.07.2026, closes PL accounts 31.12.2026); Bybit EU named without link (partner link goes to global bybit.com); 3 presidential vetoes, no PL MiCA act — update when a crypto act passes |
| 2026-11-26 | Turkey | tr, en | how-to-buy-bitcoin-in-turkey | NO partner links: our /go/ links go to global entities and Law 7518 bars foreign platforms targeting TR residents; SPK-listed TR entities (BtcTurk, Paribu, Binance TR, OKX TR, Bybit TR…) named without links, «SPK listesinde» not «lisanslı»; tax: 0.03% + 10% stopaj withdrawn 27.03.2026 — update if reintroduced |
| 2026-11-27 | India | hi, en | how-to-buy-bitcoin-in-india | partners: Binance + Bybit (both FIU-IND registered, India not on their restricted lists; INR mostly via P2P); OKX NOT linked (left India 2024), MEXC left 28.02.2026, BingX/Gate/Kraken blocked or unregistered; tax 30%+cess, 1% TDS, unchanged by Budget 2026 / Income-tax Act 2025. Bonuses «in» added: Binance Referral Lite (feat, go binance, «up to» vouchers), Angel One, ZebPay (official pages); Bybit (conflicting «up to» figures), CoinDCX/CoinSwitch/Mudrex skipped (terms not confirmed officially) |
| 2026-11-27 | Japan | ja, en | how-to-buy-bitcoin-in-japan | NO partner links: Binance global left JP 1.12.2023 (→ Binance Japan), Bybit phasing out JP, OKX = separate OKJ, Kraken left 2023; FSA register 27 firms (31.10.2026); FIEA amendment passed 15.07.2026, promulgated 23.07.2026 — 20% separate tax expected 1.01.2028 (update when confirmed). Bonuses «jp» added (no feat, no partner): bitFlyer invite ¥1,500 BTC each, bitbank first deposit ¥1,000; Coincheck referral not confirmed on its own site — skipped |
| 2026-11-28 | guide: TransferGo Poland → Ukraine | uk, ru | send-money-from-poland-to-ukraine | offer guide; partner TransferGo (/go/transfergo) + {{offer:transfergo}} box, promo WhatIfStack1; compared TransferGo, Alior, Paysend, Wise, Western Union on World Bank RPW Q3 2025 (860 zł) + Wise live rate 28.11.2026, WU agent fee table, Wise PrivatBank limit 399,999 UAH/20 per month, PrivatBank 0 fee/instant; no bonuses/taxes changes (even day) |
| 2026-11-29 | Germany | de, en | how-to-buy-bitcoin-in-germany | partners: Kraken (Payward Europe, CBI) + OKX (OKX Europe, MFSA), both passported to DE; Binance NOT linked (no MiCA, no new EU users since 1.07.2026); Bybit EU/Gate EU named without link (our links go to global sites); Bitpanda + Bison (BaFin), Coinbase (CSSF) named. Taxes: de entry refreshed (status = BMF draft 30.09.2026, coins bought from 2027 → 25% + Soli, cabinet postponed 14.10, not passed on 29.11 — update when decided; BMF letter 6.03.2025 added to src). Bonuses «de» added (tz Europe/Berlin + Busingen moved out of «eu»): TransferGo (feat, banner de) + Trade Republic refer-a-friend (€5–200 share fraction each, per its promotion T&C PDF; go null) |
| 2026-11-29 | Spain | es, en | how-to-buy-bitcoin-in-spain | partners: Kraken (CBI, on the CNMV passport list) + OKX (OKX Europe, MFSA); Binance NOT linked (withdrew MiCA application 24.06.2026, stopped new users/orders in ES 1.07.2026); Bit2Me/Criptan (CNMV), BBVA & other banks, Bitpanda, Coinbase, Revolut named without links; Bizum not confirmed for crypto deposits — left out. Taxes «es» added (base del ahorro 19/21/23/27/30%, rate_user, no allowance, swaps taxed, FIFO, Modelo 721 >€50k abroad; status: Sumar amendments of late 2025 not in force) + TAX «es» strings in i18n_tax.py. Bonuses «es» added (tz Europe/Madrid, Africa/Ceuta, Atlantic/Canary moved out of «eu»): TransferGo (feat, banner es) + Trade Republic referral; Bit2Me referral skipped (May 2026 sprint expired, no current terms found) |
| 2026-12-02 | guide: how to trade on Hyperliquid (part 1/2) | en, uk, ru, es, pt, de, tr, ja | how-to-trade-on-hyperliquid | offer guide; facts from official docs checked 2.12.2026: perps fees 0.045% taker / 0.015% maker (spot 0.070/0.040), staking discount 5–40%, referral discount first $25M; min deposit 5 USDC (wallet: lost below), Arbitrum USDC (+Ethereum/Base/Polygon for e-mail accounts), withdraw 3–4 min; maintenance margin = half of initial at max leverage, mark price, backstop keeps margin; terms (15.06.2026, via Datawallet — app terms page not fetchable) bar US, Ontario, sanctioned regions; ESMA 2018 74–89% retail CFD accounts lose. Partner /go/hyperliquid?from=guide-hl in en uk ru es pt de; NOT linked in tr (Law 7518: unlicensed foreign platforms may not target TR residents, Hyperliquid not on SPK list) or ja (not FSA-registered, domestic retail crypto leverage cap 2x) — note: the automatic whale box under posts still shows its own /go/hyperliquid CTA in tr/ja (site code, owner to decide). {{whales:BTC}} + tracker link in all; no bonuses/taxes changes (even day). Remaining 12 languages next even day |
| 2026-12-03 | Mexico | es, en | how-to-buy-bitcoin-in-mexico | partners: Binance (SPEI via its IFPE Medá), Kraken (Payward Trading BVI, SPEI min MXN 150) + OKX (OKX El Salvador entity per ToS 29.10.2026) — none restrict MX; no Mexican crypto licence exists (Circular 4/2019: banks/ITFs can't offer crypto; exchanges = «actividad vulnerable», UIF threshold 210 UMA from 2026); Bitso named without link. Taxes «mx» added (ISR progressive 1.92–35%, rate_user default 21.36%; 3-UMA exemption only as advisers' reading; stocks 10% definitive; CARF from 2027 in status). Bonuses «mx» (no feat, no partner): Bitso referral MXN 400/friend up to 6,000 (inviter only), BBVA credit-card 3,000 points; Nu/Mercado Pago/Klar/GBM/Binance/OKX referral terms not confirmed — skipped. TAX «es» note made country-neutral («Agencia Tributaria, SAT…»). NOTE for owner: build.py _tax_rate() prints a fixed «14–45%» for every rate_user country (wrong for es 19–30% and mx 1.92–35%) — code fix needs owner OK |
| 2026-12-03 | Brazil | pt, en | how-to-buy-bitcoin-in-brazil | partners: Binance, OKX, Kraken (all applied for BCB SPSAV authorisation by 30.10.2026, decision pending; Pix deposits; Kraken Pix not yet for all clients); Bybit applied too (not linked, 3 is enough); Mercado Bitcoin/Foxbit/Nubank/Itaú/BB named without links; Bitso, NovaDAX, Revolut crypto left BR. Taxes «br» added (15% crypto, monthly SALES ≤ R$35k exempt — explained in status/points because the calculator's threshold works on gain; brackets 17.5/20/22.5%; DARF 4600; DeCripto from 1.07.2026; stocks 15%/20% day trade, R$20k sales exemption, DARF 6015; MP 1.303 lapsed 8.10.2025) + TAX «pt» strings in i18n_tax.py. Bonuses «br» (no feat): Inter Indique e Ganhe 200 Loop points each, Kraken Pro referral $20 each (only from an inviter living in Brazil — our /go/kraken invite does not qualify, so go null); Mercado Bitcoin/Nubank/PicPay/Binance/OKX/Foxbit terms not confirmed — skipped |
