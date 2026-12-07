---
title: "Funding rate: bakit ka nagbabayad o binabayaran habang may hawak na perpetual"
description: Ang funding rate ay maliit na bayad sa pagitan ng longs at shorts kada ilang oras. Paano ito gumagana, saan makikita, halimbawa at 3 pinakamahal na pagkakamali.
date: 2026-12-07T02:25:00Z
category: learn
track: trading
step: 12
assets: btc, eth, hype
stat: 10.95%
stat_label: bawat taon — ang kabuuan ng default funding rate ng Binance na 0.01% kada 8 oras kung babayaran sa bawat bayad sa loob ng 365 araw (mga patakaran sa funding ng Binance)
---
**Ano ang funding rate?** Isa itong maliit na bayad na ibinibigay ng mga trader ng [perpetual contract]({lang}/blog/futures-and-perpetual-contracts/) sa isa't isa kada ilang oras. Kapag **positibo** ito, ang mga tumataya sa pagtaas (**longs**) ang nagbabayad sa mga tumataya sa pagbaba (**shorts**); kapag **negatibo**, ang shorts ang nagbabayad sa longs. Ginagamit ito ng exchange para manatiling malapit ang presyo ng perp sa totoong (spot) presyo.

> **Mga dapat tandaan**
> - Sinisingil ang funding sa **buong posisyon**, hindi sa deposito mo — kapag may [leverage]({lang}/blog/leverage-explained/), mabilis nitong makakain ang margin mo.
> - Magbabayad o makakatanggap ka lang kung hawak mo ang posisyon sa mismong oras ng funding.
> - Kapag napakataas ng funding rate, siksikan ang isang panig — babala ito, hindi signal para mag-trade.

## Bakit may funding

Ang karaniwang futures contract ay may petsa ng pagtatapos, kaya kailangang magtagpo ang presyo nito at ang totoong presyo sa araw na iyon. Hindi natatapos ang perpetual, kaya kailangan nito ng ibang "magnet". Ang magnet na iyon ay ang funding:

- Sobrang daming bumibili → ang perp ay nasa **itaas** ng spot → nagiging positibo ang funding → longs ang nagbabayad sa shorts → mas mahal ang humawak ng long, at nahihila pababa ang presyo.
- Sobrang daming nagbebenta → ang perp ay nasa **ibaba** ng spot → nagiging negatibo ang funding → shorts ang nagbabayad sa longs.

## Paano gumagana ang mga numero

Sa Binance futures, binabayaran ang funding kada **8 oras** bilang default (00:00, 08:00 at 16:00 UTC). May dalawang bahagi ang rate: isang fixed na **interest part** na 0.03% kada araw (0.01% kada 8 oras) at isang **premium** — kung gaano kalayo ang presyo ng perp sa index price. Sa kalmadong market, madalas na eksaktong 0.01% ang rate. Puwedeng paikliin ng Binance ang interval sa 1 oras kapag umabot ang rate sa cap nito. Sa Hyperliquid, binabayaran ang funding **kada oras**.

Simple lang ang formula na talagang kailangan mo:

**Bayad sa funding = laki ng posisyon × funding rate**

Walang kinukuhang fee ang exchange sa funding — lumilipat ang pera mula sa isang grupo ng traders papunta sa kabila.

## Hakbang-hakbang: pag-check ng funding bago magbukas ng trade

1. **Hakbang 1 — Hanapin ang linya ng funding** sa perp screen, malapit sa presyo: halimbawa "Funding / Countdown 0.0100% 03:12:45". Ipinapakita ng countdown ang oras hanggang sa susunod na bayad.
2. **Hakbang 2 — Basahin ang sign.** Plus = longs ang nagbabayad. Minus = shorts ang nagbabayad. Kung balak mong mag-long at + ang funding, ikaw ang magbabayad.
3. **Hakbang 3 — Tingnan ang interval.** 8 oras, 4 oras o 1 oras? Ipinapakita ito ng maraming app sa "Contract details". Ang 0.01% kada oras ay walong beses na mas malaki kaysa 0.01% kada 8 oras.
4. **Hakbang 4 — Kuwentahin para sa plano mo.** Laki ng posisyon × rate × bilang ng bayad habang hawak mo ito. Ikumpara ang resulta sa margin mo, hindi sa posisyon.
5. **Hakbang 5 — Tingnan ang history.** Karamihan ng exchange ay may chart ng funding history. Kung tumalon nang malayo sa normal ang funding, siksikan ang market sa isang panig at mas malamang ang biglaang galaw laban sa panig na iyon (at mga liquidation).

## Halimbawang may numero

Nagbukas ka ng **long** BTC perp na **$10,000** gamit ang **$1,000** na margin (10x). Bilog na numero para madaling kuwentahin.

| Funding rate (kada 8 oras) | Bawat bayad | Bawat araw (3 bayad) | 30 araw | Bahagi ng $1,000 mong margin |
|---|---|---|---|---|
| +0.01% (kalmadong market) | $1 | $3 | $90 | **9%** |
| +0.05% (excited na market) | $5 | $15 | $450 | **45%** |
| −0.01% (shorts ang nagbabayad) | +$1 sa iyo | +$3 | +$90 | +9% |

Kahit kalmado ang market, ang 10x long na hawak nang isang buwan ay gumagastos ng mga 9% ng deposito mo sa funding pa lang — bago ang trading fees at bago pa gumalaw ang presyo. Sa loob ng isang taon, ang 0.01% kada 8 oras ay umaabot sa 10.95% ng buong posisyon.

Bitcoin ngayon: {{price:btc}}. Ano ang ginagawa ng pinakamalalaking trader sa perps? Long at short positions ng whales sa BTC, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Mag-ingat**
> - **Nakakalimutan ang multiplier.** Mukhang maliit ang 0.01%, pero sinisingil ito sa buong posisyon. Sa 10x leverage, 0.1% iyon ng pera mo kada bayad.
> - **Bulag na "pag-farm" ng negatibong funding.** Walang saysay ang pagkolekta ng funding bilang short kung tumalon nang 10% ang presyo laban sa iyo. Mas malaki ang price risk kaysa sa bayad.
> - **Pagturing sa mataas na funding bilang trading signal.** Ipinapakita nito ang siksikan, hindi ang direksyon. Puwedeng manatiling siksikan ang market nang mas matagal kaysa itatagal ng margin mo. Sukatin ang bawat trade gamit ang [1% rule]({lang}/blog/position-size-and-the-1-percent-rule/) at maglagay ng [stop-loss]({lang}/blog/stop-loss-and-take-profit/).

Karamihan ng retail traders ay nalulugi sa leveraged products — natuklasan ng European regulator na ESMA na 74–89% ng retail CFD accounts ang nalugi nang higpitan nito ang mga produktong iyon noong 2018. Isa pang gastos ang funding sa ibabaw nito.

## Ano ang ibig sabihin kung regular kang bumibili

Kung bumibili ka ng coin sa spot market nang kaunti bawat buwan, hindi ka kailanman magbabayad ng funding: walang kontrata, walang expiry at walang liquidation. Gastos lang ang funding para sa mga nagte-trade ng perpetuals. Kung gusto mong maintindihan ang mood ng market, kapaki-pakinabang pa ring tingnan ang funding — bilang impormasyon lang.

Susunod sa WhatIfStack: tingnan kung karamihan ng whales ay long o short sa [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), basahin ang [seksyong Trading]({lang}/trading/), ikumpara ang mga [exchange]({lang}/exchanges/), tingnan ang [Bitcoin]({lang}/btc/), at hanapin ang lahat ng aralin sa [pahina ng Matuto]({lang}/learn/).

## Mga pinagmulan

- [Binance: Panimula sa funding rates ng Binance Futures](https://www.binance.com/en/support/faq/360033525031)
- [Hyperliquid docs: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [CFTC: Crypto asset perpetual contracts — one-pager](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [ESMA: Product intervention measures sa CFDs at binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Hindi ito payo sa pamumuhunan.*
