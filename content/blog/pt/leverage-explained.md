---
title: "Alavancagem no trading: o que é e por que a maioria perde com ela"
description: A alavancagem permite operar com dinheiro emprestado: a 10x, um movimento de 5% vira 50% do seu dinheiro. Como funciona, exemplo, dados oficiais e 3 erros.
date: 2026-12-06T13:45:00Z
category: learn
track: trading
step: 10
assets: btc, eth, spy
stat: 74–89%
stat_label: das contas de varejo em CFD perderam dinheiro nos dados que a ESMA analisou antes de limitar a alavancagem em 2018
---
**O que é alavancagem?** Alavancagem significa operar com **dinheiro emprestado** além do seu. Com alavancagem de 10x, US$ 100 do seu dinheiro controlam uma posição de US$ 1.000. Aí cada movimento do preço atinge o **seu** dinheiro com força 10 vezes maior — tanto os ganhos quanto as perdas. Se a perda consumir o seu depósito, a exchange fecha a operação automaticamente (uma **liquidação**) e o dinheiro some.

> **Pontos principais**
> - A alavancagem multiplica o resultado, não a sua habilidade: a 10x, um movimento de 5% contra você custa 50% do seu dinheiro, e um de ~10% pode zerá-lo.
> - Os reguladores constataram que a maioria dos traders comuns que usam produtos alavancados perde dinheiro; foi por isso que a Europa limitou a alavancagem de varejo em CFDs de cripto a 2:1.
> - Taxas e funding são cobrados sobre a posição **inteira**, não sobre o seu próprio dinheiro — então também crescem com a alavancagem.

## A ideia em um minuto

O seu próprio dinheiro numa operação alavancada se chama **margem** (um depósito que garante o empréstimo). A exchange ou a corretora empresta o resto. "10x" ou "10:1" quer dizer que a posição é 10 vezes a sua margem.

- Posição **+10%** a 10x → sua margem **+100%**.
- Posição **−10%** a 10x → sua margem **−100%** — liquidada, normalmente até um pouco antes, porque a exchange mantém uma pequena reserva de segurança.

A alavancagem aparece com nomes diferentes: **operar na margem** (pegar emprestado com a corretora para comprar mais ações), **futuros e contratos perpétuos** nas exchanges de cripto e **CFDs** (contratos por diferença — apostas no preço vendidas por corretoras). Nos EUA, a corretora normalmente pode emprestar no máximo 50% de uma compra de ações (ou seja, cerca de 2x) e pode vender suas ações sem perguntar se a conta cair demais, segundo o site para investidores da SEC. Exchanges de cripto muitas vezes oferecem 50x, 100x ou mais.

Em 2018, o regulador europeu ESMA limitou a alavancagem para clientes de varejo em CFDs: **30:1** para os principais pares de moedas, **20:1** para ouro e os principais índices, **5:1** para ações individuais e **2:1** para criptomoedas, além de um fechamento automático quando a margem cai para metade do valor exigido e de uma proteção contra perder mais do que o seu depósito.

## Passo a passo: antes de usar alavancagem

1. **Passo 1 — Encontre a configuração de alavancagem.** Na tela de futuros, normalmente é um botão como "10x" ou "Cross 20x" ao lado do formulário de ordem. Antes de tudo, reduza para **1x–2x**; muitos apps começam com um valor alto por padrão.
2. **Passo 2 — Escolha margem "isolada".** Isolada significa que só o dinheiro dessa operação pode ser perdido; a "cruzada" pode usar todo o saldo da conta para manter aberta uma operação perdedora.
3. **Passo 3 — Leia o preço de liquidação.** O formulário mostra "Liq. price" antes de você confirmar. Pergunte-se: a que distância ele está do preço de hoje? Se as oscilações diárias normais podem chegar lá, a operação está grande demais.
4. **Passo 4 — Dimensione a partir do stop, não da alavancagem.** Decida onde você sai (veja [stop-loss e take-profit]({lang}/blog/stop-loss-and-take-profit/)) e mantenha a perda nesse stop em cerca de 1% da conta ([a regra de 1%]({lang}/blog/position-size-and-the-1-percent-rule/)).
5. **Passo 5 — Confira os custos.** Veja a taxa de negociação e a taxa de funding (um pagamento periódico entre traders comprados e vendidos nos contratos perpétuos). Elas são cobradas sobre a posição inteira.

## Um exemplo com números

Você tem **US$ 1.000** e o bitcoin está cotado a US$ 100.000 (número redondo para a conta).

| | Sem alavancagem | Alavancagem de 10x |
|---|---|---|
| Tamanho da posição | US$ 1.000 | US$ 10.000 |
| Bitcoin **+5%** | +US$ 50 (+5%) | +US$ 500 (+50%) |
| Bitcoin **−5%** | −US$ 50 (−5%) | −US$ 500 (−50%) |
| Bitcoin **−10%** | −US$ 100 (−10%) | cerca de −US$ 1.000 — **liquidado** |
| Taxa de 0,05% na abertura + 0,05% no fechamento | US$ 1 | US$ 10 |

Sem alavancagem, uma queda de 10% é um dia ruim e você pode esperar. A 10x, a mesma queda encerra a operação — mesmo que o preço se recupere totalmente na manhã seguinte.

Qual o tamanho dos movimentos reais? O bitcoin agora: {{price:btc}}, {{fromath:btc}} do recorde. Oscilações diárias de 5–10% aconteceram muitas vezes na história dele.

O que os maiores traders estão fazendo com alavancagem agora? Posições compradas e vendidas das baleias em BTC, ao vivo: [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Atenção**
> - **Propaganda de "100x".** Alavancagem máxima alta é número de marketing. A 100x, um movimento de 1% contra você pode liquidar a posição.
> - **Colocar mais dinheiro para salvar uma operação perdedora.** Reforçar a margem para evitar a liquidação muitas vezes só aumenta a perda final.
> - **Copiar "sinais" e gurus alavancados.** Prints de operações com +500% escondem as contas liquidadas. Ninguém pode prometer lucro a você.

## O que isso significa se você compra todo mês

Se você compra um pouco todo mês e mantém — por exemplo [bitcoin]({lang}/btc/) ou um [fundo do S&P 500]({lang}/spy/) —, você não precisa de alavancagem nenhuma. Sem alavancagem, você não pode ser liquidado: um crash dói, mas você continua dono do que comprou e pode esperar. A alavancagem transforma um plano de longo prazo numa corrida contra o tempo. Se quiser aprender trading, comece com uma pequena quantia separada e 1x.

Próximos passos no WhatIfStack: veja como as posições alavancadas dos grandes traders abrem e fecham no [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/), leia a [seção de Trading]({lang}/trading/), compare [exchanges]({lang}/exchanges/), acompanhe o seu dinheiro na [sua carteira]({lang}/me/) e encontre todas as lições na [página Aprender]({lang}/learn/).

## Fontes

- [ESMA: ESMA concorda em proibir opções binárias e restringir CFDs para proteger investidores de varejo (março de 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [ESMA: ESMA adota as medidas finais de intervenção sobre CFDs e opções binárias (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)
- [Investor.gov (SEC): boletim para investidores — entendendo as contas de margem](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-understanding-margin-accounts)
- [FINRA: contas de margem — temas principais](https://www.finra.org/rules-guidance/key-topics/margin-accounts)

*Não é recomendação de investimento.*
