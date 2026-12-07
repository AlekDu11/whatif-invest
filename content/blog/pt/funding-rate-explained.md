---
title: "Taxa de funding: por que você paga ou recebe para manter um perpétuo"
description: A taxa de funding é um pequeno pagamento entre longs e shorts a cada poucas horas. Como funciona, onde ver, um exemplo com números e os 3 erros que mais custam.
date: 2026-12-07T02:25:00Z
category: learn
track: trading
step: 12
assets: btc, eth, hype
stat: 10,95%
stat_label: ao ano — quanto soma a taxa de funding padrão da Binance de 0,01% a cada 8 horas, se paga em todos os pagamentos durante 365 dias (regras de funding da Binance)
---
**O que é a taxa de funding?** É um pequeno pagamento que os traders de um [contrato perpétuo]({lang}/blog/futures-and-perpetual-contracts/) fazem entre si a cada poucas horas. Quando ela é **positiva**, quem aposta na alta (**longs**) paga quem aposta na queda (**shorts**); quando é **negativa**, os shorts pagam os longs. A exchange usa a taxa para manter o preço do perpétuo perto do preço real (spot).

> **Pontos principais**
> - O funding é cobrado sobre a **posição inteira**, não sobre o seu depósito — com [alavancagem]({lang}/blog/leverage-explained/) ele pode comer a sua margem rápido.
> - Você só paga ou recebe se estiver com a posição aberta no momento exato do funding.
> - Uma taxa de funding muito alta significa que um lado está lotado — é um alerta, não um sinal para operar.

## Por que o funding existe

Um contrato futuro normal tem data de vencimento, então nesse dia o preço dele precisa encontrar o preço real. Um perpétuo nunca vence, por isso precisa de outro "ímã". Esse ímã é o funding:

- Compradores demais → o perpétuo é negociado **acima** do spot → o funding fica positivo → os longs pagam os shorts → manter um long fica mais caro, e o preço é puxado de volta para baixo.
- Vendedores demais → o perpétuo é negociado **abaixo** do spot → o funding fica negativo → os shorts pagam os longs.

## Como funcionam os números

Nos futuros da Binance, o funding é pago por padrão a cada **8 horas** (00:00, 08:00 e 16:00 UTC). A taxa tem duas partes: uma **parte de juros** fixa de 0,03% ao dia (0,01% a cada 8 horas) e um **prêmio** — o quanto o preço do perpétuo se afasta do preço do índice. Com o mercado calmo, a taxa costuma ficar em exatamente 0,01%. A Binance pode encurtar o intervalo para 1 hora quando a taxa chega ao limite. Na Hyperliquid, o funding é pago **a cada hora**.

A fórmula de que você realmente precisa é simples:

**Pagamento de funding = tamanho da posição × taxa de funding**

A exchange não cobra taxa sobre o funding — o dinheiro passa de um grupo de traders para o outro.

## Passo a passo: conferindo o funding antes de abrir uma operação

1. **Passo 1 — Encontre a linha do funding** na tela do perpétuo, perto do preço: por exemplo "Funding / Countdown 0.0100% 03:12:45". A contagem regressiva mostra o tempo até o próximo pagamento.
2. **Passo 2 — Leia o sinal.** Mais = os longs pagam. Menos = os shorts pagam. Se você pretende abrir um long e o funding está +, quem paga é você.
3. **Passo 3 — Confira o intervalo.** 8 horas, 4 horas ou 1 hora? Muitos apps mostram isso em "Detalhes do contrato". 0,01% por hora é oito vezes mais que 0,01% a cada 8 horas.
4. **Passo 4 — Faça a conta do seu plano.** Tamanho da posição × taxa × número de pagamentos enquanto você mantém a posição. Compare o resultado com a sua margem, não com a posição.
5. **Passo 5 — Olhe o histórico.** A maioria das exchanges mostra um gráfico do histórico do funding. Se o funding disparou muito acima do normal, o mercado está lotado de um lado, e movimentos bruscos contra esse lado (e liquidações) ficam mais prováveis.

## Um exemplo com números

Você abre um **long** no perpétuo de BTC de **US$ 10.000** com **US$ 1.000** de margem (10x). Números redondos para facilitar a conta.

| Taxa de funding (a cada 8 horas) | Por pagamento | Por dia (3 pagamentos) | 30 dias | Parte da sua margem de US$ 1.000 |
|---|---|---|---|---|
| +0,01% (mercado calmo) | US$ 1 | US$ 3 | US$ 90 | **9%** |
| +0,05% (mercado eufórico) | US$ 5 | US$ 15 | US$ 450 | **45%** |
| −0,01% (os shorts pagam) | +US$ 1 para você | +US$ 3 | +US$ 90 | +9% |

Mesmo com o mercado calmo, um long de 10x mantido por um mês custa cerca de 9% do seu depósito só em funding — antes das taxas de negociação e antes de o preço se mexer. Em um ano, 0,01% a cada 8 horas soma 10,95% da posição inteira.

Bitcoin agora: {{price:btc}}. O que os maiores traders estão fazendo nos perpétuos? Posições long e short das baleias em BTC, ao vivo: [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Atenção**
> - **Esquecer o multiplicador.** 0,01% parece pouco, mas é cobrado sobre a posição inteira. Com alavancagem de 10x, é 0,1% do seu dinheiro a cada pagamento.
> - **"Farmar" funding negativo às cegas.** Receber funding num short não vale nada se o preço pular 10% contra você. O risco de preço é muito maior que o pagamento.
> - **Tratar funding alto como sinal de trade.** Ele mostra lotação, não direção. Um mercado lotado pode continuar assim por mais tempo do que a sua margem aguenta. Dimensione cada operação com [a regra do 1%]({lang}/blog/position-size-and-the-1-percent-rule/) e use um [stop-loss]({lang}/blog/stop-loss-and-take-profit/).

A maioria dos traders comuns perde dinheiro com produtos alavancados — o regulador europeu ESMA constatou que 74–89% das contas de CFD de varejo perdiam dinheiro quando restringiu esses produtos em 2018. O funding é mais um custo em cima disso.

## O que isso significa se você compra todo mês

Se você compra uma moeda no mercado spot um pouco todo mês, nunca paga funding: não há contrato, nem vencimento, nem liquidação. O funding só é custo para quem opera perpétuos. Ainda assim, para entender o humor do mercado, vale a pena olhar o funding — apenas como informação.

Próximos passos no WhatIfStack: veja se as baleias estão mais em long ou em short no [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/), leia a [seção de Trading]({lang}/trading/), compare [exchanges]({lang}/exchanges/), confira o [Bitcoin]({lang}/btc/) e encontre todas as lições na [página Aprender]({lang}/learn/).

## Fontes

- [Binance: Introduction to Binance Futures funding rates](https://www.binance.com/en/support/faq/360033525031)
- [Documentação da Hyperliquid: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [CFTC: Crypto asset perpetual contracts — one-pager](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [ESMA: medidas de intervenção sobre CFDs e opções binárias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Não é recomendação de investimento.*
