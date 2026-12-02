---
title: "Het orderboek en de spread: zo lees je ze, stap voor stap"
description: Wat de groene en rode lijsten op een handelsscherm betekenen, hoe de spread en een dun orderboek je geld kosten, met een rekenvoorbeeld en 3 fouten.
date: 2026-12-02T15:25:00Z
category: learn
track: trading
step: 3
assets: btc, aapl
stat: 5%
stat_label: direct kwijt bij $100 kopen en terugverkopen als de spread van een kleine coin 0,095 / 0,100 is
---
**Wat is een orderboek?** Het is de live lijst van iedereen die wacht om te kopen (biedingen, bids, meestal groen) en iedereen die wacht om te verkopen (laten, asks, meestal rood), per prijs. De **spread** is het verschil tussen het beste bod en de beste laat — verborgen kosten die je betaalt elke keer dat je tegen de marktprijs koopt of verkoopt.

> **Key takeaways**
> - De beste ask is de laagste prijs waarvoor je nu meteen kunt kopen; de beste bid is de hoogste prijs waarvoor je nu meteen kunt verkopen.
> - De spread is een kostenpost: bij een grote coin of een groot aandeel piepklein, bij een kleine coin soms 5% of meer.
> - Een grote marktorder 'eet' meerdere prijsniveaus van het boek op, waardoor de gemiddelde prijs slechter uitvalt dan de prijs op je scherm (slippage).

## Het scherm, in gewone taal

Open het handelsscherm van een willekeurige exchange of broker en je ziet twee kolommen met getallen:

- **Asks (rood, boven):** prijzen en hoeveelheden van verkopers. De laagste is de **beste ask**.
- **Bids (groen, onder):** prijzen en hoeveelheden van kopers. De hoogste is de **beste bid**.
- **De middelste regel:** de prijs van de laatste transactie, wat de meeste apps als 'de prijs' tonen.
- **Diepte** (hoeveel er op elk niveau wacht): lange balken = veel orders, korte balken = weinig. Veel apps tekenen ook een **dieptegrafiek** — twee 'heuvels' met daartussen de spread.

Elke **limietorder** (zie de vorige les over ordertypes) staat in dit boek tot iemand hem accepteert. Een **marktorder** neemt de beste orders die al klaarliggen.

## Een rekenvoorbeeld (voorbeeldgetallen)

Stel dat het orderboek van een coin er zo uitziet:

| Kant | Prijs | Hoeveelheid |
|---|---|---|
| Ask | $100.050 | 0,5 |
| Ask | $100.010 | 0,2 |
| Ask (beste) | $100.000 | 0,1 |
| Bid (beste) | $99.990 | 0,3 |
| Bid | $99.950 | 0,6 |

- **Spread:** $100.000 − $99.990 = **$10**, ongeveer 0,01%. Een diepe, liquide markt.
- **Je drukt op Marktorder kopen 0,5.** De order neemt 0,1 tegen $100.000 ($10.000), 0,2 tegen $100.010 ($20.002) en de overige 0,2 tegen $100.050 ($20.010). Totaal **$50.012**, gemiddeld **$100.024** — $24 boven de 'prijs' die je zag, nog vóór kosten. Dat is **slippage**.
- **Bij een kleine coin:** beste bid $0,095, beste ask $0,100. Je koopt voor $100 → 1.000 tokens. Je verkoopt ze meteen terug → $95. Je bent **5%** kwijt alleen aan de spread, terwijl de prijs niet eens bewoog.

Kijk bij echte beleggingen altijd naar het live boek: Bitcoin staat nu op {{price:btc}}, en op een grote exchange is de spread meestal een heel klein deel van een procent; een groot aandeel zoals [Apple]({lang}/aapl/) tijdens normale beursuren ook. Kleine coins en kleine bedrijven kunnen heel anders zijn.

## Stap voor stap: lees het boek voordat je handelt

1. **Stap 1 — Open het handelsscherm** en zoek het tabblad 'Orderboek' / 'Order book' (op de telefoon vaak verstopt achter een klein 'Book'- of lijsticoontje).
2. **Stap 2 — Zoek de beste bid en beste ask** — de twee getallen het dichtst bij de middelste regel.
3. **Stap 3 — Bereken de spread in %:** (ask − bid) ÷ ask × 100. Onder 0,1% is prima voor een beginner; boven 1% is duur; boven 3% — denk twee keer na.
4. **Stap 4 — Controleer de diepte** aan de kant die je raakt: koop je, tel dan de hoeveelheden aan de ask-kant op tot ze je order dekken. Gaat je order door veel niveaus, dan wordt de gemiddelde prijs slechter.
5. **Stap 5 — Gebruik een limietorder** in een dun boek: zet je prijs op of net boven de beste ask, zodat je nooit meer betaalt dan gepland.
6. **Stap 6 — Kijk opnieuw op drukke momenten.** Spreads worden breder 's nachts, in het weekend op sommige markten, buiten beursuren en bij groot nieuws.

> **⚠️ Let op**
> - **Marktorders op kleine coins.** Een dun boek plus een brede spread kan je met één klik 5–20% kosten. Gebruik limietorders.
> - **Vertrouwen op een 'muur'.** Een enorme order in het boek kan binnen een seconde verdwijnen (sommige handelaren plaatsen nepmuren; dat heet spoofing en is verboden op gereguleerde markten). Het boek toont bedoelingen, geen beloftes.
> - **De spread vergeten in je berekening.** Kosten + spread + slippage betaal je bij elke aankoop en elke verkoop. Vaak handelen vermenigvuldigt ze — een van de redenen waarom toezichthouders zoals ESMA vaststelden dat de meeste particuliere rekeningen die met hefboom in CFD's handelen geld verliezen.

## Wat het betekent als je regelmatig koopt

Koop je elke maand een beetje en houd je vast, dan is de spread op grote beleggingen een piepkleine, eenmalige kostenpost — veel kleiner dan voor iemand die elke dag in en uit gaat. Blijf bij liquide beleggingen, vermijd marktorders in dunne markten, en de spread doet er nauwelijks toe. Zo zou $10 per dag in Bitcoin gedurende 3 jaar nu {{dca:btc:3}} waard zijn voor {{dcainv:3}} inleg — resultaten uit het verleden, geen voorspelling.

Op WhatIfStack: zie hoe de grootste handelaren zich positioneren in de [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/), bekijk de [trading-hub]({lang}/trading/), vergelijk [exchanges]({lang}/exchanges/) op kosten en volume en vind alle lessen op de [Leren-pagina]({lang}/learn/).

## Bronnen

- [Investor.gov (SEC): bied-laatspread (bid-ask spread)](https://www.investor.gov/introduction-investing/investing-basics/glossary/bid-ask-spread)
- [Binance Support: orderboek en marktdiepte begrijpen](https://www.binance.com/en/support/faq/detail/da311403b10347f09ff783a2525c8aa6)
- [Coinbase Learn: wat is een orderboek?](https://www.coinbase.com/learn/advanced-trading/what-is-an-order-book)
- [ESMA: verbod op binaire opties en beperking van CFD's (2018)](https://www.esma.europa.eu/node/84933)

*Geen beleggingsadvies.*
