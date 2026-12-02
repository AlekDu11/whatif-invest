---
title: "Il book di negoziazione e lo spread: come leggerli, passo dopo passo"
description: Cosa significano le liste verdi e rosse nella schermata di trading, come spread e book sottile ti costano soldi, con un esempio e 3 errori da evitare.
date: 2026-12-02T15:25:00Z
category: learn
track: trading
step: 3
assets: btc, aapl
stat: 5%
stat_label: persi subito su un acquisto e rivendita da 100 $ quando lo spread di una piccola crypto è 0,095 / 0,100
---
**Cos'è il book di negoziazione?** È l'elenco in tempo reale di tutti quelli che aspettano di comprare (le proposte di acquisto, bid, di solito in verde) e di vendere (le proposte di vendita, ask, di solito in rosso) a ogni prezzo. Lo **spread** è la distanza tra il miglior bid e il miglior ask: un costo nascosto che paghi ogni volta che compri o vendi a mercato.

> **Key takeaways**
> - Il miglior ask è il prezzo più basso a cui puoi comprare subito; il miglior bid è il prezzo più alto a cui puoi vendere subito.
> - Lo spread è un costo: minimo su una grande crypto o una grande azione, può arrivare al 5% o più su una piccola crypto.
> - Un ordine a mercato grande «mangia» diversi livelli di prezzo del book, quindi il prezzo medio è peggiore di quello che vedi (slippage).

## La schermata, in parole semplici

Apri la schermata di trading di qualsiasi exchange o broker e vedrai due colonne di numeri:

- **Ask (rosso, in alto):** prezzi e quantità dei venditori. Il più basso è il **miglior ask**.
- **Bid (verde, in basso):** prezzi e quantità dei compratori. Il più alto è il **miglior bid**.
- **La riga centrale:** il prezzo dell'ultimo scambio, quello che la maggior parte delle app chiama «il prezzo».
- **La profondità** (quanto c'è in attesa a ogni livello): barre lunghe = tanti ordini, barre corte = pochi. Molte app mostrano anche un **grafico di profondità**: due «colline» e, in mezzo, lo spread.

Ogni **ordine limite** (vedi la lezione precedente sui tipi di ordine) resta nel book finché qualcuno lo accetta. Un **ordine a mercato** prende i migliori ordini già in attesa.

## Un esempio con i numeri (cifre di esempio)

Immagina che il book di una crypto sia così:

| Lato | Prezzo | Quantità |
|---|---|---|
| Ask | 100.050 $ | 0,5 |
| Ask | 100.010 $ | 0,2 |
| Ask (migliore) | 100.000 $ | 0,1 |
| Bid (migliore) | 99.990 $ | 0,3 |
| Bid | 99.950 $ | 0,6 |

- **Spread:** 100.000 $ − 99.990 $ = **10 $**, circa lo 0,01%. È un mercato profondo e liquido.
- **Premi Acquisto a mercato 0,5.** L'ordine prende 0,1 a 100.000 $ (10.000 $), 0,2 a 100.010 $ (20.002 $) e gli ultimi 0,2 a 100.050 $ (20.010 $). Totale **50.012 $**, media **100.024 $**: 24 $ sopra il «prezzo» che vedevi, commissioni escluse. Questo è lo **slippage**.
- **Con una piccola crypto:** miglior bid 0,095 $, miglior ask 0,100 $. Compri per 100 $ → 1.000 token. Li rivendi subito → 95 $. Hai perso il **5%** solo per lo spread, senza che il prezzo si muovesse.

Per gli asset reali guarda sempre il book dal vivo: il Bitcoin ora scambia a {{price:btc}}, e su un grande exchange il suo spread è di solito una minuscola frazione di punto percentuale; un grande titolo come [Apple]({lang}/aapl/) durante l'orario di borsa è simile. Piccole crypto e piccole società possono essere tutt'altra cosa.

## Passo dopo passo: leggi il book prima di fare trading

1. **Passo 1 — Apri la schermata di trading** e trova la scheda «Order book» (sul telefono spesso è nascosta dietro una piccola icona «Book» o a elenco).
2. **Passo 2 — Trova il miglior bid e il miglior ask**: i due numeri più vicini alla riga centrale.
3. **Passo 3 — Calcola lo spread in %:** (ask − bid) ÷ ask × 100. Sotto lo 0,1% va bene per un principiante; oltre l'1% è caro; oltre il 3%, pensaci due volte.
4. **Passo 4 — Controlla la profondità** dal lato che vai a colpire: se compri, somma le quantità sul lato ask finché coprono il tuo ordine. Se il tuo ordine attraversa molti livelli, il prezzo medio peggiora.
5. **Passo 5 — Usa un ordine limite** nei book sottili: metti il prezzo al miglior ask o appena sopra, così non paghi mai più di quanto previsto.
6. **Passo 6 — Ricontrolla negli orari di punta.** Gli spread si allargano di notte, nel weekend su alcuni mercati, fuori dall'orario di borsa e durante le grandi notizie.

> **⚠️ Attenzione**
> - **Ordini a mercato sulle piccole crypto.** Un book sottile e uno spread largo possono costarti il 5–20% in un clic. Usa ordini limite.
> - **Fidarsi di un «muro».** Un ordine enorme nel book può sparire in un secondo (alcuni trader piazzano muri finti: si chiama spoofing ed è illegale nei mercati regolamentati). Il book mostra intenzioni, non promesse.
> - **Dimenticare lo spread nei conti.** Commissioni + spread + slippage si pagano a ogni acquisto e a ogni vendita. Fare trading spesso li moltiplica: uno dei motivi per cui autorità come l'ESMA hanno rilevato che la maggior parte dei conti retail che operano in CFD con leva perde soldi.

## Cosa significa se compri regolarmente

Se compri un po' ogni mese e tieni, lo spread sui grandi asset è un costo minimo e una tantum, molto più basso che per chi entra ed esce ogni giorno. Resta su asset liquidi, evita ordini a mercato nei mercati sottili e lo spread conta pochissimo. Per esempio, 10 $ al giorno in Bitcoin per 3 anni oggi varrebbero {{dca:btc:3}} a fronte di {{dcainv:3}} versati: risultati passati, non una previsione.

Su WhatIfStack: guarda come si posizionano i trader più grandi nel [tracker delle balene di Hyperliquid]({lang}/trading/hyperliquid/), esplora la [sezione trading]({lang}/trading/), confronta gli [exchange]({lang}/exchanges/) per commissioni e volumi e trova tutte le lezioni nella [pagina Impara]({lang}/learn/).

## Fonti

- [Investor.gov (SEC): spread denaro-lettera (bid-ask spread)](https://www.investor.gov/introduction-investing/investing-basics/glossary/bid-ask-spread)
- [Binance Support: capire l'order book e la profondità di mercato](https://www.binance.com/en/support/faq/detail/da311403b10347f09ff783a2525c8aa6)
- [Coinbase Learn: cos'è un order book?](https://www.coinbase.com/learn/advanced-trading/what-is-an-order-book)
- [ESMA: divieto delle opzioni binarie e limiti ai CFD (2018)](https://www.esma.europa.eu/node/84933)

*Non è una consulenza finanziaria.*
