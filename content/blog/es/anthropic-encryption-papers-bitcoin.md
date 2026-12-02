---
title: "Bitcoin cayó a 57.873 $ por un rumor de IA: lo que dicen 4 estudios de Anthropic"
description: ¿La IA ha roto el cifrado? Los 4 estudios de Anthropic no afectan a ningún sistema real, pero Bitcoin cayó a 57.873 $ y Cloudflare subió un 11,8%. Qué implica.
date: 2026-12-02
category: ai
tags: ai, anthropic, encryption, quantum, bitcoin, cybersecurity, lattice cryptography
assets: anthropic, btc, eth, panw, net-etf, crwd, zec, qrl
stat: $57,873
stat_label: Mínimo de Bitcoin por el susto del cifrado e IA, 30 de noviembre
---
No, la IA no ha roto el cifrado que protege tu banco ni tus bitcoins. El 30 de noviembre Anthropic publicó cuatro estudios teóricos, elaborados con modelos de Claude aún no lanzados, que muestran un ataque cuántico más rápido contra la criptografía de retículos, las matemáticas en las que se basan los nuevos estándares poscuánticos de Estados Unidos. El ataque necesita un ordenador cuántico que no existe y solo funciona con tamaños de clave muy superiores a los que se usan. Aun así, un fin de semana de rumores hundió a Bitcoin hasta 57.873 $ en Binance, mientras las acciones de ciberseguridad y las de la propia Anthropic se disparaban.

> **Claves**
> - Los cuatro estudios de Anthropic apuntan a la criptografía de retículos (ML-KEM y ML-DSA), no a RSA ni a las firmas de curva elíptica que usan Bitcoin y Ethereum; Anthropic afirma que hoy no tienen consecuencias prácticas en el mundo real.
> - Bitcoin marcó un mínimo de 57.873 $ el 30 de noviembre después de que Elon Musk repitiera el rumor de que un laboratorio de IA había roto RSA-2048, y el 1 de diciembre volvió a superar los 60.000 $.
> - Ese mismo día Cloudflare subió un 11,8%, Palo Alto Networks un 10,1% y Anthropic un 15,86% hasta 106,45 $, su mayor cierre desde su salida a bolsa el 19 de noviembre.

## Qué encontró realmente Anthropic

Los estudios tratan de los "retículos estructurados", las matemáticas que hay detrás de ML-KEM y ML-DSA, dos estándares de cifrado y firma que Estados Unidos aprobó definitivamente en 2024 para proteger los datos frente a los futuros ordenadores cuánticos. Uno de los estudios describe un algoritmo cuántico que ataca estos problemas más rápido que los métodos conocidos hasta ahora, pero solo con tamaños de clave muy por encima de los que se usan en la práctica. Con los tamaños actuales es más lento que los ataques existentes.

Anthropic aseguró que los resultados no afectan a los sistemas de seguridad actuales y que no pueden convertirse en una amenaza práctica para los esquemas más extendidos. También reconoció que el trabajo reduce su confianza a largo plazo en los retículos estructurados. Un grupo externo de criptógrafos, el Cryptography Incident Review Group, que tuvo acceso a los resultados desde el 16 de noviembre, calificó de "galáctica" la potencia de cálculo que necesita el ataque, aunque espera que el método mejore.

El informático Scott Aaronson lo describió como un avance importante en criptoanálisis (el estudio de cómo romper códigos), pero no como un peligro inminente para el cifrado actual.

## Cómo un rumor acabó en una oleada de ventas

El miedo se fue acumulando durante una semana. El 25 de noviembre Aaronson escribió que, según se decía, los laboratorios de IA guardaban "bombas" en criptografía. El 26 de noviembre el Banco de Inglaterra advirtió de que la IA más avanzada podría usarse para explotar debilidades del cifrado. Entre el domingo 29 y el 30 de noviembre, Elon Musk respondió "lo he oído de varias personas" a una publicación que aseguraba que un laboratorio había roto RSA de 2048 bits, el cifrado en el que se apoya buena parte de la banca online.

Bitcoin, que ya vivía su peor mes desde junio de 2022, cayó a 57.873 $ en Binance a última hora del 30 de noviembre. Cuando se publicaron los estudios y quedó claro que no había nada práctico, se recuperó: el 1 de diciembre cotizaba en torno a 61.000 $, alrededor de un 4% por encima del mínimo. Zcash, una moneda de privacidad, subió cerca de un 10% ese día.

Hoy Bitcoin cotiza a **{{price:btc}}** y Ethereum a **{{price:eth}}**.

{{whales:BTC}}

¿Qué están haciendo los grandes traders? Posiciones largas y cortas de las ballenas en BTC, en directo: [rastreador de ballenas de Hyperliquid]({lang}/trading/hyperliquid/).

## Por qué Bitcoin y Ethereum no se ven afectados

Bitcoin y Ethereum firman las transacciones con criptografía de curva elíptica (ECDSA, y Schnorr en el caso de Bitcoin), no con retículos. Rob Hamilton, colaborador de Bitcoin Core, dijo que los estudios tienen "impacto cero" en Bitcoin. El criptógrafo Dev Ojha señaló la otra cara incómoda: un ordenador cuántico lo bastante potente rompería las curvas elípticas antes que los retículos. Ese es el verdadero riesgo a largo plazo, y no tiene nada que ver con estos estudios.

Los desarrolladores de Bitcoin ya trabajan en ello. BIP-361, una propuesta presentada en abril de 2026, retiraría poco a poco las firmas actuales para sustituirlas por firmas poscuánticas. Un estudio de junio de 2026 calculó que unos 6 millones de BTC, aproximadamente el 30% de la oferta, están en direcciones que quedarían expuestas a un ataque cuántico. Vitalik Buterin defendió que el sector necesita criptografía de respaldo. Ninguna máquina se ha acercado siquiera a romper una clave de Bitcoin; los plazos se miden en años.

## Quién se movió con la noticia

El mercado interpretó el susto como una buena noticia para las empresas que venden seguridad. Cloudflare subió un 11,8% y Palo Alto Networks un 10,1% el 30 de noviembre; CrowdStrike, además, comunicó que su negocio de seguridad en la nube superó los 1.000 millones de dólares en ingresos recurrentes anuales. Anthropic cerró con una subida del 15,86% en 106,45 $, impulsada también por su entrada en los índices MSCI el 1 de diciembre. El 1 de diciembre Anthropic llegó a caer más de un 4% y después pasó a ganar un 1,3%. Hoy cotiza a **{{price:anthropic}}** ([página de Anthropic]({lang}/anthropic/)).

{{table:panw,net-etf,crwd,zs,ftnt:1}}

## Los dos lados del debate

**"Es una advertencia real".** Los modelos de IA encontraron matemáticas nuevas que a los criptógrafos humanos se les habían escapado. Los estándares que los gobiernos pidieron adoptar a todo el mundo parecen ahora menos seguros a largo plazo, y no hay un sustituto evidente si los retículos fallan. La advertencia del Banco de Inglaterra demuestra que los reguladores se toman en serio que la IA pueda romper códigos.

**"Es un susto".** Nada de lo que está en uso hoy se ha roto; el ataque es teórico y necesita un hardware que nadie tiene. Algunos críticos dijeron que el verdadero problema fue la semana de silencio antes de la divulgación, que permitió que rumores como la publicación de Musk movieran los precios. Los expertos recomendaron no entrar en pánico y no retrasar las actualizaciones.

## Qué significa si compras de forma periódica

El DCA (promediar el coste) consiste en comprar una cantidad fija con un calendario, así que una caída provocada por un rumor se convierte en un día de compra más entre muchos, y no en una decisión bajo presión. En cinco años, 10 dólares al día se habrían convertido en {{dca:btc:5}} en Bitcoin ({{dcaroi:btc:5}}), {{dca:panw:5}} en Palo Alto Networks ({{dcaroi:panw:5}}) y {{dca:spy:5}} en un fondo del S&P 500 ({{dcaroi:spy:5}}), con {{dcainv:5}} invertidos. La cuestión cuántica es un riesgo real a largo plazo para cualquier inversión en cripto, y noticias como esta volverán; una cartera amplia de activos reparte ese riesgo. Los resultados pasados no son una previsión.

Las monedas que se venden como "resistentes a la computación cuántica" también se mueven con estos titulares sin ninguna prueba de que vayan a hacer falta; en 12 meses, Quantum Resistant Ledger va {{chg1y:qrl}} y Zcash {{chg1y:zec}}.

{{table:btc,eth,zec,qrl,tao:1}}

Consulta todas las acciones y tokens de IA en nuestra [página de IA]({lang}/ai/), a qué distancia está cada activo de su máximo en [máximos históricos]({lang}/ath/) y pon a prueba tu propio plan en [Comparar]({lang}/compare/).

## Preguntas frecuentes

**¿La IA ha roto RSA o el cifrado de los bancos?** No. Los estudios de Anthropic no tratan sobre RSA, sino sobre la criptografía de retículos, y Anthropic afirma que no tienen ningún efecto práctico en los sistemas que se usan hoy.

**¿Están seguros mis bitcoins?** Estos estudios no afectan a las firmas de curva elíptica de Bitcoin. El riesgo a largo plazo es un gran ordenador cuántico, que todavía no existe; los desarrolladores debaten pasar a firmas poscuánticas (BIP-361).

**¿Qué es la criptografía poscuántica?** Un cifrado diseñado para resistir a los futuros ordenadores cuánticos. Los estándares estadounidenses ML-KEM y ML-DSA usan retículos; los expertos aconsejan ahora usar los niveles de seguridad más altos y combinar esquemas basados en matemáticas distintas.

## Fuentes

- [Fortune, 1 de diciembre de 2026: tras el rumor de Musk sobre RSA, Anthropic dice que un Claude no lanzado encontró un ataque poscuántico teórico](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/)
- [CoinDesk, 30 de noviembre de 2026: el avance criptográfico de Claude; los investigadores dicen que Bitcoin y Ethereum están a salvo](https://www.coindesk.com/tech/2026/11/30/anthropic-s-claude-discovers-major-cryptography-breakthrough-but-researchers-say-bitcoin-and-ethereum-are-safe)
- [Bitcoin.com News: Bitcoin cayó por debajo de 58.000 $ por un estudio sobre IA y cifrado que no rompió "nada"](https://news.bitcoin.com/market-updates/anthropic-claude-lattice-papers-bitcoin-58k/)
- [Startup Fortune: Bitcoin vuelve a superar los 60.000 $ al disiparse el susto del cifrado de Anthropic](https://startupfortune.com/bitcoin-climbs-back-above-60000-after-anthropics-encryption-scare-fades/)
- [AP vía Pittsburgh Post-Gazette, 1 de diciembre de 2026: suben Nvidia y otras acciones de IA](https://www.post-gazette.com/business/personal-finance/stock-market-today-december-1-2026-7BCEJEUDVZ6AYBVV6B77RFU2SE/)
- Precios, variaciones a 12 meses y resultados de 10 dólares al día: datos de WhatIfStack, actualizados el {{date}}.

*No es asesoramiento de inversión. Las rentabilidades pasadas no garantizan resultados futuros.*
