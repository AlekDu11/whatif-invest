---
title: "Futures en perpetual contracts eenvoudig uitgelegd"
description: Een future is een contract op een koers, niet de munt zelf. Perpetuals lopen nooit af en hebben funding. Hoe ze werken, een voorbeeld en 3 grote fouten.
date: 2026-12-06T13:55:00Z
category: learn
track: trading
step: 11
assets: btc, eth, hype
stat: $6,4 biljoen
stat_label: maandvolume van crypto-perpetual contracts in mei 2025, tegen $35 miljard in januari 2018 (CoinDesk Data via FIA)
---
**Wat zijn futures en perpetuals?** Een **futurecontract** is een afspraak om iets op een vaste datum in de toekomst tegen een vaste prijs te kopen of te verkopen. Je handelt in het **contract**, niet in de waarde zelf. Een **perpetual contract** ("perp") is een crypto-variant van een future **zonder einddatum**: je kunt hem zo lang aanhouden als je wilt, en een kleine, regelmatige betaling – de **funding rate** – houdt de prijs dicht bij de echte (spot)koers.

> **Belangrijkste punten**
> - Met futures en perps bezit je nooit de munt of het vat olie – je wint of verliest alleen geld op de koersverandering.
> - Er wordt bijna altijd met een [hefboom]({lang}/blog/leverage-explained/) in gehandeld, dus een kleine beweging kan je geld wegvagen (liquidatie).
> - Perps rekenen elke paar uur funding af of betalen die uit; aan de drukke kant van de markt lopen die kosten snel op.

## Futures in één minuut

Futures zijn uitgevonden voor boeren en fabrieken. Een boer spreekt in het voorjaar af om in september tarwe te verkopen tegen de prijs van vandaag; een bakkerij spreekt af om die te kopen. Allebei nemen ze onzekerheid weg. Tegenwoordig gebruiken traders futures ook om te speculeren op de prijzen van olie, goud, aandelenindices en bitcoin.

- Een future heeft een **expiratiedatum** (bijvoorbeeld het einde van een maand of kwartaal). Op die dag wordt het contract afgerekend, meestal in geld.
- Om een positie na de expiratie aan te houden moet je **"doorrollen"**: het oude contract sluiten en het volgende openen – elke keer met kosten.
- Je stort alleen **margin** (een onderpand), niet de volledige waarde. Daar komt de hefboom vandaan.

## Perpetuals in één minuut

Perpetual contracts werden in 2016 voor het eerst gelanceerd door de crypto-exchange BitMEX. De Amerikaanse derivatentoezichthouder, de CFTC, noemt ze wereldwijd de dominante vorm van handel in cryptoderivaten.

- **Geen expiratie.** Je houdt de positie aan tot je hem sluit – of tot je wordt geliquideerd.
- **Funding rate.** Elke paar uur betalen traders aan de ene kant de traders aan de andere kant. Handelt de perp **boven** de spotkoers (te veel kopers, "longs"), dan betalen longs aan shorts. Handelt hij **eronder**, dan betalen shorts aan longs. Zo wordt de prijs terug richting spot getrokken.
- **Hoe vaak.** Offshore-exchanges rekenen funding vaak elke 8 uur af; Hyperliquid elk uur. Funding wordt berekend over de **hele positie**, niet alleen over je margin.
- **24/7.** Perps worden de klok rond verhandeld, ook in het weekend, wanneer de liquiditeit laag kan zijn.

## Stap voor stap: een perp-scherm lezen voordat je ergens op drukt

1. **Stap 1 — Zoek de naam van het contract.** Iets als "BTC-USDT Perpetual" of "BTC-PERP". "Perpetual" betekent geen expiratie; een datum (bijvoorbeeld "BTC 0327") betekent een future met einddatum.
2. **Stap 2 — Vergelijk twee prijzen.** De "Mark price" (gebruikt voor liquidaties) en de "Index" of "Spot". Een groot verschil betekent dat de markt eenzijdig is.
3. **Stap 3 — Lees de funding-regel.** Bijvoorbeeld "Funding 0.01% / 8h, next in 02:14". Positief = longs betalen. Vermenigvuldig met de omvang van de positie om je kosten te zien.
4. **Stap 4 — Stel de hefboom en de margin-modus in.** Zet de hefboom op 1x–2x en kies "isolated" (geïsoleerd), zodat alleen het geld van deze trade op het spel staat.
5. **Stap 5 — Controleer de liquidatieprijs** in het orderformulier en je exit (zie [stop-loss en take-profit]({lang}/blog/stop-loss-and-take-profit/)). Bepaal de omvang van de trade met [de 1%-regel]({lang}/blog/position-size-and-the-1-percent-rule/).

## Een rekenvoorbeeld

Je opent een **long** BTC-perpetual ter waarde van **$5.000** met **$1.000** margin (5x). De funding is **+0,01% elke 8 uur** (ronde getallen om makkelijk te rekenen).

| | Bedrag |
|---|---|
| Funding per betaling: $5.000 × 0,01% | $0,50 |
| Per dag (3 betalingen) | $1,50 |
| Per 30 dagen | ongeveer $45 = **4,5% van je $1.000 margin** |
| Handelskosten: 0,05% bij openen + 0,05% bij sluiten | $5 |
| Bitcoin −10% | −$500 = **−50% van je margin** |
| Bitcoin ongeveer −20% | margin weg – **geliquideerd** |

Let op: zelfs als de koers een maand lang nergens heen gaat, sta je ongeveer 5% in de min, alleen door funding en kosten. Als de markt erg opgewonden is, kan de funding meerdere keren hoger zijn.

Bitcoin nu: {{price:btc}}, {{fromath:btc}} van zijn record. Wat doen de grootste traders op perps? Long- en shortposities van walvissen op BTC, live: [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Let op**
> - **Funding vergeten.** Een perp wekenlang aanhouden kan meer kosten dan de handelskosten. Het is huur die je elke paar uur betaalt.
> - **Hoge standaardhefboom.** Veel apps openen het futuresscherm op 10x–20x. Zet hem lager vóór je eerste order.
> - **"Een perp is hetzelfde als de munt kopen".** Nee: je bezit niets, je kunt bij een korte piek worden geliquideerd en je kunt de munt niet opnemen naar je [eigen wallet]({lang}/blog/how-to-withdraw-crypto-to-your-own-wallet/).

## Wat het betekent als je regelmatig koopt

Als je elke maand een beetje koopt en vasthoudt – bijvoorbeeld [bitcoin]({lang}/btc/) op de spotmarkt – heb je geen futures of perps nodig. Spot kopen kent geen funding, geen expiratie en geen liquidatie. Toezichthouders waarschuwen herhaaldelijk dat de meeste particuliere traders met hefboomproducten geld verliezen; wil je het leren, gebruik dan een heel klein apart potje en 1x.

Verder op WhatIfStack: zie hoe grote traders perp-posities openen en sluiten in de [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/), lees de [Trading-hub]({lang}/trading/), vergelijk [exchanges]({lang}/exchanges/), volg je geld in [je portefeuille]({lang}/me/) en vind alle lessen op de [Leren-pagina]({lang}/learn/).

## Bronnen

- [CFTC: Crypto asset perpetual contracts — one-pager (Office of Customer Education and Outreach)](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [FIA MarketVoice: Explainer — perpetual futures contracts (24 september 2025)](https://www.fia.org/marketvoice/articles/explainer-perpetual-futures-contracts)
- [Hyperliquid docs: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [ESMA: Product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Geen beleggingsadvies.*
