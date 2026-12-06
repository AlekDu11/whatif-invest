---
title: O Ethereum é seguro? Fundação declara BN254 insegura e pede saques da Tornado Cash
description: O Ethereum é seguro? Em 6/12, a Ethereum Foundation declarou insegura a curva BN254 e pediu saques da Tornado Cash; quem tem ETH em carteira não precisa agir.
date: 2026-12-06 18:30
tags: ethereum, hacks, defi
assets: eth, torn
---
O Ethereum em si é seguro, diz a Ethereum Foundation — mas uma peça de criptografia usada por muitos aplicativos construídos sobre ele não é. No domingo, 6 de dezembro, os pesquisadores da Fundação Justin Drake e Antonio Sanso disseram que a curva elíptica BN254 «deve agora ser tratada como insegura», mesmo contra computadores comuns, e pediram aos usuários da Tornado Cash que saquem seus depósitos com calma nas próximas semanas.

## O que aconteceu

- **14:12 UTC.** A Fundação publicou um alerta de segurança: a BN254 (também chamada alt_bn128), usada para verificar provas de conhecimento zero (zero-knowledge proofs), não é mais confiável. Nenhum ataque ou roubo de fundos foi relatado.
- **Quem é afetado.** A Tornado Cash, cujos contratos não podem ser alterados, além dos aplicativos de privacidade RAILGUN (cerca de US$ 100 milhões) e Privacy Pools. Rollups e pontes que usam provas com BN254 foram orientados a revisar suas proteções; Drake disse que nenhum dos que ele analisou dependia só da BN254.
- **Quem não é.** A rede principal do Ethereum, ETH e tokens em carteiras comuns e a maioria dos aplicativos — não é preciso fazer nada.
- **Dinheiro em movimento.** Os quatro pools de ETH da Tornado Cash tinham cerca de 306.500 ETH (aproximadamente US$ 444 milhões) por volta das 17:00 UTC; cerca de 5.150 ETH saíram dos dois maiores pools nas três primeiras horas, segundo o The Block.

## Meu ETH está seguro — e por que agora?

Se você tem ETH numa corretora ou numa carteira comum, segundo a Fundação nada muda para você. O risco está nos aplicativos em que uma única prova forjada poderia permitir que um atacante sacasse dinheiro que não é dele. O alerta veio um dia depois de a OpenAI e a Anthropic dizerem que modelos de IA ainda não lançados encontraram fraquezas antigas em alguns tipos de criptografia; não foi informado quem encontrou a falha da BN254, mas Drake espera que modelos de IA públicos cheguem aos mesmos resultados em poucos meses. Cuidado com sites falsos da «Tornado Cash» e «serviços de recuperação» — nunca compartilhe sua nota de depósito (deposit note).

O ether se recuperou junto com o resto do mercado no domingo: cerca de US$ 1.450 às 17:00 UTC, aproximadamente 10% acima do dia anterior. Agora ele é negociado a {{price:eth}} ({{chg1y:eth}} em 12 meses), bem abaixo do seu recorde de {{ath:eth}} ({{athd:eth}}) — veja a [página de distância da máxima]({lang}/ath/). Contexto: [por que o bitcoin está caindo]({lang}/news/why-is-bitcoin-crashing-today-quantum-december-2026/).

{{whales:ETH}}

O que os maiores traders estão fazendo? As posições compradas e vendidas das baleias em ETH, ao vivo: [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/).

## O que isso significa para quem compra regularmente

US$ 10 por dia em ether nos últimos 5 anos — {{dcainv:5}} no total — valem hoje {{dca:eth:5}} ({{dcaroi:eth:5}}); o mesmo plano em bitcoin: {{dca:btc:5}} ({{dcaroi:btc:5}}). É histórico, não previsão — compare na [calculadora DCA]({lang}/compare/).

## Fontes

- [Ethereum Foundation Blog — A security warning about the BN254 curve](https://blog.ethereum.org/2026/12/06/bn254-security-warning)
- [The Block — Ethereum Foundation says widely used cryptography is weak, urges Tornado Cash users to withdraw funds](https://www.theblock.co/news/ecosystems/2026-12-06-ethereum-foundation-says-widely-used-cryptography-is-weak-urges-tornado-cash-users-to-withdraw-funds-450811)
- [crypto.news — Ethereum Foundation declares BN254 insecure](https://crypto.news/ethereum-foundation-bn254-security-warning-tornado/)

*Não é recomendação de investimento.*
