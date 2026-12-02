---
title: "Bitcoin fiel durch KI-Verschlüsselungsgerücht auf 57.873 $: 4 Anthropic-Papiere"
description: Hat KI die Verschlüsselung geknackt? 4 Gitter-Papiere von Anthropic trafen kein reales System, doch Bitcoin fiel auf 57.873 $ und Cloudflare stieg um 11,8%.
date: 2026-12-02
category: ai
tags: ai, anthropic, encryption, quantum, bitcoin, cybersecurity, lattice cryptography
assets: anthropic, btc, eth, panw, net-etf, crwd, zec, qrl
stat: $57,873
stat_label: Bitcoin-Tief nach der KI-Verschlüsselungspanik am 30. November
---
Nein, KI hat die Verschlüsselung, die Ihr Bankkonto oder Ihre Bitcoin schützt, nicht geknackt. Am 30. November veröffentlichte Anthropic vier theoretische Papiere mit Ergebnissen, die noch unveröffentlichte Claude-Modelle gefunden hatten: Sie zeigen einen schnelleren Quantenangriff auf gitterbasierte Kryptografie, also die Mathematik hinter den neuen US-Standards für Post-Quanten-Verschlüsselung. Der Angriff braucht einen Quantencomputer, den es nicht gibt, und funktioniert nur bei Schlüsselgrößen, die weit über allem liegen, was irgendjemand verwendet. Trotzdem drückte ein Wochenende voller Gerüchte Bitcoin auf 57.873 $ bei Binance, während Cybersecurity-Aktien und Anthropic selbst kräftig zulegten.

> **Das Wichtigste**
> - Die vier Anthropic-Papiere betreffen gitterbasierte Kryptografie (ML-KEM und ML-DSA), nicht RSA und nicht die Signaturen auf elliptischen Kurven, die Bitcoin und Ethereum verwenden; laut Anthropic haben sie heute keine praktischen Folgen.
> - Bitcoin markierte am 30. November ein Tief von 57.873 $, nachdem Elon Musk ein Gerücht wiederholt hatte, ein KI-Labor habe RSA-2048 geknackt, und stieg am 1. Dezember wieder über 60.000 $.
> - Am selben Tag stiegen Cloudflare um 11,8%, Palo Alto Networks um 10,1% und Anthropic um 15,86% auf 106,45 $, der höchste Schlusskurs seit dem Börsengang am 19. November.

## Was Anthropic tatsächlich gefunden hat

Die Papiere befassen sich mit „strukturierten Gittern“, der Mathematik hinter ML-KEM und ML-DSA, zwei Standards für Verschlüsselung und digitale Signaturen, die die USA 2024 verabschiedet haben, um Daten vor künftigen Quantencomputern zu schützen. Eines der Papiere beschreibt einen Quantenalgorithmus, der diese Probleme schneller angreift als bisher bekannte Methoden, aber nur bei Schlüsselgrößen weit jenseits der Praxis. Bei den heute verwendeten Größen ist er langsamer als bestehende Angriffe.

Anthropic erklärte, die Ergebnisse beträfen heutige Sicherheitssysteme nicht und ließen sich nicht in eine praktische Bedrohung für weit verbreitete Verfahren verwandeln. Zugleich senke die Arbeit das langfristige Vertrauen des Unternehmens in strukturierte Gitter. Eine externe Gruppe von Kryptografen, die Cryptography Incident Review Group, die die Ergebnisse seit dem 16. November kannte, nannte die nötige Rechenleistung „galaktisch“, erwartet aber, dass die Methode verbessert wird.

Der Informatiker Scott Aaronson sprach von einer wichtigen Entwicklung in der Kryptoanalyse (der Lehre vom Knacken von Codes), aber nicht von einer unmittelbaren Gefahr für die heutige Verschlüsselung.

## Wie aus einem Gerücht ein Ausverkauf wurde

Die Angst baute sich über eine Woche auf. Am 25. November schrieb Aaronson, KI-Labore säßen Berichten zufolge auf kryptografischen „Bomben“. Am 26. November warnte die Bank of England, dass Spitzen-KI genutzt werden könnte, um Schwachstellen in der Verschlüsselung auszunutzen. Am Sonntag, 29.–30. November, antwortete Elon Musk „Ich habe das von ein paar Leuten gehört“ auf einen Beitrag, ein Labor habe 2048-Bit-RSA geknackt, die Verschlüsselung hinter einem Großteil des Online-Bankings.

Bitcoin, ohnehin im schlechtesten Monat seit Juni 2022, fiel am späten 30. November bei Binance auf 57.873 $. Als die Papiere erschienen und nichts Praktisches zeigten, erholte er sich: Am 1. Dezember notierte er um 61.000 $, rund 4% über dem Tief. Zcash, eine Privacy-Coin, stieg an diesem Tag um etwa 10%.

Heute kostet Bitcoin **{{price:btc}}** und Ethereum **{{price:eth}}**.

{{whales:BTC}}

Was machen die größten Trader? Long- und Short-Positionen der Wale in BTC live: [Hyperliquid-Wal-Tracker]({lang}/trading/hyperliquid/).

## Warum Bitcoin und Ethereum nicht betroffen sind

Bitcoin und Ethereum signieren Transaktionen mit Kryptografie auf elliptischen Kurven (ECDSA, bei Bitcoin zusätzlich Schnorr), nicht mit Gittern. Bitcoin-Core-Entwickler Rob Hamilton sagte, die Papiere hätten „null Auswirkungen“ auf Bitcoin. Der Kryptograf Dev Ojha wies auf die unbequeme Kehrseite hin: Ein ausreichend leistungsfähiger Quantencomputer würde elliptische Kurven früher brechen als Gitter. Das ist das eigentliche langfristige Risiko, und es hat mit diesen Papieren nichts zu tun.

Die Bitcoin-Entwickler arbeiten bereits daran. BIP-361, ein im April 2026 eingereichter Vorschlag, würde die heutigen Signaturen schrittweise durch Post-Quanten-Signaturen ersetzen. Eine Studie vom Juni 2026 schätzte, dass rund 6 Mio. BTC, etwa 30% des Angebots, auf Adressen liegen, die einem Quantenangriff ausgesetzt wären. Vitalik Buterin argumentierte, die Branche brauche eine Reserve-Kryptografie. Keine Maschine ist auch nur in die Nähe gekommen, einen Bitcoin-Schlüssel zu knacken; der Zeithorizont wird in Jahren gemessen.

## Wer auf die Nachricht reagierte

Der Markt sah die Angst als gute Nachricht für Unternehmen, die Sicherheit verkaufen. Cloudflare sprang am 30. November um 11,8%, Palo Alto Networks um 10,1%; CrowdStrike meldete zudem, dass sein Cloud-Security-Geschäft die Marke von 1 Mrd. $ wiederkehrendem Jahresumsatz überschritten hat. Anthropic schloss 15,86% höher bei 106,45 $, auch dank der Aufnahme in die MSCI-Indizes am 1. Dezember. Am 1. Dezember fiel Anthropic zunächst um mehr als 4% und drehte dann auf ein Plus von 1,3%. Heute kostet die Aktie **{{price:anthropic}}** ([Anthropic-Seite]({lang}/anthropic/)).

{{table:panw,net-etf,crwd,zs,ftnt:1}}

## Beide Seiten der Debatte

**„Es ist eine echte Warnung.“** KI-Modelle fanden neue Mathematik, die menschliche Kryptografen übersehen hatten. Standards, deren Einführung Regierungen von allen verlangt haben, wirken langfristig nun weniger sicher, und es gibt keinen naheliegenden Ersatz, falls Gitter versagen. Die Warnung der Bank of England zeigt, dass Aufseher das KI-gestützte Knacken von Codes ernst nehmen.

**„Es ist Panikmache.“** Nichts, was heute im Einsatz ist, wurde geknackt; der Angriff ist theoretisch und braucht Hardware, die niemand hat. Einige Kritiker meinten, das eigentliche Problem sei die Woche des Schweigens vor der Veröffentlichung gewesen, in der Gerüchte wie Musks Beitrag die Kurse bewegten. Experten rieten, nicht in Panik zu geraten und Updates nicht aufzuschieben.

## Was das bedeutet, wenn Sie regelmäßig kaufen

DCA (Cost-Average-Effekt) heißt, nach Plan einen festen Betrag zu kaufen, sodass ein gerüchtegetriebener Einbruch einfach einer von vielen Kauftagen wird und keine Entscheidung unter Stress. Über fünf Jahre wären aus 10 Dollar am Tag {{dca:btc:5}} in Bitcoin ({{dcaroi:btc:5}}), {{dca:panw:5}} in Palo Alto Networks ({{dcaroi:panw:5}}) und {{dca:spy:5}} in einem S&P-500-Fonds ({{dcaroi:spy:5}}) geworden, bei {{dcainv:5}} Einsatz. Die Quantenfrage ist ein echtes langfristiges Risiko für jede Krypto-Anlage, und solche Geschichten werden wiederkommen; eine breite Mischung von Anlagen verteilt dieses Risiko. Vergangene Ergebnisse sind keine Prognose.

Coins, die als „quantenresistent“ beworben werden, handeln ebenfalls auf solche Schlagzeilen, ohne Beleg, dass sie gebraucht werden; über 12 Monate liegt Quantum Resistant Ledger bei {{chg1y:qrl}} und Zcash bei {{chg1y:zec}}.

{{table:btc,eth,zec,qrl,tao:1}}

Alle KI-Aktien und -Token finden Sie auf unserer [KI-Seite]({lang}/ai/), wie weit jede Anlage von ihrem Höchststand entfernt ist, unter [Allzeithochs]({lang}/ath/), und Ihren eigenen Plan testen Sie im [Vergleich]({lang}/compare/).

## FAQ

**Hat KI RSA oder die Bankverschlüsselung geknackt?** Nein. Die Anthropic-Papiere handeln nicht von RSA, sondern von gitterbasierter Kryptografie, und laut Anthropic haben sie keine praktischen Auswirkungen auf heute genutzte Systeme.

**Sind meine Bitcoin sicher?** Diese Papiere berühren die Bitcoin-Signaturen auf elliptischen Kurven nicht. Das langfristige Risiko ist ein großer Quantencomputer, den es noch nicht gibt; Entwickler diskutieren einen Wechsel zu Post-Quanten-Signaturen (BIP-361).

**Was ist Post-Quanten-Kryptografie?** Verschlüsselung, die künftigen Quantencomputern standhalten soll. Die US-Standards ML-KEM und ML-DSA basieren auf Gittern; Experten raten jetzt, die höchsten Sicherheitsstufen zu nutzen und Verfahren zu kombinieren, die auf unterschiedlicher Mathematik beruhen.

## Quellen

- [Fortune, 1. Dezember 2026: Nach Musks RSA-Gerücht sagt Anthropic, ein unveröffentlichtes Claude habe einen theoretischen Post-Quanten-Angriff gefunden](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/)
- [CoinDesk, 30. November 2026: Kryptografie-Durchbruch von Claude, Forscher sagen, Bitcoin und Ethereum sind sicher](https://www.coindesk.com/tech/2026/11/30/anthropic-s-claude-discovers-major-cryptography-breakthrough-but-researchers-say-bitcoin-and-ethereum-are-safe)
- [Bitcoin.com News: Bitcoin fiel unter 58.000 $ wegen eines KI-Verschlüsselungspapiers, das „nichts“ geknackt hat](https://news.bitcoin.com/market-updates/anthropic-claude-lattice-papers-bitcoin-58k/)
- [Startup Fortune: Bitcoin steigt wieder über 60.000 $, als die Anthropic-Verschlüsselungspanik abklingt](https://startupfortune.com/bitcoin-climbs-back-above-60000-after-anthropics-encryption-scare-fades/)
- [AP über Pittsburgh Post-Gazette, 1. Dezember 2026: Nvidia und andere KI-Aktien steigen](https://www.post-gazette.com/business/personal-finance/stock-market-today-december-1-2026-7BCEJEUDVZ6AYBVV6B77RFU2SE/)
- Kurse, 12-Monats-Veränderungen und Ergebnisse für 10 Dollar am Tag: WhatIfStack-Daten, aktualisiert {{date}}.

*Keine Anlageberatung. Vergangene Wertentwicklung ist kein verlässlicher Indikator für künftige Ergebnisse.*
