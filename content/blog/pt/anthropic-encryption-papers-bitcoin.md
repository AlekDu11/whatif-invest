---
title: "Bitcoin caiu a US$ 57.873 por boato de IA: o que dizem 4 estudos da Anthropic"
description: A IA quebrou a criptografia? Os 4 estudos da Anthropic não afetam nenhum sistema real, mas o Bitcoin caiu a US$ 57.873 e a Cloudflare subiu 11,8%. Entenda.
date: 2026-12-02
category: ai
tags: ai, anthropic, encryption, quantum, bitcoin, cybersecurity, lattice cryptography
assets: anthropic, btc, eth, panw, net-etf, crwd, zec, qrl
stat: $57,873
stat_label: Mínima do Bitcoin no susto da IA com a criptografia, 30 de novembro
---
Não, a IA não quebrou a criptografia que protege o seu banco ou os seus bitcoins. Em 30 de novembro a Anthropic publicou quatro estudos teóricos, feitos com modelos do Claude ainda não lançados, que mostram um ataque quântico mais rápido contra a criptografia de reticulados, a matemática por trás dos novos padrões pós-quânticos dos Estados Unidos. O ataque precisa de um computador quântico que não existe e só funciona com tamanhos de chave muito maiores do que os usados por qualquer um. Mesmo assim, um fim de semana de boatos derrubou o Bitcoin a US$ 57.873 na Binance, enquanto as ações de cibersegurança e as da própria Anthropic dispararam.

> **Principais pontos**
> - Os quatro estudos da Anthropic miram a criptografia de reticulados (ML-KEM e ML-DSA), não o RSA nem as assinaturas de curva elíptica usadas por Bitcoin e Ethereum; a Anthropic diz que hoje eles não têm consequências práticas no mundo real.
> - O Bitcoin marcou uma mínima de US$ 57.873 em 30 de novembro depois que Elon Musk repetiu o boato de que um laboratório de IA tinha quebrado o RSA-2048, e voltou a superar US$ 60.000 em 1º de dezembro.
> - No mesmo dia a Cloudflare subiu 11,8%, a Palo Alto Networks 10,1% e a Anthropic 15,86%, para US$ 106,45, seu maior fechamento desde a estreia na bolsa em 19 de novembro.

## O que a Anthropic realmente encontrou

Os estudos tratam dos "reticulados estruturados", a matemática por trás do ML-KEM e do ML-DSA, dois padrões de criptografia e assinatura que os EUA finalizaram em 2024 para proteger dados contra futuros computadores quânticos. Um dos estudos descreve um algoritmo quântico que ataca esses problemas mais rápido do que os métodos conhecidos até agora, mas só com tamanhos de chave muito acima dos usados na prática. Nos tamanhos usados hoje, ele é mais lento do que os ataques que já existem.

A Anthropic afirmou que os resultados não afetam os sistemas de segurança atuais e não podem ser transformados em uma ameaça prática aos esquemas mais difundidos. Também disse que o trabalho reduz sua confiança de longo prazo nos reticulados estruturados. Um grupo externo de criptógrafos, o Cryptography Incident Review Group, que viu os resultados a partir de 16 de novembro, chamou de "galáctico" o poder de computação exigido pelo ataque, mas espera que o método melhore.

O cientista da computação Scott Aaronson classificou o trabalho como um grande avanço em criptoanálise (o estudo de como quebrar códigos), mas não como um perigo iminente para a criptografia atual.

## Como um boato virou uma onda de vendas

O medo foi crescendo ao longo de uma semana. Em 25 de novembro Aaronson escreveu que laboratórios de IA estariam guardando "bombas" em criptografia. Em 26 de novembro o Banco da Inglaterra alertou que a IA de ponta poderia ser usada para explorar fraquezas da criptografia. Entre o domingo, 29, e o dia 30 de novembro, Elon Musk respondeu "ouvi isso de algumas pessoas" a um post que dizia que um laboratório tinha quebrado o RSA de 2048 bits, a criptografia por trás de boa parte do internet banking.

O Bitcoin, que já vivia seu pior mês desde junho de 2022, caiu a US$ 57.873 na Binance no fim do dia 30 de novembro. Quando os estudos saíram e ficou claro que não havia nada prático, ele se recuperou: em 1º de dezembro era negociado perto de US$ 61.000, cerca de 4% acima da mínima. A Zcash, uma moeda de privacidade, subiu cerca de 10% naquele dia.

Hoje o Bitcoin está em **{{price:btc}}** e o Ethereum em **{{price:eth}}**.

{{whales:BTC}}

O que os maiores traders estão fazendo? Posições compradas e vendidas das baleias em BTC, ao vivo: [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/).

## Por que Bitcoin e Ethereum não são afetados

Bitcoin e Ethereum assinam transações com criptografia de curva elíptica (ECDSA, e Schnorr no caso do Bitcoin), não com reticulados. Rob Hamilton, colaborador do Bitcoin Core, disse que os estudos têm "impacto zero" no Bitcoin. O criptógrafo Dev Ojha apontou o lado incômodo: um computador quântico poderoso o bastante quebraria as curvas elípticas antes de quebrar os reticulados. Esse é o verdadeiro risco de longo prazo, e não tem nada a ver com esses estudos.

Os desenvolvedores do Bitcoin já trabalham nisso. A BIP-361, uma proposta apresentada em abril de 2026, eliminaria aos poucos as assinaturas atuais em favor de assinaturas pós-quânticas. Um estudo de junho de 2026 estimou que cerca de 6 milhões de BTC, aproximadamente 30% da oferta, estão em endereços que ficariam expostos a um ataque quântico. Vitalik Buterin defendeu que o setor precisa de criptografia de reserva. Nenhuma máquina chegou perto de quebrar uma chave de Bitcoin; o prazo é medido em anos.

## Quem se mexeu com a notícia

O mercado tratou o susto como boa notícia para as empresas que vendem segurança. A Cloudflare saltou 11,8% e a Palo Alto Networks 10,1% em 30 de novembro; a CrowdStrike também informou que seu negócio de segurança em nuvem passou de US$ 1 bilhão em receita recorrente anual. A Anthropic fechou em alta de 15,86%, a US$ 106,45, ajudada também pela entrada nos índices MSCI em 1º de dezembro. Em 1º de dezembro a Anthropic chegou a cair mais de 4% e depois virou para uma alta de 1,3%. Hoje ela está em **{{price:anthropic}}** ([página da Anthropic]({lang}/anthropic/)).

{{table:panw,net-etf,crwd,zs,ftnt:1}}

## Os dois lados do debate

**"É um alerta real."** Modelos de IA encontraram uma matemática nova que os criptógrafos humanos não tinham visto. Padrões que os governos pediram para todos adotarem agora parecem menos seguros no longo prazo, e não há um substituto óbvio se os reticulados falharem. O alerta do Banco da Inglaterra mostra que os reguladores levam a sério a quebra de códigos com IA.

**"É só um susto."** Nada do que está em uso hoje foi quebrado; o ataque é teórico e precisa de um hardware que ninguém tem. Alguns críticos disseram que o problema real foi a semana de silêncio antes da divulgação, que deixou boatos como o post de Musk mexerem nos preços. Os especialistas recomendaram não entrar em pânico e não adiar as atualizações.

## O que isso significa se você compra regularmente

DCA (preço médio) significa comprar um valor fixo em datas definidas, então uma queda causada por boato vira apenas mais um dia de compra entre muitos, e não uma decisão sob pressão. Em cinco anos, US$ 10 por dia teriam se tornado {{dca:btc:5}} em Bitcoin ({{dcaroi:btc:5}}), {{dca:panw:5}} em Palo Alto Networks ({{dcaroi:panw:5}}) e {{dca:spy:5}} em um fundo do S&P 500 ({{dcaroi:spy:5}}), com {{dcainv:5}} investidos. A questão quântica é um risco real de longo prazo para qualquer investimento em cripto, e histórias assim vão voltar; uma carteira ampla de ativos dilui esse risco. Resultados passados não são previsão.

Moedas vendidas como "resistentes à computação quântica" também oscilam com essas manchetes, sem nenhuma prova de que serão necessárias; em 12 meses, a Quantum Resistant Ledger está em {{chg1y:qrl}} e a Zcash em {{chg1y:zec}}.

{{table:btc,eth,zec,qrl,tao:1}}

Veja todas as ações e tokens de IA na nossa [página de IA]({lang}/ai/), a que distância cada ativo está do seu pico em [máximas históricas]({lang}/ath/) e teste o seu próprio plano em [Comparar]({lang}/compare/).

## Perguntas frequentes

**A IA quebrou o RSA ou a criptografia dos bancos?** Não. Os estudos da Anthropic não são sobre RSA; eles tratam da criptografia de reticulados, e a Anthropic diz que não têm efeito prático nos sistemas usados hoje.

**Meus bitcoins estão seguros?** Esses estudos não atingem as assinaturas de curva elíptica do Bitcoin. O risco de longo prazo é um grande computador quântico, que ainda não existe; os desenvolvedores discutem a migração para assinaturas pós-quânticas (BIP-361).

**O que é criptografia pós-quântica?** Criptografia projetada para resistir a futuros computadores quânticos. Os padrões americanos ML-KEM e ML-DSA usam reticulados; os especialistas agora recomendam usar os níveis de segurança mais altos e combinar esquemas baseados em matemáticas diferentes.

## Fontes

- [Fortune, 1º de dezembro de 2026: depois do boato de Musk sobre o RSA, a Anthropic diz que um Claude não lançado encontrou um ataque pós-quântico teórico](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/)
- [CoinDesk, 30 de novembro de 2026: o avanço do Claude em criptografia; pesquisadores dizem que Bitcoin e Ethereum estão seguros](https://www.coindesk.com/tech/2026/11/30/anthropic-s-claude-discovers-major-cryptography-breakthrough-but-researchers-say-bitcoin-and-ethereum-are-safe)
- [Bitcoin.com News: o Bitcoin caiu abaixo de US$ 58 mil por um estudo sobre IA e criptografia que não quebrou "nada"](https://news.bitcoin.com/market-updates/anthropic-claude-lattice-papers-bitcoin-58k/)
- [Startup Fortune: o Bitcoin volta a superar US$ 60.000 com o fim do susto da Anthropic com a criptografia](https://startupfortune.com/bitcoin-climbs-back-above-60000-after-anthropics-encryption-scare-fades/)
- [AP via Pittsburgh Post-Gazette, 1º de dezembro de 2026: Nvidia e outras ações de IA sobem](https://www.post-gazette.com/business/personal-finance/stock-market-today-december-1-2026-7BCEJEUDVZ6AYBVV6B77RFU2SE/)
- Preços, variações em 12 meses e resultados de US$ 10 por dia: dados da WhatIfStack, atualizados em {{date}}.

*Não é recomendação de investimento. Resultados passados não garantem resultados futuros.*
