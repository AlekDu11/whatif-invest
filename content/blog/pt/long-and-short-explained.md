---
title: "Comprado e vendido (long e short): como ganhar na queda e os riscos extras"
description: Ficar comprado (long) é ganhar se o preço sobe; ficar vendido (short) é ganhar se cai — mas a perda não tem teto. Como funciona, um exemplo e 3 armadilhas.
date: 2026-12-08T14:20:00Z
category: learn
track: trading
step: 14
assets: btc, eth, gme
stat: 53%
stat_label: quanto o hedge fund Melvin Capital perdeu em janeiro de 2021, atingido pela aposta vendida contra a GameStop durante o short squeeze dos investidores de varejo (Bloomberg)
---
**O que significam «long» e «short»?** Ficar **comprado** (long) é o caminho normal: você compra e ganha se o preço subir. Ficar **vendido** (short) é o inverso: você pega emprestado e vende primeiro, esperando recomprar mais barato depois — ganha se o preço cair. Parece simétrico, mas não é: no long você perde no máximo o que colocou; no short pode perder mais do que colocou, porque um preço pode continuar subindo.

> **Pontos principais**
> - Long = lucro se o preço sobe, perda máxima = seu dinheiro. Short = lucro se o preço cai, e a perda não tem limite superior.
> - Ficar vendido custa um pouco a mais todo dia: juros ou taxa de aluguel nas ações, [funding]({lang}/blog/funding-rate-explained/) nos perpétuos de cripto.
> - Um «short squeeze» — compradores entrando enquanto os vendidos são forçados a recomprar — pode empurrar o preço para cima rápido, como a GameStop mostrou em janeiro de 2021.

## Como funciona um short, passo a passo

**Em ações** (por uma conta de margem na corretora):

1. **Passo 1 — Pegar emprestado.** A corretora empresta ações que tem ou que pega de outros clientes (no Brasil isso se chama aluguel de ações).
2. **Passo 2 — Vender.** Você vende as ações emprestadas ao preço de hoje. O dinheiro fica na conta como garantia.
3. **Passo 3 — Esperar e pagar.** Enquanto o short está aberto, você paga juros ou taxa pelo empréstimo e, se a empresa pagar dividendo, precisa repassá-lo a quem emprestou as ações (SEC).
4. **Passo 4 — Recomprar.** Depois você compra a mesma quantidade de ações e devolve. Preço menor que o da venda → lucro. Maior → prejuízo.

**Em cripto** você normalmente não pega nada emprestado diretamente. Você abre um short num [contrato perpétuo]({lang}/blog/futures-and-perpetual-contracts/): na tela de negociação escolha o contrato (por exemplo BTC-USDT perpétuo), defina a [alavancagem]({lang}/blog/leverage-explained/), digite o tamanho e toque em **Sell / Short** em vez de **Buy / Long**. Antes de tocar, confira duas coisas: o **preço de liquidação** mostrado na janela da ordem (veja [liquidação]({lang}/blog/liquidation-explained/)) e a taxa de funding atual.

## Um exemplo com números

Números redondos, só para a conta.

**Short em ações.** Você vende a descoberto 10 ações a **US$ 60** (US$ 600).
- O preço cai para US$ 40 → você recompra por US$ 400 → lucro de **US$ 200** (antes de juros e taxas). É o próprio exemplo da SEC.
- O preço sobe para US$ 120 → recompra por US$ 1.200 → prejuízo de **US$ 600** — o tamanho da posição inteira. A US$ 180 o prejuízo é de US$ 1.200, o dobro do que você recebeu. Não há teto.

**Short em cripto com alavancagem 5x.** Você coloca US$ 1.000 de margem num short de BTC de US$ 5.000.
- O BTC cai 10% → cerca de **+US$ 500** (+50% sobre a margem).
- O BTC sobe 10% → cerca de **−US$ 500** (−50%).
- O BTC sobe uns 18–20% → a margem quase acabou e a corretora **liquida** o short. Saltos grandes para cima acontecem em cripto num único dia.

Compare: um long simples, sem alavancagem, de US$ 1.000 pode perder no máximo US$ 1.000 — e só se o preço for a zero.

## O short squeeze: quando os vendidos se acumulam

Quando muitos traders estão vendidos, qualquer alta força parte deles a recomprar para parar as perdas. Essas compras empurram o preço ainda mais para cima, o que força mais vendidos a recomprar — um ciclo. Em janeiro de 2021, as ações da GameStop, muito vendidas por hedge funds, saltaram de menos de US$ 20 no início do mês para uma máxima intradiária de cerca de US$ 483 em 28 de janeiro, quando investidores de varejo entraram em massa. A Melvin Capital, uma das vendedoras a descoberto mais conhecidas, perdeu cerca de 53% naquele mês.

Em cripto o padrão é o mesmo: quando a maioria dos traders alavancados está vendida, uma alta rápida pode disparar uma onda de liquidações de shorts. Veja para que lado os maiores traders estão inclinados agora:

{{whales:BTC}}

O que os maiores traders estão fazendo? Posições compradas e vendidas das baleias em BTC, ao vivo: [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/).

> **⚠️ Atenção**
> - **Vender algo «caro demais».** Um preço que parece absurdo pode ficar ainda mais absurdo. Estar certo cedo demais também termina em liquidação.
> - **Esquecer o custo de manter.** Juros, aluguel ou funding são cobrados todo dia; um short que fica de lado por meses perde dinheiro aos poucos.
> - **Short sem stop-loss.** Como a perda não tem teto, um short sem [stop-loss]({lang}/blog/stop-loss-and-take-profit/) é o caminho mais rápido para zerar uma conta. A maioria dos traders de varejo com alavancagem perde dinheiro: nos dados que a ESMA analisou em 2018, de 74% a 89% das contas de CFD de varejo perdiam dinheiro.

## O que isso significa se você compra todo mês

Se você compra um pouco todo mês e mantém, está simplesmente comprado — sem empréstimo, sem funding e sem preço de liquidação. Vender a descoberto é ferramenta de trader, não um passo de que um iniciante precisa. Se os preços caem, quem compra com regularidade só leva mais unidades pelo mesmo dinheiro. Preço atual: Bitcoin {{price:btc}}.

Continue no WhatIfStack: acompanhe as posições compradas e vendidas dos maiores traders no [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/), leia a [seção de Trading]({lang}/trading/), veja [Bitcoin]({lang}/btc/) e [Ethereum]({lang}/eth/) e encontre todas as lições na [página Aprender]({lang}/learn/).

## Fontes

- [SEC / Investor.gov: Investor Bulletin — An Introduction to Short Sales](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-introduction-short-sales)
- [Investor.gov glossary: Short squeeze](https://www.investor.gov/introduction-investing/investing-basics/glossary/short-squeeze)
- [Bloomberg: Melvin lost 53% in January, hurt by GameStop, other bets (31 January 2021)](https://www.bloomberg.com/news/articles/2021-01-31/melvin-lost-53-in-january-hurt-by-gamestop-other-bets-dj)
- [Wikipedia: GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Não é recomendação de investimento.*
