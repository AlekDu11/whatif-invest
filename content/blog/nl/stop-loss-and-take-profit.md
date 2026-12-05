---
title: "Stop-loss en take-profit: zo stel je ze in, stap voor stap"
description: Een stop-loss verkoopt automatisch om je verlies te beperken, een take-profit om winst vast te zetten. Beide instellen in 5 stappen, een voorbeeld en 3 fouten.
date: 2026-12-05T13:45:00Z
category: learn
track: trading
step: 9
assets: btc, spy
stat: "1 : 2"
stat_label: voorbeeld van risico-rendementsverhouding — riskeer $20 om op $40 te mikken; dan mag je 2 van de 3 trades fout zitten en speel je quitte (vóór kosten)
---
**Wat zijn een stop-loss en een take-profit?** Een **stop-loss** is een order die automatisch verkoopt als de koers zakt naar een niveau dat jij kiest, zodat een slechte trade alleen kost wat je had gepland. Een **take-profit** is een order die automatisch verkoopt als de koers stijgt tot je doel, zodat winst vaststaat zonder dat je naar het scherm hoeft te kijken. Stel ze allebei in **op het moment dat je de trade opent**, niet later.

> **Belangrijkste punten**
> - Zet de stop waar je idee duidelijk fout blijkt (bijvoorbeeld net onder een steunniveau), niet op een willekeurig rond getal of een bedrag dat "pijn doet".
> - Een stop-loss garandeert een **verkoop**, geen **prijs**: bij een koersgat of crash kan hij flink onder jouw niveau worden uitgevoerd.
> - Vergelijk de afstand tot de take-profit met de afstand tot de stop. Bij 1 : 2 riskeer je $1 om op $2 te mikken.

Eerst het eerlijke deel: de meeste mensen die traden, verliezen geld. De Europese toezichthouder ESMA stelde vast dat 74–89% van de particuliere rekeningen die in cfd's handelen (gehevelde weddenschappen op koersen) geld verloor. Stops en koersdoelen maken je niet winstgevend — ze houden verliezen klein en beslissingen gepland.

## Het idee in één minuut

Als je koopt, tellen drie prijzen:

- **Instap** — waar je koopt.
- **Stop-loss** — onder de instap. "Komt de koers hier, dan zat ik fout; verkopen."
- **Take-profit** — boven de instap. "Komt de koers hier, dan ben ik tevreden; verkopen."

De beleggerssite van de Amerikaanse toezichthouder legt uit dat een stoporder een **marktorder** wordt zodra de stopprijs is bereikt — hij verkoopt tegen de eerstvolgende beschikbare prijs. Een **stop-limitorder** wordt juist een limietorder: hij verkoopt nooit onder jouw limiet, maar bij een snelle daling misschien helemaal niet. Een **trailing stop** schuift mee omhoog als de koers stijgt (bijvoorbeeld altijd 10% onder de hoogste koers) en gaat nooit omlaag.

De **risico-rendementsverhouding** vergelijkt de twee afstanden. Stop $2 verderop en doel $4 verderop = 1 : 2.

## Stap voor stap: stel een stop-loss en take-profit in

1. **Stap 1 — Beslis vóór je koopt.** Schrijf instap, stop en doel op. Kun je niet zeggen waar je fout zou zitten, open de trade dan niet.
2. **Stap 2 — Zet de stop op een logisch niveau:** net onder een recent dieptepunt of een [steunniveau]({lang}/blog/support-and-resistance/) waar de koers eerder opveerde. Laat wat ruimte, zodat gewone schommelingen hem niet raken.
3. **Stap 3 — Bepaal je positiegrootte vanaf de stop.** Gebruik de [1%-regel]({lang}/blog/position-size-and-the-1-percent-rule/): bedrag dat je wilt riskeren ÷ afstand tot de stop = hoeveel je koopt.
4. **Stap 4 — Stel het doel vast.** Kies een niveau dat minstens twee keer zo ver weg ligt als de stop (1 : 2), liefst bij een weerstandsniveau waar eerder verkopers opdoken. Ligt de dichtstbijzijnde weerstand dichterbij, dan is de trade het misschien gewoon niet waard.
5. **Stap 5 — Voer beide orders in de app in.** Bij de meeste exchanges en brokers open je het orderformulier en zoek je naar "TP/SL", "Stop-loss / Take-profit" of "bracketorder"; vul de triggerprijzen in en controleer daarna in de lijst met open orders of ze er echt allebei staan. Op Hyperliquid bijvoorbeeld wordt TP/SL getriggerd op de **mark price** (een eerlijke referentieprijs) en accepteren markt-TP/SL-orders tot 10% slippage, volgens de documentatie.

## Een rekenvoorbeeld

Je hebt een tradingaccount van $2.000 en riskeert 1% = **$20** per trade. Een munt noteert **$50**; hij veerde twee keer op rond $47.

| | Prijs | Afstand | Resultaat voor 5 munten |
|---|---|---|---|
| Instap | $50 | — | $250 ingezet |
| Stop-loss | $46 | $4 lager | **−$20** (1% van het account) |
| Take-profit | $58 | $8 hoger | **+$40** (2% van het account) |

Risico $4, rendement $8 → **1 : 2**. Nu de rekensom die dit nuttig maakt: bij 1 : 2 verlies je $20 als je fout zit en win je $40 als je gelijk hebt. Op 3 trades geven 2 verliezen (−$40) en 1 winst (+$40) = quitte vóór kosten. Je hoeft dus niet het grootste deel van de tijd gelijk te hebben — maar kosten en slippage (een slechtere prijs dan gepland) leggen het break-evenpunt hoger.

En de waarschuwing in cijfers: komt er 's nachts slecht nieuws en opent de munt op **$42**, dan verkoopt een gewone stop op $46 rond $42. Je verlies is dan 5 × $8 = $40, twee keer zoveel als gepland. Daarom houd je je positie klein en blijf je weg van hefboom zolang je nog leert.

Ter vergelijking, Bitcoin nu: {{price:btc}}, {{fromath:btc}} vanaf zijn record — bewegingen van die omvang zijn precies de reden dat de stop vooraf moet staan, niet achteraf.

> **⚠️ Let op**
> - **De stop omlaag zetten** als de koers in de buurt komt ("hij veert wel weer op"). Zo wordt een gepland verlies van 1% er een van 5% of meer. Een stop mag je alleen **omhoog** verplaatsen (richting winst), nooit omlaag.
> - **Te krappe stops.** Een stop op 0,5% bij een munt die 5% per dag schommelt, wordt geraakt door gewone ruis. Kijk eerst hoeveel de koers normaal beweegt.
> - **Geen stop met hefboom.** Met geleend geld kan de exchange je positie sluiten (liquideren) voordat je reageert. Zie hoe dat echte traders overkomt in de [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/).

## Wat het betekent als je regelmatig koopt

Koop je elke maand een beetje en houd je het jaren vast — een breed [S&P 500-fonds]({lang}/spy/) of [Bitcoin]({lang}/btc/) — dan heb je meestal **geen** stop-loss nodig: een stop zou je bij elke normale dip uit je langetermijnplan gooien. Stops en koersdoelen zijn gereedschap voor het aparte, kleine potje geld dat je voor kortetermijntrades gebruikt. Houd die twee potjes gescheiden.

Verder op WhatIfStack: zie hoe posities van grote traders gesloten worden in de [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/), lees de [Trading-hub]({lang}/trading/), volg je posities in [je portefeuille]({lang}/me/) en vind alle lessen op de [Leren-pagina]({lang}/learn/).

## Bronnen

- [Investor.gov (SEC): beleggersbulletin — stop-, stop-limit- en trailing-stoporders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [ESMA: productinterventiemaatregelen voor cfd's en binaire opties (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Hyperliquid-documentatie: take-profit- en stop-lossorders (TP/SL)](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/take-profit-and-stop-loss-orders-tp-sl)
- [FINRA: vaak intraday handelen — de basis](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Geen beleggingsadvies.*
