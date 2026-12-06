---
title: "Leverage sa trading: ano ito at bakit karamihan ay nalulugi dito"
description: Leverage: pag-trade gamit ang hiram na pera — sa 10x, ang 5% na galaw ay 50% ng pera mo. Paano ito gumagana, halimbawa, datos ng regulator at 3 pagkakamali.
date: 2026-12-06T13:45:00Z
category: learn
track: trading
step: 10
assets: btc, eth, spy
stat: 74–89%
stat_label: ng retail CFD accounts ang nalugi sa datos na sinuri ng ESMA bago nito nilimitahan ang leverage noong 2018
---
**Ano ang leverage?** Ang leverage ay pag-trade gamit ang **hiram na pera** bukod sa sarili mong pera. Sa 10x leverage, ang $100 mo ay kumokontrol ng $1,000 na posisyon. Bawat galaw ng presyo ay tatama sa **pera mo** nang 10 beses na mas malakas — kita man o lugi. Kapag naubos ng lugi ang deposito mo, kusang isasara ng exchange ang trade (**liquidation**) at wala na ang pera.

> **Mga dapat tandaan**
> - Pinararami ng leverage ang resulta, hindi ang galing mo: sa 10x, ang 5% na galaw laban sa iyo ay 50% ng pera mo, at ang ~10% na galaw ay puwedeng ubusin ito.
> - Nakita ng mga regulator na karamihan sa ordinaryong trader na gumagamit ng leveraged products ay nalulugi; kaya nilimitahan ng Europe sa 2:1 ang retail leverage para sa crypto CFDs.
> - Ang fees at funding ay sinisingil sa **buong** posisyon, hindi lang sa sarili mong pera — kaya lumalaki rin sila kasabay ng leverage.

## Ang ideya sa isang minuto

Ang sarili mong pera sa isang leveraged trade ay tinatawag na **margin** (depositong garantiya sa utang). Ang exchange o broker ang nagpapahiram ng natitira. Ang "10x" o "10:1" ay nangangahulugang 10 beses ng margin mo ang laki ng posisyon.

- Posisyon **+10%** sa 10x → margin mo **+100%**.
- Posisyon **−10%** sa 10x → margin mo **−100%** — liquidated, kadalasan mas maaga pa nang kaunti, dahil may maliit na safety buffer ang exchange.

Iba-iba ang pangalan ng leverage: **margin trading** (panghihiram sa broker para makabili ng mas maraming share), **futures at perpetual contracts** sa mga crypto exchange, at **CFDs** (contracts for difference — taya sa presyo, ibinebenta ng mga broker). Sa US, karaniwang hanggang 50% lang ng pagbili ng stock ang puwedeng ipahiram ng broker (kaya mga 2x), at puwede nitong ibenta ang mga share mo nang hindi nagtatanong kapag masyadong bumaba ang account mo, ayon sa investor site ng SEC. Ang mga crypto exchange ay madalas nag-aalok ng 50x, 100x o higit pa.

Noong 2018, nilimitahan ng regulator ng Europe na ESMA ang leverage ng retail clients sa CFDs: **30:1** para sa pangunahing currency pairs, **20:1** para sa ginto at pangunahing indices, **5:1** para sa isa-isang stock at **2:1** para sa cryptocurrencies, dagdag ang awtomatikong pagsasara kapag bumaba ang margin mo sa kalahati ng kinakailangan at proteksyon laban sa pagkaluging higit sa deposito mo.

## Hakbang-hakbang: bago ka gumamit ng leverage

1. **Hakbang 1 — Hanapin ang setting ng leverage.** Sa futures screen, kadalasan itong button na gaya ng "10x" o "Cross 20x" katabi ng order form. Ibaba ito sa **1x–2x** bago ang lahat; maraming app ang nagsisimula sa mataas na default.
2. **Hakbang 2 — Piliin ang "isolated" margin.** Ang isolated ay nangangahulugang ang pera lang sa trade na ito ang puwedeng mawala; ang "cross" ay puwedeng gamitin ang buong balanse ng account mo para panatilihing bukas ang lugi na trade.
3. **Hakbang 3 — Basahin ang liquidation price.** Ipinapakita ng order form ang "Liq. price" bago ka mag-confirm. Itanong: gaano ito kalayo sa presyo ngayon? Kung kaya itong abutin ng karaniwang galaw sa isang araw, masyadong malaki ang trade.
4. **Hakbang 4 — Ibatay ang laki sa stop, hindi sa leverage.** Magpasya kung saan ka lalabas (tingnan ang [stop-loss at take-profit]({lang}/blog/stop-loss-and-take-profit/)) at panatilihin ang lugi sa stop na iyon sa mga 1% ng account mo ([ang 1% rule]({lang}/blog/position-size-and-the-1-percent-rule/)).
5. **Hakbang 5 — Tingnan ang gastos.** Tingnan ang trading fee at ang funding rate (regular na bayaran sa pagitan ng long at short traders sa perpetual contracts). Sinisingil sila sa buong posisyon.

## Halimbawang may numero

May **$1,000** ka at nasa $100,000 ang Bitcoin (bilog na numero para madaling kuwentahin).

| | Walang leverage | 10x leverage |
|---|---|---|
| Laki ng posisyon | $1,000 | $10,000 |
| Bitcoin **+5%** | +$50 (+5%) | +$500 (+50%) |
| Bitcoin **−5%** | −$50 (−5%) | −$500 (−50%) |
| Bitcoin **−10%** | −$100 (−10%) | mga −$1,000 — **liquidated** |
| Fee 0.05% sa pagbukas + 0.05% sa pagsara | $1 | $10 |

Kung walang leverage, ang 10% na bagsak ay isang masamang araw lang at puwede kang maghintay. Sa 10x, tinatapos ng parehong bagsak ang trade — kahit bumalik nang buo ang presyo kinaumagahan.

Gaano kalaki ang totoong galaw? Bitcoin ngayon: {{price:btc}}, {{fromath:btc}} mula sa record nito. Maraming beses nang nangyari sa kasaysayan nito ang 5–10% na galaw sa isang araw.

Ano ang ginagawa ng pinakamalalaking trader sa leverage ngayon? Long at short positions ng whales sa BTC, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Mag-ingat**
> - **Anunsyong "100x".** Ang mataas na maximum leverage ay numerong pang-marketing. Sa 100x, ang 1% na galaw laban sa iyo ay puwedeng mag-liquidate ng posisyon.
> - **Pagdagdag ng pera para iligtas ang lugi na trade.** Ang pagdagdag ng margin para iwasan ang liquidation ay madalas nagpapalaki lang sa huling lugi.
> - **Pagkopya ng "signals" at mga leverage guru.** Itinatago ng mga screenshot ng +500% na trade ang mga account na na-liquidate. Walang makapangangako sa iyo ng kita.

## Ano ang ibig sabihin kung regular kang bumibili

Kung bumibili ka nang kaunti bawat buwan at hinahawakan ito — halimbawa [Bitcoin]({lang}/btc/) o isang [S&P 500 fund]({lang}/spy/) — hindi mo kailangan ng leverage. Kung walang leverage, hindi ka puwedeng ma-liquidate: masakit ang crash, pero sa iyo pa rin ang binili mo at puwede kang maghintay. Ginagawang karera laban sa oras ng leverage ang isang pangmatagalang plano. Kung gusto mong matuto ng trading, magsimula sa maliit at hiwalay na pondo at 1x.

Susunod sa WhatIfStack: tingnan kung paano nabubuksan at naisasara ang leveraged positions ng malalaking trader sa [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), basahin ang [seksyong Trading]({lang}/trading/), ikumpara ang mga [exchange]({lang}/exchanges/), subaybayan ang pera mo sa [iyong portfolio]({lang}/me/), at hanapin ang lahat ng aralin sa [pahina ng Matuto]({lang}/learn/).

## Mga pinagmulan

- [ESMA: sumang-ayon ang ESMA na ipagbawal ang binary options at higpitan ang CFDs para protektahan ang retail investors (Marso 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [ESMA: pinagtibay ng ESMA ang huling product intervention measures sa CFDs at binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)
- [Investor.gov (SEC): investor bulletin — pag-unawa sa margin accounts](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-understanding-margin-accounts)
- [FINRA: margin accounts — mahahalagang paksa](https://www.finra.org/rules-guidance/key-topics/margin-accounts)

*Hindi ito payo sa pamumuhunan.*
