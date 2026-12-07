---
title: "Funding rate: waarom je betaalt of betaald wordt voor een perpetual"
description: De funding rate is een kleine betaling tussen longs en shorts om de paar uur. Hoe het werkt, waar je het ziet, een rekenvoorbeeld en de 3 duurste fouten.
date: 2026-12-07T02:25:00Z
category: learn
track: trading
step: 12
assets: btc, eth, hype
stat: 10,95%
stat_label: per jaar — zoveel wordt de standaard funding rate van Binance, 0,01% elke 8 uur, als je die 365 dagen lang bij elke betaling betaalt (fundingregels van Binance)
---
**Wat is de funding rate?** Het is een kleine betaling die handelaren in een [perpetual contract]({lang}/blog/futures-and-perpetual-contracts/) elkaar om de paar uur doen. Is hij **positief**, dan betalen wie op een stijging inzetten (**longs**) aan wie op een daling inzetten (**shorts**); is hij **negatief**, dan betalen de shorts de longs. De beurs gebruikt het om de prijs van de perp dicht bij de echte (spot)koers te houden.

> **Belangrijkste punten**
> - Funding wordt berekend over de **hele positie**, niet over je inleg — met [hefboom]({lang}/blog/leverage-explained/) kan het je margin snel opeten.
> - Je betaalt of ontvangt het alleen als je de positie aanhoudt op het exacte fundingmoment.
> - Een heel hoge funding rate betekent dat één kant overvol is — een waarschuwing, geen signaal om te handelen.

## Waarom funding bestaat

Een gewone future heeft een einddatum, dus op die dag moet de prijs gelijk worden aan de echte koers. Een perpetual loopt nooit af en heeft dus een andere "magneet" nodig. Die magneet is funding:

- Te veel kopers → de perp noteert **boven** spot → funding wordt positief → longs betalen shorts → een long aanhouden wordt duurder, en de prijs wordt omlaag getrokken.
- Te veel verkopers → de perp noteert **onder** spot → funding wordt negatief → shorts betalen longs.

## Hoe de getallen werken

Bij Binance-futures wordt funding standaard elke **8 uur** betaald (00:00, 08:00 en 16:00 UTC). Het tarief bestaat uit twee delen: een vast **rentedeel** van 0,03% per dag (0,01% per 8 uur) en een **premie** — hoe ver de prijs van de perp van de indexprijs af ligt. In een rustige markt staat het tarief vaak precies op 0,01%. Binance kan de interval inkorten tot 1 uur als het tarief zijn maximum raakt. Op Hyperliquid wordt funding **elk uur** betaald.

De formule die je echt nodig hebt, is simpel:

**Fundingbetaling = omvang van de positie × funding rate**

De beurs houdt niets in op funding — het geld gaat van de ene groep handelaren naar de andere.

## Stap voor stap: funding checken voordat je een trade opent

1. **Stap 1 — Zoek de funding-regel** op het perp-scherm, bij de prijs: bijvoorbeeld "Funding / Countdown 0.0100% 03:12:45". De countdown toont de tijd tot de volgende betaling.
2. **Stap 2 — Lees het teken.** Plus = longs betalen. Min = shorts betalen. Ben je van plan long te gaan en is funding +, dan ben jij degene die betaalt.
3. **Stap 3 — Check de interval.** 8 uur, 4 uur of 1 uur? Veel apps tonen het onder "Contractdetails". 0,01% per uur is acht keer zoveel als 0,01% per 8 uur.
4. **Stap 4 — Reken het uit voor je plan.** Omvang van de positie × tarief × aantal betalingen zolang je de positie aanhoudt. Vergelijk de uitkomst met je margin, niet met de positie.
5. **Stap 5 — Bekijk de geschiedenis.** De meeste beurzen tonen een grafiek met de fundinggeschiedenis. Is funding ver boven normaal gesprongen, dan is de markt aan één kant overvol en worden scherpe bewegingen tegen die kant in (en liquidaties) waarschijnlijker.

## Een rekenvoorbeeld

Je opent een **long** BTC-perp ter waarde van **$10.000** met **$1.000** margin (10x). Ronde getallen om makkelijk te rekenen.

| Funding rate (elke 8 uur) | Per betaling | Per dag (3 betalingen) | 30 dagen | Deel van je $1.000 margin |
|---|---|---|---|---|
| +0,01% (rustige markt) | $1 | $3 | $90 | **9%** |
| +0,05% (opgewonden markt) | $5 | $15 | $450 | **45%** |
| −0,01% (shorts betalen) | +$1 voor jou | +$3 | +$90 | +9% |

Zelfs in een rustige markt kost een 10x-long die je een maand aanhoudt ongeveer 9% van je inleg aan funding alleen — vóór handelskosten en voordat de koers ook maar beweegt. Over een jaar loopt 0,01% elke 8 uur op tot 10,95% van de hele positie.

Bitcoin op dit moment: {{price:btc}}. Wat doen de grootste handelaren op perps? Long- en shortposities van walvissen op BTC, live: [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Let op**
> - **De vermenigvuldiger vergeten.** 0,01% klinkt piepklein, maar wordt berekend over de hele positie. Bij 10x hefboom is het 0,1% van je geld bij elke betaling.
> - **Blind negatieve funding "farmen".** Funding opstrijken met een short betekent niets als de koers 10% tegen je in springt. Het koersrisico is veel groter dan de betaling.
> - **Hoge funding als handelssignaal zien.** Het laat drukte zien, geen richting. Een overvolle markt kan langer overvol blijven dan je margin het volhoudt. Bepaal de omvang van elke trade met [de 1%-regel]({lang}/blog/position-size-and-the-1-percent-rule/) en zet een [stop-loss]({lang}/blog/stop-loss-and-take-profit/).

De meeste particuliere handelaren verliezen geld met producten met hefboom — de Europese toezichthouder ESMA stelde vast dat 74–89% van de particuliere CFD-rekeningen geld verloor toen ze die producten in 2018 aan banden legde. Funding is daar nog een extra kostenpost bovenop.

## Wat het betekent als je regelmatig koopt

Koop je elke maand een beetje van een munt op de spotmarkt, dan betaal je nooit funding: geen contract, geen einddatum en geen liquidatie. Funding is alleen een kostenpost voor wie in perpetuals handelt. Wil je de stemming op de markt begrijpen, dan is funding wel handig om naar te kijken — puur als informatie.

Verder op WhatIfStack: kijk of walvissen vooral long of short zitten in de [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/), lees de [Trading-hub]({lang}/trading/), vergelijk [beurzen]({lang}/exchanges/), bekijk [Bitcoin]({lang}/btc/) en vind alle lessen op de [Leren-pagina]({lang}/learn/).

## Bronnen

- [Binance: Introduction to Binance Futures funding rates](https://www.binance.com/en/support/faq/360033525031)
- [Hyperliquid-documentatie: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [CFTC: Crypto asset perpetual contracts — one-pager](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [ESMA: Product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Geen beleggingsadvies.*
