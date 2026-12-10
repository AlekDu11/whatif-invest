---
title: Prom（PROM）通俗解读：基于Polygon CDK的zkEVM二层网络、2024年上线主网、总量约1900万枚
description: 用大白话看Prom：这条基于Polygon CDK的zkEVM二层网络如何运作、PROM代币有什么用、它作为Prometeus的过去、主要风险，以及定投者需要了解的事。
date: 2026-12-10
kind: analysis
---
**Prom**是一条"二层网络"（Layer 2）区块链：它在以太坊之外处理交易，用零知识（ZK）密码学证明交易正确，再把结果结算到以太坊上，让应用在保留以太坊安全性的同时支付更低的手续费。这个项目以前叫Prometeus，自2019年就已存在；PROM代币是一个小市值币种，目前市值为{{mcap:prom}}（在加密货币中排名{{rank:prom}}）。

> **要点**
> - Prom是用Polygon的CDK工具包构建的zkEVM二层网络，主网于2024年11月宣布上线。
> - 对加密代币来说供应量很小：总量约1925万枚PROM，大部分已经流通。
> - 历史最高价为{{ath:prom}}（{{athd:prom}}），是旧Prometeus代币时期创下的；当前价格距高点{{fromath:prom}}。
> - 以太坊的二层网络有几十个，Prom自身网络的活跃度与头部项目相比仍然很小。

## 它如何运作

应用和用户把交易发到Prom，而不是直接发到以太坊。Prom把大量交易打包，生成一个ZK证明，说明整批交易都遵守了规则，然后发布到以太坊上。因为是"zkEVM"，开发者可以直接部署为以太坊编写的智能合约。Prom还运营一座跨链桥，把EVM链与比特币、Solana等非EVM链连接起来，其中一部分基于Hyperlane。据项目方介绍，主网之前的测试网记录了来自约200万个钱包的2500多万笔交易。

## 代币有什么用

PROM是网络自己的代币。它驱动链上活动，让持有者在决定升级和金库的Prom DAO中投票，并且据项目方说，参与者可以分享网络手续费的32%。由于总供应量固定在约1925万枚，它没有许多公链那样的年度通胀；价值取决于网络是否真的有人在用。

## 最新数据

- 当前价格：{{price:prom}}
- 历史最高价：{{ath:prom}}（{{athd:prom}}），距高点{{fromath:prom}}
- 市值：{{mcap:prom}}（在加密货币中排名{{rank:prom}}）
- 12个月价格变化：{{chg1y:prom}}
- 每天10美元、坚持3年：投入{{dcainv:3}}，变成{{dca:prom:3}}（{{dcaroi:prom:3}}）

## 一路走来

项目于2019年以Prometeus之名起步，做的是社交媒体、网红营销和NFT相关产品。代币在2021年加密牛市中暴涨，于2021年4月创下最高价，随后在2022年失去了大部分价值。之后团队把项目更名为Prom，并用Polygon的技术重建为ZK二层网络，DWF Labs成为投资方兼顾问。经过较长时间的公开测试网后，Prom于2024年11月21日宣布主网上线，之后又推出了Prom DAO。PROM代币在Binance、Upbit、KuCoin、Gate等交易所交易。

## 替代选择

Prom要与以太坊的大型二层网络竞争：[ZKsync]({lang}/zk/)、[Starknet]({lang}/strk/)、[Optimism]({lang}/op/)和[Mantle]({lang}/mnt/)，以及Polygon自己的网络（[POL]({lang}/pol/)）。它们在用户数量和锁定在应用中的资金上都大得多。也有一些应用干脆留在[以太坊]({lang}/eth/)主网上。

## 主要风险

- **大幅波动：** 小币可能下跌80–90%，PROM在2021年之后就经历过。
- **激烈竞争：** 几十个二层网络争夺同样的应用和用户，关注度集中在少数头部项目。
- **使用量低：** 代币价值取决于网络活跃度，而目前活跃度仍然有限。
- **团队与集中度：** 团队部分匿名，大户和做市商可能左右一个小市场。
- **技术与跨链桥：** ZK系统和跨链桥都很复杂，跨链桥也一直是黑客攻击的常见目标。

## 对定投者意味着什么

定投可以平滑买入成本，但如果项目输掉了争夺用户的竞赛，它保护不了你。对于小型二层代币，大多数定投者只投入很小的金额，并关注交易笔数、应用和手续费等真实指标，而不只看价格。过往表现不代表未来收益。

*不构成投资建议。*

## 资料来源

- [Prom — official website](https://prom.io/)
- [Prom announces mainnet launch (Chainwire via Investing.com, 21 November 2024)](https://investing.com/news/cryptocurrency-news/prom-announces-mainnet-launch-bringing-better-blockchain-scalability-3735641)
- [What is Prom (PROM)? (Bybit Learn)](https://www.bybit.com/en/learn/blockchain/what-is-prom-blockchain)
- [Prom price, market cap and all-time high (CoinGecko)](https://www.coingecko.com/en/coins/prometeus)
