---
title: "Rastreador de ballenas de Hyperliquid: cómo leer sus largos y cortos en 5 pasos"
description: Cómo leer un rastreador de ballenas de Hyperliquid: largos frente a cortos, tamaño, apalancamiento, precio de liquidación y lo que las ballenas no te dicen.
date: 2026-12-06 10:45
category: guides
tags: hyperliquid, trading
assets: btc, hype
stat: $10M+
stat_label: tamaño de cuenta que nuestro rastreador llama «ballena» (tiburones $1–10M, delfines $100K–1M)
---
Un rastreador de ballenas de Hyperliquid muestra las posiciones abiertas de las carteras más grandes de Hyperliquid —qué moneda, largo o corto, de qué tamaño, con qué apalancamiento y a qué distancia de la liquidación—, porque en ese exchange cada posición es pública en su blockchain. Sirve para ver dónde están ahora el dinero grande y el riesgo grande; no es una señal para copiar, porque la apuesta de una ballena puede ser una cobertura, una jugada arriesgada o simplemente un error.

> **Puntos clave**
> - Nuestro rastreador lee la API pública y gratuita de Hyperliquid para unas 200 de sus carteras grandes más activas y se actualiza cada pocos minutos.
> - «Movimientos de ballenas» muestra posiciones nuevas de $1 millón o más y cierres de $500.000 o más; una liquidación es nuestra estimación (la posición desapareció en su precio de liquidación).
> - El 30 de mayo de 2025 una ballena famosa de Hyperliquid perdió más de $100 millones cuando liquidaron en parte su largo en bitcoin con apalancamiento 40x: ser grande no significó acertar.

## Por qué se pueden ver las posiciones de las ballenas

En un exchange normal nadie de fuera ve tus posiciones. Hyperliquid es un exchange descentralizado con su propia cadena, y cualquiera puede pedir a su endpoint público «info» las posiciones abiertas, el margen y los precios de liquidación de una cartera, sin iniciar sesión. Hyperliquid también publica una tabla de clasificación con la ganancia de las cuentas por día, semana, mes y desde siempre.

Nuestro [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/) toma de esa tabla las carteras grandes activas (las cuentas más grandes que operaron esta semana, las de más volumen y las mejores del mes y del día), lee sus posiciones y las muestra en tablas sencillas. Los nombres los eligen los propios traders; casi siempre son direcciones como 0xb317…

{{whales:BTC}}

## Paso 1: «Qué tienen las ballenas», el equilibrio entre largos y cortos

El anillo de arriba muestra qué parte de todas las posiciones de ballenas seguidas, en dólares, son largos (apuestas a que el precio sube) y cuál son cortos (apuestas a que baja). Debajo, la tarjeta de cada moneda muestra el valor y el número de posiciones de cada lado, el precio y el cambio en 24 horas.

Cómo leerlo: un 70% de largos en BTC significa que las carteras grandes tienen más dólares apostando a la subida que a la bajada. Nada más. Una sola posición de $300 millones puede inclinar toda la barra, así que mira siempre el número de posiciones junto al importe: «largos $400M · 3» son tres personas; «largos $400M · 45» es una multitud.

## Paso 2: «Mayores posiciones abiertas», tamaño, entrada, apalancamiento y liquidación

Cada fila es una posición. Las columnas importantes:

- **Posición**: el tamaño total en dólares, incluido el dinero prestado. Una posición de $50M a 10x necesita unos $5M de margen propio.
- **Entrada** y **Ganancia / pérdida**: dónde entró el trader y cuánto gana o pierde ahora la posición (sin realizar, aún no cobrado).
- **Apalancamiento**: cuántas veces es mayor la posición que el margen que la respalda.
- **Liquidación** y **Hasta la liquidación**: el precio al que Hyperliquid empieza a cerrar la posición a la fuerza y a qué distancia está el precio actual. Un 3% hasta la liquidación en una moneda que se mueve un 5% al día es una posición al límite.

Haz clic en un trader para abrir su página: todas sus posiciones abiertas y sus últimas operaciones. Así ves si un gran corto en BTC está solo o convive con un gran largo en la misma cuenta.

## Paso 3: «Movimientos de ballenas», qué ha cambiado

Este listado compara cada instantánea con la anterior. Aparecen posiciones de $1M o más que se abrieron, posiciones que crecieron más de la mitad (y más de $1M) y posiciones de $500.000 o más que se cerraron. Si una posición desaparece cuando el precio estaba a menos de un 1,5% de su precio de liquidación, la marcamos como «liquidada»: es nuestra estimación con datos públicos, no un aviso oficial.

## Paso 4: «Top traders» y «Mayores cuentas», quién va ganando

La tabla de top traders cambia entre día, semana, mes y desde siempre, y entre quienes más ganaron y quienes más perdieron. La tabla de cuentas ordena las carteras por valor de la cuenta y muestra cuánta exposición tiene cada una respecto a ese valor. En nuestro [centro de trading]({lang}/trading/) las mismas carteras se agrupan por tamaño: ballenas (cuenta de $10M o más), tiburones ($1–10M), delfines ($100K–1M) y peces (menos de $100K), cada grupo con su barra de largos y cortos. Si las ballenas van cortas y los delfines largos, los grupos no están de acuerdo, y eso pasa a menudo.

## Paso 5: ponlo junto al gráfico de precio y quédate ahí

Abre la página de la moneda (por ejemplo, [Bitcoin]({lang}/btc/)) y mira el bloque de ballenas junto al gráfico: la barra de largos y cortos, la mayor posición y cuántas posiciones grandes están cerca de la liquidación (a menos de un 15%). Es contexto: dónde podría haber grandes ventas o compras forzadas si el precio se mueve rápido. No es un pronóstico.

## Lo que las posiciones de las ballenas no te dicen

- **Solo ves un exchange.** Un corto de una ballena en Hyperliquid puede ser la cobertura de bitcoin que tiene en otro exchange o en una cartera fría. El rastreador no lo ve.
- **Grande no significa acertado.** James Wynn armó un largo en BTC de unos $1.250 millones en mayo de 2025; el 30 de mayo, con apalancamiento 40x, las liquidaciones parciales le dejaron más de $100 millones en pérdidas, según The Block.
- **Acertar el momento no es una estrategia.** El 10 de octubre de 2025 una cartera abrió cortos en BTC y ETH minutos antes de un anuncio de aranceles de EE. UU. y, según se informó, ganó más de $150 millones; entre el 10 y el 11 de octubre se liquidaron más de $19.000 millones en posiciones apalancadas en todo el mercado (CoinGlass, citado por CoinGecko). En mayo de 2026 se informó que esa misma cartera perdía en total unos $128 millones tras grandes largos fallidos en ETH.
- **Lo ves después.** Las posiciones son instantáneas de hace unos minutos. Cuando un movimiento aparece en el listado, el precio muchas veces ya se ha movido.
- **Las zonas de liquidación no son objetivos para operar.** A veces el precio va hacia ellas, pero una cascada de liquidaciones golpea primero a quienes copian.

Si quieres probar a operar, lee antes nuestra guía paso a paso [cómo operar en Hyperliquid]({lang}/blog/how-to-trade-on-hyperliquid/), empieza con apalancamiento de 1x–3x y margen aislado, y solo con dinero que puedas perder. El exchange está [aquí](/go/hyperliquid?from=guide-hyperliquid-whale-tracker-explained&l=es).

## Qué significa si compras de forma periódica

Para quien compra una cantidad fija cada mes, el rastreador de ballenas es una ventana, no un volante. Las apuestas de las ballenas cambian cada hora; la compra periódica funciona precisamente porque ignora la hora. Quien puso $10 al día en bitcoin durante 5 años invirtió {{dcainv:5}} y hoy tiene {{dca:btc:5}} ({{dcaroi:btc:5}}) sin abrir nunca una posición apalancada, aunque bitcoin ha caído más de un 70% desde un máximo en el pasado y puede volver a hacerlo. Consulta otros periodos en la [calculadora de bitcoin]({lang}/btc/#calc).

## Preguntas frecuentes

**¿Es legal mirar las posiciones de otros traders?** Sí. Las publica la propia Hyperliquid; el rastreador solo lee datos públicos de la blockchain. La identidad real de los traders no se conoce salvo que la revelen.

**¿Las ballenas suelen ganar?** No. La tabla de top traders tiene un botón «los que más perdieron» por algo: cada día algunas de las cuentas más grandes registran las mayores pérdidas.

**¿Qué significa «Hasta la liquidación 5%»?** Que basta con que el precio se mueva un 5% en contra para que Hyperliquid empiece a cerrar la posición a la fuerza y el trader pierda el margen.

**¿Debería copiar la operación de una ballena?** No recomendamos copiar a nadie. No conoces sus otras posiciones, su plan de salida ni su límite de riesgo, y su precio de liquidación no es el tuyo.

## Fuentes

- [Hyperliquid Docs: info endpoint (perpetuals, clearinghouseState)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals) (consultado el 6.12.2026)
- [Hyperliquid Docs: liquidaciones](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- [Decrypt: trader de Hyperliquid liquidado por $100 millones](https://decrypt.co/es/323030/trader-de-hyperliquid-es-liquidado-por-100-millones-tras-desplomarse-su-apuesta-en-bitcoin/)
- [The Block: la ballena de Hyperliquid que ganó $150 millones con un corto, 12 de octubre de 2025](https://www.theblock.co/post/374290/hyperliquid-whale-who-made-150-million-with-short-bet-opens-new-160-million-short)
- [crypto.news: trader vinculado a la ballena pierde $128 millones, 25 de mayo de 2026](https://crypto.news/trader-linked-to-whale-now-down-128-million-after-eth-wipeout/)
- [CoinGecko: el desplome del 10 de octubre](https://www.coingecko.com/learn/october-10-crypto-crash-explained)

Guarda WhatIfStack en favoritos para seguir a las ballenas en directo y únete a [nuestro canal de Telegram](https://t.me/WhatIfStack).

*No es asesoramiento de inversión. Operar con apalancamiento puede hacerte perder todo el depósito muy rápido, y las posiciones de las ballenas no son señales. El enlace a Hyperliquid es un enlace de socio y no cambia tus comisiones.*
