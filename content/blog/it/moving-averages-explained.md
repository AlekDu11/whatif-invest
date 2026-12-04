---
title: "Medie mobili (MA 50 e MA 200) spiegate senza gergo"
description: La media mobile è il prezzo medio degli ultimi N giorni come linea. MA 50/200 in 4 passi, golden cross e death cross, un esempio reale, 3 errori.
date: 2026-12-04T03:50:00Z
category: learn
track: trading
step: 6
assets: btc, spy
stat: 14 aprile 2025
stat_label: il "death cross" dell'S&P 500 — a fine giugno 2025 l'indice era di nuovo ai massimi
---
**Cos'è una media mobile?** È il prezzo di chiusura medio degli ultimi N giorni (per esempio 50 o 200), ricalcolato ogni giorno e disegnato come una linea morbida sul grafico. Nasconde il rumore quotidiano così vedi la direzione del trend — ma, essendo costruita sui prezzi passati, reagisce sempre in ritardo.

> **In breve**
> - **MA 50** = media delle ultime 50 chiusure giornaliere (il trend breve). **MA 200** = media delle ultime 200 (il trend lungo).
> - Prezzo **sopra** una MA 200 in salita di solito si chiama trend rialzista; prezzo **sotto** una MA 200 in discesa, trend ribassista.
> - Il **golden cross** (la MA 50 incrocia sopra la MA 200) e il **death cross** (incrocia sotto) sono segnali famosi — ma arrivano tardi e spesso falliscono. Non sono ordini di acquisto o vendita.

## Come funziona, in un minuto

Prendi gli ultimi 5 prezzi di chiusura: 10, 11, 12, 11, 13. Sommali (57) e dividi per 5: la media a 5 giorni è 11,4. Domani togli il prezzo più vecchio, aggiungi il più nuovo e ricalcoli — la media "si muove". Un punto al giorno e ottieni una linea.

Questa è una **media mobile semplice (SMA)**. Esiste anche la **media mobile esponenziale (EMA)**, che dà più peso ai giorni recenti e quindi gira un po' prima. Fidelity le descrive entrambe e osserva che la 50 giorni segue più da vicino i movimenti recenti, mentre la 200 giorni leviga il trend di lungo periodo.

## Passo dopo passo: aggiungi MA 50 e MA 200 a un grafico

1. **Passo 1 — Apri un grafico,** per esempio [Bitcoin]({lang}/btc/) o il fondo sull'S&P 500 [SPY]({lang}/spy/), e scegli il timeframe **giornaliero** ("1D").
2. **Passo 2 — Premi "Indicatori"** in alto nel grafico TradingView, scrivi "Moving Average" e scegli "Moving Average" (semplice). Fallo due volte.
3. **Passo 3 — Imposta la lunghezza.** Clicca l'ingranaggio accanto al nome di ogni linea: impostane una a **50** e l'altra a **200**. Dai loro colori diversi.
4. **Passo 4 — Leggi tre cose:**
   - Il prezzo è **sopra o sotto** la MA 200?
   - La MA 200 **punta in alto, è piatta o scende**?
   - Dove sono le linee **una rispetto all'altra**? MA 50 sopra la MA 200 di solito significa che il trend recente è più forte di quello lungo.
5. **Passo 5 — Tratta le linee come zone, non come muri.** Il prezzo spesso si ferma vicino a una media mobile importante (può fare da [supporto o resistenza]({lang}/blog/support-and-resistance/)), ma a volte la attraversa senza fermarsi.

## Un esempio reale: l'S&P 500 nel 2025

All'inizio di aprile 2025 le azioni USA sono scese con forza dopo l'annuncio di nuovi dazi. Il **14 aprile 2025** la media a 50 giorni dell'S&P 500 è scesa sotto quella a 200 giorni — un "death cross". Chi ha venduto su quel segnale ha venduto quando gran parte del calo era già avvenuta: a fine giugno 2025 l'indice era di nuovo ai massimi storici, con la linea a 50 giorni pronta a tornare sopra quella a 200.

La storia va in entrambe le direzioni. Death cross sono apparsi anche prima dei mercati ribassisti del 2000 e del 2007–2008, e nel marzo 2022 ce ne sono voluti circa 11 mesi perché tornasse un golden cross. Un singolo incrocio ti dice cosa *è successo* al trend, non cosa *succederà*.

Il prezzo di Bitcoin ora: {{price:btc}}. Aggiungi le due linee al suo grafico e guarda dove sono oggi.

Cosa fanno i trader più grandi su BTC in questo momento? Posizioni long e short delle balene, in diretta: [tracker delle balene di Hyperliquid]({lang}/trading/hyperliquid/).

{{whales:BTC}}

> **⚠️ Attenzione**
> - **Operare su ogni incrocio.** In un mercato laterale il prezzo incrocia le medie più e più volte, e ogni volta è una piccola perdita più le commissioni. Le medie mobili funzionano meglio nei trend chiari; nei mercati nervosi danno molti falsi segnali.
> - **Dimenticare che sono in ritardo.** Una linea a 200 giorni reagisce a cose successe mesi fa. Quando gira, buona parte del movimento spesso è già finita.
> - **Aggiungere leva perché "il trend è al rialzo".** I soldi presi in prestito trasformano un normale ritorno verso la media in una liquidazione. L'autorità europea ESMA ha rilevato che tra il 74% e l'89% dei conti CFD retail perdeva denaro — la maggior parte usando la leva.

## Cosa significa se compri regolarmente

Se investi una somma fissa ogni mese, gli incroci non ti servono affatto. La MA 200 può comunque essere un riferimento tranquillo: un prezzo molto sopra significa che compri dopo una forte salita, un prezzo sotto che compri in un periodo debole — il che, per chi compra a lungo termine con regolarità, vuol dire semplicemente più quote con gli stessi soldi. Segui il piano.

Prossimi passi su WhatIfStack: esplora l'[area trading]({lang}/trading/), guarda le posizioni in diretta sul [tracker delle balene di Hyperliquid]({lang}/trading/hyperliquid/), aggiungi asset alla tua [watchlist]({lang}/me/) e trova tutte le lezioni nella [pagina Impara]({lang}/learn/).

## Fonti

- [Fidelity: How to use moving averages](https://www.fidelity.com/viewpoints/active-investor/moving-averages)
- [Nasdaq / MarketBeat: S&P 500 and Nasdaq-100 flashed death crosses (April 2025)](https://www.nasdaq.com/articles/sp-500-and-nasdaq-100-flashed-death-crosses-should-you-worry)
- [ESMA: product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Non è un consiglio di investimento.*
