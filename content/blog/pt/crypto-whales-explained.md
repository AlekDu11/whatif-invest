---
title: "Quem são as baleias cripto e como acompanhá-las na Hyperliquid: passo a passo"
description: Baleia é um investidor ou trader grande o bastante para mexer no preço. Quem são, por que suas apostas aparecem na Hyperliquid, 4 passos e 3 armadilhas.
date: 2026-12-08T15:20:00Z
category: learn
track: trading
step: 15
assets: btc, eth, hype
stat: US$ 4 mi
stat_label: o que o cofre HLP da própria Hyperliquid perdeu em 12 de março de 2025 ao ter de assumir a posição comprada em ETH de uma única baleia, de cerca de US$ 300 milhões (The Block)
---
**Quem são as baleias?** No mundo cripto, «baleia» é uma carteira ou um trader tão grande que as compras ou vendas dele podem mexer no preço. Na maioria das corretoras você não vê essas apostas, mas na Hyperliquid — uma corretora que roda na própria blockchain pública — toda posição aberta é visível, então qualquer pessoa pode ver o que os maiores traders têm. É um contexto interessante, não um sinal para copiar: baleias também perdem, às vezes de forma espetacular.

> **Pontos principais**
> - Não existe uma definição oficial única de «baleia»: analistas como a Glassnode chamam de baleias quem tem cerca de 1.000 BTC ou mais; numa tela de trading, são traders com posições de muitos milhões de dólares.
> - Na Hyperliquid dá para ver a moeda de cada grande trader, o lado (comprado ou vendido), o tamanho, a alavancagem e o preço de liquidação — de graça e quase em tempo real.
> - Grande não quer dizer certo: em maio de 2025 uma baleia famosa da Hyperliquid perdeu mais de US$ 100 milhões numa única posição comprada e alavancada em Bitcoin (The Block).

## Quem são as baleias

Nem toda baleia é alguém que teve muita sorte. As grandes carteiras costumam pertencer a:

- **Investidores antigos** — pessoas que compraram bitcoin ou outras moedas há anos, muito barato.
- **Empresas e fundos** — a Glassnode observa que os grupos de «baleias» dela incluem também fundos e empresas como a Strategy (antiga MicroStrategy).
- **Corretoras e formadores de mercado** (market makers, empresas pagas para oferecer sempre preços de compra e de venda) — guardam grandes quantias para os clientes e para negociar.
- **Grandes traders** — pessoas ou empresas que fazem apostas alavancadas grandes em futuros; são esses que você vê na Hyperliquid.

Por que importam: uma grande ordem de venda pode empurrar o preço para baixo para todo mundo, e uma grande posição alavancada que é [liquidada]({lang}/blog/liquidation-explained/) (fechada à força quando a margem acaba) pode disparar uma cadeia de vendas ou compras forçadas.

## Como acompanhá-las: 4 passos

**Passo 1 — Abra o rastreador.** Vá ao nosso [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/). Não precisa de cadastro: os dados vêm da API pública e gratuita da Hyperliquid e são atualizados a cada poucos minutos.

**Passo 2 — Leia o equilíbrio entre comprados e vendidos.** No topo você vê qual parte do dinheiro das baleias acompanhadas aposta na alta ([comprado, long]({lang}/blog/long-and-short-explained/)) e qual aposta na queda (vendido, short) em cada moeda. Sempre olhe o número de posições ao lado dos dólares: «US$ 400 mi comprado · 3» são três traders, não uma multidão.

**Passo 3 — Leia uma grande posição.** Em «Maiores posições abertas», olhe quatro colunas: tamanho (incluindo o dinheiro emprestado), [alavancagem]({lang}/blog/leverage-explained/), preço de liquidação e «até a liquidação» (quanto o preço precisa andar contra eles até a posição ser fechada à força). Uma posição de 40x a 2% da liquidação está no limite.

**Passo 4 — Leia «Movimentos das baleias» e pare.** Esse feed mostra novas grandes posições, grandes fechamentos e liquidações estimadas. Anote e volte ao gráfico de preço da moeda — por exemplo, [Bitcoin]({lang}/btc/) —, onde o mesmo quadro de baleias fica ao lado do gráfico. Não abra uma operação só porque uma baleia abriu.

Este é o quadro ao vivo do Bitcoin:

{{whales:BTC}}

O que os maiores traders estão fazendo? Posições compradas e vendidas das baleias em BTC, ao vivo: [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/). Cada coluna é explicada em detalhe no [guia do rastreador de baleias]({lang}/blog/hyperliquid-whale-tracker-explained/).

## Um exemplo com números: duas baleias que perderam

**12 de março de 2025.** Um trader depositou cerca de US$ 15 milhões e montou uma posição comprada em Ether que chegou a cerca de 160.000 ETH — uns US$ 307 milhões. Quando o preço foi contra ele, a posição era grande demais para o mercado absorver, então o cofre comunitário da Hyperliquid (HLP) assumiu a posição e perdeu cerca de US$ 4 milhões, enquanto o trader sacou cerca de US$ 1,8 milhão de lucro (The Block). Depois disso, a Hyperliquid reduziu a alavancagem máxima para 40x no BTC e 25x no ETH.

**30 de maio de 2025.** O trader James Wynn tinha montado uma posição comprada em Bitcoin de cerca de US$ 1,25 bilhão com alavancagem de 40x. Uma queda no preço disparou liquidações parciais, e ele terminou com prejuízo de mais de US$ 100 milhões (The Block).

A lição para quem está começando: as baleias trabalham com dinheiro, alavancagem e níveis de risco que você não enxerga por inteiro. Seguir as baleias significa assumir o risco delas sem a informação e sem o plano de saída delas.

> **⚠️ Atenção**
> - **Copiar as operações de uma baleia.** Uma posição vendida de uma baleia na Hyperliquid pode ser um hedge (proteção) para moedas que ela tem em outro lugar. Você vê só um lado da carteira dela, e com alguns minutos de atraso.
> - **Canais e bots de «sinais de baleia».** Grupos pagos que prometem lucro garantido por «seguir o dinheiro inteligente» são um golpe comum. Os dados reais das baleias são gratuitos e públicos.
> - **Usar alavancagem alta porque as baleias usam.** A maioria dos traders de varejo que usam alavancagem perde dinheiro: nos dados que a ESMA analisou em 2018, de 74% a 89% das contas de CFD de varejo tinham prejuízo. Comece sem alavancagem — ou nem use.

## O que isso significa se você compra todo mês

Se você compra um pouco todo mês, as baleias são algo para observar, não para seguir. As apostas delas mudam a cada hora; a compra regular funciona justamente porque ignora essa hora. Quem colocou US$ 10 por dia em Bitcoin durante 5 anos investiu {{dcainv:5}} e tem hoje {{dca:btc:5}} ({{dcaroi:btc:5}}) — sem nenhuma alavancagem, embora o bitcoin já tenha caído mais de 70% a partir de um pico e possa cair de novo.

Continue no WhatIfStack: abra a [seção de Trading]({lang}/trading/) para ver baleias, tubarões e golfinhos lado a lado, acompanhe o [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/), veja [Ethereum]({lang}/eth/) e [HYPE]({lang}/hype/) e encontre todas as lições na [página Aprender]({lang}/learn/).

## Fontes

- [Glassnode: o guia definitivo das baleias de Bitcoin (setembro de 2023)](https://research.glassnode.com/content/the-ultimate-guide-to-bitcoin-whales-2/)
- [The Block: HYPE cai após perda de US$ 4 milhões no cofre HLP com a liquidação de uma baleia (12 de março de 2025)](https://www.theblock.co/news/markets/2025-03-12-hype-drop-hlp-vault-loss-hyperliquid-whale-liquidation-345866)
- [The Block: James Wynn tem prejuízo de mais de US$ 100 milhões (30 de maio de 2025)](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [Hyperliquid Docs: info endpoint (perpetuals)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals)
- [ESMA: ESMA decide proibir opções binárias e restringir CFDs para proteger investidores de varejo (março de 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Não é recomendação de investimento.*
