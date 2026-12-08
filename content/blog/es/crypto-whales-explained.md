---
title: "Quiénes son las ballenas cripto y cómo seguirlas en Hyperliquid: paso a paso"
description: Una ballena es un inversor o trader tan grande que mueve el precio. Quiénes son, por qué sus apuestas se ven en Hyperliquid, 4 pasos para leerlas y 3 trampas.
date: 2026-12-08T15:20:00Z
category: learn
track: trading
step: 15
assets: btc, eth, hype
stat: 4 M$
stat_label: lo que perdió la bóveda HLP de la propia Hyperliquid el 12 de marzo de 2025 al tener que quedarse con el largo en ETH de una sola ballena, de unos 300 millones de dólares (The Block)
---
**¿Quiénes son las ballenas?** En cripto, una «ballena» es una cartera o un trader tan grande que sus compras o ventas pueden mover el precio. En la mayoría de los exchanges no ves sus apuestas, pero en Hyperliquid —un exchange que funciona sobre su propia blockchain pública— cada posición abierta es visible, así que cualquiera puede ver qué tienen los mayores traders. Es un contexto interesante, no una señal para copiar: las ballenas también pierden, a veces de forma espectacular.

> **Puntos clave**
> - «Ballena» no tiene una definición oficial única: analistas como Glassnode llaman ballenas a quienes tienen unos 1.000 BTC o más; en una pantalla de trading son traders con posiciones de muchos millones de dólares.
> - En Hyperliquid puedes ver la moneda de cada gran trader, el lado (largo o corto), el tamaño, el apalancamiento y el precio de liquidación, gratis y casi en tiempo real.
> - Ser grande no significa acertar: en mayo de 2025 una famosa ballena de Hyperliquid perdió más de 100 millones de dólares en un solo largo apalancado en Bitcoin (The Block).

## Quiénes son las ballenas

No todas las ballenas son alguien con mucha suerte. Las grandes carteras suelen pertenecer a:

- **Primeros inversores**: gente que compró bitcoin u otras monedas hace años, muy barato.
- **Empresas y fondos**: Glassnode señala que sus grupos de «ballenas» incluyen también fondos y tenedores corporativos como Strategy (antes MicroStrategy).
- **Exchanges y creadores de mercado** (market makers, empresas a las que se paga por ofrecer siempre precios de compra y de venta): guardan grandes cantidades para sus clientes y para operar.
- **Grandes traders**: personas o empresas que hacen grandes apuestas apalancadas con futuros; son las que ves en Hyperliquid.

Por qué importan: una gran orden de venta puede empujar el precio a la baja para todos, y una gran posición apalancada que se [liquida]({lang}/blog/liquidation-explained/) (se cierra a la fuerza cuando se acaba el margen) puede desatar una cadena de ventas o compras forzadas.

## Cómo seguirlas: 4 pasos

**Paso 1 — Abre el rastreador.** Entra en nuestro [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/). No hace falta registrarse: los datos salen de la API pública y gratuita de Hyperliquid y se actualizan cada par de minutos.

**Paso 2 — Lee el equilibrio entre largos y cortos.** Arriba ves qué parte del dinero de las ballenas seguidas apuesta a que sube ([largo]({lang}/blog/long-and-short-explained/)) y qué parte a que baja (corto) en cada moneda. Mira siempre el número de posiciones junto a los dólares: «400 M$ en largo · 3» son tres traders, no una multitud.

**Paso 3 — Lee una gran posición.** En «Mayores posiciones abiertas» fíjate en cuatro columnas: tamaño (incluido el dinero prestado), [apalancamiento]({lang}/blog/leverage-explained/), precio de liquidación y «hasta la liquidación» (cuánto tiene que moverse el precio en su contra para que les cierren a la fuerza). Una posición a 40x que está a un 2 % de la liquidación vive al límite.

**Paso 4 — Lee «Movimientos de ballenas» y para.** Este feed muestra nuevas grandes posiciones, grandes cierres y liquidaciones estimadas. Tómalo en cuenta y vuelve al gráfico de precio de la moneda —por ejemplo, [Bitcoin]({lang}/btc/)—, donde el mismo cuadro de ballenas está junto al gráfico. No abras una operación solo porque lo hizo una ballena.

Este es el cuadro en vivo de Bitcoin:

{{whales:BTC}}

¿Qué hacen los mayores traders? Posiciones largas y cortas de las ballenas en BTC, en vivo: [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/). Cada columna se explica en detalle en [la guía del rastreador de ballenas]({lang}/blog/hyperliquid-whale-tracker-explained/).

## Un ejemplo con números: dos ballenas que perdieron

**12 de marzo de 2025.** Un trader depositó unos 15 millones de dólares y montó un largo en Ether que llegó a unos 160.000 ETH, alrededor de 307 millones de dólares. Cuando el precio se movió en su contra, la posición era demasiado grande para que el mercado la absorbiera, así que la bóveda comunitaria de Hyperliquid (HLP) se quedó con ella y perdió unos 4 millones, mientras el trader retiraba unos 1,8 millones de beneficio (The Block). Después, Hyperliquid bajó el apalancamiento máximo a 40x en BTC y 25x en ETH.

**30 de mayo de 2025.** El trader James Wynn había montado un largo en Bitcoin de unos 1.250 millones de dólares con apalancamiento 40x. Una caída del precio provocó liquidaciones parciales y acabó perdiendo más de 100 millones de dólares (The Block).

La lección para un principiante: las ballenas manejan dinero, apalancamiento y niveles de riesgo que no ves por completo. Seguirlas significa asumir su riesgo sin su información ni su plan de salida.

> **⚠️ Cuidado**
> - **Copiar las operaciones de una ballena.** Un corto de una ballena en Hyperliquid puede ser una cobertura (protección) de monedas que tiene en otro sitio. Ves solo una parte de su cartera, y con unos minutos de retraso.
> - **Canales y bots de «señales de ballenas».** Los grupos de pago que prometen beneficios garantizados por «seguir al dinero inteligente» son una estafa habitual. Los datos reales de ballenas son gratuitos y públicos.
> - **Usar mucho apalancamiento porque lo usan las ballenas.** La mayoría de los traders minoristas que usan apalancamiento pierden dinero: en los datos que revisó ESMA en 2018, entre el 74 % y el 89 % de las cuentas minoristas de CFD perdían dinero. Empieza sin apalancamiento, o no lo uses nunca.

## Qué significa si compras de forma periódica

Si compras un poco cada mes, las ballenas son algo para observar, no para seguir. Sus apuestas cambian cada hora; las compras periódicas funcionan precisamente porque ignoran esa hora. Quien metió 10 $ al día en Bitcoin durante 5 años invirtió {{dcainv:5}} y hoy tiene {{dca:btc:5}} ({{dcaroi:btc:5}}), sin nada de apalancamiento, aunque bitcoin ya ha caído más de un 70 % desde un máximo y puede volver a hacerlo.

Sigue en WhatIfStack: abre la [sección Trading]({lang}/trading/) para ver ballenas, tiburones y delfines lado a lado, sigue el [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/), consulta [Ethereum]({lang}/eth/) y [HYPE]({lang}/hype/) y encuentra todas las lecciones en la [página Aprender]({lang}/learn/).

## Fuentes

- [Glassnode: la guía definitiva de las ballenas de Bitcoin (septiembre de 2023)](https://research.glassnode.com/content/the-ultimate-guide-to-bitcoin-whales-2/)
- [The Block: HYPE cae tras una pérdida de 4 millones en la bóveda HLP por la liquidación de una ballena (12 de marzo de 2025)](https://www.theblock.co/news/markets/2025-03-12-hype-drop-hlp-vault-loss-hyperliquid-whale-liquidation-345866)
- [The Block: James Wynn sufre una pérdida de más de 100 millones (30 de mayo de 2025)](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [Hyperliquid Docs: info endpoint (perpetuals)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals)
- [ESMA: ESMA acuerda prohibir las opciones binarias y restringir los CFD para proteger a los inversores minoristas (marzo de 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*No es asesoramiento de inversión.*
