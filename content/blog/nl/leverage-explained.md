---
title: "Hefboom bij trading: wat het is en waarom de meeste mensen ermee verliezen"
description: Met een hefboom handel je met geleend geld — bij 10x is 5% koersbeweging 50% van je geld. Hoe het werkt, een voorbeeld, cijfers van toezichthouders en 3 fouten.
date: 2026-12-06T13:45:00Z
category: learn
track: trading
step: 10
assets: btc, eth, spy
stat: 74–89%
stat_label: van de cfd-rekeningen van particulieren verloor geld in de gegevens die ESMA bekeek voordat ze de hefboom in 2018 beperkte
---
**Wat is een hefboom?** Een hefboom betekent dat je handelt met **geleend geld** bovenop je eigen geld. Met een hefboom van 10x bestuurt $100 van jou een positie van $1.000. Elke koersbeweging raakt **jouw** geld dan 10 keer harder — winst en verlies allebei. Vreet het verlies je inleg op, dan sluit de exchange de trade automatisch (een **liquidatie**) en is het geld weg.

> **Belangrijkste punten**
> - Een hefboom vermenigvuldigt het resultaat, niet je vaardigheid: bij 10x kost een beweging van 5% tegen je in 50% van je geld, en een beweging van ~10% kan alles wegvagen.
> - Toezichthouders ontdekten dat de meeste gewone traders met hefboomproducten geld verliezen; daarom heeft Europa de hefboom voor particulieren op crypto-cfd's beperkt tot 2:1.
> - Kosten en funding worden berekend over de **hele** positie, niet over je eigen geld — die groeien dus ook mee met de hefboom.

## Het idee in één minuut

Je eigen geld in een trade met hefboom heet de **margin** (een onderpand dat de lening garandeert). De exchange of broker leent de rest. "10x" of "10:1" betekent dat de positie 10 keer zo groot is als je margin.

- Positie **+10%** bij 10x → je margin **+100%**.
- Positie **−10%** bij 10x → je margin **−100%** — geliquideerd, meestal zelfs iets eerder, omdat de exchange een kleine veiligheidsbuffer aanhoudt.

Een hefboom heeft verschillende namen: **handelen op margin** (lenen bij een broker om meer aandelen te kopen), **futures en perpetual contracts** op crypto-exchanges, en **cfd's** (contracts for difference — weddenschappen op een koers, verkocht door brokers). In de VS mag een broker je meestal hooguit 50% van een aandelenaankoop lenen (dus ongeveer 2x), en hij mag je aandelen zonder te vragen verkopen als je rekening te laag zakt, volgens de beleggerssite van de SEC. Crypto-exchanges bieden vaak 50x, 100x of meer.

In 2018 beperkte de Europese toezichthouder ESMA de hefboom voor particuliere klanten op cfd's: **30:1** voor belangrijke valutaparen, **20:1** voor goud en grote indexen, **5:1** voor losse aandelen en **2:1** voor cryptomunten, plus automatische sluiting als je margin zakt tot de helft van het vereiste bedrag en bescherming tegen een verlies groter dan je inleg.

## Stap voor stap: voordat je ooit een hefboom gebruikt

1. **Stap 1 — Zoek de hefboominstelling.** Op een futuresscherm is het meestal een knop als "10x" of "Cross 20x" naast het orderformulier. Zet hem eerst op **1x–2x**; veel apps starten met een hoge standaardwaarde.
2. **Stap 2 — Kies "isolated" margin.** Isolated betekent dat je alleen het geld in deze trade kunt verliezen; "cross" kan je hele rekeningsaldo gebruiken om een verliezende trade open te houden.
3. **Stap 3 — Lees de liquidatieprijs.** Het orderformulier toont "Liq. price" voordat je bevestigt. Vraag je af: hoe ver ligt die van de koers van vandaag? Als gewone dagelijkse schommelingen hem kunnen raken, is de trade te groot.
4. **Stap 4 — Bepaal de omvang vanuit je stop, niet vanuit de hefboom.** Beslis waar je uitstapt (zie [stop-loss en take-profit]({lang}/blog/stop-loss-and-take-profit/)) en houd het verlies bij die stop op ongeveer 1% van je rekening ([de 1%-regel]({lang}/blog/position-size-and-the-1-percent-rule/)).
5. **Stap 5 — Controleer de kosten.** Kijk naar de handelskosten en de funding rate (een vaste betaling tussen long- en shorttraders bij perpetual contracts). Die worden over de volledige positie berekend.

## Een rekenvoorbeeld

Je hebt **$1.000** en Bitcoin noteert $100.000 (rond getal voor het rekenen).

| | Zonder hefboom | 10x hefboom |
|---|---|---|
| Omvang positie | $1.000 | $10.000 |
| Bitcoin **+5%** | +$50 (+5%) | +$500 (+50%) |
| Bitcoin **−5%** | −$50 (−5%) | −$500 (−50%) |
| Bitcoin **−10%** | −$100 (−10%) | ongeveer −$1.000 — **geliquideerd** |
| Kosten 0,05% bij openen + 0,05% bij sluiten | $1 | $10 |

Zonder hefboom is een daling van 10% een slechte dag en kun je wachten. Met 10x maakt dezelfde daling een einde aan de trade — ook als de koers de volgende ochtend volledig herstelt.

Hoe groot zijn echte bewegingen? Bitcoin nu: {{price:btc}}, {{fromath:btc}} vanaf zijn record. Dagelijkse schommelingen van 5–10% kwamen in zijn geschiedenis vaak voor.

Wat doen de grootste traders nu met hun hefboom? Long- en shortposities van walvissen op BTC, live: [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Let op**
> - **"100x"-reclame.** Een hoge maximale hefboom is een marketingcijfer. Bij 100x kan een beweging van 1% tegen je in de positie al liquideren.
> - **Geld bijstorten om een verliezende trade te redden.** Margin aanvullen om liquidatie te voorkomen maakt het uiteindelijke verlies vaak alleen groter.
> - **"Signalen" en hefboomgoeroes kopiëren.** Screenshots van trades met +500% verbergen de geliquideerde rekeningen. Niemand kan je winst beloven.

## Wat het betekent als je regelmatig koopt

Koop je elke maand een beetje en houd je het vast — bijvoorbeeld [Bitcoin]({lang}/btc/) of een [S&P 500-fonds]({lang}/spy/) — dan heb je helemaal geen hefboom nodig. Zonder hefboom kun je niet geliquideerd worden: een crash doet pijn, maar je bezit nog steeds wat je kocht en kunt wachten. Een hefboom maakt van een langetermijnplan een race tegen de klok. Wil je leren traden, begin dan met een klein, apart potje en 1x.

Verder op WhatIfStack: zie hoe grote traders posities met hefboom openen en sluiten in de [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/), lees de [Trading-hub]({lang}/trading/), vergelijk [exchanges]({lang}/exchanges/), volg je geld in [je portefeuille]({lang}/me/) en vind alle lessen op de [Leren-pagina]({lang}/learn/).

## Bronnen

- [ESMA: ESMA besluit binaire opties te verbieden en cfd's te beperken om particuliere beleggers te beschermen (maart 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [ESMA: ESMA neemt definitieve productinterventiemaatregelen voor cfd's en binaire opties aan (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)
- [Investor.gov (SEC): beleggersbulletin — marginrekeningen begrijpen](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-understanding-margin-accounts)
- [FINRA: marginrekeningen — kernpunten](https://www.finra.org/rules-guidance/key-topics/margin-accounts)

*Geen beleggingsadvies.*
