---
title: "Hebel beim Trading: Was er ist und warum die meisten damit verlieren"
description: Mit Hebel handeln Sie mit geliehenem Geld – bei 10x wird aus 5 % Kursbewegung 50 % Ihres Geldes. So funktioniert es, mit Beispiel, Aufsichtsdaten, 3 Fehlern.
date: 2026-12-06T13:45:00Z
category: learn
track: trading
step: 10
assets: btc, eth, spy
stat: 74–89%
stat_label: der CFD-Konten von Privatkunden machten Verluste in den Daten, die die ESMA vor der Hebelbegrenzung 2018 auswertete
---
**Was ist ein Hebel?** Hebel bedeutet, mit **geliehenem Geld** zusätzlich zu Ihrem eigenen zu handeln. Mit einem Hebel von 10x steuern 100 $ Ihres Geldes eine Position über 1.000 $. Jede Kursbewegung trifft dann **Ihr** Geld zehnmal so stark – Gewinne wie Verluste. Frisst der Verlust Ihre Einlage auf, schließt die Börse den Trade automatisch (eine **Liquidation**), und das Geld ist weg.

> **Das Wichtigste**
> - Der Hebel vervielfacht das Ergebnis, nicht Ihr Können: Bei 10x kostet eine Bewegung von 5 % gegen Sie 50 % Ihres Geldes, eine von ~10 % kann alles auslöschen.
> - Aufsichtsbehörden stellten fest, dass die meisten normalen Trader mit gehebelten Produkten Geld verlieren; deshalb hat Europa den Hebel für Privatkunden bei Krypto-CFDs auf 2:1 begrenzt.
> - Gebühren und Funding werden auf die **gesamte** Position berechnet, nicht auf Ihr eigenes Geld – sie wachsen also ebenfalls mit dem Hebel.

## Die Idee in einer Minute

Ihr eigenes Geld in einem gehebelten Trade heißt **Margin** (eine Sicherheitsleistung für den Kredit). Den Rest leiht die Börse oder der Broker. „10x“ oder „10:1“ bedeutet, dass die Position zehnmal so groß ist wie Ihre Margin.

- Position **+10 %** bei 10x → Ihre Margin **+100 %**.
- Position **−10 %** bei 10x → Ihre Margin **−100 %** – liquidiert, meist sogar etwas früher, weil die Börse einen kleinen Sicherheitspuffer behält.

Hebel taucht unter verschiedenen Namen auf: **Margin-Handel** (beim Broker leihen, um mehr Aktien zu kaufen), **Futures und Perpetual-Kontrakte** an Kryptobörsen und **CFDs** (Differenzkontrakte – Wetten auf einen Kurs, die Broker verkaufen). In den USA darf ein Broker Ihnen laut der Anlegerseite der SEC in der Regel höchstens 50 % eines Aktienkaufs leihen (also etwa 2x) und Ihre Aktien ohne Rückfrage verkaufen, wenn Ihr Konto zu tief fällt. Kryptobörsen bieten oft 50x, 100x oder mehr.

2018 begrenzte die EU-Aufsicht ESMA den Hebel für Privatkunden bei CFDs: **30:1** für wichtige Währungspaare, **20:1** für Gold und wichtige Indizes, **5:1** für Einzelaktien und **2:1** für Kryptowährungen – dazu eine automatische Glattstellung, wenn Ihre Margin auf die Hälfte des geforderten Betrags fällt, und einen Schutz davor, mehr als Ihre Einlage zu verlieren.

## Schritt für Schritt: bevor Sie überhaupt einen Hebel nutzen

1. **Schritt 1 – Finden Sie die Hebel-Einstellung.** Auf dem Futures-Bildschirm ist das meist ein Button wie „10x“ oder „Cross 20x“ neben der Ordermaske. Stellen Sie ihn als Allererstes auf **1x–2x**; viele Apps starten mit einem hohen Standardwert.
2. **Schritt 2 – Wählen Sie „isolierte“ Margin.** Isoliert heißt, dass nur das Geld in diesem Trade verloren gehen kann; „Cross“ kann Ihr gesamtes Kontoguthaben nutzen, um einen Verlusttrade offen zu halten.
3. **Schritt 3 – Lesen Sie den Liquidationspreis.** Die Ordermaske zeigt „Liq. price“, bevor Sie bestätigen. Fragen Sie sich: Wie weit ist er vom heutigen Kurs entfernt? Wenn normale Tagesschwankungen ihn erreichen können, ist der Trade zu groß.
4. **Schritt 4 – Bemessen Sie die Größe am Stop, nicht am Hebel.** Legen Sie fest, wo Sie aussteigen (siehe [Stop-Loss und Take-Profit]({lang}/blog/stop-loss-and-take-profit/)), und halten Sie den Verlust bei diesem Stop bei etwa 1 % Ihres Kontos ([die 1-%-Regel]({lang}/blog/position-size-and-the-1-percent-rule/)).
5. **Schritt 5 – Prüfen Sie die Kosten.** Schauen Sie auf die Handelsgebühr und die Funding-Rate (eine regelmäßige Zahlung zwischen Long- und Short-Tradern bei Perpetual-Kontrakten). Beide werden auf die volle Position berechnet.

## Ein Rechenbeispiel

Sie haben **1.000 $**, und Bitcoin notiert bei 100.000 $ (runde Zahl zum Rechnen).

| | Ohne Hebel | Hebel 10x |
|---|---|---|
| Positionsgröße | 1.000 $ | 10.000 $ |
| Bitcoin **+5 %** | +50 $ (+5 %) | +500 $ (+50 %) |
| Bitcoin **−5 %** | −50 $ (−5 %) | −500 $ (−50 %) |
| Bitcoin **−10 %** | −100 $ (−10 %) | etwa −1.000 $ – **liquidiert** |
| Gebühr 0,05 % beim Eröffnen + 0,05 % beim Schließen | 1 $ | 10 $ |

Ohne Hebel ist ein Minus von 10 % ein schlechter Tag, und Sie können abwarten. Mit 10x beendet derselbe Rücksetzer den Trade – selbst wenn sich der Kurs am nächsten Morgen vollständig erholt.

Wie groß sind echte Bewegungen? Bitcoin gerade: {{price:btc}}, {{fromath:btc}} vom Rekord. Tagesschwankungen von 5–10 % gab es in seiner Geschichte schon oft.

Was machen die größten Trader gerade mit Hebel? Long- und Short-Positionen der Wale auf BTC, live: [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Vorsicht**
> - **Werbung mit „100x“.** Ein hoher Maximalhebel ist eine Marketingzahl. Bei 100x kann schon 1 % Bewegung gegen Sie die Position liquidieren.
> - **Geld nachschießen, um einen Verlusttrade zu retten.** Margin aufzustocken, um der Liquidation zu entgehen, macht den Endverlust oft nur größer.
> - **„Signale“ und Hebel-Gurus kopieren.** Screenshots von +500-%-Trades verschweigen die liquidierten Konten. Niemand kann Ihnen Gewinn versprechen.

## Was das heißt, wenn Sie regelmäßig kaufen

Wenn Sie jeden Monat ein wenig kaufen und halten – zum Beispiel [Bitcoin]({lang}/btc/) oder einen [S&P-500-Fonds]({lang}/spy/) –, brauchen Sie überhaupt keinen Hebel. Ohne Hebel können Sie nicht liquidiert werden: Ein Crash tut weh, aber Sie besitzen weiterhin, was Sie gekauft haben, und können abwarten. Ein Hebel macht aus einem langfristigen Plan ein Rennen gegen die Zeit. Wenn Sie Trading lernen wollen, beginnen Sie mit einem kleinen, separaten Betrag und 1x.

Weiter auf WhatIfStack: Wie große Trader gehebelte Positionen eröffnen und schließen, zeigt der [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/); dazu der [Trading-Bereich]({lang}/trading/), der Vergleich der [Börsen]({lang}/exchanges/), Ihr Geld im [Portfolio]({lang}/me/) und alle Lektionen auf der [Lernseite]({lang}/learn/).

## Quellen

- [ESMA: ESMA beschließt Verbot binärer Optionen und Beschränkung von CFDs zum Schutz von Privatanlegern (März 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [ESMA: ESMA verabschiedet endgültige Produktinterventionsmaßnahmen zu CFDs und binären Optionen (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)
- [Investor.gov (SEC): Anlegerbulletin – Margin-Konten verstehen](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-understanding-margin-accounts)
- [FINRA: Margin-Konten – Kernthemen](https://www.finra.org/rules-guidance/key-topics/margin-accounts)

*Keine Anlageberatung.*
