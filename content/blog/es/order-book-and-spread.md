---
title: "El libro de órdenes y el spread: cómo leerlos, paso a paso"
description: Qué significan las listas verde y roja de la pantalla de trading, cómo el spread y un libro poco profundo te cuestan dinero, con un ejemplo y 3 errores.
date: 2026-12-02T15:25:00Z
category: learn
track: trading
step: 3
assets: btc, aapl
stat: 5%
stat_label: perdido al instante al comprar y vender $100 cuando el spread de una moneda pequeña es 0,095 / 0,100
---
**¿Qué es el libro de órdenes?** Es la lista en directo de todos los que esperan para comprar (bids u ofertas de compra, normalmente en verde) y todos los que esperan para vender (asks u ofertas de venta, normalmente en rojo) a cada precio. El **spread** es la diferencia entre el mejor bid y el mejor ask: un coste oculto que pagas cada vez que compras o vendes a mercado.

> **Claves**
> - El mejor ask es el precio más barato al que puedes comprar ahora mismo; el mejor bid, el precio más alto al que puedes vender ahora mismo.
> - El spread es un coste: en una moneda o acción grande es mínimo; en una moneda pequeña puede ser del 5 % o más.
> - Una orden a mercado grande «se come» varios niveles del libro, así que el precio medio acaba siendo peor que el de la pantalla (deslizamiento o slippage).

## La pantalla, en palabras sencillas

Abre la pantalla de trading de cualquier exchange o bróker y verás dos columnas de números:

- **Asks (rojo, arriba):** precios y cantidades de los vendedores. El más bajo es el **mejor ask**.
- **Bids (verde, abajo):** precios y cantidades de los compradores. El más alto es el **mejor bid**.
- **La línea central:** el precio de la última operación, que es lo que la mayoría de apps muestra como «el precio».
- **Profundidad** (cuánto espera en cada nivel): barras largas, muchas órdenes; barras cortas, pocas. Muchas apps dibujan también un **gráfico de profundidad**: dos «colinas» y el hueco entre ellas es el spread.

Cada **orden limitada** (mira la lección anterior sobre tipos de órdenes) espera en este libro hasta que alguien la acepta. Una **orden a mercado** toma las mejores órdenes que ya están esperando.

## Un ejemplo (números ilustrativos)

Imagina que el libro de órdenes de una moneda es así:

| Lado | Precio | Cantidad |
|---|---|---|
| Ask | $100,050 | 0.5 |
| Ask | $100,010 | 0.2 |
| Ask (mejor) | $100,000 | 0.1 |
| Bid (mejor) | $99,990 | 0.3 |
| Bid | $99,950 | 0.6 |

- **Spread:** $100.000 − $99.990 = **$10**, alrededor del 0,01 %. Es un mercado profundo y líquido.
- **Pulsas «Comprar a mercado 0,5».** La orden toma 0,1 a $100.000 ($10.000), 0,2 a $100.010 ($20.002) y los 0,2 restantes a $100.050 ($20.010). Total **$50.012**, media **$100.024**: $24 por encima del «precio» que veías, sin contar comisiones. Eso es el **deslizamiento**.
- **Ahora una moneda pequeña:** mejor bid $0,095, mejor ask $0,100. Compras $100 → 1.000 tokens. Los vendes enseguida → $95. Has perdido un **5 %** solo por el spread, y el precio ni se ha movido.

En activos reales, mira siempre el libro en directo: bitcoin cotiza ahora a {{price:btc}} y en un exchange grande su spread suele ser una fracción minúscula de un por ciento; una acción grande como [Apple]({lang}/aapl/) en horario normal de mercado, igual. Las monedas pequeñas y las empresas pequeñas pueden ser muy distintas.

## Paso a paso: lee el libro antes de operar

1. **Paso 1 — Abre la pantalla de trading** y busca la pestaña «Libro de órdenes» (en el móvil suele esconderse tras un pequeño icono «Book» o de lista).
2. **Paso 2 — Localiza el mejor bid y el mejor ask**, los dos números más cercanos a la línea central.
3. **Paso 3 — Calcula el spread en %:** (ask − bid) ÷ ask × 100. Menos de 0,1 % está bien para empezar; más de 1 % es caro; más de 3 %, piénsatelo dos veces.
4. **Paso 4 — Comprueba la profundidad** del lado que vas a tomar: si compras, suma las cantidades de los asks hasta cubrir tu orden. Si necesitas muchos niveles, el precio medio empeora.
5. **Paso 5 — Usa una orden limitada** en libros poco profundos: pon tu precio en el mejor ask o un poco por encima y nunca pagarás más de lo previsto.
6. **Paso 6 — Vuelve a mirar en momentos agitados.** El spread se abre de noche, en fines de semana en algunos mercados, fuera del horario bursátil y con noticias fuertes.

> **⚠️ Cuidado**
> - **Órdenes a mercado en monedas pequeñas.** Un libro poco profundo y un spread amplio pueden costarte un 5–20 % en un solo clic. Usa órdenes limitadas.
> - **Fiarse de un «muro».** Una orden enorme en el libro puede cancelarse en un segundo (hay quien pone muros falsos, el llamado spoofing, ilegal en mercados regulados). El libro muestra intenciones, no promesas.
> - **Olvidar el spread en tus cuentas.** Comisiones + spread + deslizamiento se pagan en cada compra y en cada venta. Operar a menudo los multiplica; es una de las razones por las que reguladores como la ESMA comprobaron que la mayoría de las cuentas minoristas que operan CFD con apalancamiento pierden dinero.

## Qué significa si compras de forma periódica

Si compras un poco cada mes y mantienes, el spread en activos grandes es un coste minúsculo y puntual, mucho menor que para quien entra y sale a diario. Quédate con activos líquidos, evita las órdenes a mercado en mercados poco profundos y el spread apenas importará. Por ejemplo, $10 al día en bitcoin durante 3 años valdrían hoy {{dca:btc:3}} habiendo puesto {{dcainv:3}}: resultados pasados, no una previsión.

Sigue en WhatIfStack: mira cómo se posicionan los mayores traders en el [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/), visita la [sección de trading]({lang}/trading/), compara [exchanges]({lang}/exchanges/) por comisiones y volumen y encuentra todas las lecciones en la página [Aprender]({lang}/learn/).

## Fuentes

- [Investor.gov (SEC): Diferencial entre compra y venta (bid-ask spread)](https://www.investor.gov/introduction-investing/investing-basics/glossary/bid-ask-spread)
- [Binance Support: El libro de órdenes y la profundidad de mercado](https://www.binance.com/en/support/faq/detail/da311403b10347f09ff783a2525c8aa6)
- [Coinbase Learn: ¿Qué es un libro de órdenes?](https://www.coinbase.com/learn/advanced-trading/what-is-an-order-book)
- [ESMA: Acuerdo para prohibir las opciones binarias y restringir los CFD (2018)](https://www.esma.europa.eu/node/84933)

*No es asesoramiento de inversión.*
