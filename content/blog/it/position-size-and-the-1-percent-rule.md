---
title: "Dimensione della posizione e regola dell'1%: quanto rischiare per operazione"
description: La regola dell'1%: se un'operazione va male, perdi al massimo l'1% del conto. Come calcolare la dimensione della posizione in 5 passi, un esempio e 3 errori.
date: 2026-12-05T03:50:00Z
category: learn
track: trading
step: 8
assets: btc, spy
stat: −9.6%
stat_label: conto dopo 10 operazioni in perdita di fila rischiando l'1% ciascuna — al 10% per operazione sarebbe −65%
---
**Quanto rischiare in ogni operazione?** Molte guide al trading usano la **regola dell'1%**: se l'operazione va male e scatta lo stop-loss, non perdi più dell'1% dell'intero conto di trading. La **dimensione della posizione** (quanto compri) si calcola partendo da quel limite, non da quanto ti senti sicuro.

> **In sintesi**
> - **Rischio ≠ dimensione della posizione.** Il rischio è quanto perdi se scatta lo stop-loss; la posizione può essere molto più grande dell'1% del conto.
> - **Formula:** dimensione della posizione = (conto × 1%) ÷ (prezzo d'ingresso − prezzo dello stop).
> - Un rischio piccolo per operazione ti fa superare una serie negativa: 10 perdite di fila all'1% costano circa il 9,6% del conto; al 10%, circa il 65%.

Prima di tutto, onestamente: la maggior parte di chi fa trading perde soldi. L'autorità europea ESMA ha rilevato che tra il 74% e l'89% dei conti retail in CFD (scommesse con leva sui prezzi) erano in perdita. La regola dell'1% non ti rende profittevole: evita solo che una cattiva idea ti azzeri il conto.

## L'idea in un minuto

Uno **stop-loss** (un ordine che vende in automatico se il prezzo scende al livello che scegli) stabilisce dove ammetti di aver sbagliato. La **distanza** tra prezzo d'acquisto e stop ti dice quanto perdi per moneta o per azione. Dividi i soldi che accetti di perdere per quella distanza e ottieni quante monete o azioni comprare.

Stop largo → posizione più piccola. Stop stretto → posizione più grande. I soldi a rischio restano gli stessi.

## Passo dopo passo: calcola la dimensione della posizione

1. **Passo 1 — Annota quanto vale il tuo conto di trading.** Solo i soldi messi da parte per fare trading, non i risparmi. Esempio: **2.000 $**.
2. **Passo 2 — Scegli il rischio per operazione.** L'1% è comune; chi inizia usa spesso lo 0,5%. L'1% di 2.000 $ = **20 $**. È il massimo che accetti di perdere in questa operazione.
3. **Passo 3 — Decidi lo stop-loss prima di comprare.** Mettilo dove la tua idea è chiaramente sbagliata, per esempio appena sotto un [supporto]({lang}/blog/support-and-resistance/) visibile sul grafico, non su un numero tondo a caso.
4. **Passo 4 — Misura la distanza** tra prezzo d'ingresso e stop, per moneta o per azione.
5. **Passo 5 — Dividi:** soldi a rischio ÷ distanza = quante unità comprare. Poi inserisci l'ordine **e lo stop-loss insieme**, e ricalcola l'1% ogni volta che il conto cresce o cala.

## Un esempio con i numeri

Hai 2.000 $ e vuoi comprare una moneta che quota **50 $**. Lo stop va a **46 $**, sotto un livello dove il prezzo è già rimbalzato due volte.

| | Importo |
|---|---|
| Rischio per operazione (1% di 2.000 $) | 20 $ |
| Distanza dallo stop (50 $ − 46 $) | 4 $ a moneta |
| Dimensione della posizione (20 $ ÷ 4 $) | **5 monete** |
| Soldi impiegati (5 × 50 $) | 250 $ (12,5% del conto) |

Se il prezzo scende a 46 $, perdi 5 × 4 $ = 20 $: esattamente l'1% (più una piccola commissione). Chi mettesse **tutti i 2.000 $** nella stessa operazione con lo stesso stop perderebbe 160 $, cioè l'8%, su una sola idea.

Ora la serie negativa. Anche i bravi trader possono perdere 10 volte di fila:

| Rischio per operazione | Dopo 10 perdite di fila | Guadagno necessario solo per tornare in pari |
|---|---|---|
| 1% | 0,99¹⁰ ≈ 90,4% rimasto (−9,6%) | circa +10,6% |
| 10% | 0,9¹⁰ ≈ 34,9% rimasto (−65%) | circa +187% |

Ecco il senso della regola: più la perdita è profonda, più è difficile recuperarla.

La **leva** (fare trading con soldi presi in prestito) non cambia i conti del rischio: con leva 10× la stessa posizione da 5 monete richiede solo 25 $ di soldi tuoi, ma se scatta lo stop perdi comunque 20 $. Il pericolo è che, con troppa leva, la piattaforma può chiudere (liquidare) la posizione **prima** del tuo stop. Guarda come succede a trader reali sul [tracker delle balene di Hyperliquid]({lang}/trading/hyperliquid/).

> **⚠️ Attenzione**
> - **Scegliere la dimensione a sensazione.** «Sono sicurissimo, vado pesante» è proprio il modo in cui un'operazione cancella mesi di lavoro. La distanza dallo stop decide la dimensione, non la tua fiducia.
> - **Spostare lo stop più lontano** quando il prezzo si avvicina. Il tuo 1% diventa in silenzio un 3% o un 5%. Decidi lo stop prima di comprare e lascialo stare.
> - **Credere che lo stop venga sempre eseguito al tuo prezzo.** Il sito per investitori dell'autorità americana avverte che un ordine stop diventa un ordine al mercato: in un crollo rapido o con un gap puoi vendere ben sotto lo stop. Lascia un margine.

## Cosa significa se compri con regolarità

Se semplicemente compri un po' ogni mese e tieni, per esempio un ampio [fondo sull'S&P 500]({lang}/spy/) o [bitcoin]({lang}/btc/), stai investendo, non facendo trading: niente stop-loss, niente formula della dimensione, e il tuo «controllo del rischio» è comprare solo ciò che puoi lasciare fermo per anni. La regola dell'1% vale per il salvadanaio separato con cui fai operazioni di breve periodo. Tieni separate le due cose.

Continua su WhatIfStack: guarda come i grandi trader dimensionano e perdono le posizioni sul [tracker delle balene di Hyperliquid]({lang}/trading/hyperliquid/), leggi la [sezione Trading]({lang}/trading/), segui le tue posizioni nel [tuo portafoglio]({lang}/me/) e trova tutte le lezioni nella [pagina Impara]({lang}/learn/).

## Fonti

- [ESMA: misure di intervento su CFD e opzioni binarie (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Investor.gov (SEC): Investor bulletin — stop, stop-limit and trailing stop orders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [FINRA: Frequent intraday trading — understanding the basics](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Non è una consulenza finanziaria.*
