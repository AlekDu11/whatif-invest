---
title: "Futuros e contratos perpétuos explicados de forma simples"
description: Um futuro é um contrato sobre um preço, não a moeda em si. Os perpétuos não vencem e usam uma taxa de funding. Como funcionam, um exemplo e 3 erros graves.
date: 2026-12-06T13:55:00Z
category: learn
track: trading
step: 11
assets: btc, eth, hype
stat: US$ 6,4 trilhões
stat_label: de volume mensal de contratos perpétuos de cripto em maio de 2025, contra US$ 35 bilhões em janeiro de 2018 (CoinDesk Data via FIA)
---
**O que são futuros e perpétuos?** Um **contrato futuro** é um acordo para comprar ou vender algo a um preço definido numa data futura definida. Você negocia o **contrato**, não o ativo em si. Um **contrato perpétuo** ("perp") é um futuro no estilo cripto **sem data de vencimento**: você pode mantê-lo pelo tempo que quiser, e um pequeno pagamento periódico chamado **taxa de funding** mantém o preço dele perto do preço real (spot).

> **Pontos principais**
> - Com futuros e perpétuos você nunca é dono da moeda nem do barril de petróleo — só ganha ou perde dinheiro com a variação do preço.
> - Os dois quase sempre são negociados com [alavancagem]({lang}/blog/leverage-explained/), então um movimento pequeno pode zerar o seu dinheiro (liquidação).
> - Os perpétuos cobram ou pagam funding a cada poucas horas; no lado mais lotado, esse custo cresce rápido.

## Futuros em um minuto

Os futuros foram inventados para agricultores e indústrias. Na primavera, um agricultor combina vender trigo em setembro pelo preço de hoje; uma padaria combina comprar. Os dois eliminam a incerteza. Hoje os traders também usam futuros para apostar no preço do petróleo, do ouro, de índices de ações e do bitcoin.

- Um futuro tem uma **data de vencimento** (por exemplo, o fim de um mês ou de um trimestre). Nesse dia o contrato é liquidado, normalmente em dinheiro.
- Para manter a posição depois do vencimento, você precisa **"rolar"**: fechar o contrato antigo e abrir o seguinte — pagando taxas a cada vez.
- Você deposita só uma **margem** (uma garantia), não o valor total. É daí que vem a alavancagem.

## Perpétuos em um minuto

Os contratos perpétuos foram lançados pela primeira vez em 2016 pela exchange de cripto BitMEX. O regulador de derivativos dos EUA, a CFTC, diz que eles são a forma dominante de negociar derivativos de cripto no mundo.

- **Sem vencimento.** Você mantém até fechar — ou até ser liquidado.
- **Taxa de funding.** A cada poucas horas, os traders de um lado pagam os do outro. Se o perpétuo está **acima** do preço spot (compradores demais, os "longs"), os longs pagam os shorts. Se está **abaixo**, os shorts pagam os longs. Isso puxa o preço de volta para o spot.
- **Com que frequência.** Exchanges offshore costumam pagar funding a cada 8 horas; a Hyperliquid paga a cada hora. O funding é calculado sobre a **posição inteira**, não só sobre a sua margem.
- **24/7.** Os perpétuos são negociados o tempo todo, inclusive nos fins de semana, quando a liquidez pode ser baixa.

## Passo a passo: lendo a tela de um perpétuo antes de apertar qualquer botão

1. **Passo 1 — Encontre o nome do contrato.** Algo como "BTC-USDT Perpetual" ou "BTC-PERP". "Perpetual" significa sem vencimento; uma data (por exemplo "BTC 0327") indica um futuro com vencimento.
2. **Passo 2 — Compare dois preços.** O "preço de marcação" (mark price, usado nas liquidações) e o "índice" ou "spot". Uma diferença grande mostra que o mercado está todo de um lado só.
3. **Passo 3 — Leia a linha do funding.** Por exemplo "Funding 0,01% / 8h, próximo em 02:14". Positivo = os longs pagam. Multiplique pelo tamanho da posição para ver o seu custo.
4. **Passo 4 — Defina a alavancagem e o modo de margem.** Baixe a alavancagem para 1x–2x e escolha "isolada", para que só o dinheiro desta operação fique em risco.
5. **Passo 5 — Confira o preço de liquidação** mostrado no formulário de ordem e a sua saída (veja [stop-loss e take-profit]({lang}/blog/stop-loss-and-take-profit/)). Dimensione a operação com [a regra de 1%]({lang}/blog/position-size-and-the-1-percent-rule/).

## Um exemplo com números

Você abre um **long** no perpétuo de BTC de **US$ 5.000** com **US$ 1.000** de margem (5x). O funding é de **+0,01% a cada 8 horas** (números redondos para facilitar a conta).

| | Valor |
|---|---|
| Funding por pagamento: US$ 5.000 × 0,01% | US$ 0,50 |
| Por dia (3 pagamentos) | US$ 1,50 |
| Em 30 dias | cerca de US$ 45 = **4,5% da sua margem de US$ 1.000** |
| Taxas, 0,05% na abertura + 0,05% no fechamento | US$ 5 |
| Bitcoin −10% | −US$ 500 = **−50% da sua margem** |
| Bitcoin cerca de −20% | margem perdida — **liquidado** |

Repare: mesmo que o preço fique parado por um mês, você perde cerca de 5% só com funding e taxas. Quando o mercado está muito eufórico, o funding pode ser várias vezes maior.

Bitcoin agora: {{price:btc}}, {{fromath:btc}} do seu recorde. O que os maiores traders estão fazendo nos perpétuos? Posições long e short das baleias em BTC, ao vivo: [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Atenção**
> - **Esquecer o funding.** Manter um perpétuo por semanas pode custar mais que as taxas de negociação. É um aluguel que você paga a cada poucas horas.
> - **Alavancagem alta por padrão.** Muitos apps abrem a tela de futuros em 10x–20x. Reduza antes da primeira ordem.
> - **"Perpétuo é igual a comprar a moeda".** Não é: você não é dono de nada, pode ser liquidado num pico rápido e não pode sacar a moeda para a sua [própria carteira]({lang}/blog/how-to-withdraw-crypto-to-your-own-wallet/).

## O que isso significa se você compra todo mês

Se você compra um pouco todo mês e mantém — por exemplo [bitcoin]({lang}/btc/) no mercado spot —, não precisa de futuros nem de perpétuos. Comprar no spot não tem funding, nem vencimento, nem liquidação. Os reguladores alertam repetidamente que a maioria dos traders comuns que usam produtos alavancados perde dinheiro; se quiser aprender, use uma quantia pequena separada e 1x.

Próximos passos no WhatIfStack: veja como os grandes traders abrem e fecham posições em perpétuos no [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/), leia a [seção de Trading]({lang}/trading/), compare [exchanges]({lang}/exchanges/), acompanhe o seu dinheiro na [sua carteira]({lang}/me/) e encontre todas as lições na [página Aprender]({lang}/learn/).

## Fontes

- [CFTC: Crypto asset perpetual contracts — one-pager (Office of Customer Education and Outreach)](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [FIA MarketVoice: Explainer — perpetual futures contracts (24 de setembro de 2025)](https://www.fia.org/marketvoice/articles/explainer-perpetual-futures-contracts)
- [Documentação da Hyperliquid: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [ESMA: ESMA adota as medidas finais de intervenção sobre CFDs e opções binárias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Não é recomendação de investimento.*
