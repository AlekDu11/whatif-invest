---
title: "Hyperliquid Anleitung: in 7 Schritten zum ersten Trade, 0,045 % Gebühr"
description: Hyperliquid Schritt für Schritt: wer es nutzen darf, Wallet, USDC einzahlen, erster Trade mit wenig Hebel, Liquidation, Gebühren und Auszahlung.
date: 2026-12-02 10:45
category: guides
tags: hyperliquid, trading
assets: hype, btc
stat: 0,045 %
stat_label: Taker-Gebühr für Perpetuals auf Hyperliquid, Basisstufe (2.12.2026)
---
Um auf Hyperliquid zu handeln, verbindest du eine Krypto-Wallet (oder meldest dich per E-Mail an), zahlst mindestens 5 USDC ein und eröffnest eine Long- oder Short-Position auf einen Perpetual Future – ohne Kontoeröffnung und ohne Identitätsprüfung. Das geht schnell und günstig, aber das Hauptprodukt ist Handel mit Hebel. Die erste ehrliche Lektion lautet deshalb: wie du nicht liquidiert wirst.

> **Das Wichtigste**
> - Die Basisgebühr für Perpetual Futures lag bei 0,045 % für Market-Orders und 0,015 % für Limit-Orders, die im Orderbuch warten (Gebührenseite, geprüft am 2. Dezember 2026).
> - Die Mindesteinzahlung beträgt 5 USDC. Mit einer Wallet ist ein kleinerer Betrag laut offizieller Dokumentation verloren.
> - Hyperliquids Nutzungsbedingungen schließen Einwohner der USA, der kanadischen Provinz Ontario und sanktionierter Gebiete aus.

## Was Hyperliquid ist

Hyperliquid ist eine dezentrale Börse (DEX) mit eigener Blockchain. Das bekannteste Produkt sind **Perpetual Futures** („Perps“): Kontrakte, die dem Kurs von BTC, ETH, HYPE und vielen anderen Coins folgen und kein Verfallsdatum haben. Du kannst auf steigende (Long) oder fallende Kurse (Short) setzen und einen Hebel nutzen – geliehenes Exposure, das Gewinne und Verluste vervielfacht. Daneben gibt es einen Spot-Markt, auf dem du Token einfach kaufst.

Weil es eine DEX ist, verwahrt niemand dein Konto: Deine Wallet ist dein Login, jeder Trade steht auf der Blockchain. Deshalb sind die Positionen der Wale öffentlich, und du kannst sie live in unserem [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/) verfolgen.

{{whales:BTC}}

## Wer es nutzen darf

Die Nutzungsbedingungen von Hyperliquid (Fassung vom 15. Juni 2026) stufen Einwohner der **USA**, der Provinz **Ontario** in Kanada und von Gebieten unter Sanktionen oder Exportkontrollen (etwa Kuba, Iran, Nordkorea, Syrien sowie die besetzten Regionen Krim, Donezk und Luhansk) als „eingeschränkte Personen“ ein. Wer dort lebt, ist hier falsch – Umgehungstipps gibt es von uns nicht. In Deutschland, Österreich und der Schweiz gelten die örtlichen Regeln. Hyperliquid ist kein von der BaFin oder einer anderen Aufsicht beaufsichtigter Broker, es gibt also keinen Anlegerschutz.

## Schritt für Schritt: dein erster Trade

1. **Login wählen.** Eine EVM-Wallet (die Dokumentation empfiehlt Rabby; MetaMask, Coinbase Wallet und WalletConnect gehen auch) oder deine E-Mail-Adresse. Bei einer Wallet schreibst du die Wiederherstellungsphrase auf Papier und gibst sie niemandem: Wer sie hat, hat dein Geld.
2. **USDC besorgen.** Kauf sie auf der Börse, die du schon nutzt. Für den Wallet-Login brauchst du USDC im **Arbitrum**-Netzwerk und etwas ETH auf Arbitrum für Gas. E-Mail-Konten können USDC auch von Ethereum, Base oder Polygon einzahlen.
3. **[Hyperliquid](/go/hyperliquid?from=guide-hl&l=de) öffnen und auf Connect klicken.** Per E-Mail gibst du den 6-stelligen Code ein. Mit Wallet bestätigst du die Verbindung, klickst auf **Enable Trading** und signierst – diese Signatur kostet kein Gas.
4. **Einzahlen.** Betrag eingeben und in der Wallet bestätigen. Laut Dokumentation ist das Geld in unter einer Minute da. Schick mindestens 5 USDC und nur USDC über ein unterstütztes Netzwerk.
5. **Zuerst Hebel und Margin-Modus.** Vor der Order klickst du auf den Hebel-Button und wählst **1x–3x**. Stell auf **Isolated** (isolierte Margin): Dann kann ein Verlusttrade nur seine eigene Margin kosten, nicht das ganze Konto (Standard ist Cross).
6. **Kleine Order platzieren.** Coin wählen, Long oder Short, Größe eingeben. Die nötige Margin ist Positionsgröße geteilt durch Hebel: Eine Position über 300 $ mit 3x bindet 100 $. Eine Limit-Order (dein Preis, wartet im Orderbuch) ist günstiger als eine Market-Order.
7. **Stop-Loss und Ausstieg.** Setz sofort einen Stop-Loss und schau dir den Liquidationspreis neben der Position an. Zum Auszahlen schließt du die Position und nutzt **Withdraw**: Laut Dokumentation sind die USDC nach etwa 3–4 Minuten in deiner Arbitrum-Wallet, eine kleine Gebühr zeigt die App vor der Bestätigung an.

## So funktioniert die Liquidation

Jede Position hat einen Liquidationspreis. Fällt dein Kapital unter die Erhaltungsmarge – die Hälfte der Anfangsmarge beim Maximalhebel des Coins –, schließt Hyperliquid die Position per Market-Order. Reicht das nicht, übernimmt der Liquidator-Vault des Protokolls die Position, und die verbleibende Margin wird laut Dokumentation nicht zurückgezahlt. Maßgeblich ist der **Mark Price**, der Kurse großer Börsen mit Hyperliquids Orderbuch kombiniert. Die Liquidation kann also auslösen, auch wenn der letzte Trade auf dem Bildschirm harmlos aussieht.

In einfachen Zahlen: Mit 10x Hebel löscht eine Bewegung von etwa 10 % gegen dich die Margin aus, mit 2x braucht es rund 50 %. Wenig Hebel gibt dir Spielraum für Fehler.

## Was es kostet

| Gebühr (Basisstufe, 2. Dezember 2026) | Perpetuals | Spot |
|---|---|---|
| Taker (Market-Order) | 0,045 % | 0,070 % |
| Maker (Limit-Order im Buch) | 0,015 % | 0,040 % |

Eine Position über 1.000 $, per Market-Order eröffnet und geschlossen, kostet rund 0,90 $ Gebühren. Dazu kommen **Funding-Zahlungen** zwischen Longs und Shorts, solange die Position offen ist – je nach Markt zahlst oder bekommst du. Wer HYPE staked, erhält 5 % (ab 10 HYPE) bis 40 % Rabatt, und laut Gebührenseite gelten Empfehlungsrabatte für die ersten 25 Mio. $ Handelsvolumen. Der Token der Börse selbst steht gerade bei {{price:hype}}.

## Darauf solltest du achten

- **Die meisten Hebel-Trader verlieren.** Als die EU-Aufsicht ESMA 2018 ähnliche Hebelprodukte (CFDs) für Privatkunden beschränkte, zeigten Daten der nationalen Aufseher, dass 74–89 % der Privatkonten Geld verloren. Deshalb wurde der Hebel für Krypto-CFDs auf 2x begrenzt.
- **Keine Einlagensicherung, niemand macht Fehler rückgängig.** Falsches Netzwerk oder Phishing-Seite – und das Geld ist weg. Öffne die App nur über dein eigenes Lesezeichen.
- **Gefälschte „Hyperliquid-Airdrops“ und „Claim“-Seiten** gibt es ständig. Die echte App fragt nie nach deiner Wiederherstellungsphrase.
- **Wale kopieren ist keine Strategie.** Sie können anderswo Gegenpositionen halten, und ihr Risiko ist nicht deins.
- **Steuern:** Gewinne aus Krypto-Derivaten werden in Deutschland anders behandelt als der direkte Coin-Kauf. Details auf unserer [Steuerseite]({lang}/taxes/de/).

## Was das bedeutet, wenn du regelmäßig kaufst

Hebel und Sparplan ziehen in entgegengesetzte Richtungen. Ein fester Betrag jeden Monat funktioniert, weil du keinen Zeitpunkt treffen musst; ein Hebeltrade scheitert, wenn du ein paar Stunden falsch liegst. Zum Vergleich: Wer 5 Jahre lang 10 $ am Tag in Bitcoin gesteckt hat, hat {{dcainv:5}} investiert und heute {{dca:btc:5}} ({{dcaroi:btc:5}}) – ganz ohne Liquidationspreis, auch wenn Bitcoin in der Vergangenheit mehr als 70 % vom Hoch gefallen ist. Wenn du Hyperliquid ausprobierst, dann nur mit einem kleinen Teil, den du komplett verlieren kannst. Rechne deinen Plan im [Bitcoin-Rechner]({lang}/btc/#calc) durch; andere Plattformen und Angebote findest du auf unserer [Bonus-Seite]({lang}/bonuses/).

## Häufige Fragen

**Brauche ich eine Verifizierung (KYC) bei Hyperliquid?** Nein. Du verbindest eine Wallet oder meldest dich per E-Mail an, ohne Ausweis. Das heißt aber auch: Eine verlorene Wallet kann niemand wiederherstellen.

**Wie hoch ist die Mindesteinzahlung?** 5 USDC. Mit Wallet sind kleinere Beträge verloren; bei E-Mail-Konten werden Einzahlungen zwischen 1 und 5 USDC zurückgeschickt.

**Welchen Hebel sollten Einsteiger nehmen?** Hyperliquid erlaubt jede ganze Zahl bis zum Maximum des jeweiligen Coins. Fang mit 1x–3x und isolierter Margin an; 1x auf einem Perpetual ähnelt dem Halten des Coins, abzüglich Funding.

**Ist Hyperliquid in Deutschland erlaubt?** Die Bedingungen schließen Deutschland nicht aus, nur USA, Ontario und sanktionierte Gebiete. Eine deutsche Aufsicht oder Anlegerentschädigung gibt es aber nicht.

## Quellen

- [Hyperliquid Docs: How to start trading](https://hyperliquid.gitbook.io/hyperliquid-docs/onboarding/how-to-start-trading) (geprüft am 2.12.2026)
- [Hyperliquid Docs: Gebühren](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees) (geprüft am 2.12.2026)
- [Hyperliquid Docs: Liquidationen](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations) und [Margin](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/margining)
- [Hyperliquid Docs: USDC-Einzahlungen](https://hyperliquid.gitbook.io/hyperliquid-docs/support/faq/deposit-or-transfer-issues-missing-lost/deposited-usdc.md)
- [Datawallet: unterstützte und gesperrte Länder](https://www.datawallet.com/de/crypto/hyperliquid-supported-and-restricted-countries) (Zusammenfassung der Bedingungen vom 15.06.2026)
- [ESMA: Beschränkung von CFDs für Privatanleger, 27.03.2018](https://www.esma.europa.eu/node/84933)

Setz dir ein Lesezeichen für WhatIfStack, um die Wale live zu verfolgen, und folge [unserem Telegram-Kanal](https://t.me/WhatIfStack).

*Keine Anlageberatung. Hebelhandel kann deine gesamte Einzahlung schnell vernichten; frühere Ergebnisse garantieren keine künftigen Renditen. Der Hyperliquid-Link ist ein Partnerlink und ändert deine Gebühren nicht.*
