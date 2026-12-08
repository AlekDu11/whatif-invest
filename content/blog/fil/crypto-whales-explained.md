---
title: "Sino ang mga crypto whale, at paano sila panoorin sa Hyperliquid: hakbang-hakbang"
description: Ang whale ay holder o trader na sapat ang laki para galawin ang presyo. Sino sila, bakit kita ang taya nila sa Hyperliquid, 4 na hakbang at 3 bitag.
date: 2026-12-08T15:20:00Z
category: learn
track: trading
step: 15
assets: btc, eth, hype
stat: $4M
stat_label: ang nalugi ng sariling HLP vault ng Hyperliquid noong Marso 12, 2025 nang kailangan nitong saluhin ang mga $300 milyong ETH long ng isang whale (The Block)
---
**Sino ang mga whale?** Sa crypto, ang «whale» ay wallet o trader na napakalaki kaya ang pagbili o pagbebenta nila ay kayang gumalaw ng presyo. Sa karamihan ng exchange, hindi mo nakikita ang mga taya nila. Pero sa Hyperliquid — exchange na tumatakbo sa sarili nitong pampublikong blockchain — kita ang bawat bukas na posisyon, kaya kahit sino ay puwedeng manood kung ano ang hawak ng pinakamalalaking trader. Kawili-wiling konteksto ito, hindi signal na gagayahin, dahil natatalo rin ang mga whale, minsan nang napakalaki.

> **Mga dapat tandaan**
> - Walang iisang opisyal na kahulugan ang «whale»: tinatawag ng mga analyst tulad ng Glassnode na whale ang may hawak na mga 1,000 BTC o higit pa; sa trading screen, ibig sabihin nito ay mga trader na may posisyong milyun-milyong dolyar.
> - Sa Hyperliquid, makikita mo ang coin, direksyon (long o short), laki, leverage at liquidation price ng bawat malaking trader — libre, halos real time.
> - Hindi ibig sabihin ng malaki ay tama: noong Mayo 2025, isang sikat na whale sa Hyperliquid ang nalugi ng higit $100 milyon sa iisang leveraged na Bitcoin long (The Block).

## Sino-sino ang mga whale

Hindi lahat ng whale ay taong sinuwerte lang. Ang malalaking wallet ay kadalasang pag-aari ng:

- **Mga naunang holder** — mga taong bumili ng bitcoin o ibang coin maraming taon na ang nakalipas, sa napakamurang presyo.
- **Mga kumpanya at fund** — ayon sa Glassnode, kasama rin sa mga «whale» group nila ang mga fund at corporate holder tulad ng Strategy (dating MicroStrategy).
- **Mga exchange at market maker** (mga kumpanyang binabayaran para laging mag-alok ng presyo ng bili at benta) — malaki ang hawak nila para sa mga kliyente at para sa trading.
- **Malalaking trader** — mga tao o kumpanyang naglalagay ng malalaking leveraged na taya sa futures; sila ang nakikita mo sa Hyperliquid.

Bakit sila mahalaga: ang malaking sell order ay puwedeng magpababa ng presyo para sa lahat, at ang malaking leveraged na posisyong na-[liquidate]({lang}/blog/liquidation-explained/) (sapilitang isinara kapag naubos ang margin) ay puwedeng magpasimula ng sunod-sunod na sapilitang pagbebenta o pagbili.

## Paano sila panoorin: 4 na hakbang

**Hakbang 1 — Buksan ang tracker.** Pumunta sa aming [Hyperliquid whale tracker]({lang}/trading/hyperliquid/). Walang kailangang sign-up: galing ang datos sa libreng public API ng Hyperliquid at nagre-refresh bawat ilang minuto.

**Hakbang 2 — Basahin ang balanse ng long/short.** Sa itaas makikita mo kung gaano kalaking bahagi ng pera ng mga sinusubaybayang whale ang nakataya sa pagtaas ([long]({lang}/blog/long-and-short-explained/)) laban sa pagbaba (short) para sa bawat coin. Laging tingnan ang bilang ng posisyon katabi ng dolyar: ang «$400 milyong long · 3» ay tatlong trader, hindi isang crowd.

**Hakbang 3 — Basahin ang isang malaking posisyon.** Sa «Pinakamalaking bukas na posisyon», tingnan ang apat na column: laki (kasama ang hiniram na pera), [leverage]({lang}/blog/leverage-explained/), liquidation price at «Hanggang liquidation» (gaano kalayo dapat gumalaw ang presyo laban sa kanila bago sila sapilitang isara). Ang 40x na posisyon na 2% na lang mula sa liquidation ay nasa bingit na.

**Hakbang 4 — Basahin ang «Galaw ng mga whale», saka tumigil.** Ipinapakita ng feed na ito ang mga bagong malalaking posisyon, malalaking pagsasara at tinatayang liquidations. Tandaan ito, saka bumalik sa price chart ng coin — halimbawa ang [Bitcoin]({lang}/btc/) — kung saan nasa tabi ng chart ang parehong whale box. Huwag magbukas ng trade dahil lang ginawa ito ng isang whale.

Narito ang live box para sa Bitcoin:

{{whales:BTC}}

Ano ang ginagawa ng pinakamalalaking trader? Ang long at short na posisyon ng mga whale sa BTC, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/). Para sa detalyadong paliwanag ng bawat column, basahin ang [gabay sa whale tracker]({lang}/blog/hyperliquid-whale-tracker-explained/).

## Halimbawang may numero: dalawang whale na natalo

**Marso 12, 2025.** Nagdeposito ang isang trader ng mga $15 milyon at bumuo ng Ether long na lumaki hanggang mga 160,000 ETH — humigit-kumulang $307 milyon. Nang gumalaw ang presyo laban dito, sobrang laki ng posisyon para masalo ng merkado, kaya kinuha ito ng community vault ng Hyperliquid (HLP) at nalugi ito ng mga $4 milyon, habang nag-withdraw ang trader ng mga $1.8 milyong kita (The Block). Pagkatapos, ibinaba ng Hyperliquid ang maximum leverage sa 40x para sa BTC at 25x para sa ETH.

**Mayo 30, 2025.** Ang trader na si James Wynn ay nakabuo ng Bitcoin long na mga $1.25 bilyon sa 40x leverage. Ang pagbaba ng presyo ay nagpasimula ng partial liquidations, at sa huli ay nalugi siya ng higit $100 milyon (The Block).

Aral para sa baguhan: gumagamit ang mga whale ng pera, leverage at antas ng panganib na hindi mo buong nakikita. Ang pagsunod sa kanila ay pagdadala ng panganib nila nang wala ang impormasyon nila at ang plano nila sa paglabas.

> **⚠️ Mag-ingat**
> - **Pagkopya sa trade ng whale.** Ang short ng isang whale sa Hyperliquid ay puwedeng hedge (proteksyon) para sa mga coin na hawak nila sa ibang lugar. Isang panig lang ng libro nila ang nakikita mo, ilang minutong huli.
> - **Mga channel at bot ng «whale signal».** Ang mga bayad na grupong nangangako ng «sundan ang smart money» na may garantisadong kita ay karaniwang scam. Libre at pampubliko ang tunay na datos ng whale.
> - **Paggamit ng malaking leverage dahil ginagawa ito ng whale.** Karamihan ng retail trader na gumagamit ng leverage ay nalulugi: sa datos na sinuri ng ESMA noong 2018, 74–89% ng retail CFD accounts ang nalugi. Magsimula nang walang leverage, o huwag na talaga.

## Ano ang ibig sabihin kung regular kang bumibili

Kung kaunti-kaunti kang bumibili bawat buwan, ang mga whale ay pinapanood, hindi sinusundan. Nagbabago ang taya nila kada oras; gumagana ang regular na pagbili dahil hindi nito pinapansin ang kada oras. Ang naglagay ng $10 kada araw sa Bitcoin sa loob ng 5 taon ay nag-invest ng {{dcainv:5}} at may {{dca:btc:5}} ngayon ({{dcaroi:btc:5}}) — nang walang anumang leverage, kahit bumagsak na ang bitcoin nang higit 70% mula sa tuktok noon at puwede itong maulit.

Susunod sa WhatIfStack: buksan ang [Trading hub]({lang}/trading/) para makita nang magkakatabi ang mga whale, shark at dolphin, panoorin ang [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), tingnan ang [Ethereum]({lang}/eth/) at [HYPE]({lang}/hype/) at hanapin ang lahat ng aralin sa [Learn page]({lang}/learn/).

## Mga pinagmulan

- [Glassnode: The ultimate guide to Bitcoin whales (Setyembre 2023)](https://research.glassnode.com/content/the-ultimate-guide-to-bitcoin-whales-2/)
- [The Block: HYPE drops amid $4 million HLP vault loss after whale liquidation (Marso 12, 2025)](https://www.theblock.co/news/markets/2025-03-12-hype-drop-hlp-vault-loss-hyperliquid-whale-liquidation-345866)
- [The Block: James Wynn hit with over $100 million loss (Mayo 30, 2025)](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [Hyperliquid Docs: info endpoint (perpetuals)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (Marso 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Hindi ito payo sa pamumuhunan.*
