---
title: "Suporte e resistência: a ideia mais simples do gráfico, passo a passo"
description: Suporte é uma região onde as quedas costumam parar; resistência, onde as altas costumam travar. Como traçá-los em 3 passos, um exemplo e 3 erros.
date: 2026-12-03T16:15:00Z
category: learn
track: trading
step: 5
assets: btc, spy
stat: 74–89%
stat_label: das contas de CFD de pessoas físicas perderam dinheiro (ESMA, 2018) — níveis não são garantia
---
**O que são suporte e resistência?** Suporte é uma região de preço onde uma queda já parou e virou para cima antes; resistência é uma região onde uma alta já travou e virou para baixo. São regiões no gráfico, não números exatos — e servem para ler o passado, não são uma promessa sobre amanhã.

> **Principais pontos**
> - **Suporte** = um «piso» abaixo do preço, onde compradores apareceram antes. **Resistência** = um «teto» acima do preço, onde vendedores apareceram antes.
> - São **regiões**, não linhas exatas no centavo. Quanto mais vezes o preço virou na mesma região, mais gente fica de olho nela.
> - Níveis são rompidos o tempo todo. Um piso rompido costuma virar o novo teto (e vice-versa). Nunca opere sem um plano para quando estiver errado — a maioria dos traders pessoa física perde dinheiro.

## Por que essas regiões existem

Preços são feitos por pessoas. Se muita gente comprou bitcoin perto de um preço e depois ele subiu, parte delas vai comprar de novo se o preço voltar lá — isso cria um piso. Se muita gente comprou num topo e depois ficou no prejuízo, parte vai vender assim que o preço voltar ao «zero a zero» — isso cria um teto. Números redondos (como US$ 100 numa ação ou US$ 100.000 no bitcoin) funcionam do mesmo jeito, porque muita gente coloca ordens ali.

O curso de trading da CME Group resume assim: esses níveis são mais bem vistos como regiões do que como preços exatos, e nem sempre seguram. Um estudo do Federal Reserve Bank de Nova York (Carol Osler, 2000) analisou os suportes e resistências que seis empresas passavam a seus clientes de câmbio em 1996–98. Os níveis ajudavam a prever onde as tendências dentro do dia faziam uma pausa — mas pausa não é reversão, e algumas empresas acertavam bem mais que outras.

## Passo a passo: trace sua primeira região

1. **Passo 1 — Abra um gráfico,** por exemplo [Bitcoin]({lang}/btc/) ou o fundo de S&P 500 [SPY]({lang}/spy/). Mude para candles e escolha o tempo gráfico **diário** («1D») — gráficos curtos são basicamente ruído. Novo nos candles? Veja [Como ler um gráfico de candles]({lang}/blog/how-to-read-candlestick-charts/).
2. **Passo 2 — Afaste o zoom** para 6–12 meses. Procure lugares onde o preço virou **pelo menos 2–3 vezes** mais ou menos na mesma altura.
3. **Passo 3 — Desenhe uma linha horizontal.** No gráfico do TradingView, clique na ferramenta «Linha horizontal» (na barra de desenho à esquerda) e clique nos pontos de virada. Abaixo do preço atual é suporte; acima, resistência.
4. **Passo 4 — Transforme em região.** Os pavios quase nunca param no mesmo centavo. Pense numa faixa de alguns por cento, por exemplo «US$ 58–60», não «US$ 59,37».
5. **Passo 5 — Observe o que acontece na região,** não antes dela. O preço quica, trava ou atravessa com volume alto (as barras embaixo do gráfico)? Um rompimento com volume alto vale mais que um com volume pequeno.
6. **Passo 6 — Anote o plano antes de qualquer operação:** onde você sairia se estiver errado (um stop-loss logo depois da região) e quanto dinheiro isso custaria. Se a perda é grande demais, a operação é grande demais.

## Um exemplo (números ilustrativos)

Imagine uma ação que caiu para perto de US$ 50 em março, de novo em junho e de novo em setembro, e a cada vez voltou a subir. US$ 49–51 agora é uma **região de suporte**. Ela também subiu até uns US$ 65 três vezes e caiu de volta: US$ 64–66 é a **resistência**.

- Em novembro o preço cai para US$ 50,50. Um trader que espera que o piso segure pode comprar, com stop-loss em US$ 47,90 (um pouco abaixo da região). Risco por ação: US$ 2,60. Se depois o preço chegar a US$ 64, o ganho por ação é de US$ 13,50 — mas nada garante que ele chegue lá.
- Agora imagine que o preço cai para US$ 46 com volume forte. O piso foi rompido, o stop-loss é acionado e a perda é de US$ 2,60 por ação (mais taxas). Depois o preço volta a US$ 50 e trava: o antigo piso virou **teto**. Essa «troca de papéis» é uma das coisas mais comuns que você vai ver nos gráficos.

O preço real do bitcoin agora é {{price:btc}}; sua máxima histórica foi {{ath:btc}} ({{athd:btc}}). Máximas históricas são uma região de resistência clássica — muitos compradores dali esperam «recuperar o dinheiro».

> **⚠️ Atenção**
> - **Desenhar uma linha em cada oscilação.** Dez linhas num gráfico permitem «explicar» qualquer coisa e prever nada. Fique com 2–3 regiões que o preço claramente respeitou várias vezes.
> - **Tratar um nível como garantia.** Níveis se rompem, principalmente depois de grandes notícias. Sem stop-loss, uma operação de repique «segura» pode virar um prejuízo grande. A ESMA, reguladora europeia, constatou que de 74% a 89% das contas de CFD de pessoas físicas perdiam dinheiro.
> - **Usar alavancagem num nível «forte».** Dinheiro emprestado multiplica as perdas; uma pequena queda através da região pode zerar a posição (liquidação). Veja as posições ao vivo dos grandes traders no [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/) para ver como traders alavancados são liquidados rápido.

{{whales:BTC}}

## O que isso significa se você compra regularmente

Se você investe um valor fixo todo mês, não precisa operar essas regiões. Mesmo assim, elas ajudam a ler um gráfico com calma: uma queda até um antigo suporte não é motivo para pânico, e uma alta até uma antiga máxima não é motivo para comprar tudo de uma vez. O seu plano continua sendo o plano.

Continue no WhatIfStack: explore a [área de trading]({lang}/trading/), veja o que os maiores traders têm no [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/), adicione ativos à sua [lista de acompanhamento]({lang}/me/) e encontre todas as lições em [Aprender]({lang}/learn/).

## Fontes

- [CME Group Education: suporte e resistência](https://www.cmegroup.com/education/courses/technical-analysis/support-and-resistance.html)
- [Federal Reserve Bank de Nova York: Osler (2000), Support for resistance — análise técnica e câmbio intradiário](https://www.newyorkfed.org/research/epr/00v06n2/0007osle.html)
- [ESMA: medidas de intervenção sobre CFDs e opções binárias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Não é recomendação de investimento.*
