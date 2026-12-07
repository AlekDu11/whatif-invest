---
title: "Liquidación: cómo ocurre y cómo calcular tu precio de liquidación"
description: La liquidación es cuando el exchange cierra tu operación apalancada porque tu margen casi se ha agotado. La fórmula, un ejemplo y los 3 errores más caros.
date: 2026-12-07T14:20:00Z
category: learn
track: trading
step: 13
assets: btc, eth, hype
stat: 19.000 M$
stat_label: en posiciones cripto apalancadas cerradas a la fuerza el 10 y 11 de octubre de 2025, en más de 1,6 millones de cuentas: la mayor liquidación registrada (datos de CoinGlass vía CoinGecko)
---
**¿Qué es una liquidación?** Cuando operas con [apalancamiento]({lang}/blog/leverage-explained/), el exchange te presta la mayor parte de la posición. Si el precio va en tu contra y tu propio dinero (el **margen**) cae hasta un mínimo pequeño, el exchange cierra tu posición a la fuerza. Ese cierre forzoso es una **liquidación**, y el dinero que pusiste en esa operación normalmente se pierde.

> **Puntos clave**
> - Tu precio de liquidación queda fijado en el momento en que abres la operación: revísalo antes de pulsar «Comprar» o «Vender».
> - Cuanto mayor es el apalancamiento, más cerca está: a 10x, una caída de cerca del 9% puede borrar un largo.
> - Un [stop-loss]({lang}/blog/stop-loss-and-take-profit/) te saca antes y en tus condiciones; la liquidación te saca en el peor momento.

## Cómo funciona la liquidación

Dos palabras que debes conocer:

- **Margen inicial**: el dinero que pones para abrir la operación. A 10x, 1.000 $ abren una posición de 10.000 $.
- **Margen de mantenimiento**: el pequeño mínimo que el exchange te exige mantener mientras la operación está abierta. En Hyperliquid es la mitad del margen inicial al apalancamiento máximo de la moneda: un 1,25% para monedas con apalancamiento máximo de 40x. En Binance es una tasa que crece con el tamaño de la posición.

Cuando las pérdidas reducen tu margen hasta el nivel de mantenimiento, el exchange interviene. Usa el **precio de marca** (un precio justo calculado a partir de varios exchanges), no el de la última operación, así que una operación rara no debería liquidarte. Binance cobra una comisión de liquidación sobre el importe liquidado; Hyperliquid dice que no cobra ninguna.

## La fórmula (margen aislado)

Para una posición con margen **aislado** (solo está en riesgo el margen de esta operación), el precio de liquidación es aproximadamente:

- **Largo:** precio de entrada × (1 − 1/apalancamiento) ÷ (1 − tasa de margen de mantenimiento)
- **Corto:** precio de entrada × (1 + 1/apalancamiento) ÷ (1 + tasa de margen de mantenimiento)

Las comisiones y los [pagos de funding]({lang}/blog/funding-rate-explained/) lo van acercando poco a poco al precio. Con margen **cruzado**, el exchange usa todo el saldo de tu cuenta como respaldo: el precio de liquidación queda más lejos, pero puedes perder todo lo que hay en la cuenta, no solo el margen de una operación.

## Paso a paso: encontrar y proteger tu precio de liquidación

1. **Paso 1 — Elige margen aislado** en la ventana de la orden (un interruptor «Cross / Isolated» junto al ajuste del apalancamiento). Como principiante, quieres que el riesgo de cada operación esté limitado.
2. **Paso 2 — Pon un apalancamiento bajo.** Empieza con 2–3x, no con el máximo que permite el control deslizante.
3. **Paso 3 — Lee el «Est. liquidation price»** (precio de liquidación estimado) en la ventana de la orden antes de confirmar. Todos los grandes exchanges lo muestran.
4. **Paso 4 — Compáralo con las oscilaciones normales del precio.** Si la moneda se mueve a menudo un 5% en un día y tu liquidación está a un 4%, la operación puede morir en un día cualquiera.
5. **Paso 5 — Pon un stop-loss mucho antes.** Tu stop debe saltar mucho antes que la liquidación. Calcula el tamaño de la operación con [la regla del 1%]({lang}/blog/position-size-and-the-1-percent-rule/).
6. **Paso 6 — Vigila el ratio de margen** después de abrir. Binance aconseja mantenerlo por debajo del 80%; al 100% empieza la liquidación. Añadir margen aleja el precio de liquidación; ampliar una operación que va perdiendo normalmente lo acerca.

## Un ejemplo con números

Números redondos para las cuentas. Abres un **largo** en BTC a **100.000 $**, con margen aislado y margen de mantenimiento del **1,25%**:

| Apalancamiento | Tu margen para una posición de 10.000 $ | Precio de liquidación | Caída que te liquida |
|---|---|---|---|
| 2x | 5.000 $ | 50.633 $ | −49,4% |
| 5x | 2.000 $ | 81.013 $ | −19,0% |
| 10x | 1.000 $ | 91.139 $ | −8,9% |
| 20x | 500 $ | 96.203 $ | −3,8% |
| 40x | 250 $ | 98.734 $ | −1,3% |

Ahora, historia real: el **10 de octubre de 2025**, Bitcoin cayó de un máximo de 122.574 $ a 104.782 $ al día siguiente, alrededor de un 14,5%. En esos dos días se liquidaron más de **19.000 millones de $** en posiciones apalancadas en todo el mercado, de más de 1,6 millones de cuentas (datos de CoinGlass publicados por CoinGecko). Quien estaba en largo a 10x o más cerca del máximo quedó fuera, aunque Bitcoin seguía por encima de 100.000 $.

Bitcoin ahora mismo: {{price:btc}}. ¿Dónde están los precios de liquidación de los grandes traders? Las posiciones largas y cortas de las ballenas en BTC, en directo: [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Cuidado**
> - **Usar margen cruzado sin entenderlo.** Una mala operación puede vaciar todo el saldo de tu cuenta, no solo el margen de esa operación.
> - **«Añadir margen para salvarla».** Recargar una y otra vez una operación perdedora convierte una pérdida pequeña en una grande. Decide tu salida antes de entrar.
> - **Mucho apalancamiento en un mercado rápido.** Las cascadas de liquidaciones (ventas forzosas que provocan más ventas forzosas) mueven el precio en minutos, más rápido de lo que puedes reaccionar.

La mayoría de los traders minoristas pierde dinero con productos apalancados: cuando el regulador europeo ESMA restringió los CFD en 2018, constató que entre el 74% y el 89% de las cuentas minoristas de CFD perdían dinero. La liquidación es la vía por la que se producen muchas de esas pérdidas.

## Qué significa si compras de forma periódica

Si compras monedas o ETF poco a poco y sin apalancamiento, **no hay precio de liquidación**. Una caída del 30% duele, pero nadie puede vender a la fuerza lo que es tuyo: puedes esperar a que se recupere o seguir comprando. Esa es la mayor diferencia práctica entre invertir y operar con apalancamiento.

Sigue en WhatIfStack: mira qué ballenas están cerca de la liquidación en el [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/), lee la [sección de Trading]({lang}/trading/), consulta [Bitcoin]({lang}/btc/) y [Ethereum]({lang}/eth/), compara [exchanges]({lang}/exchanges/) y encuentra todas las lecciones en la [página Aprender]({lang}/learn/).

## Fuentes

- [Documentación de Hyperliquid: Liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- [Binance: Futures liquidation protocols](https://www.binance.com/en-AE/support/faq/360033525271)
- [CoinGecko: The 10 October crypto crash explained](https://www.coingecko.com/learn/october-10-crypto-crash-explained)
- [ESMA: medidas de intervención sobre CFD y opciones binarias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*No es asesoramiento de inversión.*
