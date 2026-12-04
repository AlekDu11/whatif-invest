---
title: "Voortschrijdend gemiddelde (MA 50 en MA 200) uitgelegd zonder jargon"
description: Een voortschrijdend gemiddelde is de gemiddelde koers van N dagen als lijn. MA 50/200 in 4 stappen, golden en death cross, een echt voorbeeld, 3 fouten.
date: 2026-12-04T03:50:00Z
category: learn
track: trading
step: 6
assets: btc, spy
stat: 14 april 2025
stat_label: de "death cross" van de S&P 500 — eind juni 2025 stond de index alweer op een record
---
**Wat is een voortschrijdend gemiddelde?** Het is de gemiddelde slotkoers van de laatste N dagen (bijvoorbeeld 50 of 200), elke dag opnieuw berekend en als een vloeiende lijn over de grafiek getekend. Het verbergt de dagelijkse ruis, zodat je de richting van de trend ziet — maar omdat het uit oude koersen bestaat, reageert het altijd te laat.

> **Belangrijkste punten**
> - **MA 50** = gemiddelde van de laatste 50 dagelijkse slotkoersen (de kortere trend). **MA 200** = gemiddelde van de laatste 200 (de lange trend).
> - Een koers **boven** een stijgende MA 200 heet meestal een opwaartse trend; een koers **onder** een dalende MA 200 een neerwaartse trend.
> - Een **golden cross** (MA 50 kruist boven de MA 200) en een **death cross** (kruist eronder) zijn bekende signalen — maar ze komen laat en zitten er vaak naast. Het zijn geen koop- of verkooporders.

## Hoe het werkt, in één minuut

Neem de laatste 5 slotkoersen: 10, 11, 12, 11, 13. Tel ze op (57) en deel door 5: het 5-daags gemiddelde is 11,4. Morgen haal je de oudste koers weg, voeg je de nieuwste toe en reken je opnieuw — het gemiddelde "schuift op". Eén stip per dag, en je hebt een lijn.

Dat is een **enkelvoudig voortschrijdend gemiddelde (SMA)**. Er is ook een **exponentieel voortschrijdend gemiddelde (EMA)**, dat de laatste dagen zwaarder laat wegen en dus iets sneller draait. Fidelity beschrijft ze allebei en merkt op dat het 50-daags gemiddelde recente bewegingen dichter volgt, terwijl het 200-daags gemiddelde de langetermijntrend gladstrijkt.

## Stap voor stap: zet MA 50 en MA 200 op een grafiek

1. **Stap 1 — Open een grafiek,** bijvoorbeeld [Bitcoin]({lang}/btc/) of het S&P 500-fonds [SPY]({lang}/spy/), en kies het **dag**tijdsframe ("1D").
2. **Stap 2 — Klik op "Indicatoren"** boven in de TradingView-grafiek, typ "Moving Average" en kies "Moving Average" (enkelvoudig). Doe dat twee keer.
3. **Stap 3 — Stel de lengte in.** Klik op het tandwieltje naast de naam van elke lijn: zet de ene op **50** en de andere op **200**. Geef ze verschillende kleuren.
4. **Stap 4 — Lees drie dingen af:**
   - Staat de koers **boven of onder** de MA 200?
   - Wijst de MA 200 **omhoog, loopt hij vlak of daalt hij**?
   - Hoe liggen de lijnen **ten opzichte van elkaar**? Een MA 50 boven de MA 200 betekent meestal dat de recente trend sterker is dan de lange.
5. **Stap 5 — Zie de lijnen als zones, niet als muren.** De koers pauzeert vaak rond een belangrijk gemiddelde (dat kan werken als [steun of weerstand]({lang}/blog/support-and-resistance/)), maar snijdt er ook geregeld dwars doorheen.

## Een echt voorbeeld: de S&P 500 in 2025

Begin april 2025 daalden Amerikaanse aandelen hard na de aankondiging van nieuwe importheffingen. Op **14 april 2025** zakte het 50-daags gemiddelde van de S&P 500 onder het 200-daags gemiddelde — een "death cross". Wie op dat signaal verkocht, verkocht nadat het grootste deel van de daling al achter de rug was: eind juni 2025 stond de index weer op een recordhoogte, en de 50-daagse lijn stond op het punt weer boven de 200-daagse te komen.

De geschiedenis werkt twee kanten op. Death crosses verschenen ook vóór de beurscrashes van 2000 en 2007–2008, en na die van maart 2022 duurde het ongeveer 11 maanden voordat er weer een golden cross kwam. Eén kruising vertelt wat er met de trend *is gebeurd*, niet wat er *gaat gebeuren*.

De koers van Bitcoin nu: {{price:btc}}. Zet de twee lijnen op de grafiek en kijk waar ze vandaag staan.

Wat doen de grootste traders nu met BTC? Long- en shortposities van walvissen, live: [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/).

{{whales:BTC}}

> **⚠️ Let op**
> - **Op elke kruising handelen.** In een zijwaartse markt kruist de koers de gemiddelden steeds opnieuw, en elke keer is dat een klein verlies plus kosten. Voortschrijdende gemiddelden werken het best in duidelijke trends; in een onrustige markt geven ze veel valse signalen.
> - **Vergeten dat ze achterlopen.** Een 200-daagse lijn reageert op dingen van maanden geleden. Tegen de tijd dat hij draait, is een groot deel van de beweging vaak al voorbij.
> - **Hefboom toevoegen omdat "de trend omhoog is".** Geleend geld maakt van een normale terugval naar het gemiddelde een liquidatie. De Europese toezichthouder ESMA stelde vast dat 74–89% van de CFD-rekeningen van particulieren geld verloor — de meeste met hefboom.

## Wat het betekent als je regelmatig koopt

Beleg je elke maand een vast bedrag, dan heb je kruisingen helemaal niet nodig. De MA 200 kan wel een rustig ijkpunt zijn: een koers ver erboven betekent dat je koopt na een sterke stijging, een koers eronder dat je koopt in een zwakke periode — wat voor een regelmatige langetermijnkoper gewoon meer stukken voor hetzelfde geld betekent. Houd je aan je plan.

Verder op WhatIfStack: verken de [tradinghub]({lang}/trading/), volg live posities op de [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/), zet beleggingen op je [volglijst]({lang}/me/) en vind alle lessen op de [Leren-pagina]({lang}/learn/).

## Bronnen

- [Fidelity: How to use moving averages](https://www.fidelity.com/viewpoints/active-investor/moving-averages)
- [Nasdaq / MarketBeat: S&P 500 and Nasdaq-100 flashed death crosses (April 2025)](https://www.nasdaq.com/articles/sp-500-and-nasdaq-100-flashed-death-crosses-should-you-worry)
- [ESMA: product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Geen beleggingsadvies.*
