---
title: ¿Es seguro Ethereum? La Fundación declara insegura BN254 y pide salir de Tornado Cash
description: ¿Es seguro Ethereum? El 6 de diciembre la Ethereum Foundation declaró insegura la curva BN254 y pidió salir de Tornado Cash; quien tiene ETH no debe hacer nada.
date: 2026-12-06 18:30
tags: ethereum, hacks, defi
assets: eth, torn
---
Ethereum en sí es seguro, dice la Ethereum Foundation, pero una pieza de criptografía que usan muchas aplicaciones construidas sobre él no lo es. El domingo 6 de diciembre, los investigadores de la Fundación Justin Drake y Antonio Sanso dijeron que la curva elíptica BN254 «debe considerarse insegura a partir de ahora», incluso frente a ordenadores normales, y pidieron a los usuarios de Tornado Cash que retiren con calma sus depósitos en las próximas semanas.

## Qué pasó

- **14:12 UTC.** La Fundación publicó un aviso de seguridad: ya no se puede confiar en BN254 (también llamada alt_bn128), que se usa para verificar pruebas de conocimiento cero (zero-knowledge proofs). No se ha informado de ningún ataque ni de fondos robados.
- **A quién afecta.** A Tornado Cash, cuyos contratos no se pueden modificar, y a las aplicaciones de privacidad RAILGUN (unos 100 millones de dólares) y Privacy Pools. A los rollups y puentes que usan pruebas con BN254 se les pidió revisar sus salvaguardas; Drake dijo que ninguno de los que revisó dependía solo de BN254.
- **A quién no.** A la red principal de Ethereum, a ETH y los tokens en wallets normales ni a la mayoría de las aplicaciones: no hace falta hacer nada.
- **Movimiento de dinero.** Los cuatro pools de ETH de Tornado Cash tenían unos 306.500 ETH (unos 444 millones de dólares) hacia las 17:00 UTC; en las tres primeras horas salieron unos 5.150 ETH de los dos pools más grandes, según The Block.

## ¿Están seguros mis ETH? ¿Y por qué ahora?

Si tienes ETH en un exchange o en una wallet normal, según la Fundación no cambia nada para ti. El riesgo está en las aplicaciones donde una sola prueba falsificada podría permitir a un atacante retirar dinero que no es suyo. El aviso llegó un día después de que OpenAI y Anthropic dijeran que modelos de IA aún no publicados habían encontrado debilidades antiguas en algunos cifrados; no se ha dicho quién encontró el fallo de BN254, pero Drake espera que los modelos de IA públicos lleguen a los mismos resultados en cuestión de meses. Cuidado con webs falsas de «Tornado Cash» y con los «servicios de recuperación»: nunca compartas tu nota de depósito (deposit note).

El ether rebotó el domingo junto con el resto del mercado: unos 1.450 dólares a las 17:00 UTC, alrededor de un 10% más que un día antes. Ahora cotiza a {{price:eth}} ({{chg1y:eth}} en 12 meses), muy por debajo de su récord de {{ath:eth}} ({{athd:eth}}); consulta la [página de distancia al máximo]({lang}/ath/). Contexto: [por qué cae el bitcoin]({lang}/news/why-is-bitcoin-crashing-today-quantum-december-2026/).

{{whales:ETH}}

¿Qué hacen los grandes traders? Las posiciones largas y cortas de las ballenas en ETH, en directo: [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/).

## Qué significa si compras con regularidad

$10 al día en ether durante los últimos 5 años —{{dcainv:5}} en total— valen hoy {{dca:eth:5}} ({{dcaroi:eth:5}}); el mismo plan en bitcoin: {{dca:btc:5}} ({{dcaroi:btc:5}}). Es historia, no una previsión: compáralo en la [calculadora DCA]({lang}/compare/).

## Fuentes

- [Ethereum Foundation Blog — A security warning about the BN254 curve](https://blog.ethereum.org/2026/12/06/bn254-security-warning)
- [The Block — Ethereum Foundation says widely used cryptography is weak, urges Tornado Cash users to withdraw funds](https://www.theblock.co/news/ecosystems/2026-12-06-ethereum-foundation-says-widely-used-cryptography-is-weak-urges-tornado-cash-users-to-withdraw-funds-450811)
- [crypto.news — Ethereum Foundation declares BN254 insecure](https://crypto.news/ethereum-foundation-bn254-security-warning-tornado/)

*No es asesoramiento de inversión.*
