---
title: Interés compuesto explicado con ejemplos reales
description: El interés compuesto explicado fácil: la fórmula, por qué el tiempo pesa más que la cantidad y depósitos bancarios vs fondos indexados con datos reales.
date: 2026-11-16
category: learn
track: start
step: 6
stat: $76,123
stat_label: en lo que se convierten 10.000 $ en 30 años a un 7% anual ilustrativo, sin aportar nada más (cálculo de WhatIfStack)
assets: spy, qqq, gold
---
El **interés compuesto** ocurre cuando tu dinero genera una rentabilidad y luego esa rentabilidad también empieza a generar rentabilidad. Es "interés sobre interés" y, a largo plazo, hace la mayor parte del trabajo al invertir.

> **Lo esencial**
> - Con el interés compuesto, las ganancias generan ganancias: 10.000 $ a un 7% anual ilustrativo llegan a unos 19.700 $ en 10 años, pero a unos 76.100 $ en 30. La mayor parte del crecimiento llega al final.
> - Regla del 72: divide 72 entre la tasa anual y sabrás en cuántos años se duplica tu dinero (7% → unos 10 años).
> - Las comisiones también se componen: un 1% anual dejaría esos 76.100 $ en unos 57.400 $, casi una cuarta parte menos.

Esta guía explica la idea sin matemáticas complicadas, muestra ejemplos reales y explica por qué empezar pronto suele importar más que empezar con mucho.

## La idea en un ejemplo

Imagina que pones 1.000 $ en algo que crece un 10% al año.

- Tras el año 1: 1.000 $ + 100 $ = **1.100 $**.
- Tras el año 2: 1.100 $ + 110 $ = **1.210 $** (los 10 $ extra son interés sobre el interés del año anterior).
- Tras el año 3: 1.210 $ + 121 $ = **1.331 $**.

Cada año la ganancia es un poco mayor, porque se calcula sobre una cantidad más grande. Con interés **simple** recibirías 100 $ cada año, siempre. Con interés **compuesto** la ganancia anual no deja de crecer.

Estas cifras son solo una ilustración: las inversiones reales no crecen un porcentaje fijo cada año.

## La fórmula en palabras sencillas

La fórmula clásica es:

> Cantidad final = Cantidad inicial × (1 + tasa anual) ^ número de años

En palabras: toma tu dinero, multiplícalo por "uno más la tasa" y repítelo una vez por cada año.

Un atajo mental rápido es la **regla del 72**: divide 72 entre la tasa anual para estimar cuántos años tarda en duplicarse.

- 4% al año → unos 18 años para duplicarse.
- 6% al año → unos 12 años.
- 8% al año → unos 9 años.

No hace falta calcularlo a mano: nuestra [calculadora de interés compuesto]({lang}/compound-interest/) lo hace con cualquier cantidad, tasa, plazo y aportación mensual.

## Lo que más importa es el tiempo

El interés compuesto es lento al principio y rápido después. La mayor parte del crecimiento llega en los últimos años. Por eso **el tiempo en el mercado** suele ganar a una cantidad algo mayor.

Compara a dos personas que ganan un 7% anual ilustrativo:

- **Ana** invierte 200 $ al mes de los 25 a los 35 años (10 años), luego para y deja crecer el dinero hasta los 65.
- **Benito** empieza a los 35 e invierte 200 $ al mes durante 30 años, hasta los 65.

Benito aporta el triple de dinero (72.000 $ frente a 24.000 $). Aun así, a los 65 Ana acaba con más o menos lo mismo (en este ejemplo, algo más), porque su dinero tuvo 10 años extra para crecer. Prueba tus propias cifras en la [calculadora del millonario]({lang}/millionaire/), que muestra cuánto tardaría una cantidad mensual en alcanzar un objetivo.

La lección no es "ya es tarde para ti". Es que el mejor momento para empezar suele ser lo antes posible, con la cantidad que puedas mantener.

## Aportaciones mensuales: interés compuesto más disciplina

En la vida real, la mayoría no invierte una suma de golpe. Añade dinero cada mes. Así se combinan dos fuerzas:

1. **Tus aportaciones**: la parte que controlas.
2. **El interés compuesto**: la rentabilidad de todo lo ya invertido.

Al principio, las aportaciones hacen casi todo el trabajo. Tras 10–20 años, la rentabilidad de lo acumulado puede superar lo que añades cada año. Es la misma idea que hay detrás del DCA (inversión periódica), que puedes probar en nuestra [calculadora DCA]({lang}/compare/).

## Depósitos bancarios vs fondos indexados

Ambos pueden crecer con interés compuesto, pero se comportan de forma muy distinta.

### Cuentas de ahorro y depósitos a plazo

- **Ventajas:** tasa previsible, bajo riesgo, a menudo protegidos por un fondo de garantía de depósitos hasta un límite.
- **Inconvenientes:** las tasas suelen ser modestas y cambian con la política del banco central. Descontando la **inflación**, el crecimiento real puede ser casi cero o incluso negativo.

### Fondos indexados (por ejemplo, un fondo del S&P 500)

- **Ventajas:** tienes un trocito de cientos de empresas, y sus beneficios y dividendos han crecido históricamente a largo plazo.
- **Inconvenientes:** no hay tasa fija. Los precios caen algunos años, a veces un tercio o más, y los resultados pasados no garantizan el futuro.

### Un ejemplo real

Esto es lo que valdrían 10 $ al día invertidos en el S&P 500 (SPY) tras 10 años, según precios históricos reales:

- Valor hoy: **{{dca:spy:10}}**
- Cantidad invertida: {{dcainv:10}}
- Rentabilidad: {{dcaroi:spy:10}}

Y 1.000 $ invertidos de una sola vez hace 10 años valdrían hoy unos {{lump:spy:10}} ({{lumproi:spy:10}}). Estas cifras se actualizan con cada cierre de mercado y no incluyen comisiones, impuestos ni dividendos.

{{table:spy,qqq,gold:10}}

## La inflación: el interés compuesto al revés

La inflación también se compone, pero en tu contra. Si los precios suben un 3% al año, el dinero en efectivo pierde aproximadamente una cuarta parte de su poder de compra en unos 10 años. Mira cómo ha sido en tu país con nuestra [calculadora de inflación]({lang}/inflation/).

Por eso, al comparar opciones, fíjate en la rentabilidad **real**: el crecimiento después de la inflación.

> **⚠️ Cuidado**
> - **Comisiones que parecen pequeñas.** 10.000 $ durante 30 años al 7% → unos 76.100 $; lo mismo al 6% (comisión del 1% anual) → unos 57.400 $. Revisa la comisión antes de comprar (mira [cómo elegir un ETF]({lang}/blog/how-to-choose-an-etf/)).
> - **Parar la bola de nieve.** Retirar antes de tiempo o vender por pánico tras un desplome reinicia el interés compuesto desde una cantidad menor.
> - **Rentabilidades altas «garantizadas».** Un 2–3% fijo al mes suena a magia del interés compuesto: es una señal clásica de estafa.

## Paso a paso: mira tu propia bola de nieve en 2 minutos

**Paso 1 — Abre nuestra [calculadora de interés compuesto]({lang}/compound-interest/).** No hace falta registrarse.

**Paso 2 — Pon tus cifras reales.** La cantidad inicial (puede ser 0) y lo que puedes aportar cada mes sin agobios.

**Paso 3 — Elige una tasa anual modesta.** Prueba una prudente y otra optimista, por ejemplo 4% y 7%. Nadie conoce la rentabilidad futura real; un rango es más honesto que un solo número.

**Paso 4 — Fija los años.** Prueba con 10, 20 y 30. Fíjate cómo la línea se curva hacia arriba en los últimos años: esa curva es el interés compuesto.

**Paso 5 — Compara con la realidad.** La calculadora supone una tasa constante, pero los mercados suben y bajan. Mira qué dieron las compras mensuales reales en la lección sobre [DCA]({lang}/blog/dca-buying-a-little-every-month/) y en páginas de activos como el [fondo del S&P 500]({lang}/spy/).

**Ejemplo con números.** 100 $ al mes durante 30 años a un 7% anual ilustrativo: aportas 36.000 $ y el total sería de unos **122.700 $**. Casi 87.000 $ son crecimiento, no tus aportaciones. (Cálculo de WhatIfStack con capitalización mensual; la rentabilidad real varía y puede ser negativa.)

## Cómo aprovechar el interés compuesto en la práctica

1. Empieza con una cantidad que puedas aportar cada mes, incluso en años malos.
2. Automatízalo para que ocurra sin tener que decidir.
3. Mantén los costes bajos.
4. Reinvierte dividendos e intereses en lugar de gastarlos.
5. Dale tiempo: piensa en décadas, no en meses.

{{card:spy}}

Sigue en WhatIfStack: calcula tus cifras en la [calculadora de interés compuesto]({lang}/compound-interest/), mira cómo la inflación se comió el dinero en tu país con la [calculadora de inflación]({lang}/inflation/), sigue tus compras en [tu cartera]({lang}/me/) y encuentra todas las lecciones en la [página Aprender]({lang}/learn/).

## Preguntas frecuentes

### ¿Qué diferencia hay entre el interés simple y el compuesto?

El interés simple se paga solo sobre la cantidad inicial. El compuesto se paga sobre la cantidad inicial más todos los intereses ya ganados, así que el crecimiento se acelera con el tiempo.

### ¿Las acciones pagan interés compuesto?

No pagan intereses como tal, pero el efecto compuesto sigue funcionando: el crecimiento de las empresas y los dividendos reinvertidos se suman a las ganancias pasadas. A diferencia de un depósito, la rentabilidad no es fija y puede ser negativa.

### ¿Con qué frecuencia debería capitalizarse el interés?

Capitalizar más a menudo (mensual frente a anual) ayuda un poco, pero la tasa y el número de años importan mucho más.

### ¿Es tarde para empezar a los 40 o a los 50?

No necesariamente. Tienes menos años para que el dinero crezca, así que las aportaciones periódicas y los costes bajos importan más. Una calculadora ayuda a fijar expectativas realistas.

## Fuentes

- [Investor.gov (SEC de EE. UU.) — Calculadora y explicación del interés compuesto](https://www.investor.gov/financial-tools-calculators/calculators/compound-interest-calculator)
- [Investor.gov (SEC de EE. UU.) — Regla del 72](https://www.investor.gov/introduction-investing/investing-basics/glossary/rule-72)
- Cálculo de WhatIfStack: 10.000 $ × 1,07^30 ≈ 76.123 $; × 1,06^30 ≈ 57.435 $; 100 $/mes al 7%/12 durante 360 meses ≈ 122.709 $.
- Precios del S&P 500 (SPY): datos de mercado de WhatIfStack, cierres mensuales

*No es asesoramiento de inversión. Los ejemplos con tasas fijas son ilustraciones; las inversiones reales pueden perder valor.*
