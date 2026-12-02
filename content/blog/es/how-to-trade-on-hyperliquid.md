---
title: "Cómo operar en Hyperliquid paso a paso: 7 pasos y comisión del 0,045%"
description: Cómo usar Hyperliquid: quién puede, monedero, depósito de USDC, primera operación con poco apalancamiento, liquidación, comisiones y retiro.
date: 2026-12-02 10:45
category: guides
tags: hyperliquid, trading
assets: hype, btc
stat: 0,045%
stat_label: comisión taker en perpetuos de Hyperliquid, nivel base (2.12.2026)
---
Para operar en Hyperliquid conectas un monedero cripto (o entras con tu e-mail), depositas al menos 5 USDC y abres una posición larga o corta en un futuro perpetuo, sin formularios ni verificación de identidad. Es rápido y barato, pero el producto principal es el trading con apalancamiento, así que la primera lección honesta es cómo evitar la liquidación.

> **Puntos clave**
> - La comisión base de Hyperliquid en futuros perpetuos era del 0,045% para órdenes a mercado y del 0,015% para órdenes limitadas que esperan en el libro (página de comisiones, consultada el 2 de diciembre de 2026).
> - El depósito mínimo es de 5 USDC; con un monedero, un depósito menor se pierde, según la documentación oficial.
> - Los términos de Hyperliquid excluyen a residentes de Estados Unidos, de Ontario (Canadá) y de territorios sancionados.

## Qué es Hyperliquid

Hyperliquid es un exchange descentralizado (DEX) con su propia blockchain. Su producto más conocido son los **futuros perpetuos** («perps»): contratos que siguen el precio de BTC, ETH, HYPE y muchas otras monedas sin fecha de vencimiento. Puedes apostar a que sube (largo) o a que baja (corto) y usar apalancamiento, es decir, exposición prestada que multiplica tanto las ganancias como las pérdidas. También tiene un mercado spot donde simplemente compras tokens.

Al ser un DEX, nadie custodia tu cuenta: tu monedero es tu usuario y cada operación queda registrada en la cadena. Por eso las posiciones de las ballenas son públicas y puedes verlas en directo en nuestro [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/).

{{whales:BTC}}

## Quién puede usarlo

Los términos de uso de Hyperliquid (versión del 15 de junio de 2026) consideran «personas restringidas» a los residentes de **Estados Unidos**, de la provincia canadiense de **Ontario** y de territorios bajo sanciones o control de exportaciones (por ejemplo Cuba, Irán, Corea del Norte, Siria y las regiones ocupadas de Crimea, Donetsk y Lugansk). Si vives allí, no es para ti, y no explicamos cómo saltarse la restricción. En España y Latinoamérica se aplican las normas locales sobre derivados cripto, y Hyperliquid no es un intermediario supervisado por la CNMV ni por otro regulador, así que no hay protección del inversor.

## Paso a paso: tu primera operación

1. **Elige cómo entrar.** Con un monedero EVM (la documentación sugiere Rabby; también sirven MetaMask, Coinbase Wallet y WalletConnect) o con tu e-mail. Con monedero, apunta la frase de recuperación en papel y no se la des a nadie: quien la tiene, tiene tu dinero.
2. **Consigue USDC.** Cómpralos en el exchange que ya uses. Para entrar con monedero necesitas USDC en la red **Arbitrum** y un poco de ETH en Arbitrum para el gas. Las cuentas con e-mail también pueden depositar USDC desde Ethereum, Base o Polygon.
3. **Abre [Hyperliquid](/go/hyperliquid?from=guide-hl&l=es) y pulsa Connect.** Con e-mail, escribe el código de 6 dígitos que recibes. Con monedero, confirma la conexión, pulsa **Enable Trading** y firma: esa firma no cuesta gas.
4. **Deposita.** Introduce el importe y confírmalo en el monedero. Según la documentación, llega en menos de un minuto. Envía al menos 5 USDC y solo USDC en una red admitida.
5. **Primero el apalancamiento y el margen.** Antes de la orden, pulsa el botón de apalancamiento y elige **1x–3x**. Activa el margen **Isolated** (aislado): así una operación perdedora solo puede perder el margen de esa posición y no toda la cuenta (por defecto viene en cross).
6. **Lanza una orden pequeña.** Elige moneda, Long o Short y el tamaño. El margen necesario es el tamaño dividido entre el apalancamiento: una posición de 300 $ a 3x bloquea 100 $. Una orden limitada (tu precio, espera en el libro) es más barata que una a mercado.
7. **Stop-loss y plan de salida.** Pon un stop-loss enseguida y mira el precio de liquidación junto a tu posición. Para sacar el dinero, cierra la posición y usa **Withdraw**: según la documentación, los USDC llegan a tu monedero en Arbitrum en unos 3–4 minutos, y la app muestra cualquier pequeña comisión antes de confirmar.

## Cómo funciona la liquidación

Cada posición tiene un precio de liquidación. Cuando tu capital cae por debajo del margen de mantenimiento (la mitad del margen inicial al apalancamiento máximo de esa moneda), Hyperliquid empieza a cerrar la posición a mercado. Si no basta, la posición pasa a la bóveda liquidadora del protocolo, y según la documentación el margen restante no se devuelve. La liquidación usa el **precio de marca**, que combina precios de grandes exchanges con el libro de Hyperliquid, así que puede saltar aunque la última operación en pantalla parezca normal.

En números sencillos: con 10x, un movimiento de alrededor del 10% en tu contra borra el margen; con 2x hace falta cerca de un 50%. Poco apalancamiento te deja margen para equivocarte.

## Cuánto cuesta

| Comisión (nivel base, 2 de diciembre de 2026) | Perpetuos | Spot |
|---|---|---|
| Taker (orden a mercado) | 0,045% | 0,070% |
| Maker (orden limitada en el libro) | 0,015% | 0,040% |

Una posición de 1.000 $ abierta y cerrada a mercado cuesta unos 0,90 $ en comisiones. Además están los **pagos de financiación (funding)** entre largos y cortos mientras la posición sigue abierta, que según el mercado pagas o cobras. Hacer staking de HYPE da un descuento del 5% (más de 10 HYPE) hasta el 40%, y la página de comisiones dice que los descuentos por referido se aplican al primer volumen de 25 millones de dólares. El token del propio exchange cotiza ahora a {{price:hype}}.

## Cuidado con esto

- **La mayoría de quienes operan con apalancamiento pierde.** Cuando la ESMA restringió en 2018 productos apalancados similares (CFD) para clientes minoristas, los datos de los supervisores mostraban que entre el 74% y el 89% de las cuentas minoristas perdían dinero. Por eso también limitó el apalancamiento de los CFD cripto a 2x.
- **Sin garantía de depósitos ni nadie que deshaga un error.** Una red equivocada o una web falsa y el dinero se pierde. Entra siempre desde tu propio marcador.
- **Abundan los falsos «airdrops de Hyperliquid» y webs de «claim».** La app real nunca pide tu frase de recuperación.
- **Copiar a las ballenas no es una estrategia.** Pueden tener otras posiciones en otro sitio, y su riesgo no es el tuyo.

## Qué significa si compras de forma periódica

El apalancamiento y la compra periódica van en direcciones opuestas. Comprar una cantidad fija cada mes funciona porque no tienes que acertar el momento; una operación apalancada fracasa si te equivocas unas horas. Para comparar: quien puso 10 $ al día en bitcoin durante 5 años invirtió {{dcainv:5}} y hoy tiene {{dca:btc:5}} ({{dcaroi:btc:5}}), sin ningún precio de liquidación, aunque bitcoin ha caído más de un 70% desde un máximo en el pasado. Si pruebas Hyperliquid, que sea una parte pequeña que puedas perder entera, y prueba tu plan en la [calculadora de bitcoin]({lang}/btc/#calc). Otras plataformas y sus ofertas están en nuestra [página de bonos]({lang}/bonuses/).

## Preguntas frecuentes

**¿Hace falta verificar la identidad (KYC) en Hyperliquid?** No. Conectas un monedero o entras con e-mail, sin documentos. Eso también significa que nadie puede recuperar un monedero perdido.

**¿Cuál es el depósito mínimo?** 5 USDC. Con monedero, los depósitos menores se pierden; en cuentas con e-mail, los de entre 1 y 5 USDC se devuelven.

**¿Qué apalancamiento debería usar un principiante?** Hyperliquid permite cualquier número entero hasta el máximo de cada moneda. Empieza con 1x–3x y margen aislado; 1x en un perpetuo se parece a tener la moneda, menos el funding.

**¿Hyperliquid está disponible en mi país?** Sus términos excluyen EE. UU., Ontario y regiones sancionadas. En el resto, revisa las normas y los impuestos de tu país sobre derivados cripto.

## Fuentes

- [Hyperliquid Docs: cómo empezar a operar](https://hyperliquid.gitbook.io/hyperliquid-docs/onboarding/how-to-start-trading) (consultado el 2.12.2026)
- [Hyperliquid Docs: comisiones](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees) (consultado el 2.12.2026)
- [Hyperliquid Docs: liquidaciones](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations) y [margen](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/margining)
- [Hyperliquid Docs: depósitos de USDC](https://hyperliquid.gitbook.io/hyperliquid-docs/support/faq/deposit-or-transfer-issues-missing-lost/deposited-usdc.md)
- [Datawallet: países admitidos y restringidos por Hyperliquid](https://www.datawallet.com/es/crypto/hyperliquid-supported-and-restricted-countries) (resumen de los términos del 15.06.2026)
- [ESMA: restricciones a los CFD para minoristas, 27.03.2018](https://www.esma.europa.eu/node/84933)

Guarda WhatIfStack en marcadores para seguir a las ballenas en directo y únete a [nuestro canal de Telegram](https://t.me/WhatIfStack).

*Esto no es asesoramiento de inversión. El trading apalancado puede hacerte perder todo el depósito muy rápido; los resultados pasados no garantizan rentabilidades futuras. El enlace a Hyperliquid es de afiliado y no cambia tus comisiones.*
