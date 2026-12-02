---
title: "Bitcoin a 57.873 $ per una voce sull'IA: cosa dicono i 4 studi di Anthropic"
description: L'IA ha violato la crittografia? I 4 studi di Anthropic non toccano sistemi reali, ma Bitcoin è sceso a 57.873 $ e Cloudflare è salita dell'11,8%. Cosa cambia.
date: 2026-12-02
category: ai
tags: ai, anthropic, encryption, quantum, bitcoin, cybersecurity, lattice cryptography
assets: anthropic, btc, eth, panw, net-etf, crwd, zec, qrl
stat: $57,873
stat_label: Minimo di Bitcoin sul timore IA-crittografia, 30 novembre
---
No, l'IA non ha violato la crittografia che protegge il tuo conto in banca o i tuoi bitcoin. Il 30 novembre Anthropic ha pubblicato quattro studi teorici, realizzati con modelli Claude non ancora rilasciati, che mostrano un attacco quantistico più veloce contro la crittografia basata sui reticoli, la matematica alla base dei nuovi standard post-quantistici degli Stati Uniti. L'attacco richiede un computer quantistico che non esiste e funziona solo con chiavi molto più grandi di quelle usate da chiunque. Eppure un fine settimana di voci ha spinto Bitcoin fino a 57.873 $ su Binance, mentre i titoli della cybersicurezza e le azioni della stessa Anthropic sono balzati in alto.

> **In sintesi**
> - I quattro studi di Anthropic riguardano la crittografia basata sui reticoli (ML-KEM e ML-DSA), non RSA né le firme a curve ellittiche usate da Bitcoin ed Ethereum; Anthropic afferma che oggi non hanno conseguenze pratiche nel mondo reale.
> - Il 30 novembre Bitcoin ha toccato un minimo di 57.873 $ dopo che Elon Musk aveva rilanciato la voce secondo cui un laboratorio di IA avrebbe violato RSA-2048, per poi tornare sopra i 60.000 $ il 1° dicembre.
> - Lo stesso giorno Cloudflare è salita dell'11,8%, Palo Alto Networks del 10,1% e Anthropic del 15,86% a 106,45 $, la chiusura più alta dalla quotazione del 19 novembre.

## Cosa ha scoperto davvero Anthropic

Gli studi riguardano i "reticoli strutturati", la matematica alla base di ML-KEM e ML-DSA, due standard di cifratura e firma che gli Stati Uniti hanno definito nel 2024 per proteggere i dati dai futuri computer quantistici. Uno degli studi descrive un algoritmo quantistico che attacca questi problemi più velocemente dei metodi noti finora, ma solo con chiavi molto più grandi di quelle usate nella pratica. Con le dimensioni in uso oggi è più lento degli attacchi esistenti.

Anthropic ha dichiarato che i risultati non incidono sui sistemi di sicurezza attuali e non possono trasformarsi in una minaccia concreta per gli schemi più diffusi. Ha anche detto che il lavoro riduce la sua fiducia a lungo termine nei reticoli strutturati. Un gruppo esterno di crittografi, il Cryptography Incident Review Group, che ha visto i risultati dal 16 novembre, ha definito "galattica" la potenza di calcolo richiesta dall'attacco, ma si aspetta che il metodo migliori.

L'informatico Scott Aaronson lo ha definito un passo avanti importante nella crittoanalisi (lo studio di come violare i codici), ma non un pericolo imminente per la crittografia attuale.

## Come una voce è diventata un'ondata di vendite

La paura è cresciuta nell'arco di una settimana. Il 25 novembre Aaronson ha scritto che, a quanto si diceva, i laboratori di IA tenevano nel cassetto delle "bombe" crittografiche. Il 26 novembre la Banca d'Inghilterra ha avvertito che l'IA di frontiera potrebbe essere usata per sfruttare le debolezze della crittografia. Tra domenica 29 e il 30 novembre Elon Musk ha risposto "l'ho sentito da diverse persone" a un post secondo cui un laboratorio avrebbe violato RSA a 2048 bit, la crittografia su cui si basa buona parte dell'home banking.

Bitcoin, già nel suo mese peggiore da giugno 2022, è sceso a 57.873 $ su Binance nella tarda serata del 30 novembre. Quando sono usciti gli studi e si è visto che non c'era nulla di pratico, ha recuperato: il 1° dicembre scambiava intorno ai 61.000 $, circa il 4% sopra il minimo. Zcash, una moneta per la privacy, quel giorno è salita di circa il 10%.

Oggi Bitcoin vale **{{price:btc}}** ed Ethereum **{{price:eth}}**.

{{whales:BTC}}

Cosa stanno facendo i grandi trader? Le posizioni long e short delle balene su BTC, in tempo reale: [tracker delle balene di Hyperliquid]({lang}/trading/hyperliquid/).

## Perché Bitcoin ed Ethereum non sono coinvolti

Bitcoin ed Ethereum firmano le transazioni con la crittografia a curve ellittiche (ECDSA, e Schnorr per Bitcoin), non con i reticoli. Rob Hamilton, contributore di Bitcoin Core, ha detto che gli studi hanno "impatto zero" su Bitcoin. Il crittografo Dev Ojha ha sottolineato il rovescio scomodo della medaglia: un computer quantistico abbastanza potente violerebbe le curve ellittiche prima dei reticoli. È questo il vero rischio a lungo termine, e non ha nulla a che fare con questi studi.

Gli sviluppatori di Bitcoin ci stanno già lavorando. BIP-361, una proposta presentata ad aprile 2026, eliminerebbe gradualmente le firme attuali a favore di firme post-quantistiche. Uno studio di giugno 2026 ha stimato che circa 6 milioni di BTC, più o meno il 30% dell'offerta, si trovano in indirizzi che sarebbero esposti a un attacco quantistico. Vitalik Buterin ha sostenuto che il settore ha bisogno di una crittografia di riserva. Nessuna macchina si è nemmeno avvicinata a violare una chiave Bitcoin; i tempi si misurano in anni.

## Chi si è mosso sulla notizia

Il mercato ha letto lo spavento come una buona notizia per le aziende che vendono sicurezza. Il 30 novembre Cloudflare è balzata dell'11,8% e Palo Alto Networks del 10,1%; CrowdStrike ha inoltre comunicato che la sua attività di sicurezza cloud ha superato 1 miliardo di dollari di ricavi ricorrenti annui. Anthropic ha chiuso in rialzo del 15,86% a 106,45 $, spinta anche dal suo ingresso negli indici MSCI il 1° dicembre. Il 1° dicembre Anthropic è prima scesa di oltre il 4%, poi è passata a un guadagno dell'1,3%. Oggi quota **{{price:anthropic}}** ([pagina di Anthropic]({lang}/anthropic/)).

{{table:panw,net-etf,crwd,zs,ftnt:1}}

## Le due facce del dibattito

**"È un vero campanello d'allarme."** Modelli di IA hanno trovato matematica nuova sfuggita ai crittografi umani. Gli standard che i governi hanno chiesto a tutti di adottare ora sembrano meno sicuri nel lungo periodo, e non c'è un sostituto evidente se i reticoli dovessero cedere. L'avvertimento della Banca d'Inghilterra mostra che le autorità prendono sul serio la violazione dei codici tramite IA.

**"È solo uno spavento."** Nulla di ciò che è in uso oggi è stato violato; l'attacco è teorico e richiede un hardware che nessuno possiede. Alcuni critici hanno detto che il vero problema è stata la settimana di silenzio prima della pubblicazione, che ha lasciato che voci come il post di Musk muovessero i prezzi. Gli esperti hanno consigliato di non farsi prendere dal panico e di non rinviare gli aggiornamenti.

## Cosa significa se compri con regolarità

Il PAC (piano di accumulo, in inglese DCA) consiste nel comprare un importo fisso a scadenze regolari, così un calo provocato da una voce diventa solo uno dei tanti giorni di acquisto, non una decisione presa sotto stress. In cinque anni, 10 dollari al giorno sarebbero diventati {{dca:btc:5}} in Bitcoin ({{dcaroi:btc:5}}), {{dca:panw:5}} in Palo Alto Networks ({{dcaroi:panw:5}}) e {{dca:spy:5}} in un fondo sull'S&P 500 ({{dcaroi:spy:5}}), a fronte di {{dcainv:5}} investiti. La questione quantistica è un rischio reale di lungo periodo per qualsiasi investimento in cripto, e storie come questa torneranno; un mix ampio di asset distribuisce questo rischio. I risultati passati non sono una previsione.

Anche le monete presentate come "resistenti ai computer quantistici" si muovono su questi titoli, senza alcuna prova che serviranno davvero; in 12 mesi Quantum Resistant Ledger è a {{chg1y:qrl}} e Zcash a {{chg1y:zec}}.

{{table:btc,eth,zec,qrl,tao:1}}

Trovi tutte le azioni e i token legati all'IA nella nostra [pagina sull'IA]({lang}/ai/), quanto ogni asset è lontano dal suo picco nei [massimi storici]({lang}/ath/) e puoi mettere alla prova il tuo piano in [Confronta]({lang}/compare/).

## Domande frequenti

**L'IA ha violato RSA o la crittografia delle banche?** No. Gli studi di Anthropic non riguardano RSA ma la crittografia basata sui reticoli, e Anthropic afferma che non hanno alcun effetto pratico sui sistemi in uso oggi.

**I miei bitcoin sono al sicuro?** Questi studi non toccano le firme a curve ellittiche di Bitcoin. Il rischio di lungo periodo è un grande computer quantistico, che ancora non esiste; gli sviluppatori discutono il passaggio a firme post-quantistiche (BIP-361).

**Che cos'è la crittografia post-quantistica?** Una crittografia progettata per resistere ai futuri computer quantistici. Gli standard statunitensi ML-KEM e ML-DSA usano i reticoli; gli esperti ora consigliano di usare i livelli di sicurezza più alti e di combinare schemi basati su matematiche diverse.

## Fonti

- [Fortune, 1° dicembre 2026: dopo la voce di Musk su RSA, Anthropic dice che un Claude non rilasciato ha trovato un attacco post-quantistico teorico](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/)
- [CoinDesk, 30 novembre 2026: la svolta crittografica di Claude, i ricercatori dicono che Bitcoin ed Ethereum sono al sicuro](https://www.coindesk.com/tech/2026/11/30/anthropic-s-claude-discovers-major-cryptography-breakthrough-but-researchers-say-bitcoin-and-ethereum-are-safe)
- [Bitcoin.com News: Bitcoin sotto i 58.000 $ per uno studio su IA e crittografia che non ha violato "nulla"](https://news.bitcoin.com/market-updates/anthropic-claude-lattice-papers-bitcoin-58k/)
- [Startup Fortune: Bitcoin torna sopra i 60.000 $ mentre si dissolve lo spavento crittografico di Anthropic](https://startupfortune.com/bitcoin-climbs-back-above-60000-after-anthropics-encryption-scare-fades/)
- [AP tramite Pittsburgh Post-Gazette, 1° dicembre 2026: salgono Nvidia e altri titoli dell'IA](https://www.post-gazette.com/business/personal-finance/stock-market-today-december-1-2026-7BCEJEUDVZ6AYBVV6B77RFU2SE/)
- Prezzi, variazioni a 12 mesi e risultati di 10 dollari al giorno: dati WhatIfStack, aggiornati al {{date}}.

*Non è una consulenza di investimento. I rendimenti passati non garantiscono quelli futuri.*
