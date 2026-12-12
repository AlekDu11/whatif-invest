---
title: ¿Es seguro mi Ledger? Ledger pide a los usuarios de Taproot mover sus bitcoins ya
description: ¿Es seguro mi Ledger? Hay un fallo en la app Bitcoin anterior a la 2.6.0: si enviaste BTC desde una dirección Taproot (bc1p), actualiza y mueve tus fondos ya.
date: 2026-12-12 06:55
tags: bitcoin, hacks
assets: btc
stat: 2.6.0
stat_label: versión de la app Bitcoin de Ledger con la corrección
---
La mayoría de los usuarios de Ledger están a salvo, pero un grupo no: si alguna vez **enviaste** bitcoins desde una cuenta Taproot (direcciones que empiezan por **bc1p**) con una versión de la app Bitcoin de Ledger anterior a la 2.6.0, Ledger pide tratar toda esa cuenta como en riesgo y mover las monedas cuanto antes. La frase de recuperación de 24 palabras no está afectada.

> **Claves**
> - Afectadas: cuentas Taproot (bc1p) que enviaron bitcoins con versiones de la app Bitcoin anteriores a la 2.6.0.
> - No afectadas: Native SegWit (bc1q), SegWit anidado, direcciones legacy y cuentas Taproot que solo recibieron monedas.
> - Entre el 1 y el 10 de diciembre se sacaron unos 1,1 BTC de 22 direcciones; Galaxy Research cifra la exposición máxima en unos 1.211 BTC, un techo, no una pérdida.

## Qué pasó

- **Jueves 10 de diciembre:** el desarrollador de bitcoin Robert Clarke dio la alarma en X tras ayudar a personas cuyas direcciones Taproot habían sido vaciadas.
- **Viernes 11 de diciembre, 09:40 UTC:** Ledger confirmó el fallo y pidió a los afectados mover sus fondos ese mismo día; actualizó los consejos a las 11:43 UTC.
- **La causa:** las versiones antiguas generaban de forma débil los números aleatorios de un solo uso de las firmas Taproot (nonces), así que un atacante podía deducir la clave privada a partir de transacciones pasadas en la blockchain. La versión 2.6.0, publicada hacia el 12 de noviembre, adoptó el método que recomienda el estándar Taproot.

## Qué hacer si usas un Ledger

1. Comprueba si tu cuenta de bitcoin es Taproot (bc1p) y si alguna vez enviaste desde ella. Si no, no tienes que hacer nada.
2. Actualiza en Ledger Live la app Bitcoin a la 2.6.0 (y el firmware del dispositivo).
3. Mueve las monedas a una cuenta **nueva**, por ejemplo Native SegWit (bc1q). Enviarlas a otra dirección dentro de la misma cuenta Taproot no basta. Quien tenga un Nano S antiguo debería pasar sus fondos Taproot a una cuenta Native SegWit con una comisión suficiente para que se confirme rápido.
4. Cuidado con el falso «soporte de Ledger»: Ledger nunca llama, nunca manda mensajes directos y nunca pide tus 24 palabras.

## Qué significa para bitcoin

El error está en el software de Ledger, no en bitcoin, y las monedas en riesgo son una parte ínfima de la oferta. Aun así llega en una semana nerviosa: bitcoin cotiza a {{price:btc}}, {{chg1y:btc}} en 12 meses, muy por debajo de su récord de {{ath:btc}} ({{athd:btc}}).

{{whales:BTC}}

¿Qué hacen los grandes traders? Posiciones largas y cortas de las ballenas en BTC, en directo: [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/). Ánimo del mercado: [índice de miedo y codicia]({lang}/fear-and-greed/). Quien compró 10 $ de bitcoin al día durante 5 años ha puesto {{dcainv:5}} y ahora tiene {{dca:btc:5}} ({{dcaroi:btc:5}}); es historia, no una previsión. Mira la [calculadora DCA]({lang}/compare/).

## Sources

- [Bitcoin Magazine — Ledger confirms Taproot flaw, tells users to move funds](https://bitcoinmagazine.com/news/ledger-confirms-flaw-in-older-bitcoin)
- [The Cryptonomist — Ledger Bitcoin Taproot flaw: warning and fix details](https://en.cryptonomist.ch/2026/12/11/ledger-bitcoin-taproot-flaw/)
- [The Block — The Daily, December 12, 2026](https://theblock.co/newsletters/the-daily/2026-12-12-ledger-confirms-bitcoin-app-flaw-bitgo-ceo-a-satoshi-coin-dump-more-crypto-news-455016)
- [Ledger Support — Security update: Bitcoin Taproot](https://support.ledger.com/article/Ledger-security-update-Bitcoin-Taproot)

*No es asesoramiento de inversión.*
