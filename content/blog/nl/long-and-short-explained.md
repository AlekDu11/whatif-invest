---
title: "Long en short: zo werkt inzetten op een daling, en de extra risico's"
description: Long gaan is winst als de koers stijgt; short gaan, winst als hij daalt — maar het verlies heeft geen plafond. Hoe shorten werkt, een voorbeeld en 3 valkuilen.
date: 2026-12-08T14:20:00Z
category: learn
track: trading
step: 14
assets: btc, eth, gme
stat: 53%
stat_label: wat hedgefonds Melvin Capital in januari 2021 verloor, geraakt door zijn short op GameStop tijdens de short squeeze van particuliere beleggers (Bloomberg)
---
**Wat betekenen «long» en «short»?** **Long** gaan is de gewone manier: je koopt en verdient als de koers stijgt. **Short** gaan is het omgekeerde: je leent en verkoopt eerst, in de hoop later goedkoper terug te kopen — je verdient als de koers daalt. Het klinkt symmetrisch, maar dat is het niet: met een long verlies je hooguit wat je inlegt, met een short kun je meer verliezen, omdat een koers kan blijven stijgen.

> **Belangrijkste punten**
> - Long = winst als de koers stijgt, maximaal verlies = je inleg. Short = winst als de koers daalt, het verlies heeft geen bovengrens.
> - Shorten kost elke dag extra: rente of leenkosten bij aandelen, [funding]({lang}/blog/funding-rate-explained/) bij crypto-perpetuals.
> - Een «short squeeze» — kopers stromen toe terwijl shorters gedwongen terugkopen — kan koersen heel snel opdrijven, zoals GameStop in januari 2021 liet zien.

## Zo werkt een short, stap voor stap

**Bij aandelen** (via een margerekening bij je broker):

1. **Stap 1 — Lenen.** Je broker leent je aandelen die hij zelf heeft of van andere klanten leent.
2. **Stap 2 — Verkopen.** Je verkoopt de geleende aandelen tegen de koers van vandaag. Het geld blijft als onderpand op je rekening.
3. **Stap 3 — Wachten en betalen.** Zolang de short openstaat betaal je rente op de lening, en keert het bedrijf dividend uit, dan moet jij dat aan de uitlener betalen (SEC).
4. **Stap 4 — Terugkopen.** Later koop je hetzelfde aantal aandelen en geef je ze terug. Koers lager dan bij verkoop → winst. Hoger → verlies.

**Bij crypto** leen je meestal zelf niets. Je opent een short op een [perpetual contract]({lang}/blog/futures-and-perpetual-contracts/): kies op het handelsscherm het contract (bijvoorbeeld BTC-USDT perpetual), stel de [hefboom]({lang}/blog/leverage-explained/) in, typ de grootte en druk op **Sell / Short** in plaats van **Buy / Long**. Controleer vóór het bevestigen twee dingen: de **liquidatieprijs** in het ordervenster (zie [liquidatie]({lang}/blog/liquidation-explained/)) en de huidige funding.

## Een rekenvoorbeeld

Ronde getallen, alleen voor de som.

**Short op een aandeel.** Je shortt 10 aandelen op **$60** ($600).
- De koers zakt naar $40 → je koopt terug voor $400 → winst **$200** (vóór rente en kosten). Dit is het voorbeeld van de SEC zelf.
- De koers stijgt naar $120 → je koopt terug voor $1.200 → verlies **$600** — net zoveel als de hele positie. Bij $180 is het verlies $1.200, het dubbele van wat je verkocht. Er is geen plafond.

**Crypto-short met 5x hefboom.** Je zet $1.000 marge in een BTC-short van $5.000.
- BTC daalt 10% → ongeveer **+$500** (+50% op je marge).
- BTC stijgt 10% → ongeveer **−$500** (−50%).
- BTC stijgt zo'n 18–20% → je marge is bijna op en de exchange **liquideert** de short. Zulke sprongen binnen een dag komen in crypto voor.

Ter vergelijking: een gewone aankoop zonder hefboom van $1.000 kan hooguit $1.000 verliezen, en alleen als de koers naar nul gaat.

## De short squeeze: als shorts zich opstapelen

Als veel handelaren short zitten, dwingt elke stijging sommigen terug te kopen om hun verlies te stoppen. Hun aankopen duwen de koers hoger, wat weer andere shorters dwingt terug te kopen — een kringloop. In januari 2021 steeg het aandeel GameStop, waar hedgefondsen massaal short op zaten, van onder $20 aan het begin van de maand tot een intraday-top van ongeveer $483 op 28 januari, toen particuliere kopers instapten. Melvin Capital, een van de bekendste shorters, verloor die maand ongeveer 53%.

In crypto zie je hetzelfde patroon: als de meeste handelaren met hefboom short zitten, kan een snelle stijging een golf van short-liquidaties veroorzaken. Je kunt zien of de grootste handelaren nu vooral long of short zitten:

{{whales:BTC}}

Wat doen de grootste handelaren? Long- en shortposities van walvissen op BTC, live: [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/).

> **⚠️ Let op**
> - **Iets shorten dat «te duur» is.** Een koers die gek lijkt, kan nog gekker worden. Te vroeg gelijk hebben betekent toch liquidatie.
> - **De aanhoudkosten vergeten.** Rente, leenkosten of funding betaal je elke dag; een short die maandenlang zijwaarts gaat, verliest langzaam geld.
> - **Geen stop-loss op een short.** Omdat het verlies geen plafond heeft, is een short zonder [stop-loss]({lang}/blog/stop-loss-and-take-profit/) de snelste manier om een rekening leeg te maken. De meeste particuliere handelaren met hefboom verliezen geld: in de gegevens die ESMA in 2018 bekeek, verloor 74–89% van de CFD-rekeningen van particulieren geld.

## Wat het betekent als je regelmatig koopt

Koop je elke maand een beetje en houd je vast, dan zit je gewoon long — zonder lening, zonder funding en zonder liquidatieprijs. Shorten is gereedschap voor handelaren, geen stap die een beginner nodig heeft. Als koersen dalen, krijgt een regelmatige koper gewoon meer eenheden voor hetzelfde geld. Huidige koers: Bitcoin {{price:btc}}.

Verder op WhatIfStack: volg de long- en shortposities van de grootste handelaren op de [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/), lees de [Trading-hub]({lang}/trading/), bekijk [Bitcoin]({lang}/btc/) en [Ethereum]({lang}/eth/) en vind alle lessen op de [Leren-pagina]({lang}/learn/).

## Bronnen

- [SEC / Investor.gov: Investor Bulletin — An Introduction to Short Sales](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-introduction-short-sales)
- [Investor.gov glossary: Short squeeze](https://www.investor.gov/introduction-investing/investing-basics/glossary/short-squeeze)
- [Bloomberg: Melvin lost 53% in January, hurt by GameStop, other bets (31 January 2021)](https://www.bloomberg.com/news/articles/2021-01-31/melvin-lost-53-in-january-hurt-by-gamestop-other-bets-dj)
- [Wikipedia: GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Geen beleggingsadvies.*
