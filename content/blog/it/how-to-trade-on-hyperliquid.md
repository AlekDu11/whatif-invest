---
title: "Come fare trading su Hyperliquid passo dopo passo: 7 passaggi e commissioni dello 0,045%"
description: "Come fare trading su Hyperliquid: chi può usarlo, wallet, deposito di USDC, primo trade con leva bassa, liquidazione, commissioni e prelievo."
date: 2026-12-04 11:00
category: guides
tags: hyperliquid, trading
assets: hype, btc
stat: 0,045%
stat_label: commissione taker di Hyperliquid sui contratti perpetui, livello base (verificata il 2.12.2026)
---
Per fare trading su Hyperliquid colleghi un wallet crypto (o accedi con l'e-mail), depositi almeno 5 USDC e apri una posizione long o short su un future perpetuo — senza moduli di registrazione e senza verifica dell'identità. È veloce ed economico, ma il prodotto principale è il trading con leva: per questo la prima lezione onesta è come evitare la liquidazione.

> **Key takeaways**
> - La commissione base di Hyperliquid sui contratti perpetui era dello 0,045% per gli ordini a mercato e dello 0,015% per gli ordini limite che restano nel book (pagina delle commissioni, verificata il 2 dicembre 2026).
> - Il deposito minimo è di 5 USDC; con un wallet, un deposito inferiore va perso per sempre, secondo la documentazione ufficiale.
> - I termini di Hyperliquid escludono gli utenti di Stati Uniti, Ontario (Canada) e regioni sotto sanzioni.

## Che cos'è Hyperliquid

Hyperliquid è un exchange decentralizzato (DEX) che gira su una propria blockchain. Il suo prodotto più noto sono i **futures perpetui** («perps»): contratti che seguono il prezzo di BTC, ETH, HYPE e molte altre criptovalute senza data di scadenza. Puoi scommettere su un rialzo (long) o su un ribasso (short) e usare la leva — un'esposizione presa in prestito che moltiplica sia i guadagni sia le perdite. C'è anche un mercato spot, dove compri semplicemente i token e li tieni.

Essendo un DEX, nessuno custodisce il conto al posto tuo. Il wallet è il tuo login e ogni operazione è registrata on-chain. Per questo le posizioni delle balene sono pubbliche: puoi seguirle in diretta sul nostro [tracker delle balene di Hyperliquid]({lang}/trading/hyperliquid/).

{{whales:BTC}}

## Chi può usarlo

I termini d'uso di Hyperliquid (versione del 15 giugno 2026) indicano come «persone soggette a restrizioni» i residenti negli **Stati Uniti**, nella provincia canadese dell'**Ontario** e nei territori soggetti a sanzioni o controlli sulle esportazioni (per esempio Cuba, Iran, Corea del Nord, Siria e le regioni occupate di Crimea, Donetsk e Luhansk). Se vivi lì, l'app non fa per te — e non ti spiegheremo come aggirare il divieto. Altrove resta valida la legge locale sui derivati crypto con leva. In Italia la Consob può ordinare l'oscuramento dei siti di soggetti che offrono servizi finanziari senza autorizzazione: prima di operare, controlla gli avvisi e le regole della Consob sui derivati.

## Passo dopo passo: il tuo primo trade

1. **Scegli come accedere.** Con un wallet EVM (la documentazione suggerisce Rabby; funzionano anche MetaMask, Coinbase Wallet e WalletConnect) oppure con il tuo indirizzo e-mail. Con un wallet, scrivi la frase di recupero su carta e non condividerla mai: chi ce l'ha, ha i tuoi soldi.
2. **Procurati degli USDC.** Compra USDC su un exchange che già usi. Per l'accesso con wallet servono USDC sulla rete **Arbitrum** e un po' di ETH su Arbitrum per il gas. Gli account e-mail possono depositare USDC anche da Ethereum, Base o Polygon.
3. **Apri [Hyperliquid](/go/hyperliquid?from=guide-hl&l=it) e clicca su Connect.** Con l'e-mail inserisci il codice a 6 cifre che ricevi. Con il wallet conferma il collegamento, poi clicca su **Enable Trading** e firma: questa firma non costa gas.
4. **Deposita.** Inserisci l'importo e confermalo nel wallet. Secondo la documentazione il deposito arriva in meno di un minuto. Invia almeno 5 USDC e solo USDC su una rete supportata: altrimenti i fondi potrebbero non arrivare mai.
5. **Prima imposta leva e modalità di margine.** Prima dell'ordine, clicca sul pulsante della leva e scegli **1x–3x**. Seleziona il margine **Isolated** (isolato): così un trade in perdita può perdere solo il margine dedicato, non il resto del conto (il margine incrociato, «cross», è quello predefinito).
6. **Inserisci un ordine piccolo.** Scegli una crypto, Long o Short, e la dimensione. Il margine necessario è la dimensione della posizione divisa per la leva: una posizione da 300 $ a 3x blocca 100 $. Un ordine limite (al tuo prezzo, resta nel book) costa meno di un ordine a mercato.
7. **Aggiungi uno stop-loss e sappi come uscire.** Imposta subito uno stop-loss e guarda il prezzo di liquidazione che l'app mostra accanto alla posizione. Per incassare chiudi la posizione e usa **Withdraw**; secondo la documentazione gli USDC arrivano sul tuo wallet Arbitrum in circa 3–4 minuti, e l'app mostra l'eventuale piccola commissione prima della conferma.

## Come funziona la liquidazione

Ogni posizione ha un prezzo di liquidazione. Quando il tuo capitale scende sotto il margine di mantenimento — metà del margine iniziale alla leva massima della crypto — Hyperliquid inizia a chiudere la posizione a mercato. Se non basta, una liquidazione di riserva («backstop») la passa al vault di liquidazione del protocollo, e la documentazione dice che il margine residuo non viene restituito. La liquidazione usa il **mark price**, che combina i prezzi dei grandi exchange con il book di Hyperliquid: può quindi scattare anche se l'ultimo prezzo a schermo sembra tranquillo.

In numeri semplici: con leva 10x basta un movimento di circa il 10% contro di te per azzerare il margine; con leva 2x serve un movimento di circa il 50%. Una leva bassa ti lascia spazio per sbagliare.

## Quanto costa

| Commissione (livello base, verificata il 2 dicembre 2026) | Perpetui | Spot |
|---|---|---|
| Taker (ordine a mercato) | 0,045% | 0,070% |
| Maker (ordine limite nel book) | 0,015% | 0,040% |

Su una posizione da 1.000 $ aperta e chiusa con ordini a mercato sono circa 0,90 $ di commissioni. In più ci sono i **pagamenti di funding** tra long e short finché la posizione è aperta, che possono costarti o farti guadagnare a seconda del mercato. Mettere in staking HYPE dà uno sconto sulle commissioni dal 5% (oltre 10 HYPE) fino al 40%, e la pagina delle commissioni indica che gli sconti da referral valgono per i primi 25 milioni di dollari di volume di un utente. Il token di Hyperliquid vale {{price:hype}} in questo momento.

## Attenzione

- **La maggior parte dei trader con leva perde.** Quando nel 2018 i regolatori europei (ESMA) hanno limitato prodotti con leva simili per i clienti al dettaglio, i dati delle autorità nazionali mostravano che il 74–89% dei conti retail perdeva denaro. Per questo hanno anche fissato a 2x la leva massima sui CFD crypto.
- **Nessuna garanzia sui depositi, nessuna assistenza che annulli un errore.** Una rete sbagliata o un sito di phishing possono far perdere i fondi. Digita l'indirizzo da solo o usa un segnalibro salvato.
- **I falsi siti di «airdrop Hyperliquid» e di «claim»** sono comuni. L'app vera non chiede mai la frase di recupero.
- **Copiare le balene non è una strategia.** Possono avere altre posizioni altrove, e la loro liquidazione non è una che tu puoi permetterti.

## Cosa significa se compri regolarmente

Leva e acquisti regolari tirano in direzioni opposte. Comprare una cifra fissa ogni mese funziona perché non devi indovinare il momento giusto; un trade con leva fallisce se sbagli per qualche ora. Per confronto: chi ha messo 10 $ al giorno in Bitcoin per 5 anni ha investito {{dcainv:5}} e oggi ha {{dca:btc:5}} ({{dcaroi:btc:5}}), senza alcun prezzo di liquidazione — anche se in passato il Bitcoin è sceso di oltre il 70% da un massimo. Se provi Hyperliquid, usa solo una piccola parte che puoi permetterti di perdere del tutto, e prova il tuo piano nel [calcolatore Bitcoin]({lang}/btc/#calc). Le altre piattaforme e le loro offerte di benvenuto sono sulla nostra [pagina dei bonus]({lang}/bonuses/).

## Domande frequenti

**Serve un documento (KYC) per fare trading su Hyperliquid?** No. Colleghi un wallet o accedi con l'e-mail; non c'è verifica dell'identità. Significa anche che nessuno potrà recuperare per te un wallet perso.

**Qual è il deposito minimo?** 5 USDC. Con un wallet i depositi più piccoli vanno persi; per gli account e-mail i depositi tra 1 e 5 USDC vengono restituiti.

**Che leva dovrebbe usare un principiante?** Hyperliquid consente qualsiasi numero intero fino al massimo di ogni crypto. Inizia con 1x–3x e margine isolato; 1x su un perpetuo equivale quasi a tenere la crypto, al netto del funding.

**Hyperliquid è disponibile in Italia?** I suoi termini escludono Stati Uniti, Ontario e regioni sotto sanzioni; l'Italia non è nell'elenco. Controlla comunque le regole italiane sui derivati crypto e gli avvisi della Consob.

## Fonti

- [Hyperliquid Docs: come iniziare a fare trading](https://hyperliquid.gitbook.io/hyperliquid-docs/onboarding/how-to-start-trading) (verificata il 2.12.2026)
- [Hyperliquid Docs: commissioni](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees) (verificata il 2.12.2026)
- [Hyperliquid Docs: liquidazioni](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations) e [margine](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/margining)
- [Datawallet: paesi supportati e soggetti a restrizioni su Hyperliquid](https://www.datawallet.com/crypto/hyperliquid-supported-and-restricted-countries) (sintesi dei termini del 15 giugno 2026)
- [ESMA: restrizioni sui CFD per i clienti al dettaglio, 27 marzo 2018](https://www.esma.europa.eu/node/84933)

Aggiungi WhatIfStack ai preferiti per seguire le balene in diretta e unisciti al [nostro canale Telegram](https://t.me/WhatIfStack).

*Non è una consulenza finanziaria. Il trading con leva può far perdere rapidamente l'intero deposito; i rendimenti passati non garantiscono quelli futuri. Il link a Hyperliquid è un link partner e non cambia le tue commissioni.*
