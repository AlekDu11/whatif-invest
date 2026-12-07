---
title: "Liquidation: paano ito nangyayari at paano kuwentahin ang liquidation price mo"
description: Ang liquidation ay kapag isinara ng exchange ang leveraged trade mo dahil halos ubos na ang margin mo. Ang formula, halimbawa at 3 pinakamahal na pagkakamali.
date: 2026-12-07T14:20:00Z
category: learn
track: trading
step: 13
assets: btc, eth, hype
stat: $19 billion
stat_label: na leveraged crypto positions ang sapilitang isinara noong 10–11 Oktubre 2025, mula sa mahigit 1.6 milyong account — ang pinakamalaking liquidation sa record (CoinGlass data sa pamamagitan ng CoinGecko)
---
**Ano ang liquidation?** Kapag nagte-trade ka gamit ang [leverage]({lang}/blog/leverage-explained/), ipinapahiram sa iyo ng exchange ang malaking bahagi ng posisyon. Kung gumalaw ang presyo laban sa iyo at bumaba ang sarili mong pera (ang **margin**) sa isang maliit na minimum, sapilitang isasara ng exchange ang posisyon mo. Ang sapilitang pagsasarang iyon ang **liquidation** — at kadalasang wala na ang perang inilagay mo sa trade na iyon.

> **Mga dapat tandaan**
> - Nakatakda na ang liquidation price mo sa sandaling buksan mo ang trade — tingnan ito bago pindutin ang "Buy" o "Sell".
> - Kapag mas mataas ang leverage, mas malapit ito: sa 10x, kayang burahin ng pagbaba na mga 9% ang isang long.
> - Isinasara ka ng [stop-loss]({lang}/blog/stop-loss-and-take-profit/) nang mas maaga at sa sarili mong kondisyon; ang liquidation ay nagsasara sa iyo sa pinakamasamang sandali.

## Paano gumagana ang liquidation

Dalawang salitang dapat mong malaman:

- **Initial margin** — ang perang inilagay mo para buksan ang trade. Sa 10x, nakakabukas ang $1,000 ng $10,000 na posisyon.
- **Maintenance margin** — ang maliit na minimum na hinihingi ng exchange na panatilihin mo habang bukas ang trade. Sa Hyperliquid, kalahati ito ng initial margin sa maximum leverage ng coin: 1.25% para sa mga coin na 40x ang max leverage. Sa Binance, isa itong rate na lumalaki kasabay ng laki ng posisyon.

Kapag kinain ng lugi ang margin mo hanggang sa maintenance level, kikilos ang exchange. Ginagamit nito ang **mark price** (isang patas na presyong binuo mula sa ilang exchange), hindi ang huling trade, kaya hindi ka dapat ma-liquidate ng iisang kakaibang trade. Naniningil ang Binance ng liquidation clearance fee sa halagang na-liquidate; sabi ng Hyperliquid, wala silang sinisingil.

## Ang formula (isolated margin)

Para sa **isolated** na posisyon (ang margin lang ng trade na ito ang nasa panganib), ang liquidation price ay humigit-kumulang:

- **Long:** Entry price × (1 − 1/leverage) ÷ (1 − maintenance margin rate)
- **Short:** Entry price × (1 + 1/leverage) ÷ (1 + maintenance margin rate)

Dahan-dahan itong inilalapit ng fees at ng [funding payments]({lang}/blog/funding-rate-explained/) sa presyo. Sa **cross** margin, ginagamit ng exchange ang buong balance ng account mo bilang reserba — mas malayo ang liquidation price, pero puwede mong mawala ang lahat ng nasa account, hindi lang ang margin ng isang trade.

## Hakbang-hakbang: hanapin at protektahan ang liquidation price mo

1. **Hakbang 1 — Piliin ang isolated margin** sa order window (isang "Cross / Isolated" switch malapit sa setting ng leverage). Bilang baguhan, gusto mong may limitasyon ang panganib ng bawat trade.
2. **Hakbang 2 — Gawing mababa ang leverage.** Magsimula sa 2–3x, hindi sa maximum na pinapayagan ng slider.
3. **Hakbang 3 — Basahin ang "Est. liquidation price"** sa order window bago mag-confirm. Ipinapakita ito ng bawat malaking exchange.
4. **Hakbang 4 — Ikumpara ito sa karaniwang galaw ng presyo.** Kung madalas gumalaw nang 5% sa isang araw ang coin at 4% lang ang layo ng liquidation mo, puwedeng mamatay ang trade sa isang ordinaryong araw.
5. **Hakbang 5 — Maglagay ng stop-loss na malayo pa bago ito.** Dapat mag-trigger ang stop mo nang matagal bago ang liquidation. Sukatin ang trade gamit ang [1% rule]({lang}/blog/position-size-and-the-1-percent-rule/).
6. **Hakbang 6 — Bantayan ang margin ratio** pagkatapos magbukas. Payo ng Binance na panatilihin ito sa ilalim ng 80%; sa 100%, magsisimula ang liquidation. Ang pagdagdag ng margin ay naglalayo sa liquidation price; ang pagdagdag sa talong trade ay kadalasang naglalapit dito.

## Halimbawang may numero

Bilog na numero para sa kuwenta. Nagbukas ka ng **long** sa BTC sa **$100,000**, isolated, maintenance margin **1.25%**:

| Leverage | Margin mo para sa $10,000 na posisyon | Liquidation price | Pagbabang magli-liquidate sa iyo |
|---|---|---|---|
| 2x | $5,000 | $50,633 | −49.4% |
| 5x | $2,000 | $81,013 | −19.0% |
| 10x | $1,000 | $91,139 | −8.9% |
| 20x | $500 | $96,203 | −3.8% |
| 40x | $250 | $98,734 | −1.3% |

Ngayon, totoong kasaysayan: noong **10 Oktubre 2025**, bumagsak ang Bitcoin mula sa high na $122,574 hanggang $104,782 kinabukasan — mga 14.5%. Sa loob ng dalawang araw na iyon, mahigit **$19 billion** na leveraged positions ang na-liquidate sa buong market, mula sa mahigit 1.6 milyong account (CoinGlass data na iniulat ng CoinGecko). Naubos ang lahat ng nag-long nang 10x o higit pa malapit sa tuktok, kahit nasa itaas pa rin ng $100,000 ang Bitcoin mismo.

Bitcoin ngayon: {{price:btc}}. Nasaan ang liquidation prices ng pinakamalalaking trader? Long at short positions ng whales sa BTC, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Mag-ingat**
> - **Paggamit ng cross margin nang hindi ito naiintindihan.** Kayang ubusin ng isang masamang trade ang buong balance ng account mo, hindi lang ang margin ng trade na iyon.
> - **"Dagdagan ang margin para maisalba."** Ang paulit-ulit na pagdagdag sa talong trade ay ginagawang malaking lugi ang maliit na lugi. Magpasya kung saan ka lalabas bago ka pumasok.
> - **Mataas na leverage sa mabilis na market.** Ang liquidation cascades (sapilitang pagbebenta na nagti-trigger ng mas maraming sapilitang pagbebenta) ay gumagalaw sa presyo sa loob ng ilang minuto — mas mabilis kaysa sa kaya mong tugunan.

Karamihan ng retail traders ay nalulugi sa leveraged products: nang higpitan ng European regulator na ESMA ang CFDs noong 2018, nakita nitong 74–89% ng retail CFD accounts ang nalugi. Ang liquidation ang paraan kung paano nangyayari ang marami sa mga luging iyon.

## Ano ang ibig sabihin kung regular kang bumibili

Kung bumibili ka ng coins o ETF nang paunti-unti nang walang leverage, **walang liquidation price**. Masakit ang 30% na pagbaba, pero walang makakapagpilit na ibenta ang pag-aari mo — puwede kang maghintay ng pagbawi o magpatuloy sa pagbili. Iyan ang pinakamalaking praktikal na pagkakaiba ng pamumuhunan at leveraged trading.

Susunod sa WhatIfStack: tingnan kung aling whales ang malapit na sa liquidation sa [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), basahin ang [seksyong Trading]({lang}/trading/), tingnan ang [Bitcoin]({lang}/btc/) at [Ethereum]({lang}/eth/), ikumpara ang mga [exchange]({lang}/exchanges/) at hanapin ang lahat ng aralin sa [pahina ng Matuto]({lang}/learn/).

## Mga pinagmulan

- [Hyperliquid docs: Liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- [Binance: Mga protocol sa futures liquidation](https://www.binance.com/en-AE/support/faq/360033525271)
- [CoinGecko: Ipinaliwanag ang crypto crash noong 10 Oktubre](https://www.coingecko.com/learn/october-10-crypto-crash-explained)
- [ESMA: Product intervention measures sa CFDs at binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Hindi ito payo sa pamumuhunan.*
