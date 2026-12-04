---
title: Quantum Resistant Ledger (QRL) explicado fácil: firmas basadas en hash desde 2018 y un máximo de 105 millones de monedas
description: QRL en lenguaje sencillo: firmas a prueba de cuánticos, para qué sirve la moneda, el paso a prueba de participación con QRL 2.0, historia, rivales y riesgos.
date: 2026-12-04
kind: analysis
---
**Quantum Resistant Ledger (QRL)** es una blockchain diseñada desde el primer día para resistir los ataques de los futuros ordenadores cuánticos. Su red principal arrancó en junio de 2018, años antes de que lo «poscuántico» se pusiera de moda, y el valor de mercado total de su moneda es hoy de {{mcap:qrl}} ({{rank:qrl}} entre las criptomonedas). Se sigue como una apuesta a que los ordenadores cuánticos acabarán rompiendo la criptografía que protege a bitcoin y a la mayoría de las demás monedas.

> **Claves**
> - QRL firma cada transacción con XMSS, un esquema basado en funciones hash y estandarizado por el IETF (RFC 8391), en lugar de las firmas de curva elíptica que usan Bitcoin y Ethereum.
> - Nunca habrá más de 105 millones de QRL; las nuevas monedas se emiten poco a poco a lo largo de unos dos siglos.
> - QRL 2.0 («Project Zond») lleva la red a la prueba de participación con contratos inteligentes; su segunda testnet se lanzó a principios de 2026 y la red principal espera a las auditorías de seguridad.
> - Su máximo histórico es {{ath:qrl}} ({{athd:qrl}}); hoy el precio está {{fromath:qrl}} por debajo: una moneda pequeña que se mueve con violencia con cada noticia cuántica.

## Cómo funciona

La mayoría de las blockchains demuestran que eres dueño de tus monedas con firmas de curva elíptica. Un ordenador cuántico lo bastante potente que ejecutara el algoritmo de Shor podría, en teoría, deducir la clave privada a partir de la pública y robar las monedas. QRL lo evita con XMSS, una firma construida solo con funciones hash, que no se sabe que los ordenadores cuánticos puedan romper. La contrapartida: cada dirección XMSS puede firmar un número limitado de transacciones y las firmas son mucho más grandes. La red actual de QRL (versión 1) está protegida por prueba de trabajo, que se puede minar con procesadores de ordenador corrientes. QRL 2.0 la sustituye por prueba de participación, firma los bloques con ML-DSA-87 (el algoritmo estandarizado por el NIST antes llamado Dilithium) y añade una máquina virtual derivada de la de Ethereum, para que los desarrolladores puedan ejecutar contratos inteligentes con herramientas conocidas.

## Para qué sirve la moneda

QRL paga las comisiones de las transacciones, recompensa a los mineros que hoy protegen la red y, tras QRL 2.0, la pondrán en staking los validadores. Su valor descansa en una idea: si la amenaza cuántica se hace realidad, una cadena que ya es segura frente a ella podría atraer el dinero y las aplicaciones que abandonen las cadenas más antiguas. Esa idea recibió respaldo externo cuando, en marzo de 2026, investigadores de Google citaron QRL en un artículo como una blockchain que ya es segura frente a la computación cuántica.

## Las cifras actuales

- Precio hoy: {{price:qrl}}
- Máximo histórico: {{ath:qrl}} ({{athd:qrl}}), {{fromath:qrl}} desde él
- Valor de mercado: {{mcap:qrl}} ({{rank:qrl}} entre las criptomonedas)
- Variación del precio en 12 meses: {{chg1y:qrl}}
- 10 $ al día durante 3 años: {{dca:qrl:3}} con {{dcainv:3}} invertidos ({{dcaroi:qrl:3}})

## Su historia

QRL fue fundado por Peter Waterland y vendió sus primeros tokens en una venta colectiva (crowdsale) en 2017. En el auge cripto de enero de 2018 el token llegó a casi 4 $, antes incluso de que existiera su propia red; la red principal se lanzó en junio de 2018. Después el interés se apagó y el precio perdió más del 95%, hasta tocar unos 0,04 $ en diciembre de 2023. El trabajo en QRL 2.0 siguió adelante: una devnet pública en 2022, una testnet beta en 2024, Testnet V1 a principios de 2025 y Testnet V2 a principios de 2026, con auditorías externas iniciadas ese mismo año. El 3 de diciembre de 2026, después de que agencias de EE. UU. pidieran acelerar el paso al cifrado resistente a la computación cuántica, QRL subió casi un 40% en un día.

## Alternativas

Varios proyectos compiten por el mismo relato «a prueba de cuánticos». [Algorand]({lang}/algo/) ya usa firmas poscuánticas Falcon en sus state proofs, y [Starknet]({lang}/strk/) anunció su propia blockchain resistente a la computación cuántica en diciembre de 2026. Las cadenas más grandes, [Bitcoin]({lang}/btc/) y [Ethereum]({lang}/eth/), investigan sus propias actualizaciones: si lo consiguen, la ventaja de QRL por haber llegado primero pesará menos.

## Principales riesgos

- **Grandes vaivenes:** con un valor de mercado pequeño, movimientos del 30–50% en pocos días son habituales, a menudo provocados por titulares.
- **Liquidez:** QRL cotiza en pocos exchanges, así que comprar o vender una cantidad grande puede mover el precio.
- **Ejecución:** QRL 2.0 aún no tiene fecha para su red principal; los retrasos o los hallazgos de las auditorías podrían dañar la confianza.
- **Competencia:** si Bitcoin y Ethereum añaden firmas a prueba de cuánticos, el principal motivo para tener QRL se debilita.
- **Equipo y comunidad pequeños:** el desarrollo depende de un grupo limitado de personas y de fondos.

## Qué significa si compras con regularidad

QRL es una apuesta estrecha y de alto riesgo sobre un único tema tecnológico. Comprar una cantidad fija con regularidad reparte tu precio de entrada en el tiempo, pero no te protege si el proyecto fracasa o el tema pierde interés. Quien quiere exposición suele limitar monedas como esta a una porción muy pequeña de su cartera cripto. Las rentabilidades pasadas no garantizan las futuras.

*No es asesoramiento de inversión.*

## Fuentes

- [The Quantum Resistant Ledger — web oficial y QRL 2.0 (theqrl.org)](https://www.theqrl.org/2/)
- [Celebrating 8 years of QRL — hoja de ruta y estado de las auditorías (theqrl.org, junio de 2026)](https://www.theqrl.org/blog/celebrating-8-years/)
- [RFC 8391: XMSS — eXtended Merkle Signature Scheme (IETF)](https://www.rfc-editor.org/rfc/rfc8391)
- [Precio e historial de Quantum Resistant Ledger (CoinGecko)](https://www.coingecko.com/en/coins/quantum-resistant-ledger)
