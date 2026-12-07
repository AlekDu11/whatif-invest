---
title: "Liquidation: wie sie passiert und wie Sie Ihren Liquidationspreis berechnen"
description: Liquidation heißt: Die Börse schließt Ihren gehebelten Trade, weil Ihre Margin fast aufgebraucht ist. Die Formel, ein Rechenbeispiel und 3 teure Fehler.
date: 2026-12-07T14:20:00Z
category: learn
track: trading
step: 13
assets: btc, eth, hype
stat: 19 Mrd. $
stat_label: an gehebelten Krypto-Positionen wurden am 10. und 11. Oktober 2025 zwangsweise geschlossen, bei über 1,6 Mio. Konten – die größte Liquidation aller Zeiten (CoinGlass-Daten via CoinGecko)
---
**Was ist eine Liquidation?** Wenn Sie mit [Hebel]({lang}/blog/leverage-explained/) handeln, leiht Ihnen die Börse den größten Teil der Position. Läuft der Preis gegen Sie und fällt Ihr eigenes Geld (die **Margin**) auf ein kleines Minimum, schließt die Börse Ihre Position zwangsweise. Diese Zwangsschließung ist eine **Liquidation** – und das Geld, das Sie für diesen Trade eingesetzt haben, ist meist weg.

> **Das Wichtigste**
> - Ihr Liquidationspreis steht fest, sobald Sie den Trade eröffnen – prüfen Sie ihn, bevor Sie auf „Kaufen“ oder „Verkaufen“ drücken.
> - Je höher der Hebel, desto näher liegt er: Bei 10x kann ein Rückgang um etwa 9 % einen Long auslöschen.
> - Ein [Stop-Loss]({lang}/blog/stop-loss-and-take-profit/) schließt Sie früher und zu Ihren Bedingungen; eine Liquidation schließt Sie im schlechtesten Moment.

## Wie eine Liquidation funktioniert

Zwei Begriffe, die Sie kennen sollten:

- **Initial Margin** – das Geld, das Sie einsetzen, um den Trade zu eröffnen. Bei 10x eröffnen 1.000 $ eine Position über 10.000 $.
- **Maintenance Margin** (Erhaltungsmargin) – das kleine Minimum, das die Börse verlangt, solange der Trade offen ist. Bei Hyperliquid ist es die Hälfte der Initial Margin beim Maximalhebel der Coin: 1,25 % für Coins mit 40x Maximalhebel. Bei Binance ist es ein Satz, der mit der Positionsgröße steigt.

Wenn Verluste Ihre Margin bis auf die Erhaltungsmargin aufzehren, greift die Börse ein. Sie nutzt den **Mark Price** (einen fairen Preis aus mehreren Börsen), nicht den letzten gehandelten Preis – ein einzelner Ausreißer sollte Sie also nicht liquidieren. Binance berechnet eine Liquidationsgebühr auf den liquidierten Betrag; Hyperliquid erhebt nach eigenen Angaben keine.

## Die Formel (isolierte Margin)

Für eine **isolierte** Position (nur die Margin dieses Trades ist im Risiko) liegt der Liquidationspreis ungefähr bei:

- **Long:** Einstiegspreis × (1 − 1/Hebel) ÷ (1 − Erhaltungsmargin-Satz)
- **Short:** Einstiegspreis × (1 + 1/Hebel) ÷ (1 + Erhaltungsmargin-Satz)

Gebühren und [Funding-Zahlungen]({lang}/blog/funding-rate-explained/) schieben ihn langsam näher an den Preis. Bei **Cross**-Margin nutzt die Börse Ihr gesamtes Kontoguthaben als Reserve – der Liquidationspreis liegt weiter weg, aber Sie können alles auf dem Konto verlieren, nicht nur die Margin eines Trades.

## Schritt für Schritt: Liquidationspreis finden und schützen

1. **Schritt 1 – Wählen Sie isolierte Margin** im Orderfenster (ein Schalter „Cross / Isolated“ neben der Hebeleinstellung). Als Einsteiger wollen Sie das Risiko jedes Trades begrenzen.
2. **Schritt 2 – Stellen Sie einen niedrigen Hebel ein.** Starten Sie mit 2–3x, nicht mit dem Maximum, das der Schieberegler erlaubt.
3. **Schritt 3 – Lesen Sie den „Est. liquidation price“** (geschätzten Liquidationspreis) im Orderfenster, bevor Sie bestätigen. Jede große Börse zeigt ihn an.
4. **Schritt 4 – Vergleichen Sie ihn mit normalen Kursschwankungen.** Bewegt sich die Coin oft um 5 % am Tag und liegt Ihre Liquidation nur 4 % entfernt, kann der Trade an einem ganz gewöhnlichen Tag sterben.
5. **Schritt 5 – Setzen Sie einen Stop-Loss deutlich davor.** Ihr Stop muss lange vor der Liquidation auslösen. Bemessen Sie den Trade mit [der 1-%-Regel]({lang}/blog/position-size-and-the-1-percent-rule/).
6. **Schritt 6 – Behalten Sie die Margin Ratio im Blick**, nachdem Sie eröffnet haben. Binance rät, sie unter 80 % zu halten; bei 100 % beginnt die Liquidation. Mehr Margin schiebt den Liquidationspreis weg; Nachkaufen in einen Verlusttrade schiebt ihn meist näher heran.

## Ein Rechenbeispiel

Runde Zahlen zum Rechnen. Sie eröffnen einen **Long** auf BTC bei **100.000 $**, isoliert, Erhaltungsmargin **1,25 %**:

| Hebel | Ihre Margin für eine Position über 10.000 $ | Liquidationspreis | Rückgang, der Sie liquidiert |
|---|---|---|---|
| 2x | 5.000 $ | 50.633 $ | −49,4 % |
| 5x | 2.000 $ | 81.013 $ | −19,0 % |
| 10x | 1.000 $ | 91.139 $ | −8,9 % |
| 20x | 500 $ | 96.203 $ | −3,8 % |
| 40x | 250 $ | 98.734 $ | −1,3 % |

Jetzt echte Geschichte: Am **10. Oktober 2025** fiel Bitcoin von einem Hoch bei 122.574 $ bis zum nächsten Tag auf 104.782 $ – rund 14,5 %. In diesen zwei Tagen wurden marktweit gehebelte Positionen über mehr als **19 Mrd. $** liquidiert, bei über 1,6 Millionen Konten (CoinGlass-Daten, berichtet von CoinGecko). Wer nahe am Hoch mit 10x oder mehr long war, wurde ausgelöscht – obwohl Bitcoin selbst noch über 100.000 $ stand.

Bitcoin gerade: {{price:btc}}. Wo liegen die Liquidationspreise der großen Trader? Long- und Short-Positionen der Wale in BTC, live: [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Vorsicht**
> - **Cross-Margin nutzen, ohne sie zu verstehen.** Ein einziger schlechter Trade kann Ihr gesamtes Kontoguthaben leeren, nicht nur die Margin dieses Trades.
> - **„Margin nachschießen, um ihn zu retten.“** Einen Verlusttrade immer wieder aufzustocken macht aus einem kleinen Verlust einen großen. Legen Sie Ihren Ausstieg fest, bevor Sie einsteigen.
> - **Hoher Hebel in einem schnellen Markt.** Liquidationskaskaden (Zwangsverkäufe, die weitere Zwangsverkäufe auslösen) bewegen den Preis in Minuten – schneller, als Sie reagieren können.

Die meisten Privatanleger verlieren mit gehebelten Produkten Geld: Als die europäische Aufsichtsbehörde ESMA 2018 CFDs beschränkte, stellte sie fest, dass 74–89 % der CFD-Konten von Privatkunden Verluste machten. Über Liquidationen entstehen viele dieser Verluste.

## Was das heißt, wenn Sie regelmäßig kaufen

Wenn Sie Coins oder ETFs nach und nach ohne Hebel kaufen, gibt es **keinen Liquidationspreis**. Ein Rückgang um 30 % tut weh, aber niemand kann zwangsweise verkaufen, was Ihnen gehört – Sie können auf die Erholung warten oder weiter kaufen. Das ist der größte praktische Unterschied zwischen Investieren und gehebeltem Trading.

Weiter auf WhatIfStack: Welche Wale kurz vor der Liquidation stehen, zeigt der [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/); dazu der [Trading-Bereich]({lang}/trading/), die Seiten zu [Bitcoin]({lang}/btc/) und [Ethereum]({lang}/eth/), der Vergleich der [Börsen]({lang}/exchanges/) und alle Lektionen auf der [Lernseite]({lang}/learn/).

## Quellen

- [Hyperliquid-Dokumentation: Liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- [Binance: Futures liquidation protocols](https://www.binance.com/en-AE/support/faq/360033525271)
- [CoinGecko: The 10 October crypto crash explained](https://www.coingecko.com/learn/october-10-crypto-crash-explained)
- [ESMA: Produktinterventionsmaßnahmen zu CFDs und binären Optionen (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Keine Anlageberatung.*
