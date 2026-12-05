---
title: "Tamaño de posición y la regla del 1%: cuánto arriesgar por operación"
description: La regla del 1%: si una operación sale mal, pierdes como mucho el 1% de tu cuenta. Cómo calcular el tamaño de posición en 5 pasos, un ejemplo y 3 errores.
date: 2026-12-05T03:50:00Z
category: learn
track: trading
step: 8
assets: btc, spy
stat: −9.6%
stat_label: cuenta tras 10 operaciones perdedoras seguidas arriesgando un 1% en cada una; con un 10% por operación sería −65%
---
**¿Cuánto arriesgar en cada operación?** Muchas guías de trading usan la **regla del 1%**: si la operación sale mal y salta tu stop-loss, no pierdes más del 1% de toda tu cuenta de trading. El **tamaño de la posición** (cuánto compras) se calcula a partir de ese límite, no de lo seguro que te sientas.

> **Lo esencial**
> - **Riesgo ≠ tamaño de posición.** El riesgo es lo que pierdes si salta el stop-loss; la posición puede ser mucho mayor que el 1% de la cuenta.
> - **Fórmula:** tamaño de posición = (cuenta × 1%) ÷ (precio de entrada − precio del stop).
> - Arriesgar poco por operación te deja sobrevivir a una racha mala: 10 pérdidas seguidas al 1% cuestan cerca del 9,6% de la cuenta; al 10%, cerca del 65%.

Primero, con honestidad: la mayoría de quienes hacen trading pierden dinero. El regulador europeo ESMA comprobó que entre el 74% y el 89% de las cuentas minoristas de CFD (apuestas apalancadas sobre precios) perdían dinero. La regla del 1% no te hace rentable: solo evita que una mala idea te deje sin cuenta.

## La idea en un minuto

Un **stop-loss** (una orden que vende automáticamente si el precio cae al nivel que eliges) marca dónde admites que te equivocaste. La **distancia** entre tu precio de compra y el stop te dice cuánto pierdes por moneda o acción. Divide el dinero que aceptas perder entre esa distancia y obtienes cuántas monedas o acciones comprar.

Stop amplio → posición más pequeña. Stop ajustado → posición más grande. El dinero en riesgo es el mismo.

## Paso a paso: calcula tu tamaño de posición

1. **Paso 1 — Anota el tamaño de tu cuenta de trading.** Solo el dinero reservado para operar, no tus ahorros. Ejemplo: **2.000 $**.
2. **Paso 2 — Elige tu riesgo por operación.** El 1% es lo habitual; quien empieza suele usar el 0,5%. El 1% de 2.000 $ = **20 $**. Es lo máximo que aceptas perder en esta operación.
3. **Paso 3 — Fija el stop-loss antes de comprar.** Ponlo donde tu idea quede claramente invalidada, por ejemplo justo debajo de un [soporte]({lang}/blog/support-and-resistance/) del gráfico, no en un número redondo al azar.
4. **Paso 4 — Mide la distancia** entre el precio de entrada y el stop, por moneda o por acción.
5. **Paso 5 — Divide:** dinero en riesgo ÷ distancia = cuántas unidades comprar. Después coloca la orden **y el stop-loss a la vez**, y recalcula el 1% cada vez que tu cuenta crezca o baje.

## Un ejemplo con números

Tienes 2.000 $ y quieres comprar una moneda que cotiza a **50 $**. Tu stop va en **46 $**, por debajo de un nivel donde el precio rebotó dos veces.

| | Importe |
|---|---|
| Riesgo por operación (1% de 2.000 $) | 20 $ |
| Distancia al stop (50 $ − 46 $) | 4 $ por moneda |
| Tamaño de posición (20 $ ÷ 4 $) | **5 monedas** |
| Dinero usado (5 × 50 $) | 250 $ (12,5% de la cuenta) |

Si el precio cae a 46 $, pierdes 5 × 4 $ = 20 $: justo el 1% (más una pequeña comisión). Quien metiera **los 2.000 $** en la misma operación con el mismo stop perdería 160 $, un 8%, en una sola idea.

Ahora, la racha perdedora. Incluso los buenos traders pueden perder 10 veces seguidas:

| Riesgo por operación | Tras 10 pérdidas seguidas | Ganancia necesaria solo para volver |
|---|---|---|
| 1% | 0,99¹⁰ ≈ 90,4% restante (−9,6%) | cerca de +10,6% |
| 10% | 0,9¹⁰ ≈ 34,9% restante (−65%) | cerca de +187% |

Ese es el sentido de la regla: cuanto más profunda la pérdida, más cuesta recuperarla.

El **apalancamiento** (operar con dinero prestado) no cambia las cuentas del riesgo: con 10× la misma posición de 5 monedas solo necesita 25 $ propios, pero si salta el stop sigues perdiendo 20 $. El peligro es que, con demasiado apalancamiento, el exchange puede cerrar (liquidar) tu posición **antes** de tu stop. Mira cómo les pasa a traders reales en el [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/).

> **⚠️ Cuidado**
> - **Decidir el tamaño por intuición.** «Estoy muy seguro, voy fuerte» es justo como una operación borra meses de trabajo. La distancia al stop decide el tamaño, no tu confianza.
> - **Alejar el stop** cuando el precio se acerca. Tu 1% se convierte en silencio en un 3% o un 5%. Decide el stop antes de comprar y no lo toques.
> - **Creer que el stop siempre se ejecuta a tu precio.** La web para inversores del regulador de EE. UU. advierte que una orden stop se convierte en orden a mercado: en una caída rápida o un hueco de apertura pueden venderte bastante por debajo del stop. Deja margen para eso.

## Qué significa si compras de forma periódica

Si simplemente compras un poco cada mes y mantienes, por ejemplo un amplio [fondo del S&P 500]({lang}/spy/) o [bitcoin]({lang}/btc/), estás invirtiendo, no haciendo trading: no hay stop-loss ni fórmula de tamaño, y tu «control del riesgo» es comprar solo lo que puedas dejar quieto durante años. La regla del 1% es para el bote aparte que usas en operaciones a corto plazo. Mantén separados los dos.

Sigue en WhatIfStack: mira cómo los grandes traders dimensionan y pierden posiciones en el [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/), lee la [sección de Trading]({lang}/trading/), sigue tus posiciones en [tu cartera]({lang}/me/) y encuentra todas las lecciones en la [página Aprender]({lang}/learn/).

## Fuentes

- [ESMA: medidas de intervención sobre CFD y opciones binarias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Investor.gov (SEC): Investor bulletin — stop, stop-limit and trailing stop orders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [FINRA: Frequent intraday trading — understanding the basics](https://www.finra.org/investors/insights/frequent-intraday-trading)

*No es asesoramiento de inversión.*
