---
title: "Comisiones y deslizamiento en trading: cómo los pequeños costes se comen una cuenta"
description: Cada operación paga comisión, diferencial y a menudo deslizamiento. Cómo ver cada coste antes de pulsar Comprar, un ejemplo con 1.000 $ y los 3 errores más caros.
date: 2026-12-10T14:20:00Z
category: learn
track: trading
step: 19
assets: btc, eth
stat: 1.000 $ → 740 $
stat_label: lo que queda de 1.000 $ tras 100 operaciones sin ganancia ni pérdida que cuestan un 0,3% cada una en comisiones, diferencial y deslizamiento (cálculo de WhatIfStack)
---
**¿Cuánto cuesta de verdad una operación?** Más que la comisión que ves. Cada operación paga tres cosas: la comisión del exchange o bróker, el diferencial o spread (la distancia entre el mejor precio de compra y de venta) y el deslizamiento o slippage (cuando tu orden se ejecuta a un precio peor que el que veías). Cada uno parece diminuto —un 0,1% aquí, un 0,05% allá—, pero quien opera mucho los paga cientos de veces, así que pueden comerse la cuenta aunque las operaciones salgan en tablas.

> **Claves**
> - Coste de una vuelta completa (comprar + vender) ≈ 2 × comisión + diferencial + deslizamiento. En el mercado al contado de un exchange grande suele ser un 0,2–0,3%; en monedas pequeñas, varios puntos.
> - Con apalancamiento la comisión se cobra sobre toda la posición, no sobre tu dinero: apalancamiento 10× significa 10 veces más comisión como parte de tu cuenta.
> - Operar mucho perjudica, y está documentado: en un estudio de unos 60.000 hogares de EE. UU. (1991–1996), el 20% que más operaba ganó un 10,0% anual frente al 17,1% del mercado.

## Los tres costes, en palabras sencillas

- **Comisión.** Lo que cobra el exchange o el bróker por operación. La comisión normal de contado de Binance es del 0,1% por operación (un 25% menos si pagas en BNB, según su centro de ayuda). En el nivel base de Hyperliquid, los futuros perpetuos cuestan un 0,045% al «taker» (orden que se ejecuta al instante) y un 0,015% al «maker» (orden que espera en el libro).
- **Diferencial.** Compras al precio de venta más bajo y vendes al precio de compra más alto; esa distancia es un coste en cada vuelta. Mira la lección sobre el [libro de órdenes y el diferencial]({lang}/blog/order-book-and-spread/).
- **Deslizamiento.** Una orden a mercado se lleva lo que haya en el libro. Si el libro es fino o el precio se mueve rápido, parte de tu orden se ejecuta peor. Investor.gov (SEC) advierte que el último precio negociado no tiene por qué ser el que obtenga una orden a mercado, y que una orden grande puede ejecutarse a varios precios.

## Paso a paso: mira el coste antes de pulsar Comprar

**Paso 1 — Abre la página de comisiones del exchange.** Busca tu nivel y apunta dos cifras: comisión maker y taker. Si solo usas órdenes a mercado, siempre pagas la de taker.

**Paso 2 — Mira el diferencial.** Abre el libro de órdenes. Mejor precio de venta menos mejor precio de compra, dividido entre el precio. En bitcoin en un exchange grande suele ser una fracción mínima del 1%; en una moneda pequeña puede ser un 1% o más.

**Paso 3 — Comprueba la profundidad para tu tamaño.** Suma las cantidades de los primeros niveles del libro. Si tu orden es mayor que lo que hay al mejor precio, «recorrerás el libro» y sufrirás deslizamiento. Muchas apps muestran el precio medio esperado o una línea de «impacto en el precio»: léela.

**Paso 4 — Prefiere órdenes limitadas.** Una orden limitada fija tu peor precio (ver [tipos de órdenes]({lang}/blog/order-types-market-limit-stop/)). En los intercambios en un DEX, fija una tolerancia de deslizamiento (el cambio máximo de precio que aceptas) pequeña, por ejemplo 0,5–1% en monedas grandes.

**Paso 5 — Suma una vuelta completa.** Ejemplo al contado: 0,1% de comisión al comprar + 0,1% al vender + diferencial y deslizamiento, digamos 0,1% → alrededor de un 0,3%. Tu idea tiene que ganar más que eso solo para quedar en tablas.

**Paso 6 — Multiplica por lo que operas.** Apunta el total anual en tu [diario de trading]({lang}/blog/trading-journal/). Ver «costes este mes: 57 $» cambia el comportamiento muy rápido.

## Ejemplo con números: 1.000 $ y 100 operaciones

Ana tiene 1.000 $ y hace 5 vueltas al día al contado durante 20 días de mercado: 100 vueltas. Supongamos que las operaciones quedan en tablas (ni ganan ni pierden) y que cada vuelta cuesta un 0,3%, como en el paso 5. Tras 100 operaciones le quedan unos **740 $**. Solo los costes se llevaron un 26%.

Ahora Beto usa apalancamiento 10× en un perpetuo (un contrato de futuros sin fecha de vencimiento, ver [futuros y perpetuos]({lang}/blog/futures-and-perpetual-contracts/)): 1.000 $ propios controlan una posición de 10.000 $. Con una comisión taker del 0,045%, abrir y cerrar cuesta unos 9 $: **un 0,9% de su cuenta por vuelta**, antes del diferencial, el deslizamiento y la [tasa de financiación]({lang}/blog/funding-rate-explained/). Tras 100 vueltas así, incluso con operaciones en tablas, le quedarían unos 405 $. (Cálculo nuestro; las comisiones reales dependen del exchange y de tu nivel.)

> **⚠️ Cuidado**
> - **«Sin comisiones» no es coste cero.** El coste puede esconderse en un diferencial más ancho o un peor tipo de cambio. Compara tu precio con el de mercado.
> - **Órdenes a mercado en mercados rápidos o monedas poco líquidas.** Los picos por noticias y las monedas pequeñas es donde el deslizamiento golpea más fuerte; un 3% de «sorpresa» a la entrada y a la salida es habitual en tokens con poca liquidez.
> - **Operar de más.** La mayoría de los traders minoristas pierden: el regulador europeo ESMA halló que entre el 74% y el 89% de las cuentas minoristas de CFD perdían dinero. Los costes son una de las grandes razones: cada operación extra sube el listón que tu estrategia debe superar.

## Qué significa si compras de forma periódica

Los costes son la razón por la que comprar periódicamente y mantener sale barato: una compra al mes paga una sola comisión y rara vez vendes. 10 $ al día en bitcoin durante 5 años ({{dcainv:5}} invertidos) valdrían hoy {{dca:btc:5}} ({{dcaroi:btc:5}}); en ether, {{dca:eth:5}} ({{dcaroi:eth:5}}). Los resultados pasados no garantizan los futuros.

Siguiente en WhatIfStack: compara comisiones en nuestra [página de exchanges]({lang}/exchanges/), lee [las comisiones cripto explicadas]({lang}/blog/crypto-fees-explained/), mira cómo están posicionados los grandes traders en la [sección de trading]({lang}/trading/) y en el [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/), y encuentra todas las lecciones en la [página Aprender]({lang}/learn/).

## Fuentes

- [Binance: cómo calcular las comisiones de contado (tarifa normal 0,1%, 25% de descuento en BNB)](https://www.binance.com/en/support/faq/detail/e85d6e703b874674840122196b89780a)
- [Documentación de Hyperliquid: Fees (nivel base: taker 0,045%, maker 0,015% en perpetuos)](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees)
- [Investor.gov (SEC): Investor Bulletin — órdenes a mercado y precio de ejecución](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14)
- [Barber y Odean: The Common Stock Investment Performance of Individual Investors / «Trading Is Hazardous to Your Wealth» (Journal of Finance, 2000)](https://faculty.haas.berkeley.edu/odean/papers/returns/Returns.html)
- [ESMA: restricciones a los CFD para proteger a los inversores minoristas (74–89% de las cuentas pierden dinero)](https://www.esma.europa.eu/node/84933)
- Cálculo de WhatIfStack: 1.000 $ × (1 − 0,3%)^100 ≈ 740 $; 1.000 $ × (1 − 0,9%)^100 ≈ 405 $.

*No es asesoramiento de inversión.*
