---
title: "La leva nel trading: cos'è e perché la maggior parte delle persone ci perde"
description: La leva ti fa operare con soldi in prestito — a 10x un movimento del 5% vale il 50% dei tuoi soldi. Come funziona, un esempio, i dati dei regolatori e 3 errori.
date: 2026-12-06T13:45:00Z
category: learn
track: trading
step: 10
assets: btc, eth, spy
stat: 74–89%
stat_label: dei conti CFD dei piccoli investitori ha perso soldi nei dati esaminati dall'ESMA prima di limitare la leva nel 2018
---
**Cos'è la leva?** Usare la leva significa operare con **soldi presi in prestito** oltre ai tuoi. Con una leva 10x, 100 $ tuoi controllano una posizione da 1.000 $. Ogni movimento del prezzo colpisce allora i **tuoi** soldi 10 volte più forte — sia i guadagni sia le perdite. Se la perdita si mangia il deposito, l'exchange chiude l'operazione in automatico (una **liquidazione**) e i soldi sono persi.

> **In sintesi**
> - La leva moltiplica il risultato, non la tua bravura: a 10x un movimento del 5% contro di te costa il 50% dei tuoi soldi, e un movimento di circa il 10% può azzerarli.
> - I regolatori hanno scoperto che la maggior parte dei trader comuni che usano prodotti con leva perde soldi; per questo l'Europa ha fissato un tetto di 2:1 alla leva dei piccoli investitori sui CFD in cripto.
> - Commissioni e funding si pagano sull'**intera** posizione, non solo sui tuoi soldi — quindi crescono anch'essi con la leva.

## L'idea in un minuto

I tuoi soldi in un'operazione con leva si chiamano **margine** (un deposito che garantisce il prestito). L'exchange o il broker presta il resto. "10x" o "10:1" significa che la posizione vale 10 volte il tuo margine.

- Posizione **+10%** a 10x → il tuo margine **+100%**.
- Posizione **−10%** a 10x → il tuo margine **−100%** — liquidazione, di solito anche un po' prima, perché l'exchange tiene un piccolo cuscinetto di sicurezza.

La leva si presenta con nomi diversi: il **trading a margine** (prendere in prestito dal broker per comprare più azioni), i **future e i contratti perpetui** sugli exchange di cripto e i **CFD** (contratti per differenza — scommesse su un prezzo, venduti dai broker). Negli Stati Uniti un broker di solito può prestarti al massimo il 50% di un acquisto di azioni (quindi circa 2x), e può vendere le tue azioni senza chiedertelo se il conto scende troppo, secondo il sito della SEC per gli investitori. Gli exchange di cripto offrono spesso 50x, 100x o di più.

Nel 2018 l'autorità europea ESMA ha limitato la leva dei clienti al dettaglio sui CFD: **30:1** per le principali coppie di valute, **20:1** per l'oro e i principali indici, **5:1** per le singole azioni e **2:1** per le criptovalute, più una chiusura automatica quando il margine scende alla metà dell'importo richiesto e la protezione dal perdere più del tuo deposito.

## Passo dopo passo: prima di usare la leva

1. **Passo 1 — Trova l'impostazione della leva.** Nella schermata dei future di solito è un pulsante come "10x" o "Cross 20x" accanto al modulo dell'ordine. Abbassala a **1x–2x** prima di tutto; molte app partono con un valore predefinito alto.
2. **Passo 2 — Scegli il margine "isolato".** Isolato significa che puoi perdere solo i soldi di questa operazione; "cross" può usare tutto il saldo del conto per tenere aperta un'operazione in perdita.
3. **Passo 3 — Leggi il prezzo di liquidazione.** Il modulo dell'ordine mostra "Liq. price" prima della conferma. Chiediti: quanto è lontano dal prezzo di oggi? Se le normali oscillazioni giornaliere possono raggiungerlo, l'operazione è troppo grande.
4. **Passo 4 — Dimensiona partendo dallo stop, non dalla leva.** Decidi dove esci (vedi [stop-loss e take-profit]({lang}/blog/stop-loss-and-take-profit/)) e fai in modo che la perdita a quello stop sia circa l'1% del conto ([la regola dell'1%]({lang}/blog/position-size-and-the-1-percent-rule/)).
5. **Passo 5 — Controlla i costi.** Guarda la commissione di trading e il funding rate (un pagamento periodico tra chi è long e chi è short sui contratti perpetui). Si pagano sull'intera posizione.

## Un esempio con i numeri

Hai **1.000 $** e Bitcoin quota 100.000 $ (cifra tonda per fare i conti).

| | Senza leva | Leva 10x |
|---|---|---|
| Dimensione della posizione | 1.000 $ | 10.000 $ |
| Bitcoin **+5%** | +50 $ (+5%) | +500 $ (+50%) |
| Bitcoin **−5%** | −50 $ (−5%) | −500 $ (−50%) |
| Bitcoin **−10%** | −100 $ (−10%) | circa −1.000 $ — **liquidato** |
| Commissione 0,05% in apertura + 0,05% in chiusura | 1 $ | 10 $ |

Senza leva, un calo del 10% è una brutta giornata e puoi aspettare. A 10x, lo stesso calo chiude l'operazione — anche se il prezzo recupera tutto la mattina dopo.

Quanto sono grandi i movimenti reali? Bitcoin in questo momento: {{price:btc}}, {{fromath:btc}} dal suo record. Oscillazioni giornaliere del 5–10% sono capitate molte volte nella sua storia.

Cosa stanno facendo adesso con la leva i trader più grandi? Posizioni long e short delle balene su BTC, in tempo reale: [tracker delle balene di Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Attenzione**
> - **La pubblicità del "100x".** Una leva massima alta è un numero di marketing. A 100x, un movimento dell'1% contro di te può liquidare la posizione.
> - **Aggiungere soldi per salvare un'operazione in perdita.** Ricaricare il margine per evitare la liquidazione spesso rende solo più grande la perdita finale.
> - **Copiare "segnali" e guru della leva.** Gli screenshot di operazioni a +500% nascondono i conti liquidati. Nessuno può prometterti un guadagno.

## Cosa significa se compri con regolarità

Se compri un po' ogni mese e tieni — per esempio [Bitcoin]({lang}/btc/) o un [fondo sull'S&P 500]({lang}/spy/) — la leva non ti serve affatto. Senza leva non puoi essere liquidato: un crollo fa male, ma possiedi ancora ciò che hai comprato e puoi aspettare. La leva trasforma un piano di lungo periodo in una corsa contro il tempo. Se vuoi imparare il trading, parti con un piccolo gruzzolo separato e una leva 1x.

Continua su WhatIfStack: guarda come si aprono e si chiudono le posizioni con leva dei grandi trader nel [tracker delle balene di Hyperliquid]({lang}/trading/hyperliquid/), leggi l'[hub Trading]({lang}/trading/), confronta gli [exchange]({lang}/exchanges/), segui i tuoi soldi nel [tuo portafoglio]({lang}/me/) e trova tutte le lezioni nella [pagina Impara]({lang}/learn/).

## Fonti

- [ESMA: l'ESMA decide di vietare le opzioni binarie e limitare i CFD per tutelare i piccoli investitori (marzo 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [ESMA: l'ESMA adotta le misure definitive di intervento sui CFD e sulle opzioni binarie (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)
- [Investor.gov (SEC): bollettino per investitori — capire i conti a margine](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-understanding-margin-accounts)
- [FINRA: conti a margine — temi chiave](https://www.finra.org/rules-guidance/key-topics/margin-accounts)

*Non è una consulenza finanziaria.*
