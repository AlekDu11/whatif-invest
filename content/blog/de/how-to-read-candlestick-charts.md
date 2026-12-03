---
title: "Kerzencharts lesen: erst eine Kerze, dann der ganze Chart"
description: Eine Kerze zeigt 4 Kurse: Eröffnung, Hoch, Tief, Schluss. So lesen Sie Körper und Dochte, wählen den Zeitrahmen und vermeiden 3 typische Anfängerfehler.
date: 2026-12-03T15:25:00Z
category: learn
track: trading
step: 4
assets: btc, spy
stat: 4
stat_label: Kurse in jeder Kerze – Eröffnung, Hoch, Tief und Schluss
---
**Wie liest man einen Kerzenchart?** Jede „Kerze“ zeigt, was der Kurs in einem Zeitraum gemacht hat – zum Beispiel an einem Tag: wo er startete (Eröffnung), sein höchster und tiefster Punkt (Hoch, Tief) und wo er endete (Schluss). Grün heißt: Schluss über der Eröffnung, Rot: darunter. Reiht man viele Kerzen aneinander, sieht man die Geschichte des Marktes auf einen Blick.

> **Das Wichtigste**
> - Eine Kerze = 4 Kurse: Eröffnung, Hoch, Tief, Schluss. Der dicke **Körper** reicht von der Eröffnung bis zum Schluss, die dünnen **Dochte** (Schatten) bis zum Hoch und Tief.
> - Der **Zeitrahmen** bestimmt, was eine Kerze bedeutet: Im „1D“-Chart ist sie ein Tag, im „1h“-Chart eine Stunde. Derselbe Markt kann im einen ruhig, im anderen wild aussehen.
> - Kerzen beschreiben die Vergangenheit, sie sagen die Zukunft nicht voraus. Muster mit klangvollen Namen garantieren nichts – die meisten Privattrader, die auf kurzen Charts handeln, verlieren Geld.

## Woher die Kerzen kommen

Kerzencharts entstanden im Japan des 18. Jahrhunderts: Der Reishändler Munehisa Homma untersuchte, wie die Stimmung der Händler den Reispreis bewegte. Der US-Analyst Steve Nison brachte die Methode 1991 mit seinem Buch *Japanese Candlestick Charting Techniques* in den Westen. Heute zeigen fast alle Börsen, Broker und Chart-Seiten – auch die [TradingView-Charts auf WhatIfStack]({lang}/btc/) – standardmäßig Kerzen.

## Eine Kerze, Stück für Stück

- **Körper (der dicke Teil):** vom Eröffnungs- bis zum Schlusskurs.
- **Grüner (oder weißer/hohler) Körper:** Schluss **über** der Eröffnung – der Kurs ist im Zeitraum gestiegen.
- **Roter (oder schwarzer/gefüllter) Körper:** Schluss **unter** der Eröffnung – der Kurs ist gefallen.
- **Oberer Docht (Schatten):** die dünne Linie bis zum **höchsten** Kurs.
- **Unterer Docht:** die dünne Linie bis zum **tiefsten** Kurs.

Farben sind eine Einstellung, kein Gesetz. In China und Südkorea zeigen viele Apps steigende Kerzen rot und fallende grün oder blau. Schauen Sie immer auf die Legende.

## Ein Rechenbeispiel (Beispielzahlen)

Stellen Sie sich eine Tageskerze von Bitcoin vor:

- Eröffnung: 90.000 $ – der Kurs zu Tagesbeginn.
- Hoch: 93.000 $ – die Spitze des oberen Dochts.
- Tief: 88.500 $ – das Ende des unteren Dochts.
- Schluss: 92.000 $ – der Kurs am Tagesende.

Der Schluss (92.000 $) liegt über der Eröffnung (90.000 $), also ist die Kerze **grün**. Der Körper misst 2.000 $ (+2,2 %). Im Tagesverlauf fiel der Kurs 1.500 $ unter die Eröffnung und erreichte später 93.000 $, hielt sich oben aber nicht: Er schloss 1.000 $ tiefer. Die ganze Spanne vom Tief bis zum Hoch betrug 4.500 $ – rund 5 % an einem Tag. Diese Spanne ist ein schnelles Maß dafür, wie sprunghaft (volatil) der Markt war.

Der echte Bitcoin-Kurs jetzt: {{price:btc}}.

## Schritt für Schritt: einen echten Chart in 2 Minuten lesen

1. **Schritt 1 – Öffnen Sie eine Anlageseite,** zum Beispiel [Bitcoin]({lang}/btc/) oder den S&P-500-Fonds [SPY]({lang}/spy/), und scrollen Sie zum Chart.
2. **Schritt 2 – Schalten Sie auf Kerzen um,** falls Sie eine Linie sehen: Im TradingView-Chart den Charttyp-Knopf (kleines Kerzensymbol) drücken und „Kerzen“ wählen.
3. **Schritt 3 – Wählen Sie den Zeitrahmen.** Starten Sie mit „1D“ (eine Kerze = ein Tag). „1W“ (Woche) zeigt das große Bild; „1h“ oder „15m“ zeigen Rauschen, das sich jede Minute ändert.
4. **Schritt 4 – Fahren Sie mit der Maus über eine Kerze.** Oben erscheinen O, H, L, C (Eröffnung, Hoch, Tief, Schluss). Gleichen Sie sie mit der Form ab: Körper = O bis C, Dochte = H und L.
5. **Schritt 5 – Lesen Sie die Reihe, nicht eine Kerze.** Überwiegen in den letzten Wochen grüne oder rote Kerzen? Werden die Körper länger (starke Bewegungen) oder kürzer (der Markt beruhigt sich)? Lange Dochte heißen: Der Kurs lief weit und kam zurück – Käufer oder Verkäufer haben ihn zurückgedrängt.
6. **Schritt 6 – Schauen Sie auf die Volumenbalken** unter dem Chart: Eine große Kerze bei hohem Volumen heißt, viele haben gehandelt; bei winzigem Volumen zählt sie weniger.

> **⚠️ Vorsicht**
> - **Muster für Signale halten.** „Hammer“, „Doji“ oder „Engulfing“ beschreiben eine Form, kein Versprechen. Eine Studie von 2006 im *Journal of Banking & Finance* testete Kerzenmuster an großen US-Aktien (1992–2002) und fand keinen Mehrwert für Anleger.
> - **Auf dem 1-Minuten-Chart handeln.** Kurze Zeitrahmen sind vor allem Rauschen, und jeder Trade kostet Gebühren und Spread (siehe die Lektion zu [Orderbuch und Spread]({lang}/blog/order-book-and-spread/)). Die EU-Aufsicht ESMA stellte fest, dass 74–89 % der Privatkundenkonten mit CFDs Geld verloren.
> - **Den Zeitrahmen vergessen.** Eine „riesige rote Kerze“ im 5-Minuten-Chart kann im Tageschart ein winziger Rücksetzer sein. Prüfen Sie vor jeder Reaktion, welchen Zeitrahmen Sie sehen.

## Was das bedeutet, wenn Sie regelmäßig kaufen

Wer jeden Monat ein wenig kauft, muss nicht jede Kerze lesen. Ein Wochen- oder Monatschart reicht, um zu sehen, wo der Kurs im Vergleich zum letzten Jahr steht – und eine rote Kerze heißt nur, dass Ihr nächster regelmäßiger Kauf etwas mehr fürs gleiche Geld bekommt. Kerzen sind eine Lesefähigkeit, kein Grund, öfter zu handeln.

Weiter auf WhatIfStack: Was die größten Krypto-Trader tun, sehen Sie im [Trading-Bereich]({lang}/trading/) und im Live-[Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/); Anlagen kommen auf Ihre [Watchlist]({lang}/me/), alle Lektionen finden Sie unter [Lernen]({lang}/learn/).

## Quellen

- [CME Group Education: Charttypen – Kerzen, Linie, Balken](https://www.cmegroup.com/education/courses/technical-analysis/chart-types-candlestick-line-bar.html)
- [Britannica Money: Kerzencharts und Muster](https://britannica.com/money/candlestick-pattern-charts)
- [Marshall, Young & Rose (2006): Candlestick technical trading strategies — can they create value for investors? Journal of Banking & Finance 30(8)](https://ideas.repec.org/a/eee/jbfina/v30y2006i8p2303-2323.html)
- [ESMA: Produktinterventionsmaßnahmen zu CFDs und binären Optionen (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Keine Anlageberatung.*
