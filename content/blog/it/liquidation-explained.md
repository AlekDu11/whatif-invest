---
title: "Liquidazione: come avviene e come calcolare il tuo prezzo di liquidazione"
description: La liquidazione è quando l'exchange chiude la tua operazione con leva perché il margine è quasi finito. La formula, un esempio e i 3 errori più costosi.
date: 2026-12-07T14:20:00Z
category: learn
track: trading
step: 13
assets: btc, eth, hype
stat: 19 miliardi $
stat_label: di posizioni crypto con leva chiuse a forza il 10–11 ottobre 2025, su oltre 1,6 milioni di conti — la più grande ondata di liquidazioni mai registrata (dati CoinGlass tramite CoinGecko)
---
**Cos'è la liquidazione?** Quando fai trading con la [leva]({lang}/blog/leverage-explained/), l'exchange ti presta la maggior parte della posizione. Se il prezzo va contro di te e i tuoi soldi (il **margine**) scendono fino a un piccolo minimo, l'exchange chiude la posizione a forza. Questa chiusura forzata è una **liquidazione** — e i soldi che avevi messo in quell'operazione di solito sono persi.

> **In sintesi**
> - Il tuo prezzo di liquidazione è fissato nel momento in cui apri l'operazione — controllalo prima di premere "Compra" o "Vendi".
> - Più alta è la leva, più è vicino: a 10x un calo di circa il 9% può azzerare un long.
> - Uno [stop-loss]({lang}/blog/stop-loss-and-take-profit/) ti fa uscire prima e alle tue condizioni; la liquidazione ti fa uscire nel momento peggiore.

## Come funziona la liquidazione

Due parole da conoscere:

- **Margine iniziale** — i soldi che metti per aprire l'operazione. A 10x, 1.000 $ aprono una posizione da 10.000 $.
- **Margine di mantenimento** — il piccolo minimo che l'exchange ti chiede di tenere finché l'operazione è aperta. Su Hyperliquid è la metà del margine iniziale alla leva massima della moneta: 1,25% per le monete con leva massima 40x. Su Binance è un tasso che cresce con la dimensione della posizione.

Quando le perdite riducono il margine fino al livello di mantenimento, l'exchange interviene. Usa il **prezzo mark** (un prezzo equo calcolato su più exchange), non l'ultimo scambio, così una sola operazione strana non dovrebbe liquidarti. Binance applica una commissione di liquidazione sull'importo liquidato; Hyperliquid dice di non applicarne nessuna.

## La formula (margine isolato)

Per una posizione a margine **isolato** (è a rischio solo il margine di questa operazione), il prezzo di liquidazione è più o meno:

- **Long:** prezzo di entrata × (1 − 1/leva) ÷ (1 − tasso di margine di mantenimento)
- **Short:** prezzo di entrata × (1 + 1/leva) ÷ (1 + tasso di margine di mantenimento)

Commissioni e [pagamenti di funding]({lang}/blog/funding-rate-explained/) lo avvicinano piano piano al prezzo. Con il margine **incrociato** (cross), l'exchange usa tutto il saldo del conto come riserva — il prezzo di liquidazione è più lontano, ma puoi perdere tutto il conto, non solo il margine di un'operazione.

## Passo dopo passo: trovare e proteggere il tuo prezzo di liquidazione

1. **Passo 1 — Scegli il margine isolato** nella finestra dell'ordine (un selettore "Cross / Isolated" vicino all'impostazione della leva). Da principiante vuoi che il rischio di ogni operazione sia limitato.
2. **Passo 2 — Tieni la leva bassa.** Parti da 2–3x, non dal massimo che permette il cursore.
3. **Passo 3 — Leggi il "prezzo di liquidazione stimato"** ("Est. liquidation price") nella finestra dell'ordine prima di confermare. Tutti i grandi exchange lo mostrano.
4. **Passo 4 — Confrontalo con le normali oscillazioni del prezzo.** Se la moneta si muove spesso del 5% in un giorno e la tua liquidazione è al 4%, l'operazione può morire in una giornata qualsiasi.
5. **Passo 5 — Metti uno stop-loss molto prima.** Il tuo stop deve scattare molto prima della liquidazione. Dimensiona l'operazione con [la regola dell'1%]({lang}/blog/position-size-and-the-1-percent-rule/).
6. **Passo 6 — Tieni d'occhio il margin ratio** dopo l'apertura. Binance consiglia di restare sotto l'80%; al 100% parte la liquidazione. Aggiungere margine allontana il prezzo di liquidazione; aggiungere a un'operazione in perdita di solito lo avvicina.

## Un esempio con i numeri

Numeri tondi per fare i conti. Apri un **long** su BTC a **100.000 $**, margine isolato, margine di mantenimento **1,25%**:

| Leva | Il tuo margine per una posizione da 10.000 $ | Prezzo di liquidazione | Calo che ti liquida |
|---|---|---|---|
| 2x | 5.000 $ | 50.633 $ | −49,4% |
| 5x | 2.000 $ | 81.013 $ | −19,0% |
| 10x | 1.000 $ | 91.139 $ | −8,9% |
| 20x | 500 $ | 96.203 $ | −3,8% |
| 40x | 250 $ | 98.734 $ | −1,3% |

Ora la storia vera: il **10 ottobre 2025** il bitcoin è sceso da un massimo di 122.574 $ a 104.782 $ il giorno dopo — circa il 14,5%. In quei due giorni sono state liquidate in tutto il mercato posizioni con leva per oltre **19 miliardi di dollari**, da più di 1,6 milioni di conti (dati CoinGlass riportati da CoinGecko). Chi era long a 10x o più vicino al massimo è stato spazzato via, anche se il bitcoin restava sopra i 100.000 $.

Il bitcoin in questo momento: {{price:btc}}. Dove sono i prezzi di liquidazione dei grandi trader? Le posizioni long e short delle balene su BTC, in tempo reale: [tracker delle balene Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Attenzione**
> - **Usare il margine incrociato senza capirlo.** Una sola operazione sbagliata può svuotare tutto il saldo del conto, non solo il margine di quell'operazione.
> - **"Aggiungo margine per salvarla."** Ricaricare più volte un'operazione in perdita trasforma una piccola perdita in una grande. Decidi l'uscita prima di entrare.
> - **Leva alta in un mercato veloce.** Le cascate di liquidazioni (vendite forzate che fanno scattare altre vendite forzate) muovono il prezzo in pochi minuti — più in fretta di quanto tu possa reagire.

La maggior parte dei trader al dettaglio perde soldi con i prodotti a leva: quando nel 2018 l'autorità europea ESMA ha limitato i CFD, ha rilevato che il 74–89% dei conti CFD retail perdeva denaro. Molte di quelle perdite avvengono proprio con la liquidazione.

## Cosa significa se compri con regolarità

Se compri monete o ETF un po' alla volta senza leva, **non esiste un prezzo di liquidazione**. Un calo del 30% fa male, ma nessuno può vendere a forza quello che possiedi — puoi aspettare la ripresa o continuare a comprare. È la differenza pratica più grande tra investire e fare trading con leva.

Prossimi passi su WhatIfStack: guarda quali balene sono vicine alla liquidazione sul [tracker delle balene Hyperliquid]({lang}/trading/hyperliquid/), leggi l'[hub Trading]({lang}/trading/), controlla [Bitcoin]({lang}/btc/) ed [Ethereum]({lang}/eth/), confronta gli [exchange]({lang}/exchanges/) e trova tutte le lezioni nella [pagina Impara]({lang}/learn/).

## Fonti

- [Documentazione Hyperliquid: Liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- [Binance: protocolli di liquidazione dei Futures](https://www.binance.com/en-AE/support/faq/360033525271)
- [CoinGecko: il crollo crypto del 10 ottobre spiegato](https://www.coingecko.com/learn/october-10-crypto-crash-explained)
- [ESMA: misure di intervento sui CFD e le opzioni binarie (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Non è una consulenza finanziaria.*
