---
title: "Médias móveis (MM 50 e MM 200) explicadas sem jargão"
description: Média móvel é o preço médio dos últimos N dias em forma de linha. MM 50/200 em 4 passos, cruz dourada e cruz da morte, um exemplo real e 3 erros.
date: 2026-12-04T03:50:00Z
category: learn
track: trading
step: 6
assets: btc, spy
stat: 14 de abril de 2025
stat_label: «cruz da morte» do S&P 500 — no fim de junho de 2025 o índice já estava em recorde de novo
---
**O que é uma média móvel?** É o preço médio de fechamento dos últimos N dias (por exemplo, 50 ou 200), recalculado todo dia e desenhado como uma linha suave sobre o gráfico. Ela esconde o ruído do dia a dia para você ver a direção da tendência — mas, como é feita com preços passados, sempre reage atrasada.

> **Principais pontos**
> - **MM 50** (em inglês, MA 50) = média dos últimos 50 fechamentos diários (a tendência curta). **MM 200** = média dos últimos 200 (a tendência longa).
> - Preço **acima** de uma MM 200 subindo costuma ser chamado de tendência de alta; preço **abaixo** de uma caindo, de tendência de baixa.
> - A **cruz dourada** (a MM 50 cruza para cima da MM 200) e a **cruz da morte** (cruza para baixo) são sinais famosos — mas chegam tarde e falham com frequência. Não são ordens de compra ou venda.

## Como funciona, em um minuto

Pegue os últimos 5 preços de fechamento: 10, 11, 12, 11, 13. Some (57) e divida por 5: a média de 5 dias é 11,4. Amanhã você tira o preço mais antigo, coloca o novo e calcula de novo — a média «se move». Um ponto por dia e você tem uma linha.

Essa é a **média móvel simples (MMS, ou SMA)**. Existe também a **média móvel exponencial (MME, ou EMA)**, que dá mais peso aos dias recentes e por isso vira um pouco mais rápido. A Fidelity descreve as duas e observa que a de 50 dias acompanha mais de perto os movimentos recentes, enquanto a de 200 suaviza a tendência de longo prazo.

## Passo a passo: coloque a MM 50 e a MM 200 num gráfico

1. **Passo 1 — Abra um gráfico,** por exemplo do [Bitcoin]({lang}/btc/) ou do fundo do S&P 500 [SPY]({lang}/spy/), e escolha o tempo gráfico **diário** («1D»).
2. **Passo 2 — Clique em «Indicadores»** (Indicators) no topo do gráfico do TradingView, digite «Moving Average» e escolha «Moving Average» (simples). Faça isso duas vezes.
3. **Passo 3 — Defina o período.** Clique na engrenagem ao lado do nome de cada linha: coloque uma em **50** e a outra em **200**. Use cores diferentes.
4. **Passo 4 — Leia três coisas:**
   - O preço está **acima ou abaixo** da MM 200?
   - A MM 200 está **apontando para cima, de lado ou para baixo**?
   - Onde as linhas estão **uma em relação à outra**? MM 50 acima da MM 200 costuma indicar que a tendência recente é mais forte que a longa.
5. **Passo 5 — Trate as linhas como regiões, não como paredes.** O preço muitas vezes para perto de uma média importante (ela pode funcionar como [suporte ou resistência]({lang}/blog/support-and-resistance/)), mas também passa direto por ela.

## Um exemplo real: o S&P 500 em 2025

No começo de abril de 2025 as ações americanas despencaram após o anúncio de novas tarifas. Em **14 de abril de 2025** a média de 50 dias do S&P 500 cruzou para baixo da de 200 dias — uma «cruz da morte». Quem vendeu por esse sinal vendeu depois que a maior parte da queda já tinha acontecido: no fim de junho de 2025 o índice já estava em recorde de novo, com a linha de 50 dias prestes a cruzar de volta para cima da de 200.

A história vale para os dois lados. Cruzes da morte também apareceram antes dos mercados de baixa de 2000 e de 2007–2008, e em março de 2022 uma levou cerca de 11 meses para virar cruz dourada outra vez. Um único cruzamento mostra o que *já aconteceu* com a tendência, não o que *vai acontecer*.

Preço do Bitcoin agora: {{price:btc}}. Coloque as duas linhas no gráfico dele e veja onde estão hoje.

O que os maiores traders estão fazendo com BTC agora? Posições compradas e vendidas das baleias, ao vivo: [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/).

{{whales:BTC}}

> **⚠️ Atenção**
> - **Operar todo cruzamento.** Num mercado lateral o preço cruza as médias várias vezes, e cada vez é um pequeno prejuízo mais taxas. Médias móveis funcionam melhor em tendências claras; em mercados sem direção dão muitos sinais falsos.
> - **Esquecer que elas atrasam.** Uma linha de 200 dias reage a coisas que aconteceram meses atrás. Quando ela vira, boa parte do movimento muitas vezes já passou.
> - **Usar alavancagem porque «a tendência é de alta».** Dinheiro emprestado transforma uma volta normal até a média numa liquidação. O regulador europeu ESMA constatou que 74–89% das contas de varejo em CFD perdiam dinheiro — a maioria usando alavancagem.

## O que isso significa se você compra regularmente

Se você investe um valor fixo todo mês, não precisa de cruzamentos. Ainda assim, a MM 200 serve como um teste de realidade tranquilo: preço muito acima dela significa que você está comprando depois de uma forte alta; preço abaixo, que está comprando numa fase fraca — o que, para quem compra regularmente no longo prazo, só quer dizer mais unidades pelo mesmo dinheiro. Siga o plano.

A seguir no WhatIfStack: explore a [área de trading]({lang}/trading/), acompanhe posições ao vivo no [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/), adicione ativos à sua [lista de observação]({lang}/me/) e encontre todas as lições na página [Aprender]({lang}/learn/).

## Fontes

- [Fidelity: How to use moving averages](https://www.fidelity.com/viewpoints/active-investor/moving-averages)
- [Nasdaq / MarketBeat: cruzes da morte no S&P 500 e no Nasdaq-100 (abril de 2025)](https://www.nasdaq.com/articles/sp-500-and-nasdaq-100-flashed-death-crosses-should-you-worry)
- [ESMA: medidas sobre CFDs e opções binárias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Não é recomendação de investimento.*
