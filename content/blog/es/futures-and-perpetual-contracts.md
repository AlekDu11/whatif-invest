---
title: "Futuros y contratos perpetuos explicados de forma sencilla"
description: Un futuro es un contrato sobre un precio, no la moneda en sí. Los perpetuos no vencen y usan una tasa de funding. Cómo funcionan, un ejemplo y 3 errores.
date: 2026-12-06T13:55:00Z
category: learn
track: trading
step: 11
assets: btc, eth, hype
stat: 6,4 billones $
stat_label: de volumen mensual de contratos perpetuos de cripto en mayo de 2025, frente a 35.000 millones $ en enero de 2018 (CoinDesk Data vía FIA)
---
**¿Qué son los futuros y los perpetuos?** Un **contrato de futuros** es un acuerdo para comprar o vender algo a un precio fijado en una fecha futura concreta. Operas con el **contrato**, no con el activo en sí. Un **contrato perpetuo** («perp») es un futuro al estilo cripto **sin fecha de vencimiento**: puedes mantenerlo todo el tiempo que quieras, y un pequeño pago periódico llamado **tasa de funding** mantiene su precio cerca del precio real (spot).

> **Puntos clave**
> - Con futuros y perpetuos nunca eres dueño de la moneda ni del barril de petróleo: solo ganas o pierdes dinero con el cambio de precio.
> - Casi siempre se operan con [apalancamiento]({lang}/blog/leverage-explained/), así que un movimiento pequeño puede borrar tu dinero (liquidación).
> - Los perpetuos cobran o pagan funding cada pocas horas; si estás en el lado más concurrido, ese coste se acumula rápido.

## Los futuros en un minuto

Los futuros se inventaron para agricultores y fábricas. En primavera, un agricultor acuerda vender trigo en septiembre al precio de hoy; una panadería acuerda comprarlo. Los dos eliminan la incertidumbre. Hoy los traders también usan futuros para apostar por el precio del petróleo, el oro, los índices bursátiles y bitcoin.

- Un futuro tiene una **fecha de vencimiento** (por ejemplo, el final de un mes o de un trimestre). Ese día el contrato se liquida, normalmente en efectivo.
- Para mantener una posición después del vencimiento tienes que **«renovarla» (roll)**: cerrar el contrato viejo y abrir el siguiente, pagando comisiones cada vez.
- Solo depositas un **margen** (una garantía), no el valor completo. De ahí sale el apalancamiento.

## Los perpetuos en un minuto

Los contratos perpetuos los lanzó por primera vez en 2016 el exchange de cripto BitMEX. El regulador de derivados de EE. UU., la CFTC, dice que son la forma dominante de operar con derivados de cripto en todo el mundo.

- **Sin vencimiento.** Lo mantienes hasta que lo cierras… o hasta que te liquidan.
- **Tasa de funding.** Cada pocas horas, los traders de un lado pagan a los del otro. Si el perpetuo cotiza **por encima** del precio spot (demasiados compradores, «largos»), los largos pagan a los cortos. Si cotiza **por debajo**, los cortos pagan a los largos. Así el precio vuelve hacia el spot.
- **Con qué frecuencia.** Los exchanges offshore suelen pagar funding cada 8 horas; Hyperliquid lo paga cada hora. El funding se calcula sobre **toda la posición**, no solo sobre tu margen.
- **24/7.** Los perpetuos se operan a todas horas, incluidos los fines de semana, cuando la liquidez puede ser escasa.

## Paso a paso: leer la pantalla de un perpetuo antes de pulsar nada

1. **Paso 1 — Busca el nombre del contrato.** Algo como «BTC-USDT Perpetual» o «BTC-PERP». «Perpetual» significa sin vencimiento; una fecha (por ejemplo «BTC 0327») indica un futuro con vencimiento.
2. **Paso 2 — Compara dos precios.** El «precio de marca» (mark price, el que se usa para las liquidaciones) y el «índice» o «spot». Una gran diferencia significa que el mercado está muy cargado hacia un lado.
3. **Paso 3 — Lee la línea del funding.** Por ejemplo «Funding 0,01% / 8h, siguiente en 02:14». Positivo = pagan los largos. Multiplícalo por el tamaño de la posición para ver tu coste.
4. **Paso 4 — Ajusta el apalancamiento y el tipo de margen.** Baja el apalancamiento a 1x–2x y elige margen «aislado», para que solo esté en riesgo el dinero de esta operación.
5. **Paso 5 — Revisa el precio de liquidación** que aparece en el formulario de la orden y tu salida (mira [stop-loss y take-profit]({lang}/blog/stop-loss-and-take-profit/)). Calcula el tamaño de la operación con [la regla del 1%]({lang}/blog/position-size-and-the-1-percent-rule/).

## Un ejemplo con números

Abres un **largo** en el perpetuo de BTC por valor de **5.000 $** con **1.000 $** de margen (5x). El funding es **+0,01% cada 8 horas** (números redondos para las cuentas).

| | Importe |
|---|---|
| Funding por pago: 5.000 $ × 0,01% | 0,50 $ |
| Al día (3 pagos) | 1,50 $ |
| En 30 días | unos 45 $ = **4,5% de tu margen de 1.000 $** |
| Comisiones, 0,05% al abrir + 0,05% al cerrar | 5 $ |
| Bitcoin −10% | −500 $ = **−50% de tu margen** |
| Bitcoin cerca de −20% | margen perdido: **liquidado** |

Fíjate: aunque el precio no se mueva en todo un mes, pierdes cerca de un 5% solo por el funding y las comisiones. Cuando el mercado está muy eufórico, el funding puede ser varias veces más alto.

Bitcoin ahora mismo: {{price:btc}}, {{fromath:btc}} desde su récord. ¿Qué hacen los grandes traders con los perpetuos? Las posiciones largas y cortas de las ballenas en BTC, en directo: [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Cuidado**
> - **Olvidarte del funding.** Mantener un perpetuo durante semanas puede costar más que las comisiones de trading. Es un alquiler que pagas cada pocas horas.
> - **Apalancamiento alto por defecto.** Muchas apps abren la pantalla de futuros en 10x–20x. Bájalo antes de la primera orden.
> - **«Un perpetuo es como comprar la moneda».** No lo es: no eres dueño de nada, te pueden liquidar en un pico breve y no puedes retirar la moneda a tu [propia wallet]({lang}/blog/how-to-withdraw-crypto-to-your-own-wallet/).

## Qué significa si compras de forma periódica

Si compras un poco cada mes y mantienes, por ejemplo [bitcoin]({lang}/btc/) en el mercado spot, no necesitas futuros ni perpetuos. Comprar al contado no tiene funding, ni vencimiento, ni liquidación. Los reguladores advierten una y otra vez que la mayoría de los traders minoristas que usan productos apalancados pierden dinero; si quieres aprender, usa una cantidad pequeña aparte y 1x.

Sigue en WhatIfStack: mira cómo abren y cierran posiciones en perpetuos los grandes traders en el [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/), lee la [sección de Trading]({lang}/trading/), compara [exchanges]({lang}/exchanges/), sigue tu dinero en [tu cartera]({lang}/me/) y encuentra todas las lecciones en la [página Aprender]({lang}/learn/).

## Fuentes

- [CFTC: Crypto asset perpetual contracts — one-pager (Office of Customer Education and Outreach)](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [FIA MarketVoice: Explainer — perpetual futures contracts (24 de septiembre de 2025)](https://www.fia.org/marketvoice/articles/explainer-perpetual-futures-contracts)
- [Documentación de Hyperliquid: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [ESMA: ESMA adopta las medidas definitivas de intervención sobre CFD y opciones binarias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*No es asesoramiento de inversión.*
