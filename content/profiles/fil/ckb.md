---
title: Nervos Network (CKB) sa simpleng paliwanag: proof-of-work na blockchain mula 2019, ang Cell model at 1 CKB = 1 byte ng storage
description: Nervos Network sa simpleng salita: paano gumagana ang proof-of-work chain at Cell model, bakit 1 byte ang katumbas ng 1 CKB, issuance at mga panganib.
date: 2026-12-06
kind: analysis
---
Ang **Nervos Network** ay isang proof-of-work na blockchain na idinisenyo bilang ligtas na base layer para sa mahahalagang data at asset, habang mas mabibilis na network ang tumatakbo sa ibabaw nito. Common Knowledge Base ang tawag sa pangunahing chain, at ang coin nitong **CKB** ay may kabuuang halagang {{mcap:ckb}} ngayon ({{rank:ckb}} sa mga cryptocurrency). Mula 2024, ipinapakilala rin ng proyekto ang sarili bilang paraan para magdagdag ng smart contract sa bitcoin.

> **Mahahalagang punto**
> - Inilunsad ng Nervos ang main network noong 16 Nobyembre 2019 at, gaya ng bitcoin, mga miner ang nagbabantay dito, hindi mga staker.
> - Ang isang CKB ay nagbibigay ng karapatang mag-imbak ng isang byte ng data sa chain, kaya direktang nakatali ang coin sa storage space.
> - Ang pinakamataas na presyo nito ay {{ath:ckb}} ({{athd:ckb}}); ngayon, {{fromath:ckb}} ang presyo mula roon.
> - Walang takdang limitasyon ang supply: bukod sa "base" issuance na nahahati sa kalahati, may nakapirming "secondary" issuance na 1.344 bilyong CKB kada taon.

## Paano ito gumagana

Gaya ng bitcoin, gumagamit ang Nervos ng mining: nag-uunahan ang mga computer na magdagdag ng block at kumita ng bagong CKB. Pero mas flexible ang data model nito, ang tinatawag na "cells", kaysa sa bitcoin. Puwedeng maglaman ang isang cell ng coin, token o anumang data, kasama ang maliliit na programa na nagpapasya kung sino ang puwedeng gumastos o magbago nito. Kaya nakakagawa ang mga developer ng smart contract nang hindi isinusuko ang seguridad na parang sa bitcoin. Noong 2024 ipinakilala ng team ang RGB++, na nag-uugnay ng mga transaksyon sa bitcoin sa mga cell ng CKB para mapamahalaan ng smart contract ng CKB ang mga token na inilabas sa bitcoin, at binubuo nito ang Fiber, isang payment-channel network na kahawig ng Lightning ng bitcoin.

## Para saan ang token

Ginagamit ang CKB sa pagbabayad ng fee at, kakaiba, nagsisilbi itong upa sa espasyo sa chain: para mag-imbak ng 1 byte, kailangan mong humawak ng 1 CKB. Napupunta ang "secondary" issuance sa mga miner, sa mga nagla-lock ng coin sa Nervos DAO (na nagpoprotekta sa kanila sa dilution na ito), at ang bahaging katumbas ng mga coin na nakatengga lang ay sa treasury. Ang "base" issuance ay nahahati sa kalahati kada apat na taon, gaya ng reward ng bitcoin; ang unang halving ay noong Nobyembre 2023.

## Ang mga numero ngayon

- Presyo ngayon: {{price:ckb}}
- Pinakamataas na presyo: {{ath:ckb}} ({{athd:ckb}}), {{fromath:ckb}} mula roon
- Halaga sa merkado: {{mcap:ckb}} ({{rank:ckb}} sa mga cryptocurrency)
- Pagbabago ng presyo sa loob ng 12 buwan: {{chg1y:ckb}}
- $10 kada araw sa loob ng 5 taon: {{dca:ckb:5}} mula sa {{dcainv:5}} na inilagay ({{dcaroi:ckb:5}})

## Ang kuwento nito hanggang ngayon

Sinimulan ang Nervos noong 2018 nina Jan Xie, Kevin Wang, Terry Tai at Daniel Lv, mga developer mula sa blockchain scene ng China, at nagbenta ito ng token sa mga pribadong investor at sa isang public sale sa CoinList noong 2019. Naging live ang main network noong 16 Nobyembre 2019. Naitala ng CKB ang rekord nitong mga $0.044 noong 31 Marso 2021 sa gitna ng crypto boom, saka nawala ang karamihan ng halaga nito. Panandalian itong sumigla noong 2024 dahil sa temang "bitcoin layer 2" sa paligid ng RGB++, at noong huling bahagi ng Nobyembre 2026 bumagsak ito sa bagong pinakamababa, mahigit 98% mas mababa sa tuktok noong 2021.

## Mga alternatibo

Ang [bitcoin]({lang}/btc/) mismo ang pundasyong gustong palawakin ng Nervos. Ang [Kaspa]({lang}/kas/) at [Ergo]({lang}/erg/) ay iba pang proof-of-work chain na may programmable na feature, at ang [Ethereum]({lang}/eth/) pa rin ang pangunahing tahanan ng mga smart contract.

## Pangunahing panganib

- **Malalaking galaw:** bumagsak ang CKB nang mahigit 98% mula sa tuktok noong 2021 at puwede pang bumaba.
- **Dilution:** lumalaki ang supply bawat taon; nababawasan ang bahagi sa network ng mga hindi nagla-lock ng coin sa Nervos DAO.
- **Paggamit:** kailangan ng Cell model, RGB++ at Fiber ng mga developer at user; sa ngayon maliit pa ang paggamit kumpara sa malalaking chain.
- **Konsentrasyon:** malaki ang nakuha ng founding team, foundation at mga naunang investor, at nakadepende ang development sa maliit na grupo.
- **Regulasyon:** iba-iba sa bawat bansa at mabilis magbago ang mga patakaran sa crypto, exchange at token sale.

## Ano ang ibig sabihin nito kung regular kang bumibili

Ipinapakita ng chart ng CKB ang isang malaking tuktok noong 2021 at mahabang pagdausdos mula noon. Ang regular na pagbili ng parehong halaga ay nagpapakalat ng presyo ng pagpasok mo, pero hindi nito mapupunan ang proyektong hindi nakakakuha ng user. Maraming tao ang naglilimita sa mga coin gaya ng CKB sa maliit na bahagi ng kanilang crypto na kaya nilang makitang bumagsak nang malaki. Hindi garantiya ng nakaraang resulta ang kita sa hinaharap.

*Hindi ito payo sa pamumuhunan.*

## Mga pinagmulan

- [Nervos Network — opisyal na site (nervos.org)](https://www.nervos.org/)
- [Dokumentasyon ng Nervos CKB (docs.nervos.org)](https://docs.nervos.org/)
- [Ano ang Nervos Network (CKB)? (KuCoin Learn)](https://www.kucoin.com/knowledge-base/Concepts/what-is-nervos-network-ckb)
- [Presyo, market cap at pinakamataas na presyo ng Nervos Network (CoinGecko)](https://www.coingecko.com/en/coins/nervos-network)
