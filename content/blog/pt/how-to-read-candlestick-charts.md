---
title: "Como ler um gráfico de candles: um candle e depois o gráfico todo"
description: Um candle mostra 4 preços: abertura, máxima, mínima e fechamento. Como ler o corpo e os pavios, escolher o tempo gráfico e 3 erros de iniciante.
date: 2026-12-03T15:25:00Z
category: learn
track: trading
step: 4
assets: btc, spy
stat: 4
stat_label: preços em cada candle — abertura, máxima, mínima e fechamento
---
**Como ler um gráfico de candles?** Cada «candle» (vela) mostra o que o preço fez em um período — por exemplo, um dia: onde começou (abertura), o ponto mais alto e o mais baixo (máxima, mínima) e onde terminou (fechamento). Verde quer dizer que fechou acima da abertura; vermelho, abaixo. Coloque muitos candles lado a lado e você vê a história do mercado num relance.

> **Principais pontos**
> - Um candle = 4 preços: abertura, máxima, mínima e fechamento. O **corpo** grosso vai da abertura ao fechamento; os **pavios** finos chegam à máxima e à mínima.
> - O **tempo gráfico** define o que é um candle: no «1D» é um dia; no «1h», uma hora. O mesmo mercado pode parecer calmo em um e maluco em outro.
> - Candles descrevem o passado, não preveem o futuro. Padrões com nomes chamativos não garantem nada — a maioria dos traders pessoa física que opera em gráficos curtos perde dinheiro.

## De onde vêm os candles

Os gráficos de candles surgiram no Japão do século XVIII, onde o comerciante de arroz Munehisa Homma estudou como o humor dos negociantes mexia no preço do arroz. O analista americano Steve Nison levou o método ao Ocidente com o livro *Japanese Candlestick Charting Techniques*, de 1991. Hoje quase toda corretora, exchange e site de gráficos — incluindo os [gráficos do TradingView no WhatIfStack]({lang}/btc/) — mostra candles por padrão.

## Um candle, parte por parte

- **Corpo (a parte grossa):** do preço de abertura ao de fechamento.
- **Corpo verde (ou branco/vazado):** o fechamento ficou **acima** da abertura — o preço subiu no período.
- **Corpo vermelho (ou preto/preenchido):** o fechamento ficou **abaixo** da abertura — o preço caiu.
- **Pavio superior (ou sombra):** a linha fina até o preço **mais alto**.
- **Pavio inferior:** a linha fina até o preço **mais baixo**.

Cores são uma configuração, não uma lei. Na China e na Coreia do Sul muitos apps mostram alta em vermelho e queda em verde ou azul. Sempre confira a legenda.

## Um exemplo (números ilustrativos)

Imagine um candle diário de bitcoin:

- Abertura: US$ 90.000 — o preço no início do dia.
- Máxima: US$ 93.000 — a ponta do pavio superior.
- Mínima: US$ 88.500 — o fim do pavio inferior.
- Fechamento: US$ 92.000 — o preço no fim do dia.

O fechamento (US$ 92.000) está acima da abertura (US$ 90.000), então o candle é **verde**. O corpo tem US$ 2.000 (+2,2%). Durante o dia o preço caiu US$ 1.500 abaixo da abertura e depois tocou US$ 93.000, mas não ficou no topo: fechou US$ 1.000 abaixo. A faixa inteira, da mínima à máxima, foi de US$ 4.500 — cerca de 5% em um dia. Essa faixa é uma medida rápida de quão agitado (volátil) o mercado estava.

O preço real do bitcoin agora é {{price:btc}}.

## Passo a passo: leia um gráfico real em 2 minutos

1. **Passo 1 — Abra a página de um ativo,** por exemplo [Bitcoin]({lang}/btc/) ou o fundo de S&P 500 [SPY]({lang}/spy/), e role até o gráfico.
2. **Passo 2 — Ative os candles** se aparecer uma linha: no gráfico do TradingView, toque no botão de tipo de gráfico (o ícone de vela) e escolha «Candles».
3. **Passo 3 — Escolha o tempo gráfico.** Comece com «1D» (um candle = um dia). «1W» (semana) mostra o quadro geral; «1h» ou «15m» mostram ruído que muda a cada minuto.
4. **Passo 4 — Passe o cursor sobre um candle.** No topo aparecem O, H, L, C (abertura, máxima, mínima, fechamento). Compare com o formato: corpo = de O a C, pavios = H e L.
5. **Passo 5 — Leia a sequência, não um candle só.** Nas últimas semanas há mais verdes ou vermelhos? Os corpos estão crescendo (movimentos fortes) ou encolhendo (o mercado se acalma)? Pavios longos mostram que o preço foi longe e voltou — compradores ou vendedores o empurraram de volta.
6. **Passo 6 — Olhe as barras de volume** embaixo do gráfico: um candle grande com muito volume significa que muita gente negociou; com volume minúsculo, significa menos.

> **⚠️ Atenção**
> - **Tratar padrões como sinais.** «Martelo», «doji» ou «engolfo» descrevem um formato, não uma promessa. Um estudo de 2006 no *Journal of Banking & Finance* testou padrões de candles em grandes ações dos EUA (1992–2002) e concluiu que eles não geravam valor para os investidores.
> - **Operar no gráfico de 1 minuto.** Tempos curtos são quase só ruído, e cada operação custa taxas e spread (veja a lição sobre o [livro de ofertas e o spread]({lang}/blog/order-book-and-spread/)). O regulador europeu ESMA constatou que 74% a 89% das contas de varejo perdiam dinheiro com CFDs.
> - **Esquecer o tempo gráfico.** Um «enorme candle vermelho» no gráfico de 5 minutos pode ser uma pequena correção no diário. Antes de reagir, confira qual tempo gráfico você está vendo.

## O que isso significa se você compra regularmente

Se você compra um pouco todo mês, não precisa ler cada candle. Um gráfico semanal ou mensal basta para ver onde o preço está em relação ao último ano — e um candle vermelho só significa que sua próxima compra regular leva um pouco mais pelo mesmo dinheiro. Candles são uma habilidade de leitura, não um motivo para operar mais.

Continue no WhatIfStack: veja o que os maiores traders de cripto estão fazendo na [área de trading]({lang}/trading/) e no [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/) ao vivo, adicione ativos à sua [lista de acompanhamento]({lang}/me/) e encontre todas as lições em [Aprender]({lang}/learn/).

## Fontes

- [CME Group Education: tipos de gráfico — candles, linha, barras](https://www.cmegroup.com/education/courses/technical-analysis/chart-types-candlestick-line-bar.html)
- [Britannica Money: gráficos e padrões de candles](https://britannica.com/money/candlestick-pattern-charts)
- [Marshall, Young & Rose (2006): Candlestick technical trading strategies — can they create value for investors? Journal of Banking & Finance 30(8)](https://ideas.repec.org/a/eee/jbfina/v30y2006i8p2303-2323.html)
- [ESMA: medidas de intervenção sobre CFDs e opções binárias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Não é recomendação de investimento.*
