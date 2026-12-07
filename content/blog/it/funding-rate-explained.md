---
title: "Tasso di funding: perché paghi o vieni pagato per tenere un perpetuo"
description: Il tasso di funding è un piccolo pagamento tra long e short ogni poche ore. Come funziona, dove vederlo, un esempio e i 3 errori che costano di più.
date: 2026-12-07T02:25:00Z
category: learn
track: trading
step: 12
assets: btc, eth, hype
stat: 10,95%
stat_label: all'anno — quanto fa il tasso di funding predefinito di Binance, 0,01% ogni 8 ore, se pagato a ogni scadenza per 365 giorni (regole di funding di Binance)
---
**Cos'è il tasso di funding?** È un piccolo pagamento che i trader di un [contratto perpetuo]({lang}/blog/futures-and-perpetual-contracts/) si scambiano ogni poche ore. Quando è **positivo**, chi scommette sul rialzo (**long**) paga chi scommette sul ribasso (**short**); quando è **negativo**, gli short pagano i long. L'exchange lo usa per tenere il prezzo del perpetuo vicino a quello reale (spot).

> **In sintesi**
> - Il funding si calcola sull'**intera posizione**, non sul tuo deposito — con la [leva]({lang}/blog/leverage-explained/) può mangiarti il margine in fretta.
> - Lo paghi o lo ricevi solo se hai la posizione aperta nel momento esatto del funding.
> - Un tasso di funding molto alto significa che un lato è affollato — un avvertimento, non un segnale per fare trading.

## Perché esiste il funding

Un normale future ha una data di scadenza, quindi quel giorno il suo prezzo deve incontrare quello reale. Un perpetuo non scade mai, quindi gli serve un'altra "calamita". Quella calamita è il funding:

- Troppi compratori → il perpetuo quota **sopra** lo spot → il funding diventa positivo → i long pagano gli short → tenere un long costa di più e il prezzo viene riportato giù.
- Troppi venditori → il perpetuo quota **sotto** lo spot → il funding diventa negativo → gli short pagano i long.

## Come funzionano i numeri

Sui future di Binance il funding si paga, di default, ogni **8 ore** (00:00, 08:00 e 16:00 UTC). Il tasso ha due parti: una **quota di interesse** fissa dello 0,03% al giorno (0,01% ogni 8 ore) e un **premio** — quanto il prezzo del perpetuo si discosta dal prezzo dell'indice. Nei mercati calmi il tasso resta spesso esattamente allo 0,01%. Binance può accorciare l'intervallo a 1 ora quando il tasso tocca il suo limite massimo. Su Hyperliquid il funding si paga **ogni ora**.

La formula che ti serve davvero è semplice:

**Pagamento di funding = dimensione della posizione × tasso di funding**

L'exchange non trattiene commissioni sul funding — i soldi passano da un gruppo di trader all'altro.

## Passo dopo passo: controllare il funding prima di aprire un'operazione

1. **Passo 1 — Trova la riga del funding** nella schermata del perpetuo, vicino al prezzo: per esempio "Funding / Countdown 0.0100% 03:12:45". Il conto alla rovescia mostra quanto manca al prossimo pagamento.
2. **Passo 2 — Leggi il segno.** Più = pagano i long. Meno = pagano gli short. Se vuoi aprire un long e il funding è +, sei tu a pagare.
3. **Passo 3 — Controlla l'intervallo.** 8 ore, 4 ore o 1 ora? Molte app lo mostrano nei "Dettagli del contratto". 0,01% all'ora è otto volte di più di 0,01% ogni 8 ore.
4. **Passo 4 — Fai i conti per il tuo piano.** Dimensione della posizione × tasso × numero di pagamenti mentre la tieni aperta. Confronta il risultato con il tuo margine, non con la posizione.
5. **Passo 5 — Guarda lo storico.** La maggior parte degli exchange mostra un grafico dello storico del funding. Se il funding è schizzato molto sopra il normale, il mercato è affollato da un lato e movimenti bruschi contro quel lato (e liquidazioni) sono più probabili.

## Un esempio con i numeri

Apri un **long** sul perpetuo BTC da **10.000 $** con **1.000 $** di margine (10x). Numeri tondi per fare i conti.

| Tasso di funding (ogni 8 ore) | Per pagamento | Al giorno (3 pagamenti) | 30 giorni | Quota del tuo margine da 1.000 $ |
|---|---|---|---|---|
| +0,01% (mercato calmo) | 1 $ | 3 $ | 90 $ | **9%** |
| +0,05% (mercato euforico) | 5 $ | 15 $ | 450 $ | **45%** |
| −0,01% (pagano gli short) | +1 $ a te | +3 $ | +90 $ | +9% |

Anche in un mercato calmo, un long a 10x tenuto per un mese costa circa il 9% del tuo deposito solo di funding — prima delle commissioni di trading e prima che il prezzo si muova. In un anno, lo 0,01% ogni 8 ore fa il 10,95% dell'intera posizione.

Bitcoin in questo momento: {{price:btc}}. Cosa fanno i trader più grandi sui perpetui? Le posizioni long e short delle balene su BTC, in tempo reale: [tracker delle balene Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Attenzione**
> - **Dimenticare il moltiplicatore.** Lo 0,01% sembra niente, ma si applica all'intera posizione. Con leva 10x è lo 0,1% dei tuoi soldi a ogni pagamento.
> - **"Farmare" il funding negativo alla cieca.** Incassare il funding da short non serve a nulla se il prezzo salta del 10% contro di te. Il rischio di prezzo è molto più grande del pagamento.
> - **Prendere un funding alto come segnale di trading.** Mostra l'affollamento, non la direzione. Un mercato affollato può restarlo più a lungo di quanto duri il tuo margine. Dimensiona ogni operazione con [la regola dell'1%]({lang}/blog/position-size-and-the-1-percent-rule/) e imposta uno [stop-loss]({lang}/blog/stop-loss-and-take-profit/).

La maggior parte dei trader retail perde soldi con i prodotti a leva — l'autorità europea ESMA ha rilevato che il 74–89% dei conti CFD retail perdeva denaro quando ha limitato questi prodotti nel 2018. Il funding è un costo in più, sopra a tutto questo.

## Cosa significa se compri con regolarità

Se compri una criptovaluta sul mercato spot un po' ogni mese, non paghi mai il funding: niente contratto, niente scadenza, niente liquidazione. Il funding è un costo solo per chi fa trading sui perpetui. Se vuoi capire l'umore del mercato, però, vale la pena guardarlo — solo come informazione.

Prossimi passi su WhatIfStack: guarda se le balene sono soprattutto long o short sul [tracker delle balene Hyperliquid]({lang}/trading/hyperliquid/), leggi l'[hub Trading]({lang}/trading/), confronta gli [exchange]({lang}/exchanges/), controlla [Bitcoin]({lang}/btc/) e trova tutte le lezioni nella [pagina Impara]({lang}/learn/).

## Fonti

- [Binance: Introduction to Binance Futures funding rates](https://www.binance.com/en/support/faq/360033525031)
- [Documentazione Hyperliquid: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [CFTC: Crypto asset perpetual contracts — one-pager](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [ESMA: Product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Non è una consulenza finanziaria.*
