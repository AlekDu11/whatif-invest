---
title: "Futures und Perpetual-Kontrakte einfach erklärt"
description: Ein Future ist ein Vertrag auf einen Preis, nicht die Coin. Perpetuals laufen nie ab und nutzen eine Funding-Rate. So funktionieren sie, ein Beispiel, 3 Fehler.
date: 2026-12-06T13:55:00Z
category: learn
track: trading
step: 11
assets: btc, eth, hype
stat: 6,4 Billionen $
stat_label: monatliches Handelsvolumen mit Krypto-Perpetuals im Mai 2025 – im Januar 2018 waren es 35 Mrd. $ (CoinDesk Data via FIA)
---
**Was sind Futures und Perpetuals?** Ein **Future** (Terminkontrakt) ist eine Vereinbarung, etwas zu einem festgelegten Preis an einem festgelegten Tag in der Zukunft zu kaufen oder zu verkaufen. Sie handeln den **Kontrakt**, nicht den Vermögenswert selbst. Ein **Perpetual-Kontrakt** („Perp“) ist ein Future im Krypto-Stil **ohne Ablaufdatum**: Sie können ihn so lange halten, wie Sie wollen, und eine kleine regelmäßige Zahlung, die **Funding-Rate**, hält seinen Preis nahe am echten Kassapreis (Spot).

> **Das Wichtigste**
> - Mit Futures und Perps besitzen Sie nie die Coin oder das Barrel Öl – Sie gewinnen oder verlieren nur Geld mit der Preisänderung.
> - Beide werden fast immer mit [Hebel]({lang}/blog/leverage-explained/) gehandelt, sodass schon eine kleine Bewegung Ihr Geld auslöschen kann (Liquidation).
> - Perps kosten oder bringen alle paar Stunden Funding; auf der überfüllten Seite summieren sich diese Kosten schnell.

## Futures in einer Minute

Futures wurden für Landwirte und Fabriken erfunden. Ein Bauer vereinbart im Frühjahr, im September Weizen zum heutigen Preis zu verkaufen; eine Bäckerei verpflichtet sich zum Kauf. Beide schalten so die Unsicherheit aus. Heute nutzen Trader Futures auch, um auf die Preise von Öl, Gold, Aktienindizes und Bitcoin zu setzen.

- Ein Future hat ein **Verfallsdatum** (zum Beispiel das Ende eines Monats oder Quartals). An diesem Tag wird der Kontrakt abgerechnet, meist in bar.
- Um eine Position über den Verfall hinaus zu halten, müssen Sie **„rollen“**: den alten Kontrakt schließen und den nächsten eröffnen – jedes Mal mit Gebühren.
- Sie hinterlegen nur eine **Margin** (Sicherheitsleistung), nicht den vollen Wert. Daher kommt der Hebel.

## Perpetuals in einer Minute

Perpetual-Kontrakte wurden 2016 erstmals von der Kryptobörse BitMEX eingeführt. Die US-Aufsicht für Derivate, die CFTC, bezeichnet sie als die weltweit vorherrschende Form des Handels mit Krypto-Derivaten.

- **Kein Verfall.** Sie halten, bis Sie schließen – oder bis Sie liquidiert werden.
- **Funding-Rate.** Alle paar Stunden zahlen die Trader der einen Seite an die der anderen. Notiert der Perp **über** dem Spotpreis (zu viele Käufer, „Longs“), zahlen die Longs an die Shorts. Notiert er **darunter**, zahlen die Shorts an die Longs. Das zieht den Preis zurück Richtung Spot.
- **Wie oft.** Offshore-Börsen zahlen Funding oft alle 8 Stunden; Hyperliquid jede Stunde. Funding wird auf die **gesamte Position** berechnet, nicht nur auf Ihre Margin.
- **Rund um die Uhr.** Perps werden 24/7 gehandelt, auch am Wochenende, wenn die Liquidität dünn sein kann.

## Schritt für Schritt: einen Perp-Bildschirm lesen, bevor Sie irgendetwas klicken

1. **Schritt 1 – Finden Sie den Namen des Kontrakts.** Etwa „BTC-USDT Perpetual“ oder „BTC-PERP“. „Perpetual“ heißt ohne Verfall; ein Datum (z. B. „BTC 0327“) steht für einen Future mit Laufzeit.
2. **Schritt 2 – Vergleichen Sie zwei Preise.** Den „Mark Price“ (maßgeblich für Liquidationen) und den „Index“ oder „Spot“. Eine große Lücke zeigt, dass der Markt einseitig ist.
3. **Schritt 3 – Lesen Sie die Funding-Zeile.** Zum Beispiel „Funding 0,01 % / 8h, nächste in 02:14“. Positiv = Longs zahlen. Multiplizieren Sie mit der Positionsgröße, um Ihre Kosten zu sehen.
4. **Schritt 4 – Stellen Sie Hebel und Margin-Modus ein.** Senken Sie den Hebel auf 1x–2x und wählen Sie „isoliert“, damit nur das Geld dieses Trades auf dem Spiel steht.
5. **Schritt 5 – Prüfen Sie den Liquidationspreis** in der Ordermaske und Ihren Ausstieg (siehe [Stop-Loss und Take-Profit]({lang}/blog/stop-loss-and-take-profit/)). Bemessen Sie die Positionsgröße mit [der 1-%-Regel]({lang}/blog/position-size-and-the-1-percent-rule/).

## Ein Rechenbeispiel

Sie eröffnen einen **Long** auf den BTC-Perpetual über **5.000 $** mit **1.000 $** Margin (5x). Das Funding beträgt **+0,01 % alle 8 Stunden** (runde Zahlen zum Rechnen).

| | Betrag |
|---|---|
| Funding pro Zahlung: 5.000 $ × 0,01 % | 0,50 $ |
| Pro Tag (3 Zahlungen) | 1,50 $ |
| Pro 30 Tage | etwa 45 $ = **4,5 % Ihrer 1.000 $ Margin** |
| Handelsgebühren, 0,05 % beim Eröffnen + 0,05 % beim Schließen | 5 $ |
| Bitcoin −10 % | −500 $ = **−50 % Ihrer Margin** |
| Bitcoin etwa −20 % | Margin weg – **liquidiert** |

Beachten Sie: Selbst wenn sich der Kurs einen Monat lang nicht bewegt, liegen Sie allein durch Funding und Gebühren etwa 5 % im Minus. Wenn der Markt sehr euphorisch ist, kann das Funding ein Mehrfaches betragen.

Bitcoin gerade: {{price:btc}}, {{fromath:btc}} vom Rekord entfernt. Was machen die größten Trader mit Perps? Long- und Short-Positionen der Wale in BTC, live: [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Vorsicht**
> - **Das Funding vergessen.** Einen Perp wochenlang zu halten, kann mehr kosten als die Handelsgebühren. Es ist eine Miete, die Sie alle paar Stunden zahlen.
> - **Hoher Standardhebel.** Viele Apps öffnen den Futures-Bildschirm mit 10x–20x. Senken Sie ihn vor der ersten Order.
> - **„Perps sind wie der Kauf der Coin“.** Sind sie nicht: Sie besitzen nichts, können bei einem kurzen Ausschlag liquidiert werden und die Coin nicht auf Ihre [eigene Wallet]({lang}/blog/how-to-withdraw-crypto-to-your-own-wallet/) abheben.

## Was das heißt, wenn Sie regelmäßig kaufen

Wenn Sie jeden Monat ein wenig kaufen und halten – zum Beispiel [Bitcoin]({lang}/btc/) am Spotmarkt –, brauchen Sie weder Futures noch Perps. Beim Spotkauf gibt es kein Funding, keinen Verfall und keine Liquidation. Aufsichtsbehörden warnen immer wieder, dass die meisten Privatanleger mit gehebelten Produkten Geld verlieren; wenn Sie es lernen wollen, nutzen Sie einen kleinen, separaten Betrag und 1x.

Weiter auf WhatIfStack: Wie große Trader Perp-Positionen eröffnen und schließen, zeigt der [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/); dazu der [Trading-Bereich]({lang}/trading/), der Vergleich der [Börsen]({lang}/exchanges/), Ihr Geld im [Portfolio]({lang}/me/) und alle Lektionen auf der [Lernseite]({lang}/learn/).

## Quellen

- [CFTC: Crypto asset perpetual contracts — one-pager (Office of Customer Education and Outreach)](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [FIA MarketVoice: Explainer — perpetual futures contracts (24. September 2025)](https://www.fia.org/marketvoice/articles/explainer-perpetual-futures-contracts)
- [Hyperliquid-Dokumentation: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [ESMA: ESMA verabschiedet endgültige Produktinterventionsmaßnahmen zu CFDs und binären Optionen (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Keine Anlageberatung.*
