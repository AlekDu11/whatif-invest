---
title: "Stop-loss y take-profit: cómo ponerlos, paso a paso"
description: El stop-loss vende solo para limitar tu pérdida; el take-profit asegura la ganancia. Cómo poner ambos en 5 pasos, un ejemplo y los 3 errores más comunes.
date: 2026-12-05T13:45:00Z
category: learn
track: trading
step: 9
assets: btc, spy
stat: "1 : 2"
stat_label: ejemplo de relación riesgo-beneficio — arriesgas 20 $ para buscar 40 $; así puedes fallar 2 de cada 3 operaciones y quedarte a cero (sin comisiones)
---
**¿Qué son el stop-loss y el take-profit?** Un **stop-loss** es una orden que vende automáticamente si el precio cae hasta el nivel que elegiste, así una mala operación solo te cuesta lo que habías previsto. Un **take-profit** es una orden que vende automáticamente cuando el precio sube hasta tu objetivo, así aseguras la ganancia sin estar pegado a la pantalla. Pon los dos **en el momento de abrir la operación**, no después.

> **Lo esencial**
> - Pon el stop donde tu idea queda claramente invalidada (por ejemplo, justo debajo de un soporte), no en un número redondo al azar ni en la cantidad que «te duele» perder.
> - Un stop-loss garantiza la **venta**, no el **precio**: en un hueco o un desplome puede ejecutarse muy por debajo de tu nivel.
> - Compara la distancia hasta el take-profit con la distancia hasta el stop. Con 1 : 2 arriesgas 1 $ para buscar 2 $.

Primero, con honestidad: la mayoría de quienes hacen trading pierden dinero. El regulador europeo ESMA comprobó que entre el 74% y el 89% de las cuentas minoristas de CFD (apuestas apalancadas sobre precios) perdían dinero. Los stops y los objetivos no te hacen rentable: mantienen las pérdidas pequeñas y las decisiones planificadas.

## La idea en un minuto

Cuando compras, importan tres precios:

- **Entrada**: donde compras.
- **Stop-loss**: por debajo de la entrada. «Si el precio llega aquí, me equivoqué; vendo».
- **Take-profit**: por encima de la entrada. «Si el precio llega aquí, estoy contento; vendo».

La web para inversores del regulador estadounidense explica que una orden stop se convierte en **orden de mercado** en cuanto se alcanza el precio stop: vende al siguiente precio disponible. Una orden **stop-limit**, en cambio, se convierte en orden limitada: nunca vende por debajo de tu límite, pero en una caída rápida puede no venderse en absoluto. Un **stop dinámico** (trailing stop) sube a medida que sube el precio (por ejemplo, siempre un 10% por debajo del máximo) y nunca baja.

La **relación riesgo-beneficio** compara las dos distancias. Stop a 2 $ y objetivo a 4 $ = 1 : 2.

## Paso a paso: pon un stop-loss y un take-profit

1. **Paso 1 — Decide antes de comprar.** Anota entrada, stop y objetivo. Si no sabes decir dónde estarías equivocado, no abras la operación.
2. **Paso 2 — Pon el stop en un nivel lógico:** un poco por debajo de un mínimo reciente o de un [soporte]({lang}/blog/support-and-resistance/) donde el precio ya rebotó. Deja algo de margen para que los vaivenes normales no lo toquen.
3. **Paso 3 — Calcula el tamaño de la posición a partir del stop.** Usa la [regla del 1%]({lang}/blog/position-size-and-the-1-percent-rule/): dinero que aceptas perder ÷ distancia al stop = cuánto comprar.
4. **Paso 4 — Fija el objetivo.** Elige un nivel al menos el doble de lejos que el stop (1 : 2), idealmente cerca de una resistencia donde antes aparecieron vendedores. Si la resistencia más cercana está más cerca que eso, puede que la operación no merezca la pena.
5. **Paso 5 — Introduce las dos órdenes en la app.** En la mayoría de exchanges y brókeres, abre el formulario de orden y busca «TP/SL», «Stop-loss / Take-profit» u «orden bracket»; rellena los precios de activación y luego revisa la lista de órdenes abiertas para comprobar que las dos están ahí. En Hyperliquid, por ejemplo, el TP/SL se activa con el **mark price** (un precio de referencia justo), y las órdenes TP/SL a mercado aceptan hasta un 10% de deslizamiento, según su documentación.

## Un ejemplo con números

Tienes una cuenta de trading de 2.000 $ y arriesgas un 1% = **20 $** por operación. Una moneda cotiza a **50 $**; rebotó dos veces cerca de 47 $.

| | Precio | Distancia | Resultado con 5 monedas |
|---|---|---|---|
| Entrada | 50 $ | — | 250 $ usados |
| Stop-loss | 46 $ | 4 $ por debajo | **−20 $** (1% de la cuenta) |
| Take-profit | 58 $ | 8 $ por encima | **+40 $** (2% de la cuenta) |

Riesgo 4 $, beneficio 8 $ → **1 : 2**. Ahora las cuentas que lo hacen útil: con 1 : 2 pierdes 20 $ cuando fallas y ganas 40 $ cuando aciertas. De 3 operaciones, 2 pérdidas (−40 $) y 1 ganancia (+40 $) = a cero antes de comisiones. No necesitas acertar la mayoría de las veces, pero las comisiones y el deslizamiento (conseguir un precio peor del previsto) suben el punto de equilibrio.

Y el aviso en números: si llega una mala noticia de noche y la moneda abre a **42 $**, un stop normal en 46 $ vende cerca de 42 $. Tu pérdida es entonces 5 × 8 $ = 40 $, el doble de lo previsto. Por eso, mientras aprendes, mantén posiciones pequeñas y evita el apalancamiento.

Para comparar, bitcoin ahora mismo: {{price:btc}}, {{fromath:btc}} desde su récord; movimientos de ese tamaño son justo la razón para poner el stop antes, no después.

> **⚠️ Cuidado**
> - **Bajar el stop** cuando el precio se acerca («ya rebotará»). Así una pérdida prevista del 1% se convierte en un 5% o más. El stop solo se mueve **hacia arriba** (hacia el beneficio), nunca hacia abajo.
> - **Stops demasiado ajustados.** Un stop a un 0,5% en una moneda que se mueve un 5% al día salta con el ruido normal. Mira cuánto suele moverse el precio antes de elegir.
> - **Sin stop y con apalancamiento.** Con dinero prestado, el exchange puede cerrar (liquidar) tu posición antes de que reacciones. Mira cómo les pasa a traders reales en el [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/).

## Qué significa si compras de forma periódica

Si compras un poco cada mes y mantienes durante años, ya sea un [fondo amplio del S&P 500]({lang}/spy/) o [bitcoin]({lang}/btc/), normalmente **no** necesitas stop-loss: un stop te sacaría de un plan a largo plazo en cada caída normal. Los stops y objetivos son herramientas para la bolsa de dinero separada y pequeña que usas para operaciones a corto plazo. Mantén las dos bolsas separadas.

Sigue en WhatIfStack: mira cómo se cierran las posiciones de los grandes traders en el [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/), lee la [sección de Trading]({lang}/trading/), sigue tus posiciones en [tu cartera]({lang}/me/) y encuentra todas las lecciones en la [página Aprender]({lang}/learn/).

## Fuentes

- [Investor.gov (SEC): boletín para inversores sobre órdenes stop, stop-limit y trailing stop](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [ESMA: medidas de intervención sobre CFD y opciones binarias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Documentación de Hyperliquid: órdenes take profit y stop loss (TP/SL)](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/take-profit-and-stop-loss-orders-tp-sl)
- [FINRA: trading intradía frecuente, lo básico](https://www.finra.org/investors/insights/frequent-intraday-trading)

*No es asesoramiento de inversión.*
