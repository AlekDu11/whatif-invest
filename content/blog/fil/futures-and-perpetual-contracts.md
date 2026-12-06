---
title: "Futures at perpetual contracts, ipinaliwanag nang simple"
description: Ang future ay kontrata sa presyo, hindi ang coin mismo. Walang expiry ang perpetuals at may funding rate. Paano gumagana, halimbawa at 3 pagkakamali.
date: 2026-12-06T13:55:00Z
category: learn
track: trading
step: 11
assets: btc, eth, hype
stat: $6.4 trilyon
stat_label: buwanang volume ng crypto perpetual contracts noong Mayo 2025, mula $35 bilyon noong Enero 2018 (CoinDesk Data via FIA)
---
**Ano ang futures at perpetuals?** Ang **futures contract** ay kasunduang bumili o magbenta ng isang bagay sa takdang presyo sa takdang petsa sa hinaharap. Ang tine-trade mo ay ang **kontrata**, hindi ang asset mismo. Ang **perpetual contract** ("perp") ay future na pang-crypto na **walang katapusang petsa**: puwede mo itong hawakan hangga't gusto mo, at may maliit na regular na bayad na tinatawag na **funding rate** na nagpapanatili sa presyo nito malapit sa totoong (spot) presyo.

> **Mga dapat tandaan**
> - Sa futures at perps, hindi mo kailanman pag-aari ang coin o ang bariles ng langis — kumikita o nalulugi ka lang sa pagbabago ng presyo.
> - Halos palaging may [leverage]({lang}/blog/leverage-explained/) ang pag-trade sa dalawa, kaya kayang ubusin ng maliit na galaw ang pera mo (liquidation).
> - Naniningil o nagbabayad ng funding ang perps bawat ilang oras; sa siksikang panig, mabilis na lumalaki ang gastos na ito.

## Futures sa isang minuto

Inimbento ang futures para sa mga magsasaka at pabrika. Sa tagsibol, pumapayag ang isang magsasaka na ibenta ang trigo sa Setyembre sa presyo ngayon; pumapayag namang bumili ang isang panaderya. Pareho nilang inaalis ang kawalan ng katiyakan. Ngayon, ginagamit din ng mga trader ang futures para tumaya sa presyo ng langis, ginto, stock indices at Bitcoin.

- May **expiry date** ang future (halimbawa katapusan ng buwan o quarter). Sa araw na iyon, sine-settle ang kontrata, kadalasan sa cash.
- Para mapanatili ang posisyon pagkatapos ng expiry, kailangan mong mag-**"roll"**: isara ang lumang kontrata at buksan ang kasunod — may fee bawat beses.
- **Margin** (panseguridad na deposito) lang ang idinedeposito mo, hindi ang buong halaga. Diyan nanggagaling ang leverage.

## Perpetuals sa isang minuto

Unang inilunsad ang perpetual contracts noong 2016 ng crypto exchange na BitMEX. Tinatawag sila ng US derivatives regulator na CFTC na nangingibabaw na anyo ng crypto derivatives trading sa buong mundo.

- **Walang expiry.** Hawak mo ito hanggang isara mo — o hanggang ma-liquidate ka.
- **Funding rate.** Bawat ilang oras, nagbabayad ang mga trader sa isang panig sa mga trader sa kabila. Kung **mas mataas** sa spot price ang presyo ng perp (masyadong maraming bumibili, "longs"), nagbabayad ang longs sa shorts. Kung **mas mababa**, shorts ang nagbabayad sa longs. Hinihila nito pabalik ang presyo sa spot.
- **Gaano kadalas.** Ang mga offshore exchange ay madalas nagbabayad ng funding bawat 8 oras; bawat oras naman sa Hyperliquid. Kinukuwenta ang funding sa **buong posisyon**, hindi lang sa margin mo.
- **24/7.** Tine-trade ang perps buong araw at gabi, pati weekend, kung kailan puwedeng manipis ang liquidity.

## Hakbang-hakbang: basahin ang perp screen bago ka pumindot ng kahit ano

1. **Hakbang 1 — Hanapin ang pangalan ng kontrata.** Gaya ng "BTC-USDT Perpetual" o "BTC-PERP". Ang "Perpetual" ay walang expiry; ang may petsa (hal. "BTC 0327") ay dated future.
2. **Hakbang 2 — Ikumpara ang dalawang presyo.** Ang "Mark price" (ginagamit sa liquidation) at ang "Index" o "Spot". Kapag malaki ang agwat, nakahilig sa isang panig ang market.
3. **Hakbang 3 — Basahin ang linya ng funding.** Halimbawa "Funding 0.01% / 8h, next in 02:14". Positibo = longs ang nagbabayad. I-multiply sa laki ng posisyon para makita ang gastos mo.
4. **Hakbang 4 — I-set ang leverage at margin mode.** Ibaba ang leverage sa 1x–2x at piliin ang "isolated", para ang pera lang sa trade na ito ang nasa panganib.
5. **Hakbang 5 — Tingnan ang liquidation price** na ipinapakita sa order form at ang exit mo (tingnan ang [stop-loss at take-profit]({lang}/blog/stop-loss-and-take-profit/)). Sukatin ang trade gamit ang [1% rule]({lang}/blog/position-size-and-the-1-percent-rule/).

## Halimbawang may numero

Nagbukas ka ng **long** na BTC perpetual na nagkakahalaga ng **$5,000** gamit ang **$1,000** na margin (5x). Ang funding ay **+0.01% bawat 8 oras** (bilog na numero para madaling kuwentahin).

| | Halaga |
|---|---|
| Funding bawat bayad: $5,000 × 0.01% | $0.50 |
| Bawat araw (3 bayad) | $1.50 |
| Bawat 30 araw | mga $45 = **4.5% ng $1,000 mong margin** |
| Trading fees, 0.05% sa pagbukas + 0.05% sa pagsara | $5 |
| Bitcoin −10% | −$500 = **−50% ng margin mo** |
| Bitcoin mga −20% | ubos ang margin — **liquidated** |

Pansinin: kahit hindi gumalaw ang presyo nang isang buwan, lugi ka na nang mga 5% dahil lang sa funding at fees. Kapag sobrang excited ang market, puwedeng ilang beses na mas mataas ang funding.

Bitcoin ngayon: {{price:btc}}, {{fromath:btc}} mula sa record nito. Ano ang ginagawa ng pinakamalalaking trader sa perps? Long at short positions ng mga whale sa BTC, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Mag-ingat**
> - **Nakakalimutan ang funding.** Ang paghawak ng perp nang ilang linggo ay puwedeng mas mahal pa kaysa trading fees. Para itong upa na binabayaran mo bawat ilang oras.
> - **Mataas na default leverage.** Maraming app ang nagbubukas ng futures screen sa 10x–20x. Ibaba ito bago ang unang order.
> - **"Parang pagbili lang ng coin ang perps".** Hindi: wala kang pag-aari, puwede kang ma-liquidate sa maikling spike, at hindi mo maiwi-withdraw ang coin sa [sarili mong wallet]({lang}/blog/how-to-withdraw-crypto-to-your-own-wallet/).

## Ano ang ibig sabihin kung regular kang bumibili

Kung bumibili ka nang kaunti bawat buwan at hinahawakan ito — halimbawa [Bitcoin]({lang}/btc/) sa spot market — hindi mo kailangan ng futures o perps. Walang funding, walang expiry at walang liquidation sa spot na pagbili. Paulit-ulit na nagbababala ang mga regulator na karamihan sa retail traders na gumagamit ng leveraged products ay nalulugi; kung gusto mong matuto, gumamit ng maliit at hiwalay na pondo at 1x.

Susunod sa WhatIfStack: panoorin kung paano nagbubukas at nagsasara ng perp positions ang malalaking trader sa [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), basahin ang [seksyong Trading]({lang}/trading/), ikumpara ang mga [exchange]({lang}/exchanges/), subaybayan ang pera mo sa [iyong portfolio]({lang}/me/), at hanapin ang lahat ng aralin sa [pahina ng Matuto]({lang}/learn/).

## Mga pinagmulan

- [CFTC: Crypto asset perpetual contracts — one-pager (Office of Customer Education and Outreach)](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [FIA MarketVoice: Explainer — perpetual futures contracts (24 Setyembre 2025)](https://www.fia.org/marketvoice/articles/explainer-perpetual-futures-contracts)
- [Hyperliquid docs: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [ESMA: Product intervention measures sa CFDs at binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Hindi ito payo sa pamumuhunan.*
