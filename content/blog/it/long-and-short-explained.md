---
title: "Long e short: come si scommette sul ribasso e i rischi in più"
description: Andare long significa guadagnare se il prezzo sale; andare short, se scende — ma la perdita non ha tetto. Come funziona lo short, un esempio e 3 trappole.
date: 2026-12-08T14:20:00Z
category: learn
track: trading
step: 14
assets: btc, eth, gme
stat: 53%
stat_label: quanto ha perso l'hedge fund Melvin Capital a gennaio 2021, colpito dalla sua scommessa al ribasso su GameStop durante lo short squeeze dei piccoli investitori (Bloomberg)
---
**Cosa significano «long» e «short»?** Andare **long** è il modo normale: compri e guadagni se il prezzo sale. Andare **short** (vendita allo scoperto) è il contrario: prendi in prestito e vendi prima, sperando di ricomprare più in basso — guadagni se il prezzo scende. Sembra simmetrico, ma non lo è: una posizione long può perdere al massimo quanto hai messo, uno short può perdere di più, perché un prezzo può continuare a salire.

> **In sintesi**
> - Long = guadagno se il prezzo sale, perdita massima = i tuoi soldi. Short = guadagno se il prezzo scende, la perdita non ha limite superiore.
> - Lo short costa in più ogni giorno: interessi o commissioni di prestito sulle azioni, [funding]({lang}/blog/funding-rate-explained/) sui perpetual crypto.
> - Uno «short squeeze» — compratori che entrano in massa mentre chi è short è costretto a ricomprare — può spingere i prezzi su molto in fretta, come ha mostrato GameStop a gennaio 2021.

## Come funziona uno short, passo dopo passo

**Sulle azioni** (tramite un conto a margine del broker):

1. **Passo 1 — Prendi in prestito.** Il broker ti presta azioni che possiede o che prende in prestito da altri clienti.
2. **Passo 2 — Vendi.** Vendi le azioni prese in prestito al prezzo di oggi. Il denaro resta sul conto come garanzia.
3. **Passo 3 — Aspetta e paga.** Finché lo short è aperto paghi gli interessi sul prestito e, se l'azienda stacca un dividendo, devi pagarlo a chi ti ha prestato le azioni (SEC).
4. **Passo 4 — Ricompra.** Più avanti ricompri lo stesso numero di azioni e le restituisci. Prezzo più basso di quando hai venduto → guadagno. Più alto → perdita.

**Nelle crypto** di solito non prendi in prestito nulla tu stesso. Apri uno short su un [contratto perpetual]({lang}/blog/futures-and-perpetual-contracts/): nella schermata di trading scegli il contratto (per esempio BTC-USDT perpetual), imposta la [leva]({lang}/blog/leverage-explained/), scrivi la dimensione e premi **Sell / Short** invece di **Buy / Long**. Prima di confermare controlla due cose: il **prezzo di liquidazione** mostrato nella finestra dell'ordine (vedi [liquidazione]({lang}/blog/liquidation-explained/)) e il funding attuale.

## Un esempio con i numeri

Numeri tondi, solo per il calcolo.

**Short su un'azione.** Vai short su 10 azioni a **60 $** (600 $).
- Il prezzo scende a 40 $ → ricompri per 400 $ → guadagno di **200 $** (prima di interessi e commissioni). È l'esempio della stessa SEC.
- Il prezzo sale a 120 $ → ricompri per 1.200 $ → perdita di **600 $** — quanto l'intera posizione. A 180 $ la perdita è 1.200 $, il doppio di quanto hai venduto. Non c'è un tetto.

**Short crypto con leva 5x.** Metti 1.000 $ di margine in uno short su BTC da 5.000 $.
- BTC scende del 10% → circa **+500 $** (+50% sul margine).
- BTC sale del 10% → circa **−500 $** (−50%).
- BTC sale di circa il 18–20% → il margine è quasi finito e l'exchange **liquida** lo short. Nelle crypto rialzi così forti in un giorno capitano.

Per confronto: un normale acquisto senza leva da 1.000 $ può perdere al massimo 1.000 $, e solo se il prezzo va a zero.

## Lo short squeeze: quando gli short si accumulano

Quando molti trader sono short, ogni rialzo costringe alcuni a ricomprare per fermare le perdite. I loro acquisti spingono il prezzo più su, e questo costringe altri short a ricomprare — un circolo. A gennaio 2021 le azioni GameStop, molto vendute allo scoperto dagli hedge fund, sono passate da meno di 20 $ a inizio mese a un massimo intraday di circa 483 $ il 28 gennaio, con l'arrivo in massa dei piccoli investitori. Melvin Capital, uno dei venditori allo scoperto più noti, ha perso circa il 53% quel mese.

Le crypto seguono lo stesso schema: quando la maggior parte dei trader a leva è short, un rialzo rapido può scatenare un'ondata di liquidazioni degli short. Puoi vedere se i trader più grandi sono più long o più short in questo momento:

{{whales:BTC}}

Cosa fanno i trader più grandi? Le posizioni long e short delle balene su BTC, in tempo reale: [tracker delle balene Hyperliquid]({lang}/trading/hyperliquid/).

> **⚠️ Attenzione**
> - **Andare short su qualcosa di «troppo caro».** Un prezzo che sembra folle può diventarlo ancora di più. Avere ragione troppo presto significa comunque liquidazione.
> - **Dimenticare il costo di mantenimento.** Interessi, commissioni di prestito o funding si pagano ogni giorno; uno short che resta laterale per mesi perde soldi lentamente.
> - **Nessuno stop-loss sullo short.** Poiché la perdita non ha tetto, uno short senza [stop-loss]({lang}/blog/stop-loss-and-take-profit/) è il modo più rapido per svuotare un conto. La maggior parte dei piccoli trader che usano la leva perde soldi: nei dati esaminati dall'ESMA nel 2018, tra il 74% e l'89% dei conti CFD retail era in perdita.

## Cosa significa se compri con regolarità

Se compri un po' ogni mese e tieni, sei semplicemente long — senza prestiti, senza funding e senza prezzo di liquidazione. Lo short è uno strumento da trader, non un passo di cui chi inizia ha bisogno. Se i prezzi scendono, chi compra con regolarità ottiene semplicemente più quote con la stessa cifra. Prezzo attuale: Bitcoin {{price:btc}}.

Prossimi passi su WhatIfStack: segui le posizioni long e short dei trader più grandi sul [tracker delle balene Hyperliquid]({lang}/trading/hyperliquid/), leggi l'[hub Trading]({lang}/trading/), guarda [Bitcoin]({lang}/btc/) ed [Ethereum]({lang}/eth/) e trova tutte le lezioni nella [pagina Impara]({lang}/learn/).

## Fonti

- [SEC / Investor.gov: Investor Bulletin — An Introduction to Short Sales](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-introduction-short-sales)
- [Investor.gov glossary: Short squeeze](https://www.investor.gov/introduction-investing/investing-basics/glossary/short-squeeze)
- [Bloomberg: Melvin lost 53% in January, hurt by GameStop, other bets (31 January 2021)](https://www.bloomberg.com/news/articles/2021-01-31/melvin-lost-53-in-january-hurt-by-gamestop-other-bets-dj)
- [Wikipedia: GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Non è una consulenza finanziaria.*
