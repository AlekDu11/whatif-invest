---
title: "Stop-Loss und Take-Profit: So setzen Sie sie, Schritt für Schritt"
description: Ein Stop-Loss verkauft automatisch, um Ihren Verlust zu begrenzen, ein Take-Profit sichert den Gewinn. Beide in 5 Schritten setzen, mit Beispiel und 3 Fehlern.
date: 2026-12-05T13:45:00Z
category: learn
track: trading
step: 9
assets: btc, spy
stat: "1 : 2"
stat_label: Beispiel für Chance-Risiko-Verhältnis – 20 $ riskieren, um 40 $ anzupeilen; dann dürfen 2 von 3 Trades danebengehen, und Sie stehen bei null (vor Gebühren)
---
**Was sind Stop-Loss und Take-Profit?** Ein **Stop-Loss** ist eine Order, die automatisch verkauft, wenn der Kurs auf ein von Ihnen gewähltes Niveau fällt – ein schlechter Trade kostet so nur, was Sie eingeplant haben. Ein **Take-Profit** ist eine Order, die automatisch verkauft, wenn der Kurs Ihr Ziel erreicht – der Gewinn wird gesichert, ohne dass Sie vor dem Bildschirm sitzen. Setzen Sie beide **in dem Moment, in dem Sie den Trade eröffnen**, nicht später.

> **Das Wichtigste**
> - Setzen Sie den Stop dort, wo Ihre Idee eindeutig widerlegt ist (zum Beispiel knapp unter einer Unterstützung), nicht bei einer beliebigen runden Zahl oder einem Betrag, der „wehtut“.
> - Ein Stop-Loss garantiert einen **Verkauf**, keinen **Preis**: Bei einer Kurslücke oder einem Crash kann er deutlich unter Ihrem Niveau ausgeführt werden.
> - Vergleichen Sie den Abstand zum Take-Profit mit dem Abstand zum Stop. Bei 1 : 2 riskieren Sie 1 $, um 2 $ anzupeilen.

Erst einmal ehrlich: Die meisten Menschen, die traden, verlieren Geld. Die EU-Wertpapieraufsicht ESMA stellte fest, dass 74–89 % der Privatkundenkonten mit CFDs (gehebelte Wetten auf Kurse) Verluste machten. Stops und Kursziele machen Sie nicht profitabel – sie halten Verluste klein und Entscheidungen geplant.

## Die Idee in einer Minute

Wenn Sie kaufen, zählen drei Kurse:

- **Einstieg** – wo Sie kaufen.
- **Stop-Loss** – unter dem Einstieg. „Erreicht der Kurs diesen Punkt, lag ich falsch; verkaufen.“
- **Take-Profit** – über dem Einstieg. „Erreicht der Kurs diesen Punkt, bin ich zufrieden; verkaufen.“

Die Anlegerseite der US-Aufsicht erklärt: Eine Stop-Order wird zur **Market-Order**, sobald der Stop-Kurs erreicht ist – sie verkauft zum nächsten verfügbaren Kurs. Eine **Stop-Limit-Order** wird dagegen zur Limit-Order: Sie verkauft nie unter Ihrem Limit, wird bei einem schnellen Absturz aber womöglich gar nicht ausgeführt. Ein **Trailing-Stop** wandert mit steigendem Kurs nach oben (zum Beispiel immer 10 % unter dem Höchstkurs) und nie nach unten.

Das **Chance-Risiko-Verhältnis** vergleicht die beiden Abstände. Stop 2 $ entfernt, Ziel 4 $ entfernt = 1 : 2.

## Schritt für Schritt: Stop-Loss und Take-Profit setzen

1. **Schritt 1 – Vor dem Kauf entscheiden.** Notieren Sie Einstieg, Stop und Ziel. Wenn Sie nicht sagen können, wo Sie falschliegen würden, eröffnen Sie den Trade nicht.
2. **Schritt 2 – Stop auf ein logisches Niveau setzen:** etwas unter ein jüngstes Tief oder eine [Unterstützung]({lang}/blog/support-and-resistance/), an der der Kurs schon abgeprallt ist. Lassen Sie etwas Luft, damit normale Schwankungen ihn nicht auslösen.
3. **Schritt 3 – Positionsgröße vom Stop ableiten.** Nutzen Sie die [1-%-Regel]({lang}/blog/position-size-and-the-1-percent-rule/): Betrag, den Sie zu verlieren bereit sind ÷ Abstand zum Stop = Kaufmenge.
4. **Schritt 4 – Ziel festlegen.** Wählen Sie ein Niveau, das mindestens doppelt so weit entfernt ist wie der Stop (1 : 2), idealerweise nahe einem Widerstand, an dem früher Verkäufer auftauchten. Liegt der nächste Widerstand näher, lohnt sich der Trade womöglich einfach nicht.
5. **Schritt 5 – Beide Orders in der App eingeben.** Bei den meisten Börsen und Brokern öffnen Sie die Ordermaske und suchen „TP/SL“, „Stop-Loss / Take-Profit“ oder „Bracket-Order“; tragen Sie die Auslösekurse ein und prüfen Sie dann in der Liste offener Orders, ob beide wirklich da sind. Bei Hyperliquid zum Beispiel löst TP/SL über den **Mark Price** aus (einen fairen Referenzkurs), und Market-TP/SL-Orders akzeptieren laut Dokumentation bis zu 10 % Slippage.

## Ein Rechenbeispiel

Sie haben ein Tradingkonto mit 2.000 $ und riskieren 1 % = **20 $** pro Trade. Ein Coin notiert bei **50 $**; bei etwa 47 $ ist er zweimal abgeprallt.

| | Kurs | Abstand | Ergebnis für 5 Coins |
|---|---|---|---|
| Einstieg | 50 $ | – | 250 $ eingesetzt |
| Stop-Loss | 46 $ | 4 $ darunter | **−20 $** (1 % des Kontos) |
| Take-Profit | 58 $ | 8 $ darüber | **+40 $** (2 % des Kontos) |

Risiko 4 $, Chance 8 $ → **1 : 2**. Jetzt die Rechnung, die das nützlich macht: Bei 1 : 2 verlieren Sie 20 $, wenn Sie falschliegen, und gewinnen 40 $, wenn Sie richtigliegen. Von 3 Trades ergeben 2 Verluste (−40 $) und 1 Gewinn (+40 $) null vor Gebühren. Sie müssen also nicht meistens richtigliegen – aber Gebühren und Slippage (ein schlechterer Ausführungskurs als geplant) schieben die Gewinnschwelle nach oben.

Und die Warnung in Zahlen: Kommen über Nacht schlechte Nachrichten und der Coin öffnet bei **42 $**, verkauft ein einfacher Stop bei 46 $ in der Nähe von 42 $. Ihr Verlust beträgt dann 5 × 8 $ = 40 $, doppelt so viel wie geplant. Deshalb halten Sie Positionen klein und verzichten auf Hebel, solange Sie lernen.

Zum Vergleich Bitcoin gerade: {{price:btc}}, {{fromath:btc}} vom Rekord – genau wegen Bewegungen dieser Größe gehört der Stop vorher gesetzt, nicht nachher.

> **⚠️ Vorsicht**
> - **Den Stop nach unten verschieben**, wenn der Kurs näherkommt („der dreht gleich“). So wird aus geplanten 1 % Verlust schnell 5 % oder mehr. Ein Stop darf nur **nach oben** (Richtung Gewinn) wandern, nie nach unten.
> - **Zu enge Stops.** Ein Stop 0,5 % entfernt bei einem Coin, der täglich 5 % schwankt, wird vom normalen Rauschen ausgelöst. Schauen Sie vorher, wie stark sich der Kurs üblicherweise bewegt.
> - **Kein Stop bei Hebel.** Mit geliehenem Geld kann die Börse Ihre Position schließen (liquidieren), bevor Sie reagieren. Wie das echten Tradern passiert, zeigt der [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/).

## Was das heißt, wenn Sie regelmäßig kaufen

Wenn Sie jeden Monat ein wenig kaufen und jahrelang halten – einen breiten [S&P-500-Fonds]({lang}/spy/) oder [Bitcoin]({lang}/btc/) –, brauchen Sie meist **keinen** Stop-Loss: Ein Stop würde Sie bei jedem normalen Rücksetzer aus Ihrem Langfristplan werfen. Stops und Ziele sind Werkzeuge für den getrennten, kleinen Topf, mit dem Sie kurzfristig traden. Halten Sie die beiden Töpfe auseinander.

Weiter auf WhatIfStack: Wie die Positionen großer Trader geschlossen werden, zeigt der [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/); dazu der [Trading-Bereich]({lang}/trading/), Ihre Positionen im [Portfolio]({lang}/me/) und alle Lektionen auf der [Lernseite]({lang}/learn/).

## Quellen

- [Investor.gov (SEC): Anlegerinfo zu Stop-, Stop-Limit- und Trailing-Stop-Orders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [ESMA: Produktinterventionsmaßnahmen zu CFDs und binären Optionen (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Hyperliquid-Dokumentation: Take-Profit- und Stop-Loss-Orders (TP/SL)](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/take-profit-and-stop-loss-orders-tp-sl)
- [FINRA: Häufiger Intraday-Handel – die Grundlagen](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Keine Anlageberatung.*
