---
title: "Liquidatie: hoe het gebeurt en hoe je je liquidatieprijs berekent"
description: Liquidatie is wanneer de beurs je trade met hefboom sluit omdat je margin bijna op is. De formule, een rekenvoorbeeld en de 3 duurste fouten.
date: 2026-12-07T14:20:00Z
category: learn
track: trading
step: 13
assets: btc, eth, hype
stat: $19 miljard
stat_label: aan crypto-posities met hefboom gedwongen gesloten op 10–11 oktober 2025, bij meer dan 1,6 miljoen accounts — de grootste liquidatiegolf ooit gemeten (CoinGlass-data via CoinGecko)
---
**Wat is liquidatie?** Als je met [hefboom]({lang}/blog/leverage-explained/) handelt, leent de beurs je het grootste deel van de positie. Gaat de koers tegen je in en zakt je eigen geld (de **margin**) tot een klein minimum, dan sluit de beurs je positie gedwongen. Dat gedwongen sluiten heet een **liquidatie** — en het geld dat je in die trade had gestoken, ben je meestal kwijt.

> **Belangrijkste punten**
> - Je liquidatieprijs staat vast op het moment dat je de trade opent — check hem voordat je op "Kopen" of "Verkopen" drukt.
> - Hoe hoger de hefboom, hoe dichterbij: bij 10x kan een daling van ongeveer 9% een long wegvagen.
> - Een [stop-loss]({lang}/blog/stop-loss-and-take-profit/) haalt je er eerder uit, op jouw voorwaarden; liquidatie haalt je eruit op het slechtste moment.

## Hoe liquidatie werkt

Twee woorden die je moet kennen:

- **Initiële margin** — het geld dat je inlegt om de trade te openen. Bij 10x opent $1.000 een positie van $10.000.
- **Onderhoudsmargin** (maintenance margin) — het kleine minimum dat de beurs je laat aanhouden zolang de trade openstaat. Op Hyperliquid is het de helft van de initiële margin bij de maximale hefboom van de munt: 1,25% voor munten met maximaal 40x hefboom. Op Binance is het een percentage dat stijgt met de omvang van de positie.

Als verliezen je margin opeten tot het onderhoudsniveau, grijpt de beurs in. Ze gebruikt de **markprijs** (een eerlijke prijs uit meerdere beurzen), niet de laatste transactie, zodat één vreemde trade je niet zou moeten liquideren. Binance rekent een liquidatievergoeding over het geliquideerde bedrag; Hyperliquid zegt geen vergoeding te rekenen.

## De formule (isolated margin)

Voor een **isolated** positie (alleen de margin van deze trade staat op het spel) is de liquidatieprijs ongeveer:

- **Long:** instapprijs × (1 − 1/hefboom) ÷ (1 − onderhoudsmarginpercentage)
- **Short:** instapprijs × (1 + 1/hefboom) ÷ (1 + onderhoudsmarginpercentage)

Kosten en [fundingbetalingen]({lang}/blog/funding-rate-explained/) schuiven hem langzaam dichter naar de koers. Bij **cross** margin gebruikt de beurs je hele accountsaldo als buffer — de liquidatieprijs ligt verder weg, maar je kunt alles op het account verliezen, niet alleen de margin van één trade.

## Stap voor stap: je liquidatieprijs vinden en beschermen

1. **Stap 1 — Kies isolated margin** in het orderscherm (een schakelaar "Cross / Isolated" bij de hefboominstelling). Als beginner wil je dat het risico van elke trade begrensd is.
2. **Stap 2 — Zet de hefboom laag.** Begin met 2–3x, niet met het maximum dat de schuifregelaar toelaat.
3. **Stap 3 — Lees de "geschatte liquidatieprijs"** ("Est. liquidation price") in het orderscherm voordat je bevestigt. Elke grote beurs toont hem.
4. **Stap 4 — Vergelijk hem met normale koersschommelingen.** Beweegt de munt vaak 5% op een dag en ligt je liquidatie 4% verderop, dan kan de trade op een heel gewone dag sneuvelen.
5. **Stap 5 — Zet ruim daarvoor een stop-loss.** Je stop moet lang vóór de liquidatie afgaan. Bepaal de omvang van de trade met [de 1%-regel]({lang}/blog/position-size-and-the-1-percent-rule/).
6. **Stap 6 — Houd na het openen de margin ratio in de gaten.** Binance raadt aan hem onder 80% te houden; bij 100% begint de liquidatie. Margin bijstorten duwt de liquidatieprijs verder weg; bijkopen in een verliezende trade brengt hem meestal dichterbij.

## Een rekenvoorbeeld

Ronde getallen om te rekenen. Je opent een **long** op BTC op **$100.000**, isolated, onderhoudsmargin **1,25%**:

| Hefboom | Jouw margin voor een positie van $10.000 | Liquidatieprijs | Daling die je liquideert |
|---|---|---|---|
| 2x | $5.000 | $50.633 | −49,4% |
| 5x | $2.000 | $81.013 | −19,0% |
| 10x | $1.000 | $91.139 | −8,9% |
| 20x | $500 | $96.203 | −3,8% |
| 40x | $250 | $98.734 | −1,3% |

Nu de echte geschiedenis: op **10 oktober 2025** zakte Bitcoin van een top van $122.574 naar $104.782 de dag erna — zo'n 14,5%. In die twee dagen werd in de hele markt voor meer dan **$19 miljard** aan posities met hefboom geliquideerd, bij meer dan 1,6 miljoen accounts (CoinGlass-data, gemeld door CoinGecko). Iedereen die dicht bij de top long zat met 10x of meer werd weggevaagd, terwijl Bitcoin zelf nog boven $100.000 stond.

Bitcoin op dit moment: {{price:btc}}. Waar liggen de liquidatieprijzen van de grote traders? Long- en shortposities van walvissen op BTC, live: [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Let op**
> - **Cross margin gebruiken zonder het te begrijpen.** Eén slechte trade kan je hele accountsaldo leegtrekken, niet alleen de margin van die trade.
> - **"Margin bijstorten om hem te redden."** Steeds weer geld in een verliezende trade stoppen maakt van een klein verlies een groot verlies. Bepaal je uitstap voordat je instapt.
> - **Hoge hefboom in een snelle markt.** Liquidatiecascades (gedwongen verkopen die weer andere gedwongen verkopen uitlokken) bewegen de koers binnen minuten — sneller dan jij kunt reageren.

De meeste particuliere traders verliezen geld met producten met hefboom: toen de Europese toezichthouder ESMA in 2018 cfd's aan banden legde, bleek dat 74–89% van de particuliere cfd-rekeningen geld verloor. Veel van die verliezen ontstaan door liquidatie.

## Wat het betekent als je regelmatig koopt

Koop je munten of ETF's beetje bij beetje en zonder hefboom, dan is er **geen liquidatieprijs**. Een daling van 30% doet pijn, maar niemand kan gedwongen verkopen wat jij bezit — je kunt wachten op herstel of blijven kopen. Dat is het grootste praktische verschil tussen beleggen en handelen met hefboom.

Verder op WhatIfStack: kijk welke walvissen dicht bij liquidatie zitten in de [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/), lees de [Trading-hub]({lang}/trading/), bekijk [Bitcoin]({lang}/btc/) en [Ethereum]({lang}/eth/), vergelijk [beurzen]({lang}/exchanges/) en vind alle lessen op de [Leren-pagina]({lang}/learn/).

## Bronnen

- [Hyperliquid-documentatie: Liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- [Binance: liquidatieregels voor Futures](https://www.binance.com/en-AE/support/faq/360033525271)
- [CoinGecko: de cryptocrash van 10 oktober uitgelegd](https://www.coingecko.com/learn/october-10-crypto-crash-explained)
- [ESMA: productinterventiemaatregelen voor cfd's en binaire opties (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Geen beleggingsadvies.*
