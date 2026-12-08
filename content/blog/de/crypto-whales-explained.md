---
title: "Wer sind Krypto-Wale und wie beobachtet man sie auf Hyperliquid? Schritt für Schritt"
description: Ein Wal ist ein Anleger oder Trader, der den Kurs bewegen kann. Wer sie sind, warum ihre Wetten auf Hyperliquid sichtbar sind, 4 Schritte und 3 Fallen.
date: 2026-12-08T15:20:00Z
category: learn
track: trading
step: 15
assets: btc, eth, hype
stat: 4 Mio. $
stat_label: verlor der hauseigene HLP-Vault von Hyperliquid am 12. März 2025, als er den ETH-Long eines einzelnen Wals von rund 300 Millionen $ übernehmen musste (The Block)
---
**Wer sind die Wale?** Im Krypto-Bereich ist ein «Wal» eine Wallet oder ein Trader, der so groß ist, dass seine Käufe oder Verkäufe den Kurs bewegen können. Auf den meisten Börsen sehen Sie deren Wetten nicht, aber auf Hyperliquid – einer Börse, die auf ihrer eigenen öffentlichen Blockchain läuft – ist jede offene Position sichtbar. So kann jeder sehen, was die größten Trader halten. Das ist interessanter Kontext, aber kein Signal zum Kopieren: Auch Wale verlieren, manchmal spektakulär.

> **Das Wichtigste**
> - Für «Wal» gibt es keine einheitliche offizielle Definition: Analysten wie Glassnode nennen Bitcoin-Halter mit etwa 1.000 BTC oder mehr Wale; auf einem Trading-Bildschirm sind es Trader mit Positionen von vielen Millionen Dollar.
> - Auf Hyperliquid sehen Sie bei jedem großen Trader Coin, Richtung (Long oder Short), Größe, Hebel und Liquidationspreis – kostenlos und fast in Echtzeit.
> - Groß heißt nicht richtig: Im Mai 2025 verlor ein bekannter Hyperliquid-Wal über 100 Millionen $ mit einem einzigen gehebelten Bitcoin-Long (The Block).

## Wer die Wale sind

Nicht jeder Wal hatte einfach viel Glück. Die großen Wallets gehören meist:

- **Frühen Haltern** – Menschen, die Bitcoin oder andere Coins vor Jahren sehr günstig gekauft haben.
- **Unternehmen und Fonds** – Glassnode weist darauf hin, dass zu seinen «Wal»-Gruppen auch Fonds und Unternehmen wie Strategy (früher MicroStrategy) gehören.
- **Börsen und Market Makern** (Firmen, die dafür bezahlt werden, ständig Kauf- und Verkaufskurse zu stellen) – sie halten große Bestände für ihre Kunden und für den Handel.
- **Großen Tradern** – Personen oder Firmen mit großen gehebelten Wetten auf Futures; genau diese sehen Sie auf Hyperliquid.

Warum sie wichtig sind: Eine große Verkaufsorder kann den Kurs für alle nach unten drücken, und eine große gehebelte Position, die [liquidiert]({lang}/blog/liquidation-explained/) wird (zwangsweise geschlossen, wenn die Margin aufgebraucht ist), kann eine Kette von Zwangsverkäufen oder -käufen auslösen.

## So beobachten Sie sie: 4 Schritte

**Schritt 1 – Öffnen Sie den Tracker.** Gehen Sie zu unserem [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/). Eine Anmeldung ist nicht nötig: Die Daten kommen aus der kostenlosen öffentlichen API von Hyperliquid und werden alle paar Minuten aktualisiert.

**Schritt 2 – Lesen Sie das Long/Short-Verhältnis.** Oben sehen Sie pro Coin, welcher Anteil des Geldes der beobachteten Wale auf steigende Kurse ([Long]({lang}/blog/long-and-short-explained/)) und welcher auf fallende (Short) setzt. Schauen Sie immer auf die Zahl der Positionen neben den Dollar: «400 Mio. $ Long · 3» sind drei Trader, keine Masse.

**Schritt 3 – Lesen Sie eine große Position.** Unter «Größte offene Positionen» achten Sie auf vier Spalten: Größe (inklusive geliehenem Geld), [Hebel]({lang}/blog/leverage-explained/), Liquidationspreis und «bis zur Liquidation» (wie weit sich der Kurs gegen sie bewegen muss, bis die Position zwangsweise geschlossen wird). Eine 40x-Position, die 2 % von der Liquidation entfernt ist, steht am Abgrund.

**Schritt 4 – Lesen Sie «Wal-Bewegungen» – und hören Sie dann auf.** Dieser Feed zeigt neue große Positionen, große Schließungen und geschätzte Liquidationen. Notieren Sie es sich und gehen Sie zurück zum Kurschart des Coins – zum Beispiel [Bitcoin]({lang}/btc/) –, wo dieselbe Wal-Box neben dem Chart steht. Eröffnen Sie keinen Trade, nur weil ein Wal es getan hat.

Hier die Live-Box für Bitcoin:

{{whales:BTC}}

Was machen die größten Trader? Long- und Short-Positionen der Wale bei BTC, live: [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/). Jede Spalte wird ausführlich im [Leitfaden zum Wal-Tracker]({lang}/blog/hyperliquid-whale-tracker-explained/) erklärt.

## Ein Rechenbeispiel: zwei Wale, die verloren haben

**12. März 2025.** Ein Trader zahlte rund 15 Millionen $ ein und baute einen Ether-Long auf, der auf etwa 160.000 ETH anwuchs – rund 307 Millionen $. Als sich der Kurs gegen ihn bewegte, war die Position zu groß, als dass der Markt sie hätte aufnehmen können. Deshalb übernahm der Gemeinschafts-Vault von Hyperliquid (HLP) sie und verlor etwa 4 Millionen $, während der Trader rund 1,8 Millionen $ Gewinn abzog (The Block). Danach senkte Hyperliquid den maximalen Hebel auf 40x bei BTC und 25x bei ETH.

**30. Mai 2025.** Trader James Wynn hatte einen Bitcoin-Long von rund 1,25 Milliarden $ mit 40-fachem Hebel aufgebaut. Ein Kursrückgang löste Teilliquidationen aus, und am Ende lag er mehr als 100 Millionen $ im Minus (The Block).

Die Lehre für Einsteiger: Wale arbeiten mit Geld, Hebel und Risikoniveaus, die Sie nicht vollständig sehen. Ihnen zu folgen heißt, ihr Risiko zu tragen – ohne ihre Informationen und ohne ihren Ausstiegsplan.

> **⚠️ Vorsicht**
> - **Einen Wal kopieren.** Ein Short eines Wals auf Hyperliquid kann eine Absicherung (Hedge) für Coins sein, die er anderswo hält. Sie sehen nur eine Seite seines Depots, und das ein paar Minuten zu spät.
> - **«Wal-Signal»-Kanäle und Bots.** Bezahlte Gruppen, die garantierten Gewinn durch «Folgen des Smart Money» versprechen, sind eine verbreitete Betrugsmasche. Echte Wal-Daten sind kostenlos und öffentlich.
> - **Hohen Hebel nutzen, weil Wale es tun.** Die meisten Privatanleger, die mit Hebel handeln, verlieren Geld: In den Daten, die die ESMA 2018 ausgewertet hat, verloren 74–89 % der CFD-Konten von Privatanlegern Geld. Fangen Sie ohne Hebel an – oder lassen Sie ihn ganz weg.

## Was das heißt, wenn Sie regelmäßig kaufen

Wenn Sie jeden Monat ein bisschen kaufen, sind Wale etwas zum Beobachten, nicht zum Nachmachen. Ihre Wetten ändern sich stündlich; regelmäßiges Kaufen funktioniert gerade deshalb, weil es die Stunde ignoriert. Wer 5 Jahre lang 10 $ am Tag in Bitcoin gesteckt hat, hat {{dcainv:5}} investiert und besitzt heute {{dca:btc:5}} ({{dcaroi:btc:5}}) – ganz ohne Hebel, obwohl Bitcoin schon mehr als 70 % von einem Hoch gefallen ist und das wieder tun kann.

Weiter auf WhatIfStack: öffnen Sie den [Trading-Bereich]({lang}/trading/), um Wale, Haie und Delfine nebeneinander zu sehen, verfolgen Sie den [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/), sehen Sie sich [Ethereum]({lang}/eth/) und [HYPE]({lang}/hype/) an und finden Sie alle Lektionen auf der [Lernseite]({lang}/learn/).

## Quellen

- [Glassnode: Der ultimative Leitfaden zu Bitcoin-Walen (September 2023)](https://research.glassnode.com/content/the-ultimate-guide-to-bitcoin-whales-2/)
- [The Block: HYPE fällt nach 4 Millionen $ Verlust im HLP-Vault durch Wal-Liquidation (12. März 2025)](https://www.theblock.co/news/markets/2025-03-12-hype-drop-hlp-vault-loss-hyperliquid-whale-liquidation-345866)
- [The Block: James Wynn mit über 100 Millionen $ Verlust (30. Mai 2025)](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [Hyperliquid Docs: info endpoint (perpetuals)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals)
- [ESMA: ESMA beschließt Verbot binärer Optionen und Beschränkung von CFDs zum Schutz von Privatanlegern (März 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Keine Anlageberatung.*
