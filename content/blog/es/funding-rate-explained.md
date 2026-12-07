---
title: "Tasa de funding: por qué pagas o cobras por mantener un perpetuo"
description: La tasa de funding es un pequeño pago entre largos y cortos cada pocas horas. Cómo funciona, dónde verla, un ejemplo con números y los 3 errores más caros.
date: 2026-12-07T02:25:00Z
category: learn
track: trading
step: 12
assets: btc, eth, hype
stat: 10,95%
stat_label: al año: lo que suma la tasa de funding por defecto de Binance, 0,01% cada 8 horas, si se paga en cada liquidación durante 365 días (reglas de funding de Binance)
---
**¿Qué es la tasa de funding?** Es un pequeño pago que los traders de un [contrato perpetuo]({lang}/blog/futures-and-perpetual-contracts/) se hacen entre sí cada pocas horas. Cuando es **positiva**, quienes apuestan a que sube (**largos**) pagan a quienes apuestan a que baja (**cortos**); cuando es **negativa**, los cortos pagan a los largos. El exchange la usa para mantener el precio del perpetuo cerca del precio real (spot).

> **Puntos clave**
> - El funding se cobra sobre **toda la posición**, no sobre tu depósito: con [apalancamiento]({lang}/blog/leverage-explained/) puede comerse tu margen rápido.
> - Solo pagas o cobras si tienes la posición abierta en el momento exacto del funding.
> - Una tasa de funding muy alta significa que un lado está saturado: es una advertencia, no una señal para operar.

## Por qué existe el funding

Un contrato de futuros normal tiene fecha de vencimiento, así que ese día su precio tiene que coincidir con el real. Un perpetuo nunca vence, por lo que necesita otro «imán». Ese imán es el funding:

- Demasiados compradores → el perpetuo cotiza **por encima** del spot → el funding se vuelve positivo → los largos pagan a los cortos → mantener un largo sale más caro y el precio vuelve a bajar.
- Demasiados vendedores → el perpetuo cotiza **por debajo** del spot → el funding se vuelve negativo → los cortos pagan a los largos.

## Cómo funcionan los números

En los futuros de Binance, el funding se paga por defecto cada **8 horas** (00:00, 08:00 y 16:00 UTC). La tasa tiene dos partes: una **parte de interés** fija del 0,03% al día (0,01% cada 8 horas) y una **prima**: cuánto se aleja el precio del perpetuo del precio índice. Con el mercado tranquilo, la tasa suele quedarse exactamente en el 0,01%. Binance puede acortar el intervalo a 1 hora cuando la tasa llega a su límite. En Hyperliquid, el funding se paga **cada hora**.

La fórmula que de verdad necesitas es sencilla:

**Pago de funding = tamaño de la posición × tasa de funding**

El exchange no cobra comisión por el funding: el dinero pasa de un grupo de traders al otro.

## Paso a paso: revisar el funding antes de abrir una operación

1. **Paso 1 — Busca la línea del funding** en la pantalla del perpetuo, cerca del precio: por ejemplo «Funding / Countdown 0.0100% 03:12:45». La cuenta atrás indica el tiempo hasta el próximo pago.
2. **Paso 2 — Lee el signo.** Más = pagan los largos. Menos = pagan los cortos. Si piensas abrir un largo y el funding es +, el que paga eres tú.
3. **Paso 3 — Revisa el intervalo.** ¿8 horas, 4 horas o 1 hora? Muchas apps lo muestran en «Detalles del contrato». Un 0,01% por hora es ocho veces más que un 0,01% cada 8 horas.
4. **Paso 4 — Haz las cuentas de tu plan.** Tamaño de la posición × tasa × número de pagos mientras la mantengas. Compara el resultado con tu margen, no con la posición.
5. **Paso 5 — Mira el historial.** La mayoría de los exchanges muestran un gráfico con el historial del funding. Si el funding se ha disparado muy por encima de lo normal, el mercado está saturado de un lado y son más probables los movimientos bruscos en contra de ese lado (y las liquidaciones).

## Un ejemplo con números

Abres un **largo** en el perpetuo de BTC por valor de **10.000 $** con **1.000 $** de margen (10x). Números redondos para las cuentas.

| Tasa de funding (cada 8 horas) | Por pago | Al día (3 pagos) | 30 días | Parte de tu margen de 1.000 $ |
|---|---|---|---|---|
| +0,01% (mercado tranquilo) | 1 $ | 3 $ | 90 $ | **9%** |
| +0,05% (mercado eufórico) | 5 $ | 15 $ | 450 $ | **45%** |
| −0,01% (pagan los cortos) | +1 $ para ti | +3 $ | +90 $ | +9% |

Incluso con el mercado tranquilo, un largo a 10x mantenido un mes cuesta cerca del 9% de tu depósito solo en funding, antes de las comisiones de trading y antes de que el precio se mueva. En un año, un 0,01% cada 8 horas suma el 10,95% de toda la posición.

Bitcoin ahora mismo: {{price:btc}}. ¿Qué hacen los grandes traders con los perpetuos? Las posiciones largas y cortas de las ballenas en BTC, en directo: [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Cuidado**
> - **Olvidar el multiplicador.** Un 0,01% parece poco, pero se cobra sobre toda la posición. Con apalancamiento 10x es un 0,1% de tu dinero en cada pago.
> - **«Farmear» funding negativo a ciegas.** Cobrar funding en un corto no sirve de nada si el precio salta un 10% en tu contra. El riesgo de precio es mucho mayor que el pago.
> - **Tomar un funding alto como señal de trading.** Indica saturación, no dirección. Un mercado saturado puede seguir así más tiempo del que aguanta tu margen. Calcula el tamaño de cada operación con [la regla del 1%]({lang}/blog/position-size-and-the-1-percent-rule/) y pon un [stop-loss]({lang}/blog/stop-loss-and-take-profit/).

La mayoría de los traders minoristas pierde dinero con productos apalancados: el regulador europeo ESMA constató que entre el 74% y el 89% de las cuentas minoristas de CFD perdían dinero cuando restringió esos productos en 2018. El funding es un coste más encima de eso.

## Qué significa si compras de forma periódica

Si compras una moneda en el mercado spot un poco cada mes, nunca pagas funding: no hay contrato, ni vencimiento, ni liquidación. El funding solo es un coste para quien opera con perpetuos. Aun así, si quieres entender el ánimo del mercado, vale la pena mirarlo, solo como información.

Sigue en WhatIfStack: mira si las ballenas están sobre todo en largo o en corto en el [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/), lee la [sección de Trading]({lang}/trading/), compara [exchanges]({lang}/exchanges/), consulta [Bitcoin]({lang}/btc/) y encuentra todas las lecciones en la [página Aprender]({lang}/learn/).

## Fuentes

- [Binance: Introduction to Binance Futures funding rates](https://www.binance.com/en/support/faq/360033525031)
- [Documentación de Hyperliquid: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [CFTC: Crypto asset perpetual contracts — one-pager](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [ESMA: medidas de intervención sobre CFD y opciones binarias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*No es asesoramiento de inversión.*
