---
title: "Chi sono le balene delle crypto e come seguirle su Hyperliquid: passo dopo passo"
description: Una balena è un holder o trader così grande da muovere il prezzo. Chi sono, perché su Hyperliquid vedi le loro scommesse, come leggerle in 4 passi e 3 trappole.
date: 2026-12-08T15:20:00Z
category: learn
track: trading
step: 15
assets: btc, eth, hype
stat: 4 mln $
stat_label: quanto ha perso il vault HLP di Hyperliquid il 12 marzo 2025, quando ha dovuto rilevare il long su ETH da circa 300 milioni di dollari di una sola balena (The Block)
---
**Chi sono le balene?** Nelle crypto una «balena» è un wallet o un trader così grande che i suoi acquisti o le sue vendite possono muovere il prezzo. Sulla maggior parte degli exchange le loro scommesse non si vedono, ma su Hyperliquid — un exchange che gira su una propria blockchain pubblica — ogni posizione aperta è visibile, quindi chiunque può guardare cosa tengono i trader più grandi. È un contesto interessante; non è un segnale da copiare, perché anche le balene perdono, a volte in modo clamoroso.

> **In sintesi**
> - «Balena» non ha una definizione ufficiale unica: analisti come Glassnode chiamano balene chi detiene circa 1.000 BTC o più; su una schermata di trading indica i trader con posizioni da molti milioni di dollari.
> - Su Hyperliquid vedi per ogni grande trader la moneta, la direzione (long o short), la dimensione, la leva e il prezzo di liquidazione — gratis, quasi in tempo reale.
> - Grande non vuol dire avere ragione: a maggio 2025 una famosa balena di Hyperliquid ha perso oltre 100 milioni di dollari su un solo long su Bitcoin a leva (The Block).

## Chi sono le balene

Non tutte le balene sono persone molto fortunate. I grandi wallet di solito appartengono a:

- **Primi holder** — persone che hanno comprato bitcoin o altre monete anni fa, a prezzi bassissimi.
- **Aziende e fondi** — Glassnode nota che i suoi gruppi di «balene» includono anche fondi e aziende come Strategy (ex MicroStrategy).
- **Exchange e market maker** (società pagate per offrire sempre un prezzo di acquisto e di vendita) — tengono grandi quantità per i clienti e per il trading.
- **Grandi trader** — persone o società che fanno grandi scommesse a leva sui futures; sono quelli che vedi su Hyperliquid.

Perché contano: un grosso ordine di vendita può spingere il prezzo giù per tutti, e una grossa posizione a leva che viene [liquidata]({lang}/blog/liquidation-explained/) (chiusa d'ufficio quando il margine finisce) può innescare una catena di vendite o acquisti forzati.

## Come seguirle: 4 passi

**Passo 1 — Apri il tracker.** Vai sul nostro [tracker delle balene Hyperliquid]({lang}/trading/hyperliquid/). Non serve registrarsi: i dati arrivano dall'API pubblica e gratuita di Hyperliquid e si aggiornano ogni due o tre minuti.

**Passo 2 — Leggi l'equilibrio long/short.** In alto vedi, per ogni moneta, quale quota dei soldi delle balene monitorate scommette su un rialzo ([long]({lang}/blog/long-and-short-explained/)) o su un ribasso (short). Guarda sempre il numero di posizioni accanto ai dollari: «400 milioni $ long · 3» sono tre trader, non una folla.

**Passo 3 — Leggi una grande posizione.** In «Maggiori posizioni aperte» guarda quattro colonne: dimensione (soldi presi in prestito inclusi), [leva]({lang}/blog/leverage-explained/), prezzo di liquidazione e «alla liquidazione» (quanto deve muoversi il prezzo contro di loro prima della chiusura forzata). Una posizione a 40x al 2% dalla liquidazione vive sul filo del rasoio.

**Passo 4 — Leggi «Movimenti delle balene», poi fermati.** Questo feed mostra le nuove grandi posizioni, le grandi chiusure e le liquidazioni stimate. Prendine nota, poi torna al grafico del prezzo della moneta — per esempio [Bitcoin]({lang}/btc/) — dove lo stesso riquadro delle balene sta accanto al grafico. Non aprire un'operazione solo perché l'ha fatto una balena.

Ecco il riquadro in tempo reale per Bitcoin:

{{whales:BTC}}

Cosa stanno facendo i trader più grandi? Le posizioni long e short delle balene su BTC, in tempo reale: [tracker delle balene Hyperliquid]({lang}/trading/hyperliquid/). Per ogni colonna spiegata nel dettaglio, leggi [la guida al tracker delle balene]({lang}/blog/hyperliquid-whale-tracker-explained/).

## Un esempio con i numeri: due balene che hanno perso

**12 marzo 2025.** Un trader ha depositato circa 15 milioni di dollari e costruito un long su Ether arrivato a circa 160.000 ETH — circa 307 milioni di dollari. Quando il prezzo si è mosso contro, la posizione era troppo grande perché il mercato la assorbisse, così il vault comunitario di Hyperliquid (HLP) l'ha rilevata e ha perso circa 4 milioni di dollari, mentre il trader ha ritirato circa 1,8 milioni di dollari di profitto (The Block). Dopo, Hyperliquid ha ridotto la leva massima a 40x su BTC e 25x su ETH.

**30 maggio 2025.** Il trader James Wynn aveva costruito un long su Bitcoin da circa 1,25 miliardi di dollari con leva 40x. Un calo del prezzo ha fatto scattare liquidazioni parziali e alla fine era sotto di oltre 100 milioni di dollari (The Block).

La lezione per chi inizia: le balene usano soldi, leva e livelli di rischio che non vedi per intero. Seguirle significa prendersi il loro rischio senza le loro informazioni né il loro piano di uscita.

> **⚠️ Attenzione**
> - **Copiare una balena.** Uno short di una balena su Hyperliquid può essere una copertura (protezione) per monete che tiene altrove. Vedi solo un lato del suo portafoglio, con qualche minuto di ritardo.
> - **Canali e bot di «segnali balena».** I gruppi a pagamento che promettono di «seguire lo smart money» con profitti garantiti sono una truffa comune. I veri dati sulle balene sono gratuiti e pubblici.
> - **Usare una leva alta perché lo fanno le balene.** La maggior parte dei trader al dettaglio che usa la leva perde soldi: nei dati esaminati dall'ESMA nel 2018, tra il 74% e l'89% dei conti CFD dei clienti al dettaglio era in perdita. Inizia senza leva, o non iniziare affatto.

## Cosa significa se compri con regolarità

Se compri un po' ogni mese, le balene sono da osservare, non da seguire. Le loro scommesse cambiano di ora in ora; l'acquisto regolare funziona proprio perché ignora l'ora. Chi ha messo 10 $ al giorno in Bitcoin per 5 anni ha investito {{dcainv:5}} e oggi ha {{dca:btc:5}} ({{dcaroi:btc:5}}) — senza alcuna leva, anche se il bitcoin è già sceso di oltre il 70% da un picco e può farlo di nuovo.

Prossimi passi su WhatIfStack: apri l'[hub Trading]({lang}/trading/) per vedere balene, squali e delfini fianco a fianco, segui il [tracker delle balene Hyperliquid]({lang}/trading/hyperliquid/), guarda [Ethereum]({lang}/eth/) e [HYPE]({lang}/hype/) e trova tutte le lezioni nella [pagina Impara]({lang}/learn/).

## Fonti

- [Glassnode: la guida definitiva alle balene di Bitcoin (settembre 2023)](https://research.glassnode.com/content/the-ultimate-guide-to-bitcoin-whales-2/)
- [The Block: HYPE scende dopo la perdita di 4 milioni di dollari del vault HLP per la liquidazione di una balena (12 marzo 2025)](https://www.theblock.co/news/markets/2025-03-12-hype-drop-hlp-vault-loss-hyperliquid-whale-liquidation-345866)
- [The Block: James Wynn perde oltre 100 milioni di dollari (30 maggio 2025)](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [Documentazione Hyperliquid: endpoint info (perpetual)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals)
- [ESMA: l'ESMA decide di vietare le opzioni binarie e limitare i CFD per proteggere gli investitori al dettaglio (marzo 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Non è una consulenza finanziaria.*
