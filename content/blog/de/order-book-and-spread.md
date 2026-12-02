---
title: "Orderbuch und Spread: so liest du sie – Schritt für Schritt"
description: Was die grüne und die rote Liste auf dem Handelsbildschirm bedeuten, wie Spread und ein dünnes Orderbuch dich Geld kosten – mit Beispiel und 3 Fehlern.
date: 2026-12-02T15:25:00Z
category: learn
track: trading
step: 3
assets: btc, aapl
stat: 5%
stat_label: sofort verloren beim Kauf und Verkauf für 100 $, wenn der Spread eines kleinen Coins 0,095 / 0,100 beträgt
---
**Was ist ein Orderbuch?** Es ist die Live-Liste aller, die kaufen wollen (Bids/Geldkurse, meist grün), und aller, die verkaufen wollen (Asks/Briefkurse, meist rot) – zu jedem Preis. Der **Spread** ist der Abstand zwischen bestem Bid und bestem Ask: versteckte Kosten, die du jedes Mal zahlst, wenn du „billigst“ bzw. zum Marktpreis kaufst oder verkaufst.

> **Das Wichtigste**
> - Der beste Ask ist der günstigste Preis, zu dem du jetzt sofort kaufen kannst; der beste Bid der höchste Preis, zu dem du jetzt sofort verkaufen kannst.
> - Der Spread kostet: Bei großen Coins oder Aktien ist er winzig, bei kleinen Coins können es 5 % und mehr sein.
> - Eine große Market-Order „frisst“ mehrere Preisstufen des Orderbuchs, der Durchschnittspreis wird schlechter als auf dem Bildschirm (Slippage).

## Der Bildschirm, einfach erklärt

Öffne den Handelsbildschirm einer Börse oder eines Brokers, und du siehst zwei Zahlenspalten:

- **Asks (rot, oben):** Preise und Mengen der Verkäufer. Der niedrigste ist der **beste Ask**.
- **Bids (grün, unten):** Preise und Mengen der Käufer. Der höchste ist der **beste Bid**.
- **Die Linie in der Mitte:** der Preis des letzten Geschäfts – das, was die meisten Apps als „Kurs“ anzeigen.
- **Markttiefe** (wie viel auf jeder Stufe wartet): lange Balken = viele Orders, kurze = wenige. Viele Apps zeichnen auch ein **Tiefendiagramm** – zwei „Hügel“, und die Lücke dazwischen ist der Spread.

Jede **Limit-Order** (siehe die vorige Lektion zu Ordertypen) wartet in diesem Buch, bis jemand sie annimmt. Eine **Market-Order** nimmt die besten bereits wartenden Orders.

## Ein Rechenbeispiel (Beispielzahlen)

Stell dir vor, das Orderbuch eines Coins sieht so aus:

| Seite | Preis | Menge |
|---|---|---|
| Ask | $100,050 | 0.5 |
| Ask | $100,010 | 0.2 |
| Ask (bester) | $100,000 | 0.1 |
| Bid (bester) | $99,990 | 0.3 |
| Bid | $99,950 | 0.6 |

- **Spread:** 100.000 $ − 99.990 $ = **10 $**, etwa 0,01 %. Das ist ein tiefer, liquider Markt.
- **Du tippst „Market-Kauf 0,5“.** Die Order nimmt 0,1 zu 100.000 $ (10.000 $), 0,2 zu 100.010 $ (20.002 $) und die restlichen 0,2 zu 100.050 $ (20.010 $). Zusammen **50.012 $**, im Schnitt **100.024 $** – 24 $ über dem „Kurs“, den du gesehen hast, noch ohne Gebühr. Das ist **Slippage**.
- **Jetzt ein kleiner Coin:** bester Bid 0,095 $, bester Ask 0,100 $. Du kaufst für 100 $ → 1.000 Token. Sofort wieder verkauft → 95 $. Du hast **5 %** allein durch den Spread verloren, ohne dass sich der Kurs bewegt hat.

Bei echten Werten schau immer ins Live-Orderbuch: Bitcoin steht gerade bei {{price:btc}}, und an einer großen Börse ist sein Spread meist ein winziger Bruchteil eines Prozents; bei einer großen Aktie wie [Apple]({lang}/aapl/) während der normalen Handelszeit ebenso. Kleine Coins und kleine Firmen können ganz anders aussehen.

## Schritt für Schritt: das Orderbuch vor dem Trade lesen

1. **Schritt 1 – Öffne den Handelsbildschirm** und such den Reiter „Orderbuch“ (auf dem Handy oft hinter einem kleinen „Book“- oder Listen-Symbol).
2. **Schritt 2 – Finde den besten Bid und den besten Ask** – die beiden Zahlen direkt an der Mittellinie.
3. **Schritt 3 – Rechne den Spread in %:** (Ask − Bid) ÷ Ask × 100. Unter 0,1 % ist für Einsteiger in Ordnung; über 1 % ist teuer; über 3 % – lieber zweimal überlegen.
4. **Schritt 4 – Prüfe die Tiefe** auf der Seite, die du nimmst: Beim Kauf addierst du die Ask-Mengen, bis sie deine Order abdecken. Braucht sie viele Stufen, wird der Durchschnittspreis schlechter.
5. **Schritt 5 – Nutze eine Limit-Order** in dünnen Büchern: Setz deinen Preis auf den besten Ask oder knapp darüber – so zahlst du nie mehr als geplant.
6. **Schritt 6 – Schau zu unruhigen Zeiten erneut hin.** Der Spread wird nachts, an Wochenenden auf manchen Märkten, außerhalb der Börsenzeiten und bei großen Nachrichten breiter.

> **⚠️ Vorsicht**
> - **Market-Orders bei kleinen Coins.** Dünnes Orderbuch plus breiter Spread können 5–20 % mit einem Klick kosten. Nutze Limit-Orders.
> - **Einer „Wand“ vertrauen.** Eine riesige Order im Buch kann in einer Sekunde gelöscht werden (manche stellen Scheinwände – sogenanntes Spoofing, auf regulierten Märkten verboten). Das Orderbuch zeigt Absichten, keine Versprechen.
> - **Den Spread in der Rechnung vergessen.** Gebühren + Spread + Slippage fallen bei jedem Kauf und jedem Verkauf an. Häufiges Handeln vervielfacht sie – ein Grund, warum Aufseher wie die ESMA feststellten, dass die meisten Privatkonten, die gehebelte CFDs handeln, Geld verlieren.

## Was das bedeutet, wenn du regelmäßig kaufst

Kaufst du jeden Monat ein wenig und hältst, ist der Spread bei großen Werten winzige Einmalkosten – viel weniger als bei jemandem, der täglich rein und raus geht. Bleib bei liquiden Werten, meide Market-Orders in dünnen Märkten, und der Spread spielt kaum eine Rolle. Zum Beispiel wären 10 $ am Tag in Bitcoin über 3 Jahre jetzt {{dca:btc:3}} wert, bei {{dcainv:3}} Einsatz – vergangene Ergebnisse, keine Prognose.

Weiter auf WhatIfStack: Sieh im [Hyperliquid-Whale-Tracker]({lang}/trading/hyperliquid/), wie sich die größten Trader positionieren, schau in den [Trading-Bereich]({lang}/trading/), vergleiche [Börsen]({lang}/exchanges/) nach Gebühren und Volumen und finde alle Lektionen auf der Seite [Lernen]({lang}/learn/).

## Quellen

- [Investor.gov (SEC): Geld-Brief-Spanne (Bid-Ask-Spread)](https://www.investor.gov/introduction-investing/investing-basics/glossary/bid-ask-spread)
- [Binance Support: Orderbuch und Markttiefe verstehen](https://www.binance.com/en/support/faq/detail/da311403b10347f09ff783a2525c8aa6)
- [Coinbase Learn: Was ist ein Orderbuch?](https://www.coinbase.com/learn/advanced-trading/what-is-an-order-book)
- [ESMA: Verbot binärer Optionen und Beschränkung von CFDs (2018)](https://www.esma.europa.eu/node/84933)

*Keine Anlageberatung.*
