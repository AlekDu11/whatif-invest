---
title: "Tamanho da posição e a regra de 1%: quanto arriscar por operação"
description: A regra de 1%: se a operação der errado, você perde no máximo 1% da conta. Como calcular o tamanho da posição em 5 passos, um exemplo e os 3 maiores erros.
date: 2026-12-05T03:50:00Z
category: learn
track: trading
step: 8
assets: btc, spy
stat: −9.6%
stat_label: conta após 10 operações perdedoras seguidas arriscando 1% em cada — com 10% por operação seria −65%
---
**Quanto arriscar em cada operação?** Muitos guias de trading usam a **regra de 1%**: se a operação der errado e o stop-loss for acionado, você não perde mais que 1% de toda a conta de trading. O **tamanho da posição** (quanto você compra) é calculado a partir desse limite — não de quanta certeza você sente.

> **Pontos principais**
> - **Risco ≠ tamanho da posição.** Risco é o que você perde se o stop-loss for acionado; a posição pode ser bem maior que 1% da conta.
> - **Fórmula:** tamanho da posição = (conta × 1%) ÷ (preço de entrada − preço do stop).
> - Risco pequeno por operação ajuda a sobreviver a uma sequência ruim: 10 perdas seguidas a 1% custam cerca de 9,6% da conta; a 10%, cerca de 65%.

Primeiro, com honestidade: a maioria das pessoas que fazem trading perde dinheiro. O regulador europeu ESMA constatou que de 74% a 89% das contas de varejo em CFD (apostas alavancadas em preços) perdiam dinheiro. A regra de 1% não torna você lucrativo — só impede que uma ideia ruim acabe com a sua conta.

## A ideia em um minuto

Um **stop-loss** (ordem que vende automaticamente se o preço cair até o nível que você escolher) define onde você admite que errou. A **distância** entre o preço de compra e o stop mostra quanto você perde por moeda ou ação. Divida o dinheiro que aceita perder por essa distância e você tem quantas moedas ou ações comprar.

Stop largo → posição menor. Stop curto → posição maior. O dinheiro em risco continua o mesmo.

## Passo a passo: calcule o tamanho da posição

1. **Passo 1 — Anote o tamanho da sua conta de trading.** Só o dinheiro separado para operar, não suas economias. Exemplo: **US$ 2.000**.
2. **Passo 2 — Escolha o risco por operação.** 1% é comum; iniciantes muitas vezes usam 0,5%. 1% de US$ 2.000 = **US$ 20**. É o máximo que você aceita perder nessa operação.
3. **Passo 3 — Defina o stop-loss antes de comprar.** Coloque onde sua ideia claramente deu errado, por exemplo logo abaixo de um [suporte]({lang}/blog/support-and-resistance/) no gráfico — não num número redondo qualquer.
4. **Passo 4 — Meça a distância** do preço de entrada até o stop, por moeda ou por ação.
5. **Passo 5 — Divida:** dinheiro em risco ÷ distância = quantas unidades comprar. Depois envie a ordem **e o stop-loss juntos**, e recalcule o 1% sempre que a conta crescer ou diminuir.

## Um exemplo com números

Você tem US$ 2.000 e quer comprar uma moeda cotada a **US$ 50**. O stop fica em **US$ 46**, abaixo de um nível onde o preço já voltou a subir duas vezes.

| | Valor |
|---|---|
| Risco por operação (1% de US$ 2.000) | US$ 20 |
| Distância até o stop (US$ 50 − US$ 46) | US$ 4 por moeda |
| Tamanho da posição (US$ 20 ÷ US$ 4) | **5 moedas** |
| Dinheiro usado (5 × US$ 50) | US$ 250 (12,5% da conta) |

Se o preço cair a US$ 46, você perde 5 × US$ 4 = US$ 20 — exatamente 1% (mais uma pequena taxa). Quem colocasse **os US$ 2.000 inteiros** na mesma operação com o mesmo stop perderia US$ 160, ou 8%, numa única ideia.

Agora a sequência de perdas. Até bons traders podem perder 10 vezes seguidas:

| Risco por operação | Depois de 10 perdas seguidas | Ganho necessário só para voltar |
|---|---|---|
| 1% | 0,99¹⁰ ≈ 90,4% restantes (−9,6%) | cerca de +10,6% |
| 10% | 0,9¹⁰ ≈ 34,9% restantes (−65%) | cerca de +187% |

Esse é o ponto da regra: quanto mais funda a perda, mais difícil recuperar.

A **alavancagem** (operar com dinheiro emprestado) não muda a conta do risco: com 10×, a mesma posição de 5 moedas exige só US$ 25 do seu dinheiro, mas se o stop for acionado você ainda perde US$ 20. O perigo é que, com alavancagem demais, a corretora pode fechar (liquidar) sua posição **antes** do stop — veja como isso acontece com traders reais no [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/).

> **⚠️ Atenção**
> - **Definir o tamanho pelo feeling.** «Tenho muita certeza, vou com tudo» é como uma operação apaga meses de trabalho. A distância até o stop decide o tamanho, não a sua confiança.
> - **Afastar o stop** quando o preço chega perto. Seu 1% vira 3% ou 5% sem você perceber. Decida o stop antes de comprar e não mexa.
> - **Acreditar que o stop sempre executa no seu preço.** O site para investidores do regulador dos EUA alerta que a ordem stop vira ordem a mercado: numa queda rápida ou num gap você pode vender bem abaixo do stop. Deixe uma folga para isso.

## O que isso significa se você compra todo mês

Se você só compra um pouco todo mês e segura, por exemplo um amplo [fundo do S&P 500]({lang}/spy/) ou [bitcoin]({lang}/btc/), você está investindo, não fazendo trading: não há stop-loss nem fórmula de tamanho, e seu «controle de risco» é comprar só o que pode deixar parado por anos. A regra de 1% é para a reserva separada que você usa em operações de curto prazo. Mantenha as duas separadas.

Próximos passos no WhatIfStack: veja como os grandes traders dimensionam e perdem posições no [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/), leia a [seção de Trading]({lang}/trading/), acompanhe suas posições na [sua carteira]({lang}/me/) e encontre todas as lições na [página Aprender]({lang}/learn/).

## Fontes

- [ESMA: medidas de intervenção sobre CFDs e opções binárias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Investor.gov (SEC): Investor bulletin — stop, stop-limit and trailing stop orders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [FINRA: Frequent intraday trading — understanding the basics](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Não é recomendação de investimento.*
