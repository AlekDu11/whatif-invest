---
title: "Long at short: paano gumagana ang pagtaya sa pagbagsak at ang dagdag na panganib"
description: Ang long ay kikita kapag tumaas ang presyo; ang short ay kikita kapag bumagsak — pero walang hangganan ang lugi. Paano gumagana ang short, halimbawa at 3 bitag.
date: 2026-12-08T14:20:00Z
category: learn
track: trading
step: 14
assets: btc, eth, gme
stat: 53%
stat_label: ang nalugi ng hedge fund na Melvin Capital noong Enero 2021, dahil sa short bet nito laban sa GameStop sa gitna ng retail short squeeze (Bloomberg)
---
**Ano ang ibig sabihin ng «long» at «short»?** Ang **long** ang karaniwang paraan: bumibili ka, at kikita kung tumaas ang presyo. Ang **short** ay kabaligtaran: nanghihiram ka at nagbebenta muna, umaasang mabibili mo ulit nang mas mura mamaya — kikita kung bumagsak ang presyo. Mukhang patas, pero hindi: sa long, ang pinakamalaking lugi ay ang perang inilagay mo, pero sa short puwede kang malugi nang higit pa roon, dahil puwedeng tuloy-tuloy ang pagtaas ng presyo.

> **Mga dapat tandaan**
> - Long = kita kung tumaas ang presyo, pinakamalaking lugi = ang pera mo. Short = kita kung bumagsak ang presyo, walang kisame ang lugi.
> - May dagdag na gastos ang short bawat araw na hawak mo: interes o borrow fee sa stocks, [funding]({lang}/blog/funding-rate-explained/) sa crypto perpetuals.
> - Ang «short squeeze» — sumusugod ang mga buyer habang napipilitang bumili pabalik ang mga naka-short — ay puwedeng magpabilis ng pagtaas ng presyo, gaya ng GameStop noong Enero 2021.

## Paano gumagana ang short, hakbang-hakbang

**Sa stocks** (gamit ang margin account ng broker):

1. **Hakbang 1 — Manghiram.** Pinapahiram ka ng broker ng shares na hawak nito o hiniram sa ibang kliyente.
2. **Hakbang 2 — Magbenta.** Ibinebenta mo ang hiniram na shares sa presyo ngayon. Nananatili ang pera sa account bilang garantiya.
3. **Hakbang 3 — Maghintay at magbayad.** Habang bukas ang short, nagbabayad ka ng interes sa utang, at kung magbigay ng dividend ang kumpanya, kailangan mo itong bayaran sa nagpahiram (SEC).
4. **Hakbang 4 — Bumili pabalik.** Mamaya, bibili ka ng parehong dami ng shares at ibabalik ito. Mas mababa sa presyong ibinenta mo → kita. Mas mataas → lugi.

**Sa crypto** kadalasan hindi ka mismo nanghihiram. Nagbubukas ka ng short sa [perpetual contract]({lang}/blog/futures-and-perpetual-contracts/): sa trading screen piliin ang contract (halimbawa BTC-USDT perpetual), i-set ang [leverage]({lang}/blog/leverage-explained/), ilagay ang size at pindutin ang **Sell / Short** sa halip na **Buy / Long**. I-check ang dalawang bagay bago pumindot: ang **liquidation price** na nasa order window (tingnan ang [liquidation]({lang}/blog/liquidation-explained/)) at ang kasalukuyang funding rate.

## Halimbawang may numero

Bilog na numero, para lang sa kuwenta.

**Short sa stock.** Nag-short ka ng 10 shares sa **$60** ($600).
- Bumaba sa $40 → binili mo pabalik sa $400 → kita **$200** (bago ang interes at fees). Ito mismo ang halimbawa ng SEC.
- Tumaas sa $120 → binili pabalik sa $1,200 → lugi **$600** — kasinlaki ng buong posisyon. Sa $180 ang lugi ay $1,200, doble ng ibinenta mo. Walang kisame.

**Crypto short na may 5x leverage.** Naglagay ka ng $1,000 na margin sa $5,000 na BTC short.
- Bumaba ang BTC nang 10% → mga **+$500** (+50% sa margin).
- Tumaas ang BTC nang 10% → mga **−$500** (−50%).
- Tumaas ang BTC nang mga 18–20% → halos ubos ang margin at **ili-liquidate** ng exchange ang short mo. Nangyayari sa crypto ang ganitong malalaking talon sa loob ng isang araw.

Ikumpara: ang simpleng long na walang leverage na $1,000 ay malulugi nang hanggang $1,000 lang, at kung bumagsak lang sa zero ang presyo.

## Ang short squeeze: kapag nagsisiksikan ang mga naka-short

Kapag maraming trader ang naka-short, anumang pagtaas ay pumipilit sa ilan na bumili pabalik para pigilan ang lugi. Ang pagbili nila ay nagpapataas pa ng presyo, kaya mas marami pang naka-short ang napipilitang bumili — isang ikot. Noong Enero 2021, ang shares ng GameStop, na mabigat na na-short ng mga hedge fund, ay tumalon mula sa ilalim ng $20 sa simula ng buwan hanggang intraday high na mga $483 noong 28 Enero habang sumusugod ang mga retail buyer. Ang Melvin Capital, isa sa pinakakilalang short seller, ay nalugi nang mga 53% nang buwang iyon.

Ganito rin sa crypto: kapag karamihan ng leveraged traders ay naka-short, puwedeng magdulot ng alon ng short liquidations ang mabilis na pagtaas. Makikita mo kung nakahilig sa long o short ang pinakamalalaking trader ngayon:

{{whales:BTC}}

Ano ang ginagawa ng pinakamalalaking trader? Long at short na posisyon ng mga whale sa BTC, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/).

> **⚠️ Mag-ingat**
> - **Mag-short dahil «sobrang taas na».** Ang presyong mukhang baliw ay puwedeng maging mas baliw pa. Tama ka nga pero masyadong maaga — liquidation pa rin.
> - **Nakakalimutan ang holding cost.** Araw-araw binabayaran ang interes, borrow fee o funding; ang short na patagilid ang presyo nang ilang buwan ay unti-unting nalulugi.
> - **Short na walang stop-loss.** Dahil walang kisame ang lugi, ang short na walang [stop-loss]({lang}/blog/stop-loss-and-take-profit/) ang pinakamabilis na paraan para maubos ang account. Karamihan ng retail traders na gumagamit ng leverage ay nalulugi: sa datos na sinuri ng ESMA noong 2018, 74–89% ng retail CFD accounts ang nawalan ng pera.

## Ano ang ibig sabihin kung regular kang bumibili

Kung bumibili ka nang kaunti buwan-buwan at hinahawakan ito, long ka lang — walang hiram, walang funding, walang liquidation price. Kasangkapan ng trader ang short, hindi hakbang na kailangan ng baguhan. Kapag bumagsak ang presyo, mas maraming unit lang ang nakukuha ng regular na bumibili sa parehong pera. Presyo ngayon: Bitcoin {{price:btc}}.

Susunod sa WhatIfStack: tingnan ang long at short na posisyon ng pinakamalalaking trader sa [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), basahin ang [Trading hub]({lang}/trading/), tingnan ang [Bitcoin]({lang}/btc/) at [Ethereum]({lang}/eth/) at hanapin ang lahat ng aralin sa [Learn page]({lang}/learn/).

## Mga pinagmulan

- [SEC / Investor.gov: Investor Bulletin — An Introduction to Short Sales](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-introduction-short-sales)
- [Investor.gov glossary: Short squeeze](https://www.investor.gov/introduction-investing/investing-basics/glossary/short-squeeze)
- [Bloomberg: Melvin lost 53% in January, hurt by GameStop, other bets (31 January 2021)](https://www.bloomberg.com/news/articles/2021-01-31/melvin-lost-53-in-january-hurt-by-gamestop-other-bets-dj)
- [Wikipedia: GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Hindi ito payo sa pamumuhunan.*
