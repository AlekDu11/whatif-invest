---
title: Quantum Resistant Ledger (QRL) explicado de forma simples: assinaturas baseadas em hash desde 2018, máximo de 105 milhões de moedas
description: QRL em linguagem simples: suas assinaturas à prova de quântica, para que serve a moeda, a ida para prova de participação no QRL 2.0, história, rivais e riscos.
date: 2026-12-04
kind: analysis
---
**Quantum Resistant Ledger (QRL)** é uma blockchain construída desde o primeiro dia para resistir a ataques de futuros computadores quânticos. Sua rede principal entrou no ar em junho de 2018, anos antes de "pós-quântico" virar palavra da moda, e o valor de mercado total da moeda é de {{mcap:qrl}} hoje ({{rank:qrl}} entre as criptomoedas). Ela é acompanhada como uma aposta de que computadores quânticos um dia vão quebrar a criptografia que protege o bitcoin e a maioria das outras moedas.

> **Pontos principais**
> - O QRL assina cada transação com XMSS, um esquema baseado em funções hash e padronizado pela IETF (RFC 8391), em vez das assinaturas de curva elíptica usadas por Bitcoin e Ethereum.
> - Nunca existirão mais de 105 milhões de QRL; novas moedas são liberadas devagar ao longo de cerca de dois séculos.
> - O QRL 2.0 ("Project Zond") leva a rede para prova de participação com contratos inteligentes; a segunda testnet entrou no ar no início de 2026, e a rede principal aguarda auditorias de segurança.
> - A máxima histórica é {{ath:qrl}} ({{athd:qrl}}); hoje o preço está {{fromath:qrl}} abaixo dela — uma moeda pequena que oscila violentamente com notícias sobre computação quântica.

## Como funciona

A maioria das blockchains comprova que você é dono das moedas com assinaturas de curva elíptica. Um computador quântico grande o suficiente, rodando o algoritmo de Shor, poderia em teoria descobrir a chave privada a partir da pública e roubar as moedas. O QRL evita isso com o XMSS, uma assinatura construída apenas com funções hash, que não se sabe que computadores quânticos consigam quebrar. A contrapartida: cada endereço XMSS pode assinar um número limitado de transações, e as assinaturas são bem maiores. A rede atual do QRL (versão 1) é protegida por prova de trabalho, que pode ser minerada com processadores de computador comuns. O QRL 2.0 a substitui por prova de participação, assina os blocos com ML-DSA-87 (o algoritmo padronizado pelo NIST, antes chamado Dilithium) e adiciona uma máquina virtual derivada da do Ethereum, para que desenvolvedores rodem contratos inteligentes com ferramentas conhecidas.

## Para que serve a moeda

O QRL paga as taxas de transação, recompensa os mineradores que hoje protegem a rede e, depois do QRL 2.0, será colocado em staking pelos validadores. Seu valor se apoia em uma ideia: se a ameaça quântica se tornar real, uma rede que já é segura contra ela pode atrair dinheiro e aplicativos que saiam das redes mais antigas. Essa ideia ganhou apoio de fora quando pesquisadores do Google citaram o QRL, em um artigo de março de 2026, como uma blockchain que já tem segurança pós-quântica.

## Os números agora

- Preço hoje: {{price:qrl}}
- Máxima histórica: {{ath:qrl}} ({{athd:qrl}}), {{fromath:qrl}} desde ela
- Valor de mercado: {{mcap:qrl}} ({{rank:qrl}} entre as criptomoedas)
- Variação do preço em 12 meses: {{chg1y:qrl}}
- US$ 10 por dia durante 3 anos: {{dca:qrl:3}} com {{dcainv:3}} investidos ({{dcaroi:qrl:3}})

## Sua história

O QRL foi fundado por Peter Waterland e vendeu seus primeiros tokens em uma venda coletiva (crowdsale) em 2017. No boom cripto de janeiro de 2018 o token chegou a quase US$ 4, antes mesmo de a rede própria existir; a rede principal foi lançada em junho de 2018. Depois o interesse esfriou e o preço perdeu mais de 95%, chegando a cerca de US$ 0,04 em dezembro de 2023. O trabalho no QRL 2.0 continuou: uma devnet pública em 2022, uma testnet beta em 2024, a Testnet V1 no início de 2025 e a Testnet V2 no início de 2026, com auditorias externas iniciadas no mesmo ano. Em 3 de dezembro de 2026, depois que órgãos dos EUA pediram uma migração mais rápida para criptografia resistente à computação quântica, o QRL saltou quase 40% em um dia.

## Alternativas

Vários projetos disputam a mesma narrativa "à prova de quântica". O [Algorand]({lang}/algo/) já usa assinaturas pós-quânticas Falcon em suas state proofs, e a [Starknet]({lang}/strk/) anunciou sua própria blockchain resistente à computação quântica em dezembro de 2026. As maiores redes, [Bitcoin]({lang}/btc/) e [Ethereum]({lang}/eth/), pesquisam suas próprias atualizações — se tiverem sucesso, a vantagem do QRL por ter saído na frente pesa menos.

## Principais riscos

- **Grandes oscilações:** com um valor de mercado pequeno, movimentos de 30–50% em poucos dias são comuns, muitas vezes provocados por manchetes.
- **Liquidez:** o QRL é negociado em poucas corretoras, então comprar ou vender um valor maior pode mexer no preço.
- **Entrega:** o QRL 2.0 ainda não tem data para a rede principal; atrasos ou problemas apontados nas auditorias podem abalar a confiança.
- **Concorrência:** se Bitcoin e Ethereum adotarem assinaturas à prova de quântica, o principal motivo para ter QRL perde força.
- **Equipe e comunidade pequenas:** o desenvolvimento depende de um grupo limitado de pessoas e de recursos.

## O que isso significa se você compra regularmente

O QRL é uma aposta estreita e de alto risco em um único tema tecnológico. Comprar um valor fixo com regularidade dilui o seu preço de entrada ao longo do tempo, mas não protege você se o projeto fracassar ou o tema perder força. Quem quer exposição costuma limitar moedas assim a uma fatia muito pequena da carteira de cripto. Resultados passados não garantem retornos futuros.

*Não é recomendação de investimento.*

## Fontes

- [The Quantum Resistant Ledger — site oficial e QRL 2.0 (theqrl.org)](https://www.theqrl.org/2/)
- [Celebrating 8 years of QRL — roadmap e status das auditorias (theqrl.org, junho de 2026)](https://www.theqrl.org/blog/celebrating-8-years/)
- [RFC 8391: XMSS — eXtended Merkle Signature Scheme (IETF)](https://www.rfc-editor.org/rfc/rfc8391)
- [Preço e histórico do Quantum Resistant Ledger (CoinGecko)](https://www.coingecko.com/en/coins/quantum-resistant-ledger)
