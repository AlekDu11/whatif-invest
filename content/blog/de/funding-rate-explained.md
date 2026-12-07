---
title: "Funding-Rate: warum Sie fürs Halten eines Perpetuals zahlen oder Geld bekommen"
description: Die Funding-Rate ist eine kleine Zahlung zwischen Longs und Shorts alle paar Stunden. Wie sie funktioniert, wo Sie sie sehen, ein Beispiel, 3 teure Fehler.
date: 2026-12-07T02:25:00Z
category: learn
track: trading
step: 12
assets: btc, eth, hype
stat: 10,95 %
stat_label: pro Jahr – so viel ergibt Binances Standard-Funding-Rate von 0,01 % alle 8 Stunden, wenn sie 365 Tage lang bei jeder Zahlung anfällt (Funding-Regeln von Binance)
---
**Was ist die Funding-Rate?** Eine kleine Zahlung, die sich Trader eines [Perpetual-Kontrakts]({lang}/blog/futures-and-perpetual-contracts/) alle paar Stunden gegenseitig leisten. Ist sie **positiv**, zahlen diejenigen, die auf steigende Kurse setzen (**Longs**), an diejenigen, die auf fallende Kurse setzen (**Shorts**); ist sie **negativ**, zahlen die Shorts an die Longs. Die Börse nutzt sie, um den Preis des Perps nahe am echten Kassapreis (Spot) zu halten.

> **Das Wichtigste**
> - Funding wird auf die **gesamte Position** berechnet, nicht auf Ihre Einlage – mit [Hebel]({lang}/blog/leverage-explained/) kann es Ihre Margin schnell aufzehren.
> - Sie zahlen oder erhalten es nur, wenn Sie die Position genau zum Funding-Zeitpunkt halten.
> - Eine sehr hohe Funding-Rate bedeutet, dass eine Seite überfüllt ist – eine Warnung, kein Handelssignal.

## Warum es Funding gibt

Ein normaler Future hat ein Enddatum, also muss sein Preis an diesem Tag mit dem echten Preis übereinstimmen. Ein Perpetual endet nie und braucht deshalb einen anderen „Magneten“. Dieser Magnet ist das Funding:

- Zu viele Käufer → der Perp notiert **über** dem Spotpreis → das Funding wird positiv → Longs zahlen an Shorts → einen Long zu halten wird teurer, und der Preis wird wieder nach unten gezogen.
- Zu viele Verkäufer → der Perp notiert **unter** dem Spotpreis → das Funding wird negativ → Shorts zahlen an Longs.

## Wie die Zahlen funktionieren

Bei Binance Futures wird Funding standardmäßig alle **8 Stunden** gezahlt (00:00, 08:00 und 16:00 UTC). Die Rate hat zwei Teile: einen festen **Zinsanteil** von 0,03 % pro Tag (0,01 % je 8 Stunden) und eine **Prämie** – wie weit der Perp-Preis vom Indexpreis abweicht. In ruhigen Märkten liegt die Rate oft bei genau 0,01 %. Binance kann das Intervall auf 1 Stunde verkürzen, wenn die Rate ihre Obergrenze erreicht. Bei Hyperliquid wird Funding **jede Stunde** gezahlt.

Die Formel, die Sie wirklich brauchen, ist einfach:

**Funding-Zahlung = Positionsgröße × Funding-Rate**

Die Börse nimmt keine Gebühr auf das Funding – das Geld geht von einer Gruppe von Tradern an die andere.

## Schritt für Schritt: Funding prüfen, bevor Sie einen Trade eröffnen

1. **Schritt 1 – Finden Sie die Funding-Zeile** auf dem Perp-Bildschirm neben dem Preis: zum Beispiel „Funding / Countdown 0.0100% 03:12:45“. Der Countdown zeigt die Zeit bis zur nächsten Zahlung.
2. **Schritt 2 – Lesen Sie das Vorzeichen.** Plus = Longs zahlen. Minus = Shorts zahlen. Planen Sie einen Long und das Funding ist +, sind Sie derjenige, der zahlt.
3. **Schritt 3 – Prüfen Sie das Intervall.** 8 Stunden, 4 Stunden oder 1 Stunde? Viele Apps zeigen es unter „Kontraktdetails“. 0,01 % pro Stunde ist achtmal so viel wie 0,01 % je 8 Stunden.
4. **Schritt 4 – Rechnen Sie Ihren Plan durch.** Positionsgröße × Rate × Anzahl der Zahlungen, solange Sie halten. Vergleichen Sie das Ergebnis mit Ihrer Margin, nicht mit der Position.
5. **Schritt 5 – Schauen Sie sich den Verlauf an.** Die meisten Börsen zeigen ein Diagramm zur Funding-Historie. Ist das Funding weit über den Normalwert gesprungen, ist der Markt auf einer Seite überfüllt, und heftige Bewegungen gegen diese Seite (samt Liquidationen) werden wahrscheinlicher.

## Ein Rechenbeispiel

Sie eröffnen einen **Long** auf den BTC-Perp über **10.000 $** mit **1.000 $** Margin (10x). Runde Zahlen zum Rechnen.

| Funding-Rate (alle 8 Stunden) | Pro Zahlung | Pro Tag (3 Zahlungen) | 30 Tage | Anteil an Ihrer 1.000 $ Margin |
|---|---|---|---|---|
| +0,01 % (ruhiger Markt) | 1 $ | 3 $ | 90 $ | **9 %** |
| +0,05 % (euphorischer Markt) | 5 $ | 15 $ | 450 $ | **45 %** |
| −0,01 % (Shorts zahlen) | +1 $ an Sie | +3 $ | +90 $ | +9 % |

Selbst in einem ruhigen Markt kostet ein 10x-Long, den Sie einen Monat halten, allein an Funding etwa 9 % Ihrer Einlage – vor Handelsgebühren und bevor sich der Preis überhaupt bewegt. Über ein Jahr summieren sich 0,01 % alle 8 Stunden auf 10,95 % der gesamten Position.

Bitcoin gerade: {{price:btc}}. Was machen die größten Trader mit Perps? Long- und Short-Positionen der Wale in BTC, live: [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Vorsicht**
> - **Den Multiplikator vergessen.** 0,01 % klingt winzig, wird aber auf die gesamte Position berechnet. Bei 10x Hebel sind das 0,1 % Ihres Geldes pro Zahlung.
> - **Blind negatives Funding „farmen“.** Als Short Funding zu kassieren bringt nichts, wenn der Preis um 10 % gegen Sie springt. Das Kursrisiko ist viel größer als die Zahlung.
> - **Hohes Funding für ein Handelssignal halten.** Es zeigt Überfüllung, nicht die Richtung. Überfüllte Märkte können länger überfüllt bleiben, als Ihre Margin reicht. Bemessen Sie jeden Trade mit [der 1-%-Regel]({lang}/blog/position-size-and-the-1-percent-rule/) und setzen Sie einen [Stop-Loss]({lang}/blog/stop-loss-and-take-profit/).

Die meisten Privatanleger verlieren mit gehebelten Produkten Geld – die europäische Aufsichtsbehörde ESMA stellte fest, dass 74–89 % der CFD-Konten von Privatkunden Verluste machten, als sie diese Produkte 2018 beschränkte. Funding ist ein weiterer Kostenpunkt obendrauf.

## Was das heißt, wenn Sie regelmäßig kaufen

Wenn Sie eine Coin jeden Monat ein wenig am Spotmarkt kaufen, zahlen Sie nie Funding: Es gibt keinen Kontrakt, keinen Verfall und keine Liquidation. Funding kostet nur diejenigen, die Perpetuals handeln. Um die Stimmung am Markt zu verstehen, lohnt sich ein Blick darauf trotzdem – einfach als Information.

Weiter auf WhatIfStack: Ob die Wale überwiegend long oder short sind, zeigt der [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/); dazu der [Trading-Bereich]({lang}/trading/), der Vergleich der [Börsen]({lang}/exchanges/), die Seite zu [Bitcoin]({lang}/btc/) und alle Lektionen auf der [Lernseite]({lang}/learn/).

## Quellen

- [Binance: Introduction to Binance Futures funding rates](https://www.binance.com/en/support/faq/360033525031)
- [Hyperliquid-Dokumentation: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [CFTC: Crypto asset perpetual contracts — one-pager](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [ESMA: Produktinterventionsmaßnahmen zu CFDs und binären Optionen (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Keine Anlageberatung.*
