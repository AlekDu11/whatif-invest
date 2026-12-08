---
title: "Largo y corto: cómo se gana con las caídas y qué riesgos extra tiene"
description: Ir largo es ganar si el precio sube; ir corto es ganar si baja, pero la pérdida no tiene techo. Cómo funciona ponerse corto, un ejemplo y 3 trampas.
date: 2026-12-08T14:20:00Z
category: learn
track: trading
step: 14
assets: btc, eth, gme
stat: 53%
stat_label: lo que perdió el fondo de cobertura Melvin Capital en enero de 2021, golpeado por su apuesta en corto contra GameStop durante el short squeeze de los minoristas (Bloomberg)
---
**¿Qué significan «largo» y «corto»?** Ir **largo** (long) es lo normal: compras y ganas si el precio sube. Ir **corto** (short) es lo contrario: primero pides prestado y vendes, con la idea de recomprar más barato después; ganas si el precio baja. Parece simétrico, pero no lo es: en largo pierdes como mucho lo que pusiste, mientras que en corto puedes perder más de lo que pusiste, porque un precio puede seguir subiendo.

> **Puntos clave**
> - Largo = ganas si el precio sube, pérdida máxima = tu dinero. Corto = ganas si baja, y la pérdida no tiene límite superior.
> - Estar en corto cuesta algo más cada día: intereses o comisión de préstamo en acciones, [funding]({lang}/blog/funding-rate-explained/) en los perpetuos de cripto.
> - Un «short squeeze» (compradores que entran mientras los cortos se ven obligados a recomprar) puede disparar el precio, como mostró GameStop en enero de 2021.

## Cómo funciona un corto, paso a paso

**En acciones** (con una cuenta de margen en tu bróker):

1. **Paso 1 — Pedir prestado.** Tu bróker te presta acciones que tiene o que toma de otros clientes.
2. **Paso 2 — Vender.** Vendes las acciones prestadas al precio de hoy. El dinero queda en tu cuenta como garantía.
3. **Paso 3 — Esperar y pagar.** Mientras el corto está abierto pagas intereses por el préstamo y, si la empresa paga dividendo, tienes que pagárselo a quien te prestó las acciones (SEC).
4. **Paso 4 — Recomprar.** Más tarde compras el mismo número de acciones y las devuelves. Precio más bajo que al vender → ganancia. Más alto → pérdida.

**En cripto** normalmente no pides nada prestado tú mismo. Abres un corto en un [contrato perpetuo]({lang}/blog/futures-and-perpetual-contracts/): en la pantalla de trading elige el contrato (por ejemplo BTC-USDT perpetuo), fija el [apalancamiento]({lang}/blog/leverage-explained/), escribe el tamaño y pulsa **Sell / Short** en lugar de **Buy / Long**. Antes de pulsar, comprueba dos cosas: el **precio de liquidación** que muestra la ventana de la orden (ver [liquidación]({lang}/blog/liquidation-explained/)) y el funding actual.

## Un ejemplo con números

Cifras redondas, solo para las cuentas.

**Corto en acciones.** Vendes en corto 10 acciones a **60 $** (600 $).
- El precio baja a 40 $ → recompras por 400 $ → ganancia de **200 $** (antes de intereses y comisiones). Es el propio ejemplo de la SEC.
- El precio sube a 120 $ → recompras por 1.200 $ → pérdida de **600 $**, tanto como toda la posición. A 180 $ la pérdida es de 1.200 $, el doble de lo que cobraste. No hay techo.

**Corto en cripto con apalancamiento 5x.** Pones 1.000 $ de margen en un corto de BTC de 5.000 $.
- BTC baja un 10 % → unos **+500 $** (+50 % sobre tu margen).
- BTC sube un 10 % → unos **−500 $** (−50 %).
- BTC sube aproximadamente un 18–20 % → tu margen casi desaparece y el exchange **liquida** el corto. En cripto hay subidas fuertes en un solo día.

Compara: un largo normal sin apalancamiento de 1.000 $ puede perder como mucho 1.000 $, y solo si el precio llega a cero.

## El short squeeze: cuando se acumulan los cortos

Cuando muchos traders están en corto, cualquier subida obliga a algunos a recomprar para cortar pérdidas. Sus compras empujan el precio más arriba, lo que obliga a más cortos a recomprar: un círculo. En enero de 2021 las acciones de GameStop, muy vendidas en corto por fondos de cobertura, pasaron de menos de 20 $ a principios de mes a un máximo intradía de unos 483 $ el 28 de enero, cuando entraron en masa los inversores minoristas. Melvin Capital, uno de los vendedores en corto más conocidos, perdió cerca de un 53 % ese mes.

En cripto pasa lo mismo: cuando la mayoría de traders apalancados está en corto, una subida rápida puede desatar una ola de liquidaciones de cortos. Puedes ver ahora mismo hacia dónde se inclinan los mayores traders:

{{whales:BTC}}

¿Qué hacen los mayores traders? Posiciones largas y cortas de las ballenas en BTC, en directo: [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/).

> **⚠️ Cuidado**
> - **Ponerse corto en algo «demasiado caro».** Un precio que parece una locura puede volverse aún más loco. Tener razón demasiado pronto también acaba en liquidación.
> - **Olvidar el coste de mantenerlo.** Intereses, comisión de préstamo o funding se pagan cada día; un corto que se queda lateral durante meses pierde dinero poco a poco.
> - **Un corto sin stop-loss.** Como la pérdida no tiene techo, un corto sin [stop-loss]({lang}/blog/stop-loss-and-take-profit/) es la forma más rápida de perder una cuenta. La mayoría de minoristas con apalancamiento pierde dinero: en los datos que revisó la ESMA en 2018, entre el 74 y el 89 % de las cuentas minoristas de CFD perdían dinero.

## Qué significa si compras de forma periódica

Si compras un poco cada mes y mantienes, simplemente estás en largo: sin préstamos, sin funding y sin precio de liquidación. Ponerse corto es una herramienta de trader, no un paso que necesite un principiante. Si los precios caen, quien compra con regularidad recibe más unidades por el mismo dinero. Precio actual: Bitcoin {{price:btc}}.

Sigue en WhatIfStack: mira las posiciones largas y cortas de los mayores traders en el [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/), lee la [sección Trading]({lang}/trading/), consulta [Bitcoin]({lang}/btc/) y [Ethereum]({lang}/eth/) y encuentra todas las lecciones en la [página Aprender]({lang}/learn/).

## Fuentes

- [SEC / Investor.gov: Investor Bulletin — An Introduction to Short Sales](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-introduction-short-sales)
- [Investor.gov glossary: Short squeeze](https://www.investor.gov/introduction-investing/investing-basics/glossary/short-squeeze)
- [Bloomberg: Melvin lost 53% in January, hurt by GameStop, other bets (31 January 2021)](https://www.bloomberg.com/news/articles/2021-01-31/melvin-lost-53-in-january-hurt-by-gamestop-other-bets-dj)
- [Wikipedia: GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*No es asesoramiento de inversión.*
