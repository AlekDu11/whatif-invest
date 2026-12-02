---
title: "Como operar na Hyperliquid passo a passo: 7 passos e taxa de 0,045%"
description: Como usar a Hyperliquid: quem pode, carteira, depósito de USDC, primeira operação com pouca alavancagem, liquidação, taxas e saque.
date: 2026-12-02 10:45
category: guides
tags: hyperliquid, trading
assets: hype, btc
stat: 0,045%
stat_label: taxa taker nos perpétuos da Hyperliquid, nível base (2.12.2026)
---
Para operar na Hyperliquid você conecta uma carteira cripto (ou entra com e-mail), deposita pelo menos 5 USDC e abre uma posição comprada ou vendida num futuro perpétuo, sem cadastro nem verificação de identidade. É rápido e barato, mas o produto principal é o trading alavancado, então a primeira lição honesta é como não ser liquidado.

> **Principais pontos**
> - A taxa base da Hyperliquid em futuros perpétuos era de 0,045% para ordens a mercado e 0,015% para ordens limitadas que ficam no livro (página de taxas, consultada em 2 de dezembro de 2026).
> - O depósito mínimo é de 5 USDC; com carteira, um depósito menor se perde de vez, segundo a documentação oficial.
> - Os termos da Hyperliquid excluem residentes dos Estados Unidos, de Ontário (Canadá) e de territórios sob sanções.

## O que é a Hyperliquid

A Hyperliquid é uma corretora descentralizada (DEX) com blockchain própria. O produto mais conhecido são os **futuros perpétuos** («perps»): contratos que acompanham o preço de BTC, ETH, HYPE e muitas outras moedas, sem data de vencimento. Dá para apostar na alta (long) ou na queda (short) e usar alavancagem, ou seja, exposição emprestada que multiplica tanto o ganho quanto a perda. Também há um mercado à vista, onde você simplesmente compra tokens.

Por ser uma DEX, ninguém guarda a sua conta: a carteira é o seu login e cada operação fica registrada na blockchain. É por isso que as posições das baleias são públicas, e você pode vê-las ao vivo no nosso [rastreador de baleias da Hyperliquid]({lang}/trading/hyperliquid/).

{{whales:BTC}}

## Quem pode usar

Os termos de uso da Hyperliquid (versão de 15 de junho de 2026) tratam como «pessoas restritas» os residentes dos **Estados Unidos**, da província canadense de **Ontário** e de territórios sob sanções ou controle de exportação (por exemplo Cuba, Irã, Coreia do Norte, Síria e as regiões ocupadas da Crimeia, Donetsk e Luhansk). Se você mora lá, não é para você, e não ensinamos a contornar a regra. No Brasil e em Portugal valem as regras locais sobre derivativos cripto, e a Hyperliquid não é uma intermediária supervisionada pela CVM nem por outro regulador, então não há proteção ao investidor.

## Passo a passo: sua primeira operação

1. **Escolha como entrar.** Com uma carteira EVM (a documentação sugere a Rabby; MetaMask, Coinbase Wallet e WalletConnect também funcionam) ou com e-mail. Com carteira, anote a frase de recuperação no papel e não mostre a ninguém: quem tem a frase tem o dinheiro.
2. **Consiga USDC.** Compre na corretora que você já usa. Para entrar com carteira você precisa de USDC na rede **Arbitrum** e um pouco de ETH na Arbitrum para o gás. Contas com e-mail também podem depositar USDC vindos de Ethereum, Base ou Polygon.
3. **Abra a [Hyperliquid](/go/hyperliquid?from=guide-hl&l=pt) e clique em Connect.** Com e-mail, digite o código de 6 dígitos recebido. Com carteira, confirme a conexão, clique em **Enable Trading** e assine: essa assinatura não custa gás.
4. **Deposite.** Digite o valor e confirme na carteira. Segundo a documentação, chega em menos de um minuto. Envie pelo menos 5 USDC e apenas USDC numa rede aceita.
5. **Primeiro a alavancagem e a margem.** Antes da ordem, clique no botão de alavancagem e escolha **1x–3x**. Ative a margem **Isolated** (isolada): assim uma operação perdedora só pode perder a margem dela, e não a conta toda (o padrão é cross).
6. **Faça uma ordem pequena.** Escolha a moeda, Long ou Short e o tamanho. A margem necessária é o tamanho dividido pela alavancagem: uma posição de US$ 300 a 3x trava US$ 100. Ordem limitada (seu preço, espera no livro) é mais barata que ordem a mercado.
7. **Stop-loss e plano de saída.** Coloque um stop-loss logo e veja o preço de liquidação ao lado da posição. Para sacar, feche a posição e use **Withdraw**: segundo a documentação, os USDC chegam à sua carteira na Arbitrum em cerca de 3–4 minutos, e o app mostra qualquer pequena taxa antes de confirmar.

## Como funciona a liquidação

Toda posição tem um preço de liquidação. Quando o seu patrimônio cai abaixo da margem de manutenção (metade da margem inicial na alavancagem máxima daquela moeda), a Hyperliquid começa a fechar a posição a mercado. Se não bastar, a posição vai para o cofre liquidante do protocolo, e segundo a documentação a margem restante não é devolvida. A liquidação usa o **preço de marcação**, que combina preços de grandes corretoras com o livro da Hyperliquid, então ela pode acontecer mesmo quando o último negócio na tela parece normal.

Em números simples: com 10x, um movimento de cerca de 10% contra você zera a margem; com 2x, é preciso perto de 50%. Pouca alavancagem dá espaço para errar.

## Quanto custa

| Taxa (nível base, 2 de dezembro de 2026) | Perpétuos | À vista |
|---|---|---|
| Taker (ordem a mercado) | 0,045% | 0,070% |
| Maker (ordem limitada no livro) | 0,015% | 0,040% |

Uma posição de US$ 1.000 aberta e fechada a mercado custa cerca de US$ 0,90 em taxas. Além disso há o **funding**, pagamentos entre comprados e vendidos enquanto a posição está aberta, que você paga ou recebe conforme o mercado. Fazer staking de HYPE dá desconto de 5% (acima de 10 HYPE) até 40%, e a página de taxas diz que os descontos de indicação valem para os primeiros US$ 25 milhões de volume. O token da própria corretora está agora em {{price:hype}}.

## Atenção

- **A maioria de quem opera alavancado perde.** Quando a ESMA restringiu em 2018 produtos alavancados parecidos (CFDs) para clientes de varejo na Europa, os dados dos supervisores mostravam que entre 74% e 89% das contas de varejo perdiam dinheiro. Por isso também limitou a alavancagem de CFDs cripto a 2x.
- **Sem garantia de depósito e sem ninguém para desfazer um erro.** Rede errada ou site falso, e o dinheiro some. Entre sempre pelo seu próprio favorito.
- **Falsos «airdrops da Hyperliquid» e sites de «claim»** são comuns. O app verdadeiro nunca pede sua frase de recuperação.
- **Copiar baleias não é estratégia.** Elas podem ter outras posições em outro lugar, e o risco delas não é o seu.

## O que isso significa se você compra todo mês

Alavancagem e compra recorrente puxam para lados opostos. Comprar um valor fixo todo mês funciona porque você não precisa acertar o momento; uma operação alavancada fracassa se você errar por algumas horas. Para comparar: quem colocou US$ 10 por dia em bitcoin durante 5 anos investiu {{dcainv:5}} e hoje tem {{dca:btc:5}} ({{dcaroi:btc:5}}), sem preço de liquidação algum, embora o bitcoin já tenha caído mais de 70% a partir de um pico no passado. Se for testar a Hyperliquid, use só uma fatia pequena que você aceita perder inteira, e teste seu plano na [calculadora de bitcoin]({lang}/btc/#calc). Outras plataformas e suas ofertas estão na nossa [página de bônus]({lang}/bonuses/).

## Perguntas frequentes

**Preciso de verificação (KYC) na Hyperliquid?** Não. Você conecta uma carteira ou entra com e-mail, sem documentos. Isso também significa que ninguém recupera uma carteira perdida.

**Qual é o depósito mínimo?** 5 USDC. Com carteira, valores menores se perdem; em contas com e-mail, depósitos entre 1 e 5 USDC são devolvidos.

**Que alavancagem um iniciante deve usar?** A Hyperliquid aceita qualquer número inteiro até o máximo de cada moeda. Comece com 1x–3x e margem isolada; 1x num perpétuo é parecido com ter a moeda, menos o funding.

**A Hyperliquid funciona no meu país?** Os termos excluem EUA, Ontário e regiões sancionadas. Nos demais, confira as regras e os impostos do seu país sobre derivativos cripto.

## Fontes

- [Hyperliquid Docs: como começar a operar](https://hyperliquid.gitbook.io/hyperliquid-docs/onboarding/how-to-start-trading) (consultado em 2.12.2026)
- [Hyperliquid Docs: taxas](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees) (consultado em 2.12.2026)
- [Hyperliquid Docs: liquidações](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations) e [margem](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/margining)
- [Hyperliquid Docs: depósitos de USDC](https://hyperliquid.gitbook.io/hyperliquid-docs/support/faq/deposit-or-transfer-issues-missing-lost/deposited-usdc.md)
- [Datawallet: países aceitos e restritos pela Hyperliquid](https://www.datawallet.com/crypto/hyperliquid-supported-and-restricted-countries) (resumo dos termos de 15.06.2026)
- [ESMA: restrições aos CFDs para o varejo, 27.03.2018](https://www.esma.europa.eu/node/84933)

Salve o WhatIfStack nos favoritos para acompanhar as baleias ao vivo e entre no [nosso canal do Telegram](https://t.me/WhatIfStack).

*Isto não é recomendação de investimento. Operar alavancado pode levar todo o seu depósito muito rápido; resultados passados não garantem retornos futuros. O link da Hyperliquid é de parceiro e não muda as suas taxas.*
