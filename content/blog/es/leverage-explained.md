---
title: "Apalancamiento en trading: qué es y por qué la mayoría pierde con él"
description: El apalancamiento te deja operar con dinero prestado: a 10x, un 5% de movimiento es el 50% de tu dinero. Cómo funciona, un ejemplo, datos oficiales y 3 errores.
date: 2026-12-06T13:45:00Z
category: learn
track: trading
step: 10
assets: btc, eth, spy
stat: 74–89%
stat_label: de las cuentas minoristas de CFD perdieron dinero en los datos que revisó ESMA antes de limitar el apalancamiento en 2018
---
**¿Qué es el apalancamiento?** Apalancarse significa operar con **dinero prestado** además del tuyo. Con un apalancamiento de 10x, 100 $ de tu dinero controlan una posición de 1.000 $. Así, cada movimiento del precio golpea a **tu** dinero 10 veces más fuerte, tanto las ganancias como las pérdidas. Si la pérdida se come tu depósito, el exchange cierra la operación automáticamente (una **liquidación**) y el dinero desaparece.

> **Puntos clave**
> - El apalancamiento multiplica el resultado, no tu habilidad: a 10x, un movimiento del 5% en tu contra te cuesta el 50% de tu dinero, y uno de ~10% puede borrarlo.
> - Los reguladores comprobaron que la mayoría de los traders de a pie que usan productos apalancados pierden dinero; por eso Europa limitó a 2:1 el apalancamiento minorista en CFD de criptomonedas.
> - Las comisiones y el funding se cobran sobre **toda** la posición, no sobre tu propio dinero, así que también crecen con el apalancamiento.

## La idea en un minuto

Tu propio dinero en una operación apalancada se llama **margen** (un depósito que garantiza el préstamo). El exchange o el bróker te presta el resto. «10x» o «10:1» significa que la posición es 10 veces tu margen.

- Posición **+10%** a 10x → tu margen **+100%**.
- Posición **−10%** a 10x → tu margen **−100%**: liquidado, normalmente incluso un poco antes, porque el exchange se guarda un pequeño colchón de seguridad.

El apalancamiento aparece con distintos nombres: **trading con margen** (pedir prestado a un bróker para comprar más acciones), **futuros y contratos perpetuos** en los exchanges de cripto y **CFD** (contratos por diferencia: apuestas sobre un precio que venden los brókeres). En EE. UU., un bróker normalmente puede prestarte como mucho el 50% de una compra de acciones (es decir, unas 2x) y puede vender tus acciones sin preguntarte si tu cuenta baja demasiado, según la web para inversores de la SEC. Los exchanges de cripto ofrecen a menudo 50x, 100x o más.

En 2018 el regulador europeo ESMA limitó el apalancamiento de los clientes minoristas en CFD: **30:1** para los principales pares de divisas, **20:1** para el oro y los principales índices, **5:1** para acciones individuales y **2:1** para criptomonedas, además de un cierre automático cuando tu margen cae a la mitad de lo exigido y una protección para no perder más que tu depósito.

## Paso a paso: antes de usar apalancamiento

1. **Paso 1 — Encuentra el ajuste de apalancamiento.** En la pantalla de futuros suele ser un botón como «10x» o «Cross 20x» junto al formulario de la orden. Antes de nada, bájalo a **1x–2x**; muchas apps empiezan con un valor alto por defecto.
2. **Paso 2 — Elige margen «aislado».** Aislado significa que solo puedes perder el dinero de esa operación; el margen «cruzado» puede usar todo el saldo de tu cuenta para mantener abierta una operación perdedora.
3. **Paso 3 — Lee el precio de liquidación.** El formulario muestra «Liq. price» antes de confirmar. Pregúntate: ¿a qué distancia está del precio de hoy? Si las oscilaciones diarias normales pueden alcanzarlo, la operación es demasiado grande.
4. **Paso 4 — Calcula el tamaño desde el stop, no desde el apalancamiento.** Decide dónde sales (mira [stop-loss y take-profit]({lang}/blog/stop-loss-and-take-profit/)) y mantén la pérdida en ese stop en torno al 1% de tu cuenta ([la regla del 1%]({lang}/blog/position-size-and-the-1-percent-rule/)).
5. **Paso 5 — Revisa los costes.** Mira la comisión de trading y la tasa de funding (un pago periódico entre traders en largo y en corto en los contratos perpetuos). Se cobran sobre la posición completa.

## Un ejemplo con números

Tienes **1.000 $** y bitcoin cotiza a 100.000 $ (número redondo para las cuentas).

| | Sin apalancamiento | Apalancamiento 10x |
|---|---|---|
| Tamaño de la posición | 1.000 $ | 10.000 $ |
| Bitcoin **+5%** | +50 $ (+5%) | +500 $ (+50%) |
| Bitcoin **−5%** | −50 $ (−5%) | −500 $ (−50%) |
| Bitcoin **−10%** | −100 $ (−10%) | unos −1.000 $: **liquidado** |
| Comisión 0,05% al abrir + 0,05% al cerrar | 1 $ | 10 $ |

Sin apalancamiento, una caída del 10% es un mal día y puedes esperar. A 10x, esa misma caída acaba con la operación, aunque el precio se recupere del todo a la mañana siguiente.

¿Cómo de grandes son los movimientos reales? Bitcoin ahora mismo: {{price:btc}}, {{fromath:btc}} desde su récord. Ha tenido oscilaciones diarias del 5–10% muchas veces en su historia.

¿Qué hacen ahora mismo con el apalancamiento los mayores traders? Posiciones largas y cortas de las ballenas en BTC, en directo: [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Cuidado**
> - **La publicidad de «100x».** Un apalancamiento máximo alto es una cifra de marketing. A 100x, un movimiento del 1% en tu contra puede liquidar la posición.
> - **Meter más dinero para salvar una operación perdedora.** Añadir margen para evitar la liquidación a menudo solo agranda la pérdida final.
> - **Copiar «señales» y gurús apalancados.** Las capturas de operaciones con +500% esconden las cuentas liquidadas. Nadie puede prometerte beneficios.

## Qué significa si compras de forma periódica

Si compras un poco cada mes y mantienes, por ejemplo [bitcoin]({lang}/btc/) o un [fondo del S&P 500]({lang}/spy/), no necesitas apalancamiento en absoluto. Sin apalancamiento no te pueden liquidar: un desplome duele, pero sigues teniendo lo que compraste y puedes esperar. El apalancamiento convierte un plan a largo plazo en una carrera contra el reloj. Si quieres aprender trading, empieza con una pequeña cantidad aparte y a 1x.

Sigue en WhatIfStack: mira cómo abren y cierran posiciones apalancadas los grandes traders en el [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/), lee la [sección de Trading]({lang}/trading/), compara [exchanges]({lang}/exchanges/), sigue tu dinero en [tu cartera]({lang}/me/) y encuentra todas las lecciones en la [página Aprender]({lang}/learn/).

## Fuentes

- [ESMA: ESMA acuerda prohibir las opciones binarias y restringir los CFD para proteger a los inversores minoristas (marzo de 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [ESMA: ESMA adopta las medidas definitivas de intervención sobre CFD y opciones binarias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)
- [Investor.gov (SEC): boletín para inversores — cómo funcionan las cuentas de margen](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-understanding-margin-accounts)
- [FINRA: cuentas de margen — temas clave](https://www.finra.org/rules-guidance/key-topics/margin-accounts)

*No es asesoramiento de inversión.*
