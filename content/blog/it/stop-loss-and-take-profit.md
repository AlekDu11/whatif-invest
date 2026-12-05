---
title: "Stop-loss e take-profit: come impostarli, passo dopo passo"
description: Lo stop-loss vende in automatico per limitare la perdita, il take-profit vende per incassare il guadagno. Come impostarli in 5 passi, un esempio e 3 errori.
date: 2026-12-05T13:45:00Z
category: learn
track: trading
step: 9
assets: btc, spy
stat: "1 : 2"
stat_label: esempio di rapporto rischio/rendimento — rischi 20 $ per puntare a 40 $; così puoi sbagliare 2 operazioni su 3 e restare in pari (prima delle commissioni)
---
**Cosa sono stop-loss e take-profit?** Uno **stop-loss** è un ordine che vende in automatico se il prezzo scende al livello che hai scelto, così un'operazione andata male ti costa solo quanto avevi previsto. Un **take-profit** è un ordine che vende in automatico quando il prezzo sale al tuo obiettivo, così il guadagno è incassato senza che tu stia davanti allo schermo. Impostali entrambi **nel momento in cui apri l'operazione**, non dopo.

> **In sintesi**
> - Metti lo stop dove la tua idea è chiaramente sbagliata (per esempio appena sotto un supporto), non su un numero tondo a caso né su una cifra che «fa male».
> - Lo stop-loss garantisce una **vendita**, non un **prezzo**: in caso di gap o di crollo può essere eseguito molto sotto il tuo livello.
> - Confronta la distanza dal take-profit con la distanza dallo stop. Con 1 : 2 rischi 1 $ per puntare a 2 $.

Prima la parte onesta: la maggior parte di chi fa trading perde soldi. L'autorità europea ESMA ha rilevato che il 74–89% dei conti retail che operano in CFD (scommesse con leva sui prezzi) era in perdita. Stop e obiettivi non ti rendono profittevole — tengono piccole le perdite e pianificate le decisioni.

## L'idea in un minuto

Quando compri, contano tre prezzi:

- **Entrata** — dove compri.
- **Stop-loss** — sotto l'entrata. «Se il prezzo arriva qui, la mia idea era sbagliata; vendo.»
- **Take-profit** — sopra l'entrata. «Se il prezzo arriva qui, sono soddisfatto; vendo.»

Il sito per investitori dell'autorità americana spiega che un ordine stop diventa un **ordine al mercato** appena viene raggiunto il prezzo di attivazione — vende al primo prezzo disponibile. Un ordine **stop-limit** invece diventa un ordine con limite: non vende mai sotto il tuo limite, ma in un crollo veloce potrebbe non vendere affatto. Un **trailing stop** sale insieme al prezzo (per esempio sempre il 10% sotto il massimo raggiunto) e non scende mai.

Il **rapporto rischio/rendimento** confronta le due distanze. Stop a 2 $ di distanza e obiettivo a 4 $ = 1 : 2.

## Passo dopo passo: imposta stop-loss e take-profit

1. **Passo 1 — Decidi prima di comprare.** Scrivi entrata, stop e obiettivo. Se non sai dire dove avresti torto, non aprire l'operazione.
2. **Passo 2 — Metti lo stop a un livello logico:** poco sotto un minimo recente o un [supporto]({lang}/blog/support-and-resistance/) da cui il prezzo è già rimbalzato. Lascia un piccolo margine perché le normali oscillazioni non lo facciano scattare.
3. **Passo 3 — Calcola la dimensione della posizione partendo dallo stop.** Usa la [regola dell'1%]({lang}/blog/position-size-and-the-1-percent-rule/): soldi che accetti di perdere ÷ distanza dallo stop = quanto comprare.
4. **Passo 4 — Fissa l'obiettivo.** Scegli un livello almeno due volte più lontano dello stop (1 : 2), meglio se vicino a una resistenza dove in passato sono comparsi i venditori. Se la resistenza più vicina è più vicina di così, forse l'operazione semplicemente non vale la pena.
5. **Passo 5 — Inserisci entrambi gli ordini nell'app.** Sulla maggior parte degli exchange e dei broker apri il modulo d'ordine e cerca «TP/SL», «Stop-loss / Take-profit» o «ordine bracket»; inserisci i prezzi di attivazione, poi controlla nell'elenco degli ordini aperti che ci siano davvero tutti e due. Su Hyperliquid, per esempio, il TP/SL si attiva sul **mark price** (un prezzo di riferimento equo) e gli ordini TP/SL al mercato accettano fino al 10% di slippage, secondo la sua documentazione.

## Un esempio con i numeri

Hai un conto di trading da 2.000 $ e rischi l'1% = **20 $** per operazione. Una moneta quota **50 $**; è rimbalzata due volte vicino a 47 $.

| | Prezzo | Distanza | Risultato per 5 monete |
|---|---|---|---|
| Entrata | 50 $ | — | 250 $ investiti |
| Stop-loss | 46 $ | 4 $ sotto | **−20 $** (1% del conto) |
| Take-profit | 58 $ | 8 $ sopra | **+40 $** (2% del conto) |

Rischio 4 $, rendimento 8 $ → **1 : 2**. Ecco il calcolo che lo rende utile: con 1 : 2 perdi 20 $ quando sbagli e guadagni 40 $ quando hai ragione. Su 3 operazioni, 2 perdite (−40 $) e 1 guadagno (+40 $) = pareggio prima delle commissioni. Non devi avere ragione la maggior parte delle volte — ma commissioni e slippage (ottenere un prezzo peggiore del previsto) spostano più in alto il punto di pareggio.

E l'avvertenza in numeri: se di notte arriva una brutta notizia e la moneta apre a **42 $**, un semplice stop a 46 $ vende intorno a 42 $. A quel punto la perdita è 5 × 8 $ = 40 $, il doppio del piano. Per questo, mentre impari, tieni piccola la posizione ed evita la leva.

Per confronto, Bitcoin adesso: {{price:btc}}, {{fromath:btc}} dal suo record — movimenti di questa portata sono proprio il motivo per cui lo stop va messo prima, non dopo.

> **⚠️ Attenzione**
> - **Abbassare lo stop** quando il prezzo si avvicina («tanto rimbalza»). Così una perdita prevista dell'1% diventa del 5% o più. Lo stop si può spostare solo **verso l'alto** (verso il guadagno), mai verso il basso.
> - **Stop troppo stretti.** Uno stop allo 0,5% su una moneta che oscilla del 5% al giorno scatta per il normale rumore. Guarda quanto si muove di solito il prezzo prima di scegliere.
> - **Nessuno stop con la leva.** Con soldi presi a prestito l'exchange può chiudere (liquidare) la tua posizione prima che tu reagisca. Guarda come succede a trader veri nel [tracker delle balene di Hyperliquid]({lang}/trading/hyperliquid/).

## Cosa significa se compri con regolarità

Se compri un po' ogni mese e tieni per anni — un ampio [fondo sull'S&P 500]({lang}/spy/) o [Bitcoin]({lang}/btc/) — di solito **non** ti servono gli stop-loss: uno stop ti farebbe uscire da un piano di lungo periodo a ogni normale ribasso. Stop e obiettivi sono strumenti per il piccolo gruzzolo separato che usi per le operazioni di breve termine. Tieni separati i due salvadanai.

Continua su WhatIfStack: guarda come vengono chiuse le posizioni dei grandi trader nel [tracker delle balene di Hyperliquid]({lang}/trading/hyperliquid/), leggi l'[hub Trading]({lang}/trading/), segui le tue posizioni nel [tuo portafoglio]({lang}/me/) e trova tutte le lezioni nella [pagina Impara]({lang}/learn/).

## Fonti

- [Investor.gov (SEC): bollettino per investitori — ordini stop, stop-limit e trailing stop](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [ESMA: misure di intervento sui CFD e sulle opzioni binarie (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Documentazione Hyperliquid: ordini take profit e stop loss (TP/SL)](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/take-profit-and-stop-loss-orders-tp-sl)
- [FINRA: trading intraday frequente, le basi](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Non è una consulenza finanziaria.*
