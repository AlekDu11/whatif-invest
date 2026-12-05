---
title: "Positiegrootte en de 1%-regel: hoeveel riskeer je per trade"
description: De 1%-regel: gaat een trade mis, dan verlies je hooguit 1% van je account. Positiegrootte berekenen in 5 stappen, met een voorbeeld en de 3 grootste fouten.
date: 2026-12-05T03:50:00Z
category: learn
track: trading
step: 8
assets: btc, spy
stat: −9.6%
stat_label: account na 10 verliezende trades op rij met elk 1% risico — met 10% per trade zou het −65% zijn
---
**Hoeveel moet je per trade riskeren?** Veel tradinggidsen gebruiken de **1%-regel**: gaat de trade mis en wordt je stop-loss geraakt, dan verlies je niet meer dan 1% van je hele tradingaccount. Je **positiegrootte** (hoeveel je koopt) reken je uit vanaf die grens — niet vanaf hoe zeker je je voelt.

> **Belangrijkste punten**
> - **Risico ≠ positiegrootte.** Risico is wat je verliest als je stop-loss wordt geraakt; de positie zelf kan veel groter zijn dan 1% van je account.
> - **Formule:** positiegrootte = (account × 1%) ÷ (instapprijs − stopprijs).
> - Weinig risico per trade laat je een slechte reeks overleven: 10 verliezen op rij van 1% kosten ongeveer 9,6% van je account; van 10% ongeveer 65%.

Eerst eerlijk: de meeste mensen die traden, verliezen geld. De Europese toezichthouder ESMA stelde vast dat 74–89% van de CFD-rekeningen van particulieren (CFD's zijn weddenschappen met hefboom op koersen) verlies maakte. De 1%-regel maakt je niet winstgevend — hij voorkomt alleen dat één slecht idee je account wegvaagt.

## Het idee in één minuut

Een **stop-loss** (een order die automatisch verkoopt als de koers zakt naar een niveau dat jij kiest) bepaalt waar je toegeeft dat je fout zat. De **afstand** tussen je aankoopprijs en je stop laat zien hoeveel je verliest per munt of aandeel. Deel het bedrag dat je wilt riskeren door die afstand en je weet hoeveel munten of aandelen je koopt.

Ruime stop → kleinere positie. Krappe stop → grotere positie. Het bedrag op het spel blijft gelijk.

## Stap voor stap: bereken je positiegrootte

1. **Stap 1 — Noteer de grootte van je tradingaccount.** Alleen geld dat je apart hebt gezet om te traden, niet je spaargeld. Voorbeeld: **$2.000**.
2. **Stap 2 — Kies je risico per trade.** 1% is gebruikelijk; beginners nemen vaak 0,5%. 1% van $2.000 = **$20**. Meer wil je op deze trade niet verliezen.
3. **Stap 3 — Kies je stop-loss vóór je koopt.** Leg hem waar je idee duidelijk niet klopt, bijvoorbeeld net onder een [steunniveau]({lang}/blog/support-and-resistance/) in de grafiek — niet op een willekeurig rond getal.
4. **Stap 4 — Meet de afstand** van je instapprijs tot de stop, per munt of aandeel.
5. **Stap 5 — Deel:** bedrag op het spel ÷ afstand = aantal stuks. Plaats daarna de order **en de stop-loss tegelijk**, en reken de 1% opnieuw uit als je account groeit of krimpt.

## Een rekenvoorbeeld

Je hebt $2.000 en wilt een munt kopen die op **$50** staat. Je stop komt op **$46**, onder een niveau waar de koers twee keer terugveerde.

| | Bedrag |
|---|---|
| Risico per trade (1% van $2.000) | $20 |
| Afstand tot de stop ($50 − $46) | $4 per munt |
| Positiegrootte ($20 ÷ $4) | **5 munten** |
| Ingezet geld (5 × $50) | $250 (12,5% van het account) |

Zakt de koers naar $46, dan verlies je 5 × $4 = $20 — precies 1% (plus een kleine transactiekost). Wie **de volle $2.000** in dezelfde trade stopte met dezelfde stop, verloor $160 of 8% op één idee.

Nu de verliesreeks. Ook goede traders verliezen soms 10 keer op rij:

| Risico per trade | Na 10 verliezen op rij | Winst nodig om alleen terug te komen |
|---|---|---|
| 1% | 0,99¹⁰ ≈ 90,4% over (−9,6%) | ongeveer +10,6% |
| 10% | 0,9¹⁰ ≈ 34,9% over (−65%) | ongeveer +187% |

Dat is het hele punt van de regel: hoe dieper het verlies, hoe moeilijker je het terugwint.

**Hefboom** (handelen met geleend geld) verandert de risicoberekening niet: met 10× hefboom heeft dezelfde positie van 5 munten maar $25 eigen geld nodig, maar als de stop wordt geraakt verlies je nog steeds $20. Het gevaar: met te veel hefboom kan de beurs je positie **vóór** je stop sluiten (liquideren). Zie hoe dat bij echte traders gaat in de [Hyperliquid walvis-tracker]({lang}/trading/hyperliquid/).

> **⚠️ Let op**
> - **Grootte op gevoel.** „Ik weet het zeker, ik ga er groot in” — zo wist één trade maanden werk uit. De stopafstand bepaalt de grootte, niet je zelfvertrouwen.
> - **De stop verder wegzetten** als de koers dichterbij komt. Je 1% wordt ongemerkt 3% of 5%. Bepaal de stop vóór je koopt en laat hem staan.
> - **Geloven dat de stop altijd op jouw prijs wordt uitgevoerd.** De beleggerssite van de Amerikaanse toezichthouder waarschuwt: een stoporder wordt een marktorder. Bij een snelle daling of een koersgat kun je flink onder je stop verkopen. Houd daar ruimte voor.

## Wat het betekent als je regelmatig koopt

Koop je gewoon elke maand een beetje en houd je vast, bijvoorbeeld een breed [S&P 500-fonds]({lang}/spy/) of [bitcoin]({lang}/btc/), dan beleg je en trade je niet: er is geen stop-loss en geen positieformule, en je „risicobeheer” is alleen kopen wat je jaren kunt laten staan. De 1%-regel is voor het aparte potje waarmee je kortetermijntrades doet. Houd de twee gescheiden.

Verder op WhatIfStack: zie hoe grote traders posities opbouwen en verliezen in de [Hyperliquid walvis-tracker]({lang}/trading/hyperliquid/), lees de [Trading-sectie]({lang}/trading/), volg je posities in [je portefeuille]({lang}/me/) en vind alle lessen op de [Leren-pagina]({lang}/learn/).

## Bronnen

- [ESMA: productinterventiemaatregelen voor CFD's en binaire opties (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Investor.gov (SEC): Investor bulletin — stop, stop-limit and trailing stop orders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [FINRA: Frequent intraday trading — understanding the basics](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Geen beleggingsadvies.*
