---
title: "Backtesting explicado fácil: cómo probar una idea de trading con datos históricos, paso a paso"
description: Un backtest comprueba cómo habría funcionado una regla de trading en el pasado. Cómo hacer uno sencillo, un ejemplo real con el S&P 500 y 3 trampas.
date: 2026-12-10T09:20:00Z
category: learn
track: trading
step: 18
assets: spy, btc
stat: ×2.13 → ×3.19
stat_label: una regla sencilla sobre el S&P 500 batió a comprar y mantener en 2001–2012 (×2,13 frente a ×1,30) y luego quedó por detrás en 2013–2025 (×3,19 frente a ×5,71); cálculo de WhatIfStack con precios mensuales de SPY
---
**¿Qué es el backtesting?** Consiste en tomar una regla de trading —por ejemplo, «compra cuando el precio esté por encima de su media y vende cuando caiga por debajo»— y comprobar cómo habría funcionado con precios pasados, antes de arriesgar dinero real. Un buen backtest puede librarte de usar una mala idea. Pero un backtest es hipotético (nunca ocurrió de verdad) y es muy fácil engañarse con él, así que trata un gran resultado como una pregunta, no como una prueba.

> **Puntos clave**
> - Un backtest es una forma barata de descartar ideas: si una regla falló con datos históricos, rara vez funcionará con tu dinero.
> - Una regla que funcionó en un periodo puede fallar en el siguiente: nuestro ejemplo de abajo batió al mercado durante 12 años y quedó por detrás los 13 siguientes.
> - La SEC recuerda a los inversores que la rentabilidad de un backtest es hipotética y no refleja resultados reales; pide siempre resultados reales.

## Paso a paso: tu primer backtest sencillo

**Paso 1 — Escribe la regla en una frase, sin margen para interpretaciones.** «Al final de cada mes, si el S&P 500 está por encima de la media de sus últimos 10 cierres mensuales, mantenlo; si está por debajo, pasa a efectivo». Si dos personas pueden leer tu regla de forma distinta, todavía no es una regla.

**Paso 2 — Consigue datos de precios fiables.** Usa precios ajustados por dividendos y desdoblamientos de acciones (si no, el índice parece peor de lo que fue). Para un primer intento bastan los precios de cierre mensuales en una hoja de cálculo. Puedes ver un largo historial de precios en la página de cualquier activo, por ejemplo el [S&P 500]({lang}/spy/).

**Paso 3 — Recorre el historial fila a fila, usando solo lo que se sabía entonces.** En cada mes, decide con datos hasta ese día y nunca con el precio de «mañana». Marca: dentro o fuera.

**Paso 4 — Cuenta los costes.** Cada cambio cuesta una comisión, el [spread]({lang}/blog/order-book-and-spread/) y a veces impuestos. Réstalos. Las reglas que operan a menudo son las más castigadas (las [comisiones]({lang}/blog/crypto-fees-explained/) son donde mueren muchas ideas «ganadoras»).

**Paso 5 — Compara con simplemente mantener.** Apunta tres números para la regla y para comprar y mantener: el resultado final, la peor caída desde un máximo (drawdown) y el número de operaciones. Una regla solo es interesante si, después de costes, supera a no hacer nada, o si da un resultado parecido con caídas mucho menores.

**Paso 6 — Pruébala en un periodo que no hayas mirado.** Divide el historial: diseña con una parte y comprueba con la otra. Si solo funciona en la parte con la que la diseñaste, probablemente sea suerte.

## Un ejemplo real: la media de 10 meses en el S&P 500

Aplicamos la regla del Paso 1 a los precios mensuales ajustados por dividendos del fondo SPY del S&P 500 guardados en WhatIfStack (sin comisiones, el efectivo no rendía nada, comprobado con precios de fin de mes). Este tipo de regla se hizo famoso con el artículo de Meb Faber de 2007 sobre el seguimiento de tendencia.

| Periodo | 10.000 $ comprando y manteniendo se convirtieron en | 10.000 $ con la regla se convirtieron en | Peor caída: mantener / regla | Operaciones |
|---|---|---|---|---|
| ene. 2001 – dic. 2012 | 13.040 $ | 21.260 $ | −51 % / −17 % | 13 |
| ene. 2013 – dic. 2025 | 57.060 $ | 31.860 $ | −24 % / −23 % | 23 |

En 2001–2012 la regla parecía brillante: se quedó fuera durante la mayor parte del desplome de 2008. En 2013–2025 las caídas breves la sacaban una y otra vez del mercado (2015–16, 2018–19, 2020, 2022, 2023, 2025) y volvía a comprar más caro, hasta acabar con más o menos la mitad de lo que ganó quien simplemente mantuvo. Si además cobramos un 1 % por operación en costes, el resultado de la regla baja a 18.650 $ y 25.280 $.

La lección no es «esta regla es buena» ni «es mala». Es esta: **un solo periodo demuestra poco, y los costes importan.**

> **⚠️ Cuidado**
> - **Sobreajuste (curve-fitting).** Si pruebas 200 variantes y te quedas con la mejor, has encontrado la regla que mejor encajaba con el ruido del pasado. Los investigadores Bailey, Borwein, López de Prado y Zhu demostraron que cuantas más variantes pruebas, más probable es que el «mejor» backtest sea una casualidad.
> - **Mirar al futuro sin querer.** Usar el cierre del día para decidir una operación a la apertura de ese mismo día, o la lista actual de las 100 mayores monedas para probar 2018 (muchas monedas de 2018 desaparecieron: es el sesgo de supervivencia), hace que los resultados parezcan mucho mejores que la realidad.
> - **Fiarte de la captura de pantalla de otro.** Cursos, bots y canales de «señales» enseñan backtests, no cuentas reales. Pide resultados reales auditados. El regulador europeo ESMA vio que entre el 74 % y el 89 % de las cuentas minoristas de CFD pierden dinero: operar de verdad es mucho más difícil que un gráfico del pasado.

## Qué significa si compras de forma periódica

Para quien simplemente compra un poco cada mes, el backtesting es una buena prueba de realidad: compara cualquier regla ingeniosa con la compra periódica de siempre, que no necesita ningún cambio. 10 $ al día en el S&P 500 durante 5 años ({{dcainv:5}} invertidos) valen hoy {{dca:spy:5}} ({{dcaroi:spy:5}}); en bitcoin, {{dca:btc:5}} ({{dcaroi:btc:5}}). Los resultados pasados no garantizan los futuros.

Sigue en WhatIfStack: prueba ideas de «qué habría pasado si» con la calculadora de la página de cualquier activo (por ejemplo, [bitcoin]({lang}/btc/)), compara activos lado a lado en la [página de comparación]({lang}/compare/), mira cómo están posicionados los mayores traders en la [sección de Trading]({lang}/trading/) y encuentra todas las lecciones en la página [Aprender]({lang}/learn/).

## Fuentes

- [Investor.gov (SEC): Investor Bulletin — afirmaciones sobre rentabilidad (rentabilidad de backtests)](https://www.investor.gov/news-alerts/investor-bulletins/investor-bulletin-performance-claims)
- [Bailey, Borwein, López de Prado, Zhu: The Probability of Backtest Overfitting (Journal of Computational Finance, 2015)](https://papers.ssrn.com/abstract=2326253)
- [Faber: A Quantitative Approach to Tactical Asset Allocation (2007) — resumen en Quantpedia](https://quantpedia.com/strategies/asset-class-trend-following)
- [ESMA: restricciones a los CFD para proteger a los inversores minoristas (entre el 74 % y el 89 % de las cuentas minoristas pierde dinero)](https://www.esma.europa.eu/node/84933)
- Cálculo de WhatIfStack: precios de cierre mensuales de SPY ajustados por dividendos, enero de 2001 – diciembre de 2025.

*No es asesoramiento de inversión.*
