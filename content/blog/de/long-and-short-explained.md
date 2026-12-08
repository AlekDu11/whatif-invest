---
title: "Long und Short: Wie man auf fallende Kurse setzt und welche Extra-Risiken das hat"
description: Long heißt, Sie gewinnen bei steigenden Kursen; Short heißt, Sie gewinnen bei fallenden – aber der Verlust hat keine Obergrenze. So funktioniert es, plus 3 Fallen.
date: 2026-12-08T14:20:00Z
category: learn
track: trading
step: 14
assets: btc, eth, gme
stat: 53%
stat_label: verlor der Hedgefonds Melvin Capital im Januar 2021, getroffen von seiner Short-Wette gegen GameStop während des Short Squeeze der Privatanleger (Bloomberg)
---
**Was heißen «Long» und «Short»?** **Long** gehen ist der normale Weg: Sie kaufen und verdienen, wenn der Kurs steigt. **Short** gehen ist das Gegenteil: Sie leihen sich etwas, verkaufen es zuerst und hoffen, es später billiger zurückzukaufen – Sie verdienen, wenn der Kurs fällt. Das klingt symmetrisch, ist es aber nicht: Long verlieren Sie höchstens Ihren Einsatz, short können Sie mehr verlieren, als Sie eingesetzt haben, weil ein Kurs immer weiter steigen kann.

> **Das Wichtigste**
> - Long = Gewinn bei steigendem Kurs, maximaler Verlust = Ihr Geld. Short = Gewinn bei fallendem Kurs, der Verlust hat keine Obergrenze.
> - Short kostet jeden Tag extra: Zinsen oder Leihgebühren bei Aktien, [Funding]({lang}/blog/funding-rate-explained/) bei Krypto-Perpetuals.
> - Ein «Short Squeeze» – Käufer strömen herein, während Short-Seller zurückkaufen müssen – kann den Kurs schnell nach oben treiben, wie GameStop im Januar 2021 zeigte.

## So funktioniert ein Short, Schritt für Schritt

**Bei Aktien** (über ein Margin-Konto beim Broker):

1. **Schritt 1 – Leihen.** Ihr Broker leiht Ihnen Aktien aus seinem Bestand oder von anderen Kunden.
2. **Schritt 2 – Verkaufen.** Sie verkaufen die geliehenen Aktien zum heutigen Kurs. Das Geld bleibt als Sicherheit auf dem Konto.
3. **Schritt 3 – Warten und zahlen.** Solange der Short offen ist, zahlen Sie Zinsen auf die Leihe, und zahlt das Unternehmen eine Dividende, müssen Sie diese an den Verleiher weitergeben (SEC).
4. **Schritt 4 – Zurückkaufen.** Später kaufen Sie die gleiche Anzahl Aktien und geben sie zurück. Kurs tiefer als beim Verkauf → Gewinn. Höher → Verlust.

**Bei Krypto** leihen Sie sich meist nichts selbst. Sie eröffnen einen Short auf einem [Perpetual-Kontrakt]({lang}/blog/futures-and-perpetual-contracts/): Wählen Sie im Handelsfenster den Kontrakt (zum Beispiel BTC-USDT Perpetual), stellen Sie den [Hebel]({lang}/blog/leverage-explained/) ein, geben Sie die Größe ein und drücken Sie **Sell / Short** statt **Buy / Long**. Prüfen Sie vorher zwei Dinge: den **Liquidationspreis** im Orderfenster (siehe [Liquidation]({lang}/blog/liquidation-explained/)) und die aktuelle Funding-Rate.

## Ein Rechenbeispiel

Runde Zahlen, nur zum Rechnen.

**Aktien-Short.** Sie gehen bei 10 Aktien zu **60 $** short (600 $).
- Der Kurs fällt auf 40 $ → Sie kaufen für 400 $ zurück → Gewinn **200 $** (vor Zinsen und Gebühren). Das ist das Beispiel der SEC selbst.
- Der Kurs steigt auf 120 $ → Rückkauf für 1.200 $ → Verlust **600 $** – so viel wie die ganze Position. Bei 180 $ sind es 1.200 $ Verlust, das Doppelte dessen, was Sie eingenommen haben. Eine Obergrenze gibt es nicht.

**Krypto-Short mit Hebel 5x.** Sie setzen 1.000 $ Margin für einen BTC-Short über 5.000 $ ein.
- BTC fällt um 10 % → rund **+500 $** (+50 % auf Ihre Margin).
- BTC steigt um 10 % → rund **−500 $** (−50 %).
- BTC steigt um etwa 18–20 % → Ihre Margin ist fast weg, und die Börse **liquidiert** den Short. Große Sprünge nach oben passieren bei Krypto an einem einzigen Tag.

Zum Vergleich: Ein normaler Long ohne Hebel über 1.000 $ kann höchstens 1.000 $ verlieren – und nur, wenn der Kurs auf null fällt.

## Der Short Squeeze: wenn sich Shorts stapeln

Sind viele Trader short, zwingt jeder Anstieg einige von ihnen zum Rückkauf, um Verluste zu stoppen. Ihre Käufe treiben den Kurs weiter, was noch mehr Shorts zum Rückkauf zwingt – ein Kreislauf. Im Januar 2021 sprangen GameStop-Aktien, die Hedgefonds stark leerverkauft hatten, von unter 20 $ zu Monatsbeginn auf ein Tageshoch von rund 483 $ am 28. Januar, als Privatanleger massenhaft einstiegen. Melvin Capital, einer der bekanntesten Leerverkäufer, verlor in diesem Monat rund 53 %.

Bei Krypto ist das Muster dasselbe: Sind die meisten gehebelten Trader short, kann ein schneller Anstieg eine Welle von Short-Liquidationen auslösen. Hier sehen Sie, ob die größten Trader gerade eher long oder short sind:

{{whales:BTC}}

Was machen die größten Trader? Long- und Short-Positionen der Wale auf BTC, live: [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/).

> **⚠️ Vorsicht**
> - **Etwas «viel zu Teures» shorten.** Ein Kurs, der verrückt wirkt, kann noch verrückter werden. Zu früh recht zu haben endet trotzdem in der Liquidation.
> - **Die Haltekosten vergessen.** Zinsen, Leihgebühren oder Funding fallen täglich an; ein Short, der monatelang seitwärts läuft, verliert langsam Geld.
> - **Short ohne Stop-Loss.** Weil der Verlust keine Obergrenze hat, ist ein Short ohne [Stop-Loss]({lang}/blog/stop-loss-and-take-profit/) der schnellste Weg, ein Konto zu verlieren. Die meisten Privatanleger mit Hebel verlieren Geld: In den Daten, die die ESMA 2018 auswertete, verloren 74–89 % der CFD-Konten von Privatkunden Geld.

## Was das heißt, wenn Sie regelmäßig kaufen

Wer jeden Monat ein wenig kauft und hält, ist einfach long – ohne Leihe, ohne Funding und ohne Liquidationspreis. Short gehen ist ein Werkzeug für Trader, kein Schritt, den Einsteiger brauchen. Fallen die Kurse, bekommt ein regelmäßiger Käufer einfach mehr Anteile fürs gleiche Geld. Aktueller Kurs: Bitcoin {{price:btc}}.

Weiter auf WhatIfStack: verfolgen Sie die Long- und Short-Positionen der größten Trader im [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/), lesen Sie den [Trading-Bereich]({lang}/trading/), sehen Sie sich [Bitcoin]({lang}/btc/) und [Ethereum]({lang}/eth/) an und finden Sie alle Lektionen auf der [Lernseite]({lang}/learn/).

## Quellen

- [SEC / Investor.gov: Investor Bulletin — An Introduction to Short Sales](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-introduction-short-sales)
- [Investor.gov glossary: Short squeeze](https://www.investor.gov/introduction-investing/investing-basics/glossary/short-squeeze)
- [Bloomberg: Melvin lost 53% in January, hurt by GameStop, other bets (31 January 2021)](https://www.bloomberg.com/news/articles/2021-01-31/melvin-lost-53-in-january-hurt-by-gamestop-other-bets-dj)
- [Wikipedia: GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Keine Anlageberatung.*
