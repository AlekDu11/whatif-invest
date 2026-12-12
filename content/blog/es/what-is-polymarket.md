---
title: "Qué es Polymarket y cómo funcionan los mercados de predicción, en 6 pasos"
description: Qué es Polymarket y cómo funciona: acciones de 1¢ a 1 $, el precio como probabilidad, comisiones, cómo se resuelve y en qué países está bloqueado.
date: 2026-12-12 10:45
category: guides
tags: polymarket, prediction-markets, crypto
assets: btc
stat: 1 $
stat_label: paga una acción ganadora
---
Polymarket es el mayor mercado de predicción con criptomonedas: una web donde la gente compra y vende acciones de «Sí» y «No» sobre preguntas reales, como una elección, una decisión de tipos de la Fed o el precio del Bitcoin en una fecha. Cada acción cotiza entre 1 centavo y 1 dólar, paga exactamente 1 $ si su respuesta acierta y 0 $ si falla, así que el precio funciona como la probabilidad que estima el público.

> **Puntos clave**
> - Una acción «Sí» a 40 centavos significa que el mercado da cerca de un 40% de probabilidad. Si ocurre, cada acción paga 1 $; si no, se pierden los 40 centavos.
> - Los *makers* no pagan comisión; los *takers* pagan una comisión que depende de la categoría y es máxima cerca de 50 centavos. Los mercados de geopolítica no tienen comisión (página de comisiones de Polymarket, consultada el 12.12.2026).
> - En **España Polymarket está bloqueado** desde el 26 de mayo de 2026 por la Dirección General de Ordenación del Juego; también Argentina y Colombia lo han bloqueado, y la propia Polymarket limita a «solo cerrar» unos 40 países.

## Cómo funciona un mercado de predicción

Cada mercado es una pregunta con fecha de cierre y reglas escritas: qué cuenta como «Sí», qué fuente decide y qué pasa si el evento se cancela. Hay dos tipos de acciones, y un «Sí» más un «No» valen siempre 1 $ juntos, porque exactamente una de las dos pagará.

Los precios se mueven porque la gente negocia entre sí, no contra la casa. Si más personas creen que el «Sí» es probable, lo compran y suben su precio —por ejemplo de 40 a 55 centavos— y el «No» baja a unos 45. Puedes vender antes del final al precio del momento, sin esperar al resultado.

Un ejemplo sencillo:

| | Compras 100 «Sí» a 40¢ | Coste 40 $ |
|---|---|---|
| Ocurre el «Sí» | 100 × 1 $ = 100 $ | ganancia 60 $ |
| Ocurre el «No» | las acciones valen 0 $ | pérdida 40 $ |
| Vendes antes a 55¢ | 100 × 55¢ = 55 $ | ganancia 15 $ antes de comisiones |

Ese es todo el mecanismo. Parece inversión, pero muchos países lo tratan legalmente como apuesta, y por eso las reglas cambian tanto de un país a otro.

## Comisiones: el *maker* no paga, el *taker* paga más cerca de 50¢

Según la página de comisiones de Polymarket (consultada el 12.12.2026), quien deja una orden limitada en el libro (*maker*) no paga nada. Quien ejecuta al momento (*taker*) paga `acciones × tasa × precio × (1 − precio)`. La tasa depende de la categoría: ahora es 0,05 en elecciones, deportes, finanzas, tecnología y mercados de Bitcoin de 5 y 15 minutos; 0,01 en la mayoría de otros mercados cripto, economía, cultura y clima; y 0 en geopolítica.

Con 100 acciones a 50 centavos y tasa 0,05, la comisión es 1,25 $ sobre 50 $, un 2,5%. Con 0,01 son 0,25 $. Hacia los extremos baja: a 10 o 90 centavos es cerca de un tercio. Polymarket no cobra por depositar ni retirar, aunque el exchange o la tarjeta que uses pueden cobrar lo suyo. Las tasas cambiaron varias veces en 2026, así que revisa la página antes de una operación grande.

## Quién decide el resultado

La mayoría de mercados se liquida con UMA, un «oráculo optimista» independiente. Según la documentación de Polymarket, tras el evento cualquiera puede proponer el resultado depositando una fianza (normalmente 750 $). Si nadie lo disputa en 2 horas, el mercado se resuelve. Si hay disputa, empieza una segunda ronda, y una segunda disputa va a votación de los poseedores del token de UMA: entre 4 y 6 días en total. Las acciones ganadoras se canjean por 1 $, las perdedoras por 0 $, y un resultado «desconocido / 50-50» paga 50 centavos por acción.

Lee siempre las reglas del mercado: muchas polémicas en Polymarket nacen de la redacción —qué cuenta como «anunciado», qué zona horaria, qué fuente—.

## Dónde está disponible y dónde no

**España.** El 26 de mayo de 2026 el BOE publicó la orden de la Dirección General de Ordenación del Juego que bloquea Polymarket y Kalshi en todo el país por operar sin licencia española de juego; el regulador también citó la falta de verificación de identidad, control de menores y autoexclusión. Desde España no se puede usar legalmente y por eso **no incluimos enlace a Polymarket en este artículo**.

**Latinoamérica.** Argentina impuso un bloqueo judicial en marzo de 2026 y Polymarket la tiene además en «solo cerrar»; Brasil la bloqueó en abril de 2026; en Colombia Coljuegos pidió bloquearla en septiembre de 2025. En México no consta un bloqueo, pero especialistas del sector citados por Bloomberg Línea (6.07.2026) consideran que una plataforma de apuestas con dinero real necesitaría autorización de juego allí. Si vives en otro país, comprueba primero a tu regulador de juego o financiero.

**La lista de Polymarket** (página de restricciones, actualizada la semana del 11.12.2026): bloqueo total en Cuba, Irán, Corea del Norte, Siria y las zonas ocupadas de Ucrania; «solo cerrar» en unos 40 lugares, entre ellos Estados Unidos, Reino Unido, Alemania, Francia, Italia, Venezuela, Nicaragua, Argentina y Brasil. En Estados Unidos existe aparte Polymarket US, regulada por la CFTC.

Usar una VPN para saltarse estas reglas viola los términos de Polymarket, puede congelar la cuenta con el dinero dentro y en algunos países es una infracción. No lo hagas.

## Cómo empezar, solo si es legal donde vives

1. **Comprueba tu país** en la página de restricciones de Polymarket y con tu regulador. Debes ser mayor de 18 años (o de la edad legal en tu país).
2. **Regístrate en polymarket.com** con correo o con un monedero cripto.
3. **Deposita poco.** Se opera con pUSD, un dólar digital en la red Polygon respaldado 1:1 por USDC; puedes enviar USDC u otra cripto desde un exchange y el puente lo convierte solo. Para comparar exchanges, mira nuestra [página de exchanges]({lang}/exchanges/).
4. **Elige un mercado que entiendas** y lee sus reglas y su fecha de cierre.
5. **Usa una orden limitada**: como *maker* no pagas comisión.
6. **Decide la salida de antemano** y nunca añadas dinero para «recuperar» una pérdida.

## Cuidado con esto

- **Puedes perder todo lo apostado.** Si la respuesta es «No», tus acciones «Sí» valen cero.
- **El precio no es la verdad.** Un mercado al 90% también puede fallar, y uno con poco volumen lo mueve un solo operador grande.
- **Seguridad.** El 29 de octubre de 2026 Polymarket puso su plataforma internacional en modo «solo cancelar» después de que un script de terceros con código malicioso vaciara fondos de algunos usuarios; dijo que los compensaría.
- **Falsos airdrops.** Aún no hay token POLY oficial ni fecha: lee [lo que se sabe del airdrop de POLY]({lang}/blog/polymarket-airdrop-poly/). Cualquier enlace para «reclamar POLY» es una estafa hasta que lo diga polymarket.com.
- **Impuestos.** Las ganancias pueden tributar como juego o como ganancia patrimonial según el país: consulta nuestras [páginas de impuestos]({lang}/taxes/).

## Qué significa si compras con regularidad

Un mercado de predicción premia acertar un evento en una fecha; la compra periódica premia la paciencia durante años. Son juegos distintos. Si pruebas Polymarket donde sea legal, usa dinero de ocio, no tu presupuesto mensual de inversión. Como referencia: 10 $ al día en Bitcoin durante el último año convirtieron {{dcainv:1}} en {{dca:btc:1}} ({{dcaroi:btc:1}}), y en 5 años {{dcainv:5}} se volvieron {{dca:btc:5}}, con caídas de más del 50% por el camino que había que aguantar. Haz tus cuentas en la [calculadora de Bitcoin]({lang}/btc/#calc).

## Preguntas frecuentes

### ¿Es legal Polymarket en España?

No. Desde el 26 de mayo de 2026 está bloqueado por la Dirección General de Ordenación del Juego por operar sin licencia de juego española.

### ¿Polymarket es apuesta o inversión?

Técnicamente compras acciones a otros usuarios, pero reguladores como el español, el portugués, el belga o el francés lo tratan como juego. Considéralo una apuesta con una pérdida máxima conocida: lo que pagaste.

### ¿Cómo gana dinero Polymarket?

Con las comisiones de los *takers*, que dependen de la categoría y son mayores cuando el precio está cerca de 50 centavos. Parte vuelve a los creadores de mercado como reembolsos.

### ¿Puedo perder más de lo que pongo?

No. Las acciones «Sí»/«No» normales no tienen apalancamiento: lo máximo que pierdes es lo que pagaste más las comisiones.

## Fuentes

- [Polymarket Help — Restricciones geográficas (consultado el 12.12.2026)](https://help.polymarket.com/en/articles/13364163-geographic-restrictions)
- [Polymarket Docs — Comisiones (consultado el 12.12.2026)](https://docs.polymarket.com/programs/fee-and-rebate-changes-november-2026)
- [Polymarket Docs — Resolución de mercados (consultado el 12.12.2026)](https://docs.polymarket.com/concepts/resolution)
- [The Block — España bloquea Polymarket y Kalshi (26.05.2026)](https://www.theblock.co/post/402620/spain-blocks-polymarket-kalshi-for-operating-without-licenses-amid-widening-global-crackdown-on-prediction-markets)
- [Bloomberg Línea — Los bloqueos en América Latina (6.07.2026)](https://www.bloomberglinea.com/mercados/el-boom-de-polymarket-y-kalshi-apunta-a-us1-billon-pero-enfrenta-bloqueos-en-america-latina/)
- [Coinperps — bloqueos nacionales de Polymarket (consultado el 12.12.2026)](https://www.coinperps.com/learn/polymarket-restricted-countries)

Guarda WhatIfStack en marcadores para más guías claras y únete a [nuestro canal de Telegram](https://t.me/WhatIfStack) para noticias de mercado.

*No es asesoramiento de inversión ni de apuestas. Los mercados de predicción son solo para mayores de 18 años y puedes perder todo lo apostado. Este artículo no contiene enlaces de socio a Polymarket. Las reglas y la disponibilidad cambian: compruébalas en tu país antes de registrarte.*
