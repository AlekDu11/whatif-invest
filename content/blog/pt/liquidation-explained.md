---
title: "Liquidação: como acontece e como calcular o seu preço de liquidação"
description: Liquidação é quando a exchange fecha a sua operação alavancada porque a margem quase acabou. A fórmula, um exemplo com números e os 3 erros que mais custam.
date: 2026-12-07T14:20:00Z
category: learn
track: trading
step: 13
assets: btc, eth, hype
stat: US$ 19 bilhões
stat_label: em posições cripto alavancadas fechadas à força em 10–11 de outubro de 2025, de mais de 1,6 milhão de contas — a maior liquidação já registrada (dados da CoinGlass via CoinGecko)
---
**O que é liquidação?** Quando você opera com [alavancagem]({lang}/blog/leverage-explained/), a exchange empresta a maior parte da posição. Se o preço vai contra você e o seu próprio dinheiro (a **margem**) cai até um mínimo pequeno, a exchange fecha a sua posição à força. Esse fechamento forçado é uma **liquidação** — e o dinheiro que você colocou nessa operação normalmente se perde.

> **Pontos principais**
> - O seu preço de liquidação é definido no momento em que você abre a operação — confira antes de apertar "Comprar" ou "Vender".
> - Quanto maior a alavancagem, mais perto ele fica: a 10x, uma queda de cerca de 9% pode zerar um long.
> - Um [stop-loss]({lang}/blog/stop-loss-and-take-profit/) tira você antes e nos seus termos; a liquidação tira você no pior momento.

## Como a liquidação funciona

Duas palavras para saber:

- **Margem inicial** — o dinheiro que você coloca para abrir a operação. A 10x, US$ 1.000 abrem uma posição de US$ 10.000.
- **Margem de manutenção** — o pequeno mínimo que a exchange exige que você mantenha enquanto a operação está aberta. Na Hyperliquid, é metade da margem inicial na alavancagem máxima da moeda: 1,25% para moedas com alavancagem máxima de 40x. Na Binance, é uma taxa que cresce com o tamanho da posição.

Quando as perdas comem a sua margem até o nível de manutenção, a exchange entra em ação. Ela usa o **preço de marcação** (um preço justo calculado a partir de várias exchanges), não o da última negociação, então uma negociação estranha não deveria liquidar você. A Binance cobra uma taxa de liquidação sobre o valor liquidado; a Hyperliquid diz que não cobra nenhuma.

## A fórmula (margem isolada)

Para uma posição **isolada** (só a margem desta operação está em risco), o preço de liquidação é mais ou menos:

- **Long:** preço de entrada × (1 − 1/alavancagem) ÷ (1 − taxa de margem de manutenção)
- **Short:** preço de entrada × (1 + 1/alavancagem) ÷ (1 + taxa de margem de manutenção)

As taxas e os [pagamentos de funding]({lang}/blog/funding-rate-explained/) aproximam o preço de liquidação aos poucos. Na margem **cruzada**, a exchange usa todo o saldo da sua conta como reserva — o preço de liquidação fica mais longe, mas você pode perder tudo o que há na conta, não só a margem de uma operação.

## Passo a passo: encontre e proteja o seu preço de liquidação

1. **Passo 1 — Escolha margem isolada** na janela da ordem (um botão "Cross / Isolated" perto do ajuste de alavancagem). Como iniciante, você quer que o risco de cada operação seja limitado.
2. **Passo 2 — Use alavancagem baixa.** Comece com 2–3x, não com o máximo que o controle deslizante permite.
3. **Passo 3 — Leia o "Est. liquidation price"** (preço de liquidação estimado) na janela da ordem antes de confirmar. Toda grande exchange mostra esse número.
4. **Passo 4 — Compare com as oscilações normais do preço.** Se a moeda costuma se mover 5% num dia e a sua liquidação está a 4%, a operação pode morrer num dia comum.
5. **Passo 5 — Coloque um stop-loss bem antes dele.** O seu stop precisa disparar muito antes da liquidação. Dimensione a operação com [a regra do 1%]({lang}/blog/position-size-and-the-1-percent-rule/).
6. **Passo 6 — Acompanhe o índice de margem** depois de abrir. A Binance recomenda mantê-lo abaixo de 80%; em 100% a liquidação começa. Adicionar margem afasta o preço de liquidação; aumentar uma operação perdedora normalmente o aproxima.

## Um exemplo com números

Números redondos para a conta. Você abre um **long** em BTC a **US$ 100.000**, margem isolada, margem de manutenção de **1,25%**:

| Alavancagem | A sua margem para uma posição de US$ 10.000 | Preço de liquidação | Queda que liquida você |
|---|---|---|---|
| 2x | US$ 5.000 | US$ 50.633 | −49,4% |
| 5x | US$ 2.000 | US$ 81.013 | −19,0% |
| 10x | US$ 1.000 | US$ 91.139 | −8,9% |
| 20x | US$ 500 | US$ 96.203 | −3,8% |
| 40x | US$ 250 | US$ 98.734 | −1,3% |

Agora, história real: em **10 de outubro de 2025**, o Bitcoin caiu de uma máxima de US$ 122.574 para US$ 104.782 no dia seguinte — cerca de 14,5%. Nesses dois dias, mais de **US$ 19 bilhões** em posições alavancadas foram liquidados no mercado, de mais de 1,6 milhão de contas (dados da CoinGlass publicados pela CoinGecko). Quem estava em long a 10x ou mais perto do topo foi zerado, mesmo com o Bitcoin ainda acima de US$ 100.000.

Bitcoin agora: {{price:btc}}. Onde estão os preços de liquidação dos grandes traders? Posições long e short das baleias em BTC, ao vivo: [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Atenção**
> - **Usar margem cruzada sem entender.** Uma operação ruim pode esvaziar todo o saldo da sua conta, não só a margem daquela operação.
> - **"Colocar mais margem para salvar."** Reforçar uma operação perdedora de novo e de novo transforma uma perda pequena numa grande. Decida a sua saída antes de entrar.
> - **Alavancagem alta num mercado rápido.** Cascatas de liquidação (vendas forçadas que provocam mais vendas forçadas) movem o preço em minutos — mais rápido do que você consegue reagir.

A maioria dos traders comuns perde dinheiro com produtos alavancados: quando o regulador europeu ESMA restringiu os CFDs em 2018, constatou que 74–89% das contas de CFD de varejo perdiam dinheiro. A liquidação é o caminho de muitas dessas perdas.

## O que isso significa se você compra todo mês

Se você compra moedas ou ETFs aos poucos e sem alavancagem, **não existe preço de liquidação**. Uma queda de 30% dói, mas ninguém pode vender à força o que é seu — você pode esperar a recuperação ou continuar comprando. Essa é a maior diferença prática entre investir e operar alavancado.

Próximos passos no WhatIfStack: veja quais baleias estão perto da liquidação no [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/), leia a [seção de Trading]({lang}/trading/), confira o [Bitcoin]({lang}/btc/) e o [Ethereum]({lang}/eth/), compare [exchanges]({lang}/exchanges/) e encontre todas as lições na [página Aprender]({lang}/learn/).

## Fontes

- [Documentação da Hyperliquid: Liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- [Binance: Futures liquidation protocols](https://www.binance.com/en-AE/support/faq/360033525271)
- [CoinGecko: The 10 October crypto crash explained](https://www.coingecko.com/learn/october-10-crypto-crash-explained)
- [ESMA: medidas de intervenção sobre CFDs e opções binárias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Não é recomendação de investimento.*
