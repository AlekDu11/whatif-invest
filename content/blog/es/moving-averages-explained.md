---
title: "Medias móviles (MA 50 y MA 200) explicadas sin jerga"
description: La media móvil es el precio medio de los últimos N días como línea. MA 50/200 en 4 pasos, cruce dorado y de la muerte, un ejemplo real y 3 errores.
date: 2026-12-04T03:50:00Z
category: learn
track: trading
step: 6
assets: btc, spy
stat: 14 de abril de 2025
stat_label: «cruce de la muerte» del S&P 500; a finales de junio de 2025 el índice volvía a estar en récord
---
**¿Qué es una media móvil?** Es el precio medio de cierre de los últimos N días (por ejemplo, 50 o 200), recalculado cada día y dibujado como una línea suave sobre el gráfico. Oculta el ruido diario para que veas la dirección de la tendencia, pero como se construye con precios pasados, siempre reacciona tarde.

> **Puntos clave**
> - **MA 50** = media de los últimos 50 cierres diarios (la tendencia corta). **MA 200** = media de los últimos 200 (la tendencia larga).
> - Un precio **por encima** de una MA 200 que sube suele llamarse tendencia alcista; **por debajo** de una que baja, tendencia bajista.
> - El **cruce dorado** (la MA 50 cruza por encima de la MA 200) y el **cruce de la muerte** (cruza por debajo) son señales famosas, pero llegan tarde y fallan a menudo. No son órdenes de compra ni de venta.

## Cómo funciona, en un minuto

Toma los últimos 5 precios de cierre: 10, 11, 12, 11, 13. Súmalos (57) y divide entre 5: la media de 5 días es 11,4. Mañana quitas el precio más antiguo, añades el nuevo y vuelves a calcular: la media se «mueve». Un punto por día y tienes una línea.

Eso es una **media móvil simple (SMA)**. También existe la **media móvil exponencial (EMA)**, que da más peso a los días recientes y por eso gira un poco antes. Fidelity describe las dos y señala que la de 50 días sigue más de cerca los movimientos recientes, mientras que la de 200 suaviza la tendencia de largo plazo.

## Paso a paso: añade la MA 50 y la MA 200 a un gráfico

1. **Paso 1 — Abre un gráfico,** por ejemplo el de [Bitcoin]({lang}/btc/) o el del fondo del S&P 500 [SPY]({lang}/spy/), y elige el marco temporal **diario** («1D»).
2. **Paso 2 — Pulsa «Indicadores»** (Indicators) arriba en el gráfico de TradingView, escribe «Moving Average» y elige «Moving Average» (simple). Hazlo dos veces.
3. **Paso 3 — Ajusta la longitud.** Pulsa el engranaje junto al nombre de cada línea: pon una en **50** y la otra en **200**. Dales colores distintos.
4. **Paso 4 — Lee tres cosas:**
   - ¿El precio está **por encima o por debajo** de la MA 200?
   - ¿La MA 200 **apunta hacia arriba, está plana o baja**?
   - ¿Dónde están las líneas **una respecto a la otra**? La MA 50 por encima de la MA 200 suele indicar que la tendencia reciente es más fuerte que la larga.
5. **Paso 5 — Trata las líneas como zonas, no como muros.** El precio a menudo se detiene cerca de una media importante (puede funcionar como [soporte o resistencia]({lang}/blog/support-and-resistance/)), pero también la atraviesa sin más.

## Un ejemplo real: el S&P 500 en 2025

A principios de abril de 2025 la bolsa estadounidense cayó con fuerza tras el anuncio de nuevos aranceles. El **14 de abril de 2025** la media de 50 días del S&P 500 cruzó por debajo de la de 200 días: un «cruce de la muerte». Quien vendió con esa señal vendió cuando ya había pasado la mayor parte de la caída: a finales de junio de 2025 el índice volvía a estar en máximos históricos, con la línea de 50 días a punto de volver a cruzar por encima de la de 200.

La historia funciona en los dos sentidos. También hubo cruces de la muerte antes de los mercados bajistas de 2000 y 2007–2008, y en marzo de 2022 uno tardó unos 11 meses en convertirse de nuevo en cruce dorado. Un solo cruce te dice lo que *ya ha pasado* con la tendencia, no lo que *va a pasar*.

Precio de Bitcoin ahora: {{price:btc}}. Añade las dos líneas a su gráfico y mira dónde están hoy.

¿Qué hacen ahora los mayores traders con BTC? Posiciones largas y cortas de las ballenas, en directo: [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/).

{{whales:BTC}}

> **⚠️ Cuidado**
> - **Operar cada cruce.** En un mercado lateral el precio cruza las medias una y otra vez, y cada vez es una pequeña pérdida más comisiones. Las medias móviles funcionan mejor en tendencias claras; en mercados sin dirección dan muchas señales falsas.
> - **Olvidar que van con retraso.** Una línea de 200 días reacciona a cosas que pasaron hace meses. Cuando gira, buena parte del movimiento suele haber terminado.
> - **Usar apalancamiento porque «la tendencia es alcista».** El dinero prestado convierte un retroceso normal hacia la media en una liquidación. El regulador europeo ESMA comprobó que entre el 74 % y el 89 % de las cuentas minoristas de CFD perdían dinero, la mayoría con apalancamiento.

## Qué significa si compras de forma periódica

Si inviertes una cantidad fija cada mes, no necesitas los cruces para nada. Aun así, la MA 200 sirve como comprobación tranquila: un precio muy por encima significa que compras tras una fuerte subida; un precio por debajo, que compras en una etapa floja, lo que para un comprador periódico a largo plazo solo significa más unidades por el mismo dinero. Sigue tu plan.

Lo siguiente en WhatIfStack: explora la [sección de trading]({lang}/trading/), sigue las posiciones en directo en el [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/), añade activos a tu [lista de seguimiento]({lang}/me/) y encuentra todas las lecciones en la página [Aprender]({lang}/learn/).

## Fuentes

- [Fidelity: How to use moving averages](https://www.fidelity.com/viewpoints/active-investor/moving-averages)
- [Nasdaq / MarketBeat: cruces de la muerte en el S&P 500 y el Nasdaq-100 (abril de 2025)](https://www.nasdaq.com/articles/sp-500-and-nasdaq-100-flashed-death-crosses-should-you-worry)
- [ESMA: medidas sobre CFD y opciones binarias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*No es asesoramiento de inversión.*
