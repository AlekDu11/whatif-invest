---
title: "Cómo llevar un diario de trading: paso a paso, con plantilla gratis"
description: Un diario de trading muestra si tus operaciones ganan dinero de verdad después de comisiones. Qué apuntar, cómo calcular tasa de acierto y esperanza, y 3 errores.
date: 2026-12-09T15:10:00Z
category: learn
track: trading
step: 16
assets: btc, eth
stat: 97 %
stat_label: de los day traders brasileños de futuros que siguieron 300+ días perdieron dinero; solo el 0,4 % ganó más que un cajero de banco (Chague, De-Losso, Giovannetti, 2019)
---
**¿Qué es un diario de trading?** Una tabla sencilla donde apuntas cada operación: por qué la abriste, cuánto arriesgaste, cómo terminó y cuánto pagaste en comisiones. Tras 30–50 operaciones, los números muestran lo que la memoria esconde: si tienes una ventaja (edge, una ventaja real que gana dinero a lo largo de muchas operaciones) o si vas perdiendo poco a poco. Para la mayoría de principiantes la respuesta honesta será «todavía no», y el diario te lo dice antes de que te salga caro.

> **Puntos clave**
> - La mayoría de traders minoristas pierde: el regulador europeo ESMA vio que entre el 74 % y el 89 % de las cuentas minoristas de CFD perdían dinero, y un estudio sobre day traders en Brasil halló que perdía el 97 % de los que persistieron.
> - Un porcentaje de aciertos alto no significa nada por sí solo. Lo que importa es la esperanza (expectancy): el resultado medio por operación después de comisiones.
> - Escribe el plan *antes* de operar y el resultado *justo después*; nunca de memoria una semana más tarde.

## Paso a paso: monta tu diario

**Paso 1 — Crea una tabla.** Basta con una hoja de cálculo gratuita (Google Sheets, Excel, LibreOffice). Crea estas columnas:

| Columna | Qué escribir |
|---|---|
| Fecha y hora | Cuándo abriste la operación |
| Activo y dirección | Por ejemplo «BTC, largo» ([largo y corto]({lang}/blog/long-and-short-explained/)) |
| Motivo | Una frase: ¿por qué ahora? «Rebote en el soporte del mínimo diario» |
| Entrada, stop, objetivo | Tus precios planificados ([stop-loss y take-profit]({lang}/blog/stop-loss-and-take-profit/)) |
| Riesgo en $ | Lo que pierdes si salta el stop ([la regla del 1 %]({lang}/blog/position-size-and-the-1-percent-rule/)) |
| Apalancamiento | 1x si no usas ([el apalancamiento explicado]({lang}/blog/leverage-explained/)) |
| Estado de ánimo | Tranquilo / aburrido / FOMO / enfadado tras una pérdida |
| Salida y resultado en $ | Después de comisiones y funding |
| Resultado en R | Resultado ÷ riesgo. Perder todo el riesgo = −1R; ganar el doble del riesgo = +2R |
| Lección | ¿Seguiste tu plan? Sí o no |

**Paso 2 — Rellena la primera mitad antes de pulsar «Comprar».** Motivo, entrada, stop, objetivo y riesgo van *antes* de la orden. Si no puedes escribir un motivo claro, es señal de que debes saltarte la operación.

**Paso 3 — Rellena la segunda mitad nada más cerrar.** Usa el precio de salida real y las comisiones reales del historial de operaciones del exchange, no una cifra redondeada. Si puedes, añade una captura del gráfico.

**Paso 4 — Revisa cada 20–30 operaciones.** Calcula tres números: tasa de acierto (operaciones ganadoras ÷ todas), ganancia media y pérdida media en R, y esperanza (suma de R ÷ número de operaciones). Luego ordena por «Motivo» y «Estado de ánimo»: ¿qué tipos de operación pierden?, ¿operas peor después de una pérdida?

**Paso 5 — Cambia una sola cosa cada vez.** Si un tipo de operación pierde una y otra vez, elimínalo y reúne otras 30 operaciones. Si lo cambias todo a la vez, nunca sabrás qué funcionó.

## Un ejemplo con números: 60 % de aciertos y aun así perdiendo

Dos traders inventados, 10 operaciones cada uno, arriesgando 20 $ por operación (1R = 20 $):

- **Trader A** gana 4 operaciones a +2R y pierde 6 a −1R. Total = 8 − 6 = +2R, esperanza +0,2R por operación (+4 $). Unas comisiones de unos 0,1R por operación la reducen a +0,1R: positiva, pero justa.
- **Trader B** gana 6 operaciones a +0,8R y pierde 4 a −1,5R (porque aleja el stop «para darle espacio»). Total = 4,8 − 6 = −1,2R, esperanza −0,12R por operación, y las comisiones lo empeoran.

El trader B acierta más y *se siente* mejor, pero pierde dinero. Sin diario, B probablemente recordaría las seis ganadoras. Y 10 operaciones son demasiado pocas para demostrar nada; por eso la revisión llega después de varias decenas.

Puedes ver lo volátil que es el mercado en la [página de Bitcoin]({lang}/btc/) (precio en directo {{price:btc}}): cuanto mayores son las oscilaciones, más amplio debe ser un stop razonable y más pequeña la posición.

> **⚠️ Cuidado**
> - **Apuntar solo las operaciones buenas.** Si te saltas las dolorosas, el diario no sirve. Todas van dentro, también las impulsivas, que suelen ser las más caras.
> - **Olvidar comisiones, spread y funding.** Muchas operaciones pequeñas con una ganancia media diminuta pueden volverse negativas tras los costes. Usa las cifras del historial; mira [el libro de órdenes y el spread]({lang}/blog/order-book-and-spread/) y [la tasa de financiación]({lang}/blog/funding-rate-explained/).
> - **Sacar conclusiones tras 5 operaciones.** Tres aciertos seguidos son suerte, no habilidad. Mantén el riesgo pequeño hasta que una muestra grande diga otra cosa, y acéptalo si el diario dice que no tienes ventaja.

## Qué significa si compras de forma periódica

Si eres comprador a largo plazo y no trader, el diario también ayuda: apunta cada compra, el motivo y cómo te sentías al comprar o cuando quisiste vender. Enseguida verás si mantienes tu plan cuando el mercado cae. Para registrar compras no necesitas hoja de cálculo: añádelas a tu [cartera]({lang}/me/) gratuita y lee por qué [trading e inversión son juegos distintos]({lang}/blog/trading-vs-investing/).

Sigue en WhatIfStack: mira en qué apuestan los grandes traders en nuestro [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/) (como contexto, no como señales), vuelve a la sección de [Trading]({lang}/trading/) y encuentra todas las lecciones en la página [Aprender]({lang}/learn/).

## Fuentes

- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (74–89 % de las cuentas minoristas pierde dinero)](https://www.esma.europa.eu/node/84933)
- [Chague, De-Losso, Giovannetti (2019): Day trading for a living?](https://ideas.repec.org/p/fgv/eesptd/525.html)
- [Investor.gov (SEC): Day trading — your dollars at risk](https://www.investor.gov/introduction-investing/investing-basics/glossary/day-trading-your-dollars-at-risk)

*No es asesoramiento de inversión.*
