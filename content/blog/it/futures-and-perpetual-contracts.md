---
title: "Future e contratti perpetui spiegati in modo semplice"
description: Un future è un contratto sul prezzo, non la moneta in sé. I perpetui non scadono e usano un tasso di funding. Come funzionano, un esempio e 3 grandi errori.
date: 2026-12-06T13:55:00Z
category: learn
track: trading
step: 11
assets: btc, eth, hype
stat: 6.400 miliardi $
stat_label: di volume mensile dei contratti perpetui cripto a maggio 2025, contro i 35 miliardi $ di gennaio 2018 (CoinDesk Data tramite FIA)
---
**Cosa sono future e perpetui?** Un **contratto future** è un accordo per comprare o vendere qualcosa a un prezzo stabilito in una data futura stabilita. Fai trading sul **contratto**, non sul bene in sé. Un **contratto perpetuo** ("perp") è un future in stile cripto **senza data di scadenza**: puoi tenerlo quanto vuoi, e un piccolo pagamento periodico chiamato **tasso di funding** mantiene il suo prezzo vicino a quello reale (spot).

> **In sintesi**
> - Con future e perpetui non possiedi mai la moneta o il barile di petrolio: guadagni o perdi soldi solo sulla variazione del prezzo.
> - Entrambi si negoziano quasi sempre con la [leva]({lang}/blog/leverage-explained/), quindi un piccolo movimento può azzerare i tuoi soldi (liquidazione).
> - I perpetui fanno pagare o pagano il funding ogni poche ore; se stai dal lato più affollato, questo costo cresce in fretta.

## I future in un minuto

I future sono nati per agricoltori e fabbriche. In primavera un agricoltore si impegna a vendere il grano a settembre al prezzo di oggi; un panificio si impegna a comprarlo. Entrambi eliminano l'incertezza. Oggi i trader usano i future anche per scommettere sul prezzo di petrolio, oro, indici azionari e Bitcoin.

- Un future ha una **data di scadenza** (per esempio la fine di un mese o di un trimestre). Quel giorno il contratto viene regolato, di solito in contanti.
- Per mantenere una posizione dopo la scadenza devi fare il **"rollover"**: chiudere il vecchio contratto e aprire il successivo, pagando commissioni ogni volta.
- Depositi solo un **margine** (una garanzia), non il valore intero. È da qui che nasce la leva.

## I perpetui in un minuto

I contratti perpetui sono stati lanciati per la prima volta nel 2016 dall'exchange cripto BitMEX. L'autorità statunitense sui derivati, la CFTC, li definisce la forma dominante di trading sui derivati cripto nel mondo.

- **Nessuna scadenza.** Tieni la posizione finché non la chiudi, o finché non vieni liquidato.
- **Tasso di funding.** Ogni poche ore i trader di un lato pagano quelli dell'altro. Se il perpetuo quota **sopra** il prezzo spot (troppi compratori, i "long"), i long pagano gli short. Se quota **sotto**, gli short pagano i long. Così il prezzo torna verso lo spot.
- **Ogni quanto.** Gli exchange offshore pagano spesso il funding ogni 8 ore; Hyperliquid ogni ora. Il funding si calcola sull'**intera posizione**, non solo sul tuo margine.
- **24/7.** I perpetui si negoziano a tutte le ore, anche nel fine settimana, quando la liquidità può essere scarsa.

## Passo dopo passo: leggere la schermata di un perpetuo prima di premere qualsiasi tasto

1. **Passo 1 — Trova il nome del contratto.** Qualcosa come "BTC-USDT Perpetual" o "BTC-PERP". "Perpetual" significa senza scadenza; una data (per esempio "BTC 0327") indica un future con scadenza.
2. **Passo 2 — Confronta due prezzi.** Il "mark price" (usato per le liquidazioni) e l'"indice" o lo "spot". Una grande differenza significa che il mercato è sbilanciato da un lato.
3. **Passo 3 — Leggi la riga del funding.** Per esempio "Funding 0,01% / 8h, prossimo tra 02:14". Positivo = pagano i long. Moltiplicalo per la dimensione della posizione per vedere quanto ti costa.
4. **Passo 4 — Imposta la leva e la modalità di margine.** Abbassa la leva a 1x–2x e scegli "isolato", così è a rischio solo il denaro di questa operazione.
5. **Passo 5 — Controlla il prezzo di liquidazione** mostrato nel modulo dell'ordine e la tua uscita (vedi [stop-loss e take-profit]({lang}/blog/stop-loss-and-take-profit/)). Dimensiona l'operazione con [la regola dell'1%]({lang}/blog/position-size-and-the-1-percent-rule/).

## Un esempio con i numeri

Apri un **long** sul perpetuo BTC da **5.000 $** con **1.000 $** di margine (5x). Il funding è **+0,01% ogni 8 ore** (numeri tondi per fare i conti).

| | Importo |
|---|---|
| Funding per pagamento: 5.000 $ × 0,01% | 0,50 $ |
| Al giorno (3 pagamenti) | 1,50 $ |
| In 30 giorni | circa 45 $ = **4,5% del tuo margine da 1.000 $** |
| Commissioni di trading, 0,05% in apertura + 0,05% in chiusura | 5 $ |
| Bitcoin −10% | −500 $ = **−50% del tuo margine** |
| Bitcoin circa −20% | margine perso — **liquidato** |

Nota: anche se il prezzo resta fermo per un mese, sei in perdita di circa il 5% solo per funding e commissioni. Quando il mercato è molto euforico, il funding può essere parecchie volte più alto.

Bitcoin adesso: {{price:btc}}, {{fromath:btc}} dal suo record. Cosa stanno facendo i trader più grandi sui perpetui? Le posizioni long e short delle balene su BTC, in diretta: [tracker delle balene di Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Attenzione**
> - **Dimenticare il funding.** Tenere un perpetuo per settimane può costare più delle commissioni di trading. È un affitto che paghi ogni poche ore.
> - **Leva alta di default.** Molte app aprono la schermata dei future a 10x–20x. Abbassala prima del primo ordine.
> - **"I perpetui sono come comprare la moneta".** Non lo sono: non possiedi nulla, puoi essere liquidato da un picco di pochi minuti e non puoi prelevare la moneta sul tuo [wallet personale]({lang}/blog/how-to-withdraw-crypto-to-your-own-wallet/).

## Cosa significa se compri con regolarità

Se compri un po' ogni mese e tieni — per esempio [Bitcoin]({lang}/btc/) sul mercato spot — non ti servono né future né perpetui. Comprare a pronti non comporta funding, scadenze né liquidazioni. I regolatori avvertono di continuo che la maggior parte dei piccoli trader che usano prodotti con leva perde soldi; se vuoi imparare, usa un piccolo gruzzolo separato e una leva 1x.

Continua su WhatIfStack: guarda come i grandi trader aprono e chiudono posizioni sui perpetui nel [tracker delle balene di Hyperliquid]({lang}/trading/hyperliquid/), leggi l'[hub Trading]({lang}/trading/), confronta gli [exchange]({lang}/exchanges/), segui i tuoi soldi nel [tuo portafoglio]({lang}/me/) e trova tutte le lezioni nella [pagina Impara]({lang}/learn/).

## Fonti

- [CFTC: Crypto asset perpetual contracts — one-pager (Office of Customer Education and Outreach)](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [FIA MarketVoice: Explainer — perpetual futures contracts (24 settembre 2025)](https://www.fia.org/marketvoice/articles/explainer-perpetual-futures-contracts)
- [Documentazione Hyperliquid: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [ESMA: l'ESMA adotta le misure definitive di intervento sui CFD e sulle opzioni binarie (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Non è una consulenza finanziaria.*
