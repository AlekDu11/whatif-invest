---
title: "Cómo leer un gráfico de velas: una vela y luego el gráfico entero"
description: Una vela muestra 4 precios: apertura, máximo, mínimo y cierre. Cómo leer el cuerpo y las mechas, elegir el marco temporal y 3 errores de principiante.
date: 2026-12-03T15:25:00Z
category: learn
track: trading
step: 4
assets: btc, spy
stat: 4
stat_label: precios en cada vela: apertura, máximo, mínimo y cierre
---
**¿Cómo se lee un gráfico de velas?** Cada «vela» muestra lo que hizo el precio en un periodo, por ejemplo un día: dónde empezó (apertura), su punto más alto y más bajo (máximo, mínimo) y dónde terminó (cierre). Verde significa que cerró por encima de la apertura; rojo, por debajo. Pon muchas velas en fila y verás la historia del mercado de un vistazo.

> **Puntos clave**
> - Una vela = 4 precios: apertura, máximo, mínimo y cierre. El **cuerpo** grueso va de la apertura al cierre; las **mechas** finas llegan al máximo y al mínimo.
> - El **marco temporal** decide qué es una vela: en «1D» es un día; en «1h», una hora. El mismo mercado puede parecer tranquilo en uno y loco en otro.
> - Las velas describen el pasado, no predicen el futuro. Los patrones con nombres llamativos no garantizan nada: la mayoría de los traders minoristas que operan en gráficos cortos pierde dinero.

## De dónde vienen las velas

Los gráficos de velas nacieron en el Japón del siglo XVIII, donde el comerciante de arroz Munehisa Homma estudió cómo el ánimo de los operadores movía el precio del arroz. El analista estadounidense Steve Nison llevó el método a Occidente con su libro de 1991 *Japanese Candlestick Charting Techniques*. Hoy casi todos los exchanges, brókeres y webs de gráficos —incluidos los [gráficos de TradingView en WhatIfStack]({lang}/btc/)— muestran velas por defecto.

## Una vela, pieza a pieza

- **Cuerpo (la parte gruesa):** del precio de apertura al de cierre.
- **Cuerpo verde (o blanco/hueco):** el cierre fue **mayor** que la apertura: el precio subió en ese periodo.
- **Cuerpo rojo (o negro/relleno):** el cierre fue **menor** que la apertura: el precio bajó.
- **Mecha superior (o sombra):** la línea fina hasta el precio **más alto**.
- **Mecha inferior:** la línea fina hasta el precio **más bajo**.

Los colores son un ajuste, no una ley. En China y Corea del Sur muchas apps muestran las subidas en rojo y las bajadas en verde o azul. Revisa siempre la leyenda.

## Un ejemplo (cifras ilustrativas)

Imagina una vela diaria de bitcoin:

- Apertura: 90.000 $ — el precio al empezar el día.
- Máximo: 93.000 $ — la punta de la mecha superior.
- Mínimo: 88.500 $ — el extremo de la mecha inferior.
- Cierre: 92.000 $ — el precio al acabar el día.

El cierre (92.000 $) está por encima de la apertura (90.000 $), así que la vela es **verde**. El cuerpo mide 2.000 $ (+2,2%). Durante el día el precio bajó 1.500 $ por debajo de la apertura y luego tocó 93.000 $, pero no se quedó arriba: cerró 1.000 $ más abajo. Todo el rango, del mínimo al máximo, fue de 4.500 $, cerca de un 5% en un día. Ese rango es una medida rápida de lo nervioso (volátil) que estuvo el mercado.

El precio real de bitcoin ahora es {{price:btc}}.

## Paso a paso: lee un gráfico real en 2 minutos

1. **Paso 1 — Abre la página de un activo,** por ejemplo [Bitcoin]({lang}/btc/) o el fondo del S&P 500 [SPY]({lang}/spy/), y baja hasta el gráfico.
2. **Paso 2 — Activa las velas** si ves una línea: en el gráfico de TradingView pulsa el botón de tipo de gráfico (el icono de vela) y elige «Velas».
3. **Paso 3 — Elige el marco temporal.** Empieza con «1D» (una vela = un día). «1W» (semana) muestra el panorama general; «1h» o «15m» muestran ruido que cambia cada minuto.
4. **Paso 4 — Pasa el cursor sobre una vela.** Arriba aparecen O, H, L, C (apertura, máximo, mínimo, cierre). Compáralos con la forma: cuerpo = de O a C, mechas = H y L.
5. **Paso 5 — Lee la fila, no una sola vela.** ¿Predominan las verdes o las rojas en las últimas semanas? ¿Los cuerpos se alargan (movimientos fuertes) o se acortan (el mercado se calma)? Las mechas largas indican que el precio fue lejos y volvió: compradores o vendedores lo empujaron de vuelta.
6. **Paso 6 — Mira las barras de volumen** bajo el gráfico: una vela grande con mucho volumen significa que operó mucha gente; con volumen mínimo, significa menos.

> **⚠️ Cuidado**
> - **Tomar los patrones como señales.** «Martillo», «doji» o «envolvente» describen una forma, no una promesa. Un estudio de 2006 en el *Journal of Banking & Finance* probó patrones de velas en grandes acciones de EE. UU. (1992–2002) y concluyó que no aportaban valor a los inversores.
> - **Operar en el gráfico de 1 minuto.** Los marcos cortos son sobre todo ruido, y cada operación cuesta comisiones y spread (mira la lección sobre el [libro de órdenes y el spread]({lang}/blog/order-book-and-spread/)). El regulador europeo ESMA halló que entre el 74% y el 89% de las cuentas minoristas perdía dinero con CFD.
> - **Olvidar el marco temporal.** Una «enorme vela roja» en el gráfico de 5 minutos puede ser un pequeño retroceso en el diario. Antes de reaccionar, comprueba qué marco estás mirando.

## Qué significa si compras de forma periódica

Si compras un poco cada mes, no necesitas leer cada vela. Un gráfico semanal o mensual basta para ver dónde está el precio respecto al último año, y una vela roja solo significa que tu próxima compra periódica obtendrá algo más por el mismo dinero. Las velas son una habilidad de lectura, no un motivo para operar más.

Sigue en WhatIfStack: mira qué hacen los mayores traders cripto en la [sección de trading]({lang}/trading/) y en el [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/) en directo, añade activos a tu [lista de seguimiento]({lang}/me/) y encuentra todas las lecciones en [Aprender]({lang}/learn/).

## Fuentes

- [CME Group Education: tipos de gráficos — velas, línea, barras](https://www.cmegroup.com/education/courses/technical-analysis/chart-types-candlestick-line-bar.html)
- [Britannica Money: gráficos y patrones de velas](https://britannica.com/money/candlestick-pattern-charts)
- [Marshall, Young & Rose (2006): Candlestick technical trading strategies — can they create value for investors? Journal of Banking & Finance 30(8)](https://ideas.repec.org/a/eee/jbfina/v30y2006i8p2303-2323.html)
- [ESMA: medidas de intervención sobre CFD y opciones binarias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*No es asesoramiento de inversión.*
