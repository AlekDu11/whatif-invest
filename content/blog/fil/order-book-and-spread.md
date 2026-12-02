---
title: "Ang order book at ang spread: paano basahin, hakbang-hakbang"
description: Ano ang ibig sabihin ng berde at pulang listahan sa trade screen, paano ka ginagastusan ng spread at manipis na order book, may halimbawa at 3 pagkakamali.
date: 2026-12-02T15:25:00Z
category: learn
track: trading
step: 3
assets: btc, aapl
stat: 5%
stat_label: agad na nawawala sa $100 na bili-at-benta kapag 0.095 / 0.100 ang spread ng maliit na coin
---
**Ano ang order book?** Ito ang live na listahan ng lahat ng naghihintay bumili (bids, kadalasang berde) at lahat ng naghihintay magbenta (asks, kadalasang pula) sa bawat presyo. Ang **spread** ay ang agwat ng pinakamataas na bid at pinakamababang ask — isang nakatagong gastos na binabayaran mo tuwing bumibili o nagbebenta ka sa market price.

> **Mahahalagang punto**
> - Ang best ask ang pinakamurang presyo na mabibili mo ngayon; ang best bid ang pinakamataas na presyo na maibebenta mo ngayon.
> - Gastos ang spread: napakaliit sa malalaking coin o stock, pero puwedeng 5% o higit pa sa maliit na coin.
> - Ang malaking market order ay "kumakain" ng ilang antas ng presyo sa book, kaya mas masama ang average na presyo kaysa sa nasa screen (slippage).

## Ang screen, sa simpleng salita

Buksan ang trade screen ng kahit anong exchange o broker app at makikita mo ang dalawang hanay ng numero:

- **Asks (pula, itaas):** presyo at dami ng mga nagbebenta. Ang pinakamababa ang **best ask**.
- **Bids (berde, ibaba):** presyo at dami ng mga bumibili. Ang pinakamataas ang **best bid**.
- **Ang gitnang linya:** ang huling trade price, na siyang ipinapakita ng karamihan ng app bilang "ang presyo".
- **Depth** (gaano karami ang naghihintay sa bawat antas): mahabang bar = maraming order, maikling bar = kaunti. Maraming app din ang may **depth chart** — dalawang "burol" at ang puwang sa pagitan nila ang spread.

Bawat **limit order** (tingnan ang nakaraang aralin tungkol sa mga uri ng order) ay nakaupo sa book na ito hanggang may tumanggap. Ang **market order** ay kumukuha sa pinakamagandang order na naghihintay na.

## Halimbawang kalkulasyon (numerong pang-ilustrasyon)

Isipin na ganito ang order book ng isang coin:

| Panig | Presyo | Dami |
|---|---|---|
| Ask | $100,050 | 0.5 |
| Ask | $100,010 | 0.2 |
| Ask (best) | $100,000 | 0.1 |
| Bid (best) | $99,990 | 0.3 |
| Bid | $99,950 | 0.6 |

- **Spread:** $100,000 − $99,990 = **$10**, mga 0.01%. Malalim at liquid ang market na ito.
- **Pinindot mo ang Market buy 0.5.** Kukunin ng order ang 0.1 sa $100,000 ($10,000), 0.2 sa $100,010 ($20,002) at ang natitirang 0.2 sa $100,050 ($20,010). Kabuuan **$50,012**, average **$100,024** — $24 na mas mataas sa "presyong" nakita mo, bago pa ang fee. Iyan ang **slippage**.
- **Kung maliit na coin naman:** best bid $0.095, best ask $0.100. Bumili ng $100 → 1,000 tokens. Ibenta agad → $95. Nawalan ka ng **5%** dahil lang sa spread, at hindi man lang gumalaw ang presyo.

Sa totoong assets, laging tingnan ang live na book: ang Bitcoin ay nasa {{price:btc}} ngayon, at sa malaking exchange kadalasang napakaliit na bahagi ng isang porsiyento ang spread nito; ganoon din ang malaking share gaya ng [Apple]({lang}/aapl/) sa normal na oras ng trading. Ibang-iba ang puwedeng mangyari sa maliliit na coin at kompanya.

## Hakbang-hakbang: basahin ang book bago mag-trade

1. **Hakbang 1 — Buksan ang trade screen** at hanapin ang tab na "Order book" (sa phone, madalas nakatago ito sa maliit na "Book" o list icon).
2. **Hakbang 2 — Hanapin ang best bid at best ask** — ang dalawang numerong pinakamalapit sa gitnang linya.
3. **Hakbang 3 — Kuwentahin ang spread bilang %:** (ask − bid) ÷ ask × 100. Ayos ang mas mababa sa 0.1% para sa baguhan; mahal na kapag lampas 1%; lampas 3% — pag-isipan muli.
4. **Hakbang 4 — Tingnan ang depth** sa panig na tatamaan mo: kung bibili ka, pagsamahin ang dami sa ask side hanggang matakpan ang order mo. Kung maraming antas ang kailangan, mas sasama ang average na presyo.
5. **Hakbang 5 — Gumamit ng limit order** sa manipis na book: ilagay ang presyo sa best ask o bahagyang mas mataas, para hindi ka kailanman magbayad nang higit sa plano mo.
6. **Hakbang 6 — Tumingin ulit sa abalang oras.** Lumalaki ang spread sa gabi, tuwing weekend sa ilang market, sa labas ng oras ng stock market at kapag may malaking balita.

> **⚠️ Mag-ingat**
> - **Market order sa maliliit na coin.** Ang manipis na book at malapad na spread ay puwedeng magpatalo sa iyo ng 5–20% sa isang click. Gumamit ng limit order.
> - **Pagtitiwala sa "wall".** Ang napakalaking order sa book ay puwedeng i-cancel sa isang segundo (may mga trader na naglalagay ng pekeng wall, tinatawag na spoofing, na ilegal sa mga regulated market). Intensyon ang ipinapakita ng book, hindi pangako.
> - **Nakakalimutan ang spread sa kuwenta.** Binabayaran ang fees + spread + slippage sa bawat bili at bawat benta. Lalo itong lumalaki kapag madalas mag-trade — isa sa mga dahilan kung bakit nakita ng ESMA (regulator ng EU) na karamihan ng retail account na nagte-trade ng leveraged CFD ay nalulugi.

## Ano ang ibig sabihin nito kung regular kang bumibili

Kung bumibili ka nang kaunti bawat buwan at hinahawakan ito, maliit na one-time na gastos lang ang spread sa malalaking asset — mas maliit kaysa sa nagte-trade araw-araw. Manatili sa mga liquid na asset, iwasan ang market order sa manipis na market, at halos hindi na mahalaga ang spread. Halimbawa, $10 kada araw sa Bitcoin sa loob ng 3 taon ay nagkakahalaga na ngayon ng {{dca:btc:3}} mula sa {{dcainv:3}} na inilagay — nakaraang resulta, hindi hula.

Susunod sa WhatIfStack: panoorin kung paano pumoposisyon ang pinakamalalaking trader sa [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), silipin ang [trading hub]({lang}/trading/), ikumpara ang [exchanges]({lang}/exchanges/) ayon sa fees at volume, at makikita ang lahat ng aralin sa [Learn page]({lang}/learn/).

## Mga pinagmulan

- [Investor.gov (SEC): Bid-ask spread](https://www.investor.gov/introduction-investing/investing-basics/glossary/bid-ask-spread)
- [Binance Support: Pag-unawa sa order book at market depth](https://www.binance.com/en/support/faq/detail/da311403b10347f09ff783a2525c8aa6)
- [Coinbase Learn: Ano ang order book?](https://www.coinbase.com/learn/advanced-trading/what-is-an-order-book)
- [ESMA: Kasunduan na ipagbawal ang binary options at higpitan ang CFDs (2018)](https://www.esma.europa.eu/node/84933)

*Hindi ito payo sa pamumuhunan.*
