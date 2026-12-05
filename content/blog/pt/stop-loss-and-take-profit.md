---
title: "Stop-loss e take-profit: como configurar, passo a passo"
description: O stop-loss vende sozinho para limitar a perda; o take-profit vende para garantir o lucro. Como configurar os dois em 5 passos, um exemplo e os 3 maiores erros.
date: 2026-12-05T13:45:00Z
category: learn
track: trading
step: 9
assets: btc, spy
stat: "1 : 2"
stat_label: exemplo de relação risco-retorno — arriscar US$ 20 para buscar US$ 40; assim dá para errar 2 de cada 3 operações e ficar no zero a zero (antes das taxas)
---
**O que são stop-loss e take-profit?** Um **stop-loss** é uma ordem que vende automaticamente se o preço cair até o nível que você escolheu, então uma operação ruim custa só o que você planejou. Um **take-profit** é uma ordem que vende automaticamente quando o preço sobe até o seu alvo, então o lucro fica garantido sem você precisar olhar a tela. Configure os dois **no momento em que abre a operação**, não depois.

> **Pontos principais**
> - Coloque o stop onde a sua ideia fica claramente errada (por exemplo, logo abaixo de um suporte), não num número redondo qualquer nem num valor que "dói" perder.
> - O stop-loss garante a **venda**, não o **preço**: num gap ou num crash ele pode ser executado bem abaixo do seu nível.
> - Compare a distância até o take-profit com a distância até o stop. Em 1 : 2 você arrisca US$ 1 para buscar US$ 2.

Primeiro, com honestidade: a maioria das pessoas que fazem trading perde dinheiro. O regulador europeu ESMA constatou que de 74% a 89% das contas de varejo em CFD (apostas alavancadas em preços) perdiam dinheiro. Stops e alvos não tornam você lucrativo — eles mantêm as perdas pequenas e as decisões planejadas.

## A ideia em um minuto

Quando você compra, três preços importam:

- **Entrada** — onde você compra.
- **Stop-loss** — abaixo da entrada. "Se o preço chegar aqui, minha ideia estava errada; vendo."
- **Take-profit** — acima da entrada. "Se o preço chegar aqui, estou satisfeito; vendo."

O site para investidores do regulador americano explica que uma ordem stop vira **ordem a mercado** assim que o preço de stop é atingido — ela vende ao próximo preço disponível. Já uma ordem **stop-limit** vira ordem limitada: nunca vende abaixo do seu limite, mas numa queda rápida pode simplesmente não vender. Um **stop móvel** (trailing stop) sobe junto com o preço (por exemplo, sempre 10% abaixo da máxima) e nunca desce.

A **relação risco-retorno** compara as duas distâncias. Stop a US$ 2 e alvo a US$ 4 = 1 : 2.

## Passo a passo: configure stop-loss e take-profit

1. **Passo 1 — Decida antes de comprar.** Anote entrada, stop e alvo. Se você não consegue dizer onde estaria errado, não abra a operação.
2. **Passo 2 — Coloque o stop num nível lógico:** um pouco abaixo de uma mínima recente ou de um [suporte]({lang}/blog/support-and-resistance/) onde o preço já voltou a subir antes. Deixe uma pequena folga para que oscilações normais não o atinjam.
3. **Passo 3 — Calcule o tamanho da posição a partir do stop.** Use a [regra de 1%]({lang}/blog/position-size-and-the-1-percent-rule/): dinheiro que você aceita perder ÷ distância até o stop = quanto comprar.
4. **Passo 4 — Defina o alvo.** Escolha um nível pelo menos duas vezes mais distante que o stop (1 : 2), de preferência perto de uma resistência onde vendedores apareceram antes. Se a resistência mais próxima estiver mais perto que isso, talvez a operação não valha a pena.
5. **Passo 5 — Lance as duas ordens no app.** Na maioria das corretoras e exchanges, abra o formulário de ordem e procure "TP/SL", "Stop-loss / Take-profit" ou "ordem bracket"; preencha os preços de disparo e depois confira na lista de ordens abertas se as duas estão mesmo lá. Na Hyperliquid, por exemplo, o TP/SL dispara pelo **mark price** (um preço de referência justo), e ordens TP/SL a mercado aceitam até 10% de slippage, segundo a documentação.

## Um exemplo com números

Você tem uma conta de trading de US$ 2.000 e arrisca 1% = **US$ 20** por operação. Uma moeda está cotada a **US$ 50**; ela voltou a subir duas vezes perto de US$ 47.

| | Preço | Distância | Resultado com 5 moedas |
|---|---|---|---|
| Entrada | US$ 50 | — | US$ 250 usados |
| Stop-loss | US$ 46 | US$ 4 abaixo | **−US$ 20** (1% da conta) |
| Take-profit | US$ 58 | US$ 8 acima | **+US$ 40** (2% da conta) |

Risco de US$ 4, retorno de US$ 8 → **1 : 2**. Agora a conta que torna isso útil: em 1 : 2 você perde US$ 20 quando erra e ganha US$ 40 quando acerta. Em 3 operações, 2 perdas (−US$ 40) e 1 ganho (+US$ 40) = zero a zero antes das taxas. Você não precisa acertar na maioria das vezes — mas taxas e slippage (conseguir um preço pior do que o planejado) empurram o ponto de equilíbrio para cima.

E o alerta em números: se uma notícia ruim sair de madrugada e a moeda abrir a **US$ 42**, um stop comum em US$ 46 vende perto de US$ 42. A perda então é 5 × US$ 8 = US$ 40, o dobro do plano. Por isso, enquanto aprende, mantenha posições pequenas e evite alavancagem.

Para comparar, o bitcoin agora: {{price:btc}}, {{fromath:btc}} do recorde — movimentos desse tamanho são exatamente o motivo para configurar o stop antes, não depois.

> **⚠️ Atenção**
> - **Baixar o stop** quando o preço chega perto ("vai voltar a subir"). Isso transforma uma perda planejada de 1% em 5% ou mais. O stop só pode ser movido **para cima** (na direção do lucro), nunca para baixo.
> - **Stops apertados demais.** Um stop a 0,5% numa moeda que oscila 5% por dia é atingido pelo ruído normal. Veja quanto o preço costuma se mexer antes de escolher.
> - **Sem stop e com alavancagem.** Com dinheiro emprestado, a exchange pode fechar (liquidar) sua posição antes de você reagir. Veja como isso acontece com traders reais no [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/).

## O que isso significa se você compra todo mês

Se você compra um pouco todo mês e mantém por anos — um [fundo amplo do S&P 500]({lang}/spy/) ou [bitcoin]({lang}/btc/) —, normalmente **não** precisa de stop-loss: um stop tiraria você de um plano de longo prazo a cada queda normal. Stops e alvos são ferramentas para o pote separado e pequeno de dinheiro que você usa em operações de curto prazo. Mantenha os dois potes separados.

Próximos passos no WhatIfStack: veja como as posições dos grandes traders são fechadas no [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/), leia a [seção de Trading]({lang}/trading/), acompanhe suas posições na [sua carteira]({lang}/me/) e encontre todas as lições na [página Aprender]({lang}/learn/).

## Fontes

- [Investor.gov (SEC): boletim ao investidor — ordens stop, stop-limit e trailing stop](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [ESMA: medidas de intervenção sobre CFDs e opções binárias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Documentação da Hyperliquid: ordens take profit e stop loss (TP/SL)](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/take-profit-and-stop-loss-orders-tp-sl)
- [FINRA: day trade frequente — o básico](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Não é recomendação de investimento.*
