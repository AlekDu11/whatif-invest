---
title: "Paano mag-trade sa Hyperliquid step by step: 7 hakbang at 0.045% na fee"
description: Paano mag-trade sa Hyperliquid: sino ang puwedeng gumamit, ang rules sa Pilipinas, wallet, pag-deposit ng USDC, unang trade sa mababang leverage, liquidation at fees.
date: 2026-12-04 11:00
category: guides
tags: hyperliquid, trading
assets: hype, btc
stat: 0.045%
stat_label: Taker fee ng Hyperliquid sa perpetuals, base tier (na-check noong 2.12.2026)
---
Para mag-trade sa Hyperliquid, ikokonekta mo ang isang crypto wallet (o mag-log in gamit ang e-mail), magde-deposit ng hindi bababa sa 5 USDC, at magbubukas ng long o short position sa isang perpetual futures contract — walang account form at walang ID check. Mabilis at mura ito, pero ang pangunahing produkto ay leveraged trading, kaya ang pinakatapat na unang aral: paano hindi ma-liquidate.

> **Mga dapat tandaan**
> - Ang base fee ng Hyperliquid sa perpetual futures ay 0.045% para sa market order at 0.015% para sa limit order na naghihintay sa order book (fee page, na-check noong 2 Disyembre 2026).
> - Ang minimum deposit ay 5 USDC; ayon sa official docs, kapag wallet ang gamit at mas mababa diyan ang dineposito, tuluyan itong mawawala.
> - Sa Pilipinas, kailangang nakarehistro sa SEC ang mga crypto-asset service provider; hindi nakarehistro ang Hyperliquid.

## Ano ang Hyperliquid

Ang Hyperliquid ay isang decentralised exchange (DEX) na tumatakbo sa sarili nitong blockchain. Ang pinakakilala nitong produkto ay ang **perpetual futures** ("perps"): mga kontratang sumusunod sa presyo ng BTC, ETH, HYPE at marami pang coin, at walang expiry date. Puwede kang tumaya na tataas (long) o bababa (short) ang presyo at gumamit ng leverage — hiram na exposure na nagpapalaki ng kita at pati ng lugi. Mayroon ding spot market kung saan basta ka lang bibili at magho-hold ng token.

Dahil DEX ito, walang ibang humahawak ng account mo. Ang wallet mo ang login mo, at bawat trade ay naka-record on-chain. Kaya public ang positions ng mga whale — panoorin mo sila nang live sa aming [Hyperliquid whale tracker]({lang}/trading/hyperliquid/).

{{whales:BTC}}

## Sino ang puwedeng gumamit, at ang sitwasyon sa Pilipinas

Ayon sa terms of use ng Hyperliquid (bersyon ng 15 Hunyo 2026), "restricted persons" ang mga residente ng **United States**, ng probinsiyang **Ontario** sa Canada, at ng mga lugar na may sanctions o export controls (halimbawa Cuba, Iran, North Korea, Syria at ang mga sinakop na rehiyon ng Crimea, Donetsk at Luhansk). Wala ang Pilipinas sa listahang iyon. Pero sa ilalim ng CASP rules ng Philippine SEC noong 2025, kailangang nakarehistro ang mga crypto-asset service provider na nagsisilbi sa mga Pilipino. Noong Agosto 2025, pinangalanan ng SEC ang mga hindi rehistradong platform (kasama ang OKX, Bybit, KuCoin, Kraken at iba pa) at kumilos para i-block ang access sa kanila. Hindi rin nakarehistro ang Hyperliquid at walang investor protection dito. Kaya pang-edukasyon lang ang gabay na ito: walang partner link, at hindi namin ituturo kung paano lusutan ang mga restriction. I-check mo muna ang sarili mong legal na sitwasyon bago magdesisyon.

## Step by step: ang una mong trade

1. **Piliin kung paano mag-log in.** Puwedeng EVM wallet (Rabby ang suggestion ng docs; gumagana rin ang MetaMask, Coinbase Wallet at WalletConnect) o ang e-mail mo. Kung wallet, isulat sa papel ang recovery phrase at huwag itong ibigay kahit kanino: kung sino ang may hawak nito, siya ang may hawak ng pera mo.
2. **Kumuha ng USDC.** Para sa wallet login, kailangan mo ng USDC sa **Arbitrum** network at kaunting ETH sa Arbitrum para sa gas. Ang mga e-mail account ay puwede ring mag-deposit ng USDC mula Ethereum, Base o Polygon.
3. **Kumonekta.** Buksan ang app at pindutin ang Connect. Kung e-mail, i-type ang 6-digit code na matatanggap mo. Kung wallet, i-confirm ang connection, tapos pindutin ang **Enable Trading** at mag-sign — walang gas ang signature na ito.
4. **Mag-deposit.** Ilagay ang halaga at i-confirm sa wallet. Ayon sa docs, darating ang deposit sa loob ng wala pang isang minuto. Magpadala ng hindi bababa sa 5 USDC at USDC lang sa supported network — ibang token o ibang network ay posibleng hindi na dumating.
5. **I-set muna ang leverage at margin mode.** Bago mag-order, pindutin ang leverage button at piliin ang **1x–3x**. Piliin ang **Isolated** margin para ang natatalong trade ay ang margin lang nito ang puwedeng maubos, hindi ang buong account mo (cross margin ang default).
6. **Maglagay ng maliit na order.** Pumili ng coin, piliin ang Long o Short, ilagay ang size. Ang kailangang margin ay position size na hinati sa leverage — ang $300 na position sa 3x ay magla-lock ng $100. Mas mura ang limit order (ikaw ang pipili ng presyo, maghihintay sa order book) kaysa market order.
7. **Mag-set ng stop-loss at alamin ang exit mo.** Mag-set agad ng stop-loss at tingnan ang liquidation price na ipinapakita ng app sa tabi ng position mo. Para mag-cash out, isara ang position at gamitin ang **Withdraw**; ayon sa docs, darating ang USDC sa Arbitrum wallet mo sa mga 3–4 minuto, at ipapakita ng app ang maliit na fee bago ka mag-confirm.

## Paano gumagana ang liquidation

Bawat position ay may liquidation price. Kapag bumaba ang equity mo sa maintenance margin — kalahati ng initial margin sa maximum leverage ng coin — sisimulan ng Hyperliquid na isara ang position mo sa market. Kung hindi pa rin sapat, ipapasa ng backstop liquidation ang position sa liquidator vault ng protocol, at ayon sa docs, hindi na ibabalik ang natitirang margin. Ginagamit sa liquidation ang **mark price**, na pinagsasama ang presyo ng malalaking exchange at ang sariling order book ng Hyperliquid, kaya puwede kang ma-liquidate kahit mukhang okay pa ang huling trade sa screen.

Sa simpleng numero: sa 10x leverage, mga 10% na galaw laban sa iyo ay ubos na ang margin; sa 2x, kailangan ng mga 50% na galaw. Ang mababang leverage ay nagbibigay sa iyo ng puwang para magkamali.

## Magkano ang gastos

| Fee (base tier, na-check noong 2 Disyembre 2026) | Perpetuals | Spot |
|---|---|---|
| Taker (market order) | 0.045% | 0.070% |
| Maker (limit order sa book) | 0.015% | 0.040% |

Sa $1,000 na position na binuksan at isinara gamit ang market orders, mga $0.90 ang trading fees. Dagdag pa rito ang **funding payments** sa pagitan ng longs at shorts habang bukas ang position, na puwedeng magpabawas o magdagdag sa pera mo depende sa market. Ang pag-stake ng HYPE ay may fee discount mula 5% (higit 10 HYPE) hanggang 40%, at sabi ng fee page, ang referral discounts ay para sa unang $25 milyon na volume ng user. Ang sariling token ng Hyperliquid ay nasa {{price:hype}} ngayon.

## Mag-ingat

- **Karamihan sa nagte-trade gamit ang leverage ay nalulugi.** Nang higpitan ng EU regulators (ESMA) ang ganitong leveraged products para sa retail clients noong 2018, lumabas sa data ng mga national supervisor na 74–89% ng retail accounts ay nalugi. Dahil dito, nilimitahan nila sa 2x ang leverage sa crypto CFDs.
- **Walang deposit insurance, walang support desk na magbabalik ng mali mo.** Ang maling network o phishing site ay puwedeng mangahulugan ng nawalang pondo. I-type mo mismo ang address o gumamit ng naka-save na bookmark.
- **Maraming pekeng "Hyperliquid airdrop" at "claim" sites.** Hindi kailanman hihingin ng totoong app ang recovery phrase mo.
- **Hindi strategy ang pagkopya sa whales.** Puwedeng may iba silang positions sa ibang lugar, at hindi mo kakayanin ang liquidation na kaya nila.

## Ano ang ibig sabihin nito kung regular kang bumibili

Magkasalungat ang direksyon ng leverage at ng regular na pagbili. Gumagana ang pag-invest ng parehong halaga buwan-buwan dahil hindi mo kailangang i-time ang market; ang leveraged trade naman ay puwedeng bumagsak kung mali ka lang nang ilang oras. Para maikumpara: ang naglagay ng $10 kada araw sa Bitcoin sa loob ng 5 taon ay nag-invest ng {{dcainv:5}} at may {{dca:btc:5}} ngayon ({{dcaroi:btc:5}}), nang walang liquidation price — kahit bumagsak na ang Bitcoin nang higit 70% mula sa isang peak noon. Subukan ang plano mo sa [Bitcoin calculator]({lang}/btc/#calc). Ang ibang platform at ang kanilang sign-up offers ay nasa aming [bonuses page]({lang}/bonuses/).

## FAQ

**Kailangan ba ng ID (KYC) para mag-trade sa Hyperliquid?** Hindi. Magkokonekta ka ng wallet o mag-log in gamit ang e-mail; walang identity check. Ibig sabihin din nito, walang makakabawi ng nawalang wallet para sa iyo.

**Magkano ang minimum deposit?** 5 USDC. Kapag wallet, nawawala ang mas maliit na deposit; sa e-mail accounts, ibinabalik ang deposit na nasa pagitan ng 1 at 5 USDC.

**Anong leverage ang dapat gamitin ng beginner?** Puwede kang pumili ng kahit anong whole number hanggang sa maximum ng bawat coin. Magsimula sa 1x–3x at isolated margin; ang 1x sa perpetual ay halos parang nagho-hold ka ng coin, bawas ang funding.

**Legal ba ang Hyperliquid sa Pilipinas?** Hindi ipinagbabawal ng terms ng Hyperliquid ang Pilipinas, pero kailangang nakarehistro sa SEC ang mga CASP na nagsisilbi sa mga Pilipino at hindi nakarehistro ang Hyperliquid. I-check muna ang mga advisory ng SEC.

## Mga source

- [Hyperliquid Docs: paano magsimulang mag-trade](https://hyperliquid.gitbook.io/hyperliquid-docs/onboarding/how-to-start-trading) (na-check noong 2.12.2026)
- [Hyperliquid Docs: fees](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees) (na-check noong 2.12.2026)
- [Hyperliquid Docs: liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations) at [margining](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/margining)
- [Philstar: 10 crypto platforms targeted in SEC crackdown (6.08.2025)](https://www.philstar.com/business/2025/08/06/2463539/10-crypto-platforms-targeted-sec-crackdown-over-lack-registration)
- [Datawallet: Hyperliquid supported and restricted countries](https://www.datawallet.com/crypto/hyperliquid-supported-and-restricted-countries) (buod ng terms ng 15.06.2026)
- [ESMA: restrictions on CFDs for retail investors, 27.03.2018](https://www.esma.europa.eu/node/84933)

I-bookmark ang WhatIfStack para mapanood nang live ang whales, at sumali sa aming [Telegram channel](https://t.me/WhatIfStack).

*Hindi ito investment advice. Puwedeng maubos agad ang buong deposit mo sa leveraged trading; hindi garantiya ng resulta sa hinaharap ang nakaraan. Walang partner link ang gabay na ito sa Filipino.*
