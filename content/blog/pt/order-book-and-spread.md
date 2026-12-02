---
title: "Livro de ofertas e spread: como ler, passo a passo"
description: O que as listas verde e vermelha da tela de negociação significam, como o spread e um livro raso custam dinheiro, com um exemplo e 3 erros comuns.
date: 2026-12-02T15:25:00Z
category: learn
track: trading
step: 3
assets: btc, aapl
stat: 5%
stat_label: perdidos na hora ao comprar e vender US$ 100 quando o spread de uma moeda pequena é 0,095 / 0,100
---
**O que é o livro de ofertas?** É a lista ao vivo de todos que esperam para comprar (bids, normalmente em verde) e todos que esperam para vender (asks, normalmente em vermelho), em cada preço. O **spread** é a diferença entre o melhor bid e o melhor ask — um custo escondido que você paga sempre que compra ou vende a mercado.

> **Pontos principais**
> - O melhor ask é o preço mais barato pelo qual você consegue comprar agora; o melhor bid é o preço mais alto pelo qual você consegue vender agora.
> - O spread é um custo: numa moeda ou ação grande é mínimo; numa moeda pequena pode passar de 5%.
> - Uma ordem a mercado grande «come» vários níveis do livro, e o preço médio fica pior do que o da tela (slippage, ou derrapagem).

## A tela, em palavras simples

Abra a tela de negociação de qualquer corretora ou exchange e você verá duas colunas de números:

- **Asks (vermelho, em cima):** preços e quantidades dos vendedores. O mais baixo é o **melhor ask**.
- **Bids (verde, embaixo):** preços e quantidades dos compradores. O mais alto é o **melhor bid**.
- **A linha do meio:** o preço do último negócio, que a maioria dos apps mostra como «o preço».
- **Profundidade** (quanto está esperando em cada nível): barras longas, muitas ordens; barras curtas, poucas. Muitos apps também desenham um **gráfico de profundidade** — duas «montanhas», e o vão entre elas é o spread.

Cada **ordem limitada** (veja a aula anterior sobre tipos de ordem) fica nesse livro até alguém aceitá-la. Uma **ordem a mercado** pega as melhores ordens que já estão esperando.

## Um exemplo (números ilustrativos)

Imagine que o livro de ofertas de uma moeda seja assim:

| Lado | Preço | Quantidade |
|---|---|---|
| Ask | $100,050 | 0.5 |
| Ask | $100,010 | 0.2 |
| Ask (melhor) | $100,000 | 0.1 |
| Bid (melhor) | $99,990 | 0.3 |
| Bid | $99,950 | 0.6 |

- **Spread:** US$ 100.000 − US$ 99.990 = **US$ 10**, cerca de 0,01%. É um mercado profundo e líquido.
- **Você aperta «Comprar a mercado 0,5».** A ordem pega 0,1 a US$ 100.000 (US$ 10.000), 0,2 a US$ 100.010 (US$ 20.002) e os 0,2 restantes a US$ 100.050 (US$ 20.010). Total **US$ 50.012**, média **US$ 100.024** — US$ 24 acima do «preço» que você via, antes das taxas. Isso é **slippage**.
- **Agora uma moeda pequena:** melhor bid US$ 0,095, melhor ask US$ 0,100. Você compra US$ 100 → 1.000 tokens. Vende na hora → US$ 95. Perdeu **5%** só com o spread, sem o preço sequer se mexer.

Em ativos reais, olhe sempre o livro ao vivo: o bitcoin está agora em {{price:btc}} e, numa exchange grande, seu spread costuma ser uma fração minúscula de um por cento; uma ação grande como a [Apple]({lang}/aapl/) no horário normal de pregão também. Moedas pequenas e empresas pequenas podem ser bem diferentes.

## Passo a passo: leia o livro antes de negociar

1. **Passo 1 — Abra a tela de negociação** e encontre a aba «Livro de ofertas» (no celular ela costuma ficar atrás de um pequeno ícone «Book» ou de lista).
2. **Passo 2 — Ache o melhor bid e o melhor ask** — os dois números mais perto da linha do meio.
3. **Passo 3 — Calcule o spread em %:** (ask − bid) ÷ ask × 100. Abaixo de 0,1% está ok para iniciantes; acima de 1% é caro; acima de 3%, pense duas vezes.
4. **Passo 4 — Confira a profundidade** do lado que você vai pegar: se for comprar, some as quantidades dos asks até cobrir sua ordem. Se precisar de muitos níveis, o preço médio piora.
5. **Passo 5 — Use ordem limitada** em livros rasos: coloque seu preço no melhor ask ou um pouco acima, e você nunca paga mais do que planejou.
6. **Passo 6 — Olhe de novo em horários agitados.** O spread abre à noite, nos fins de semana em alguns mercados, fora do horário da bolsa e em notícias fortes.

> **⚠️ Atenção**
> - **Ordens a mercado em moedas pequenas.** Livro raso mais spread largo podem custar 5–20% num clique. Use ordens limitadas.
> - **Confiar num «paredão».** Uma ordem enorme no livro pode ser cancelada em um segundo (há quem coloque paredões falsos — o chamado spoofing, ilegal em mercados regulados). O livro mostra intenções, não promessas.
> - **Esquecer o spread nas contas.** Taxas + spread + slippage são pagos em toda compra e toda venda. Negociar com frequência multiplica esses custos — um dos motivos pelos quais reguladores como a ESMA constataram que a maioria das contas de varejo que operam CFDs alavancados perde dinheiro.

## O que isso significa se você compra regularmente

Se você compra um pouco todo mês e mantém, o spread em ativos grandes é um custo minúsculo e pontual — bem menor do que para quem entra e sai todo dia. Fique em ativos líquidos, evite ordens a mercado em mercados rasos, e o spread quase não pesa. Por exemplo, US$ 10 por dia em bitcoin durante 3 anos valeriam hoje {{dca:btc:3}}, tendo aplicado {{dcainv:3}} — resultado passado, não previsão.

Continue no WhatIfStack: veja como os maiores traders se posicionam no [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/), visite a [seção de trading]({lang}/trading/), compare [exchanges]({lang}/exchanges/) por taxas e volume e encontre todas as aulas na página [Aprender]({lang}/learn/).

## Fontes

- [Investor.gov (SEC): Spread entre compra e venda (bid-ask)](https://www.investor.gov/introduction-investing/investing-basics/glossary/bid-ask-spread)
- [Binance Support: Livro de ofertas e profundidade de mercado](https://www.binance.com/en/support/faq/detail/da311403b10347f09ff783a2525c8aa6)
- [Coinbase Learn: O que é um livro de ofertas?](https://www.coinbase.com/learn/advanced-trading/what-is-an-order-book)
- [ESMA: Acordo para proibir opções binárias e restringir CFDs (2018)](https://www.esma.europa.eu/node/84933)

*Não é recomendação de investimento.*
