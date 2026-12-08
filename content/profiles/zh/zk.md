---
title: ZKsync（ZK）通俗解读：基于零知识证明的以太坊二层网络、210亿枚上限、2024年起发行代币
description: 用大白话看ZKsync：这个以太坊二层网络如何用零知识证明运作、ZK代币有什么用、2024年空投、竞争对手、主要风险，以及给定投者的提示。
date: 2026-12-08
kind: analysis
---
**ZKsync**是运行在[以太坊]({lang}/eth/)之上的"二层"（Layer 2）网络：它把成千上万笔交易打包，用密码学证明这些交易是正确的，再把证明提交到以太坊上。这样一来，使用应用的成本大大降低，而结果仍由以太坊来保证。它由Matter Labs开发，2024年6月推出的**ZK**代币总市值为{{mcap:zk}}（在加密货币中排名{{rank:zk}}）。

> **要点**
> - ZKsync是一种零知识Rollup：以太坊无需逐笔重新验证交易，只需检查一份简短的数学证明。
> - ZK总量上限为210亿枚；其中约17.5%在2024年6月的空投中分给了用户。
> - 历史最高价为{{ath:zk}}（{{athd:zk}}），出现在上线交易的头几天；当前价格距离该高点{{fromath:zk}}。
> - ZK最初是一种治理代币；2026年ZKsync试行了质押奖励（"ZKnomics"），为它增加更多用途。

## 它如何运作

在ZKsync上，用户把交易发送给排序器（sequencer），由它把交易排好顺序、打包成批次。随后"证明者"（prover）生成一份零知识证明——一段简洁的数学数据，证明该批次中的每笔交易都遵守了规则——并把它连同重建状态所需的数据一起提交到以太坊。以太坊验证证明后，这一批次即告最终确认，不需要像乐观Rollup那样等待一周。主网ZKsync Era可以运行兼容以太坊的智能合约，ZK Stack则让其他公司也能推出彼此互通的自有链，其中包括面向银行的私有链（Prividium）。手续费以ETH而不是ZK支付。

## 代币有什么用

ZK主要是治理代币：持有者通过ZKsync的代币大会，就升级方案和生态金库资金的用途进行投票，或把投票权委托给他人。2026年2月，一项为期六个月的质押试点启动，向把投票权委托给活跃投票者的持有者发放少量ZK奖励，这是让代币与网络活动联系更紧密的计划的一部分。由于用户用ETH支付手续费，网络再繁忙，ZK的需求也不会自动增长。

## 最新数据

- 当前价格：{{price:zk}}
- 历史最高价：{{ath:zk}}（{{athd:zk}}），距高点{{fromath:zk}}
- 市值：{{mcap:zk}}（在加密货币中排名{{rank:zk}}）
- 12个月价格变化：{{chg1y:zk}}
- 每天10美元、坚持1年：投入{{dcainv:1}}，变成{{dca:zk:1}}（{{dcaroi:zk:1}}）

## 一路走来

由Alex Gluchowski领导的Matter Labs于2020年推出了第一个版本（如今称为ZKsync Lite），用于简单的支付。支持完整智能合约的ZKsync Era于2023年3月向公众开放，很快吸引了大批期待空投的用户。ZK代币于2024年6月17日上线，约36亿枚分发给了约70万个钱包，许多用户批评这次分配过少。价格在上线头几天就见顶，随着投资者和团队的代币从2025年6月开始解锁，此后近两年的大部分时间都在下跌。ZKsync在2026年路线图中宣布将停用ZKsync Lite，并把重心放在新的证明系统Airbender和企业链上。

## 替代选择

最直接的竞争对手是其他以太坊二层网络：[Starknet]({lang}/strk/)、[Scroll]({lang}/scr/)和[Linea]({lang}/linea/)同样使用零知识证明，[Optimism]({lang}/op/)和[Mantle]({lang}/mnt/)则是乐观Rollup。[Polygon]({lang}/pol/)也在开发自己的ZK技术。[Solana]({lang}/sol/)等高速独立公链也在争夺同样的用户和应用。

## 主要风险

- **大幅波动：** ZK较上线首周的高点已下跌超过95%。
- **代币解锁：** 投资者和团队份额持续解锁，不断增加市场供应。
- **与使用量关联弱：** 手续费以ETH支付，因此网络使用再多，本身也不会带来对ZK的需求。
- **竞争：** 数十个二层网络争夺同一批用户，活跃度可能很快转移到对手那里。
- **集中与技术：** 主排序器由Matter Labs运营，开发也由其主导；证明或跨链桥一旦出现漏洞，用户可能蒙受损失。

## 对定投者意味着什么

ZK的历史很短，而且几乎全是从上线价格一路下跌。定期定额买入可以分散买入价格，但无法解决一个代币供应不断增加、用途却仍在摸索中的问题。许多人只把ZK这类代币控制在加密资产配置中很小的一部分，并且是即使大幅下跌也承受得起的那部分。过往表现不代表未来收益。

*不构成投资建议。*

## 资料来源

- [ZKsync官方文档（docs.zksync.io）](https://docs.zksync.io/)
- [ZKsync启动ZKnomics质押试点（KuCoin News，2026年2月）](https://www.kucoin.com/news/articles/zksync-launches-zknomics-staking-pilot-second-evolution-of-token-economics-for-ethereum-layer-2)
- [ZKsync公布2026年路线图：Prividium与Airbender（KuCoin News，2026年2月）](https://www.kucoin.com/news/articles/zksync-unveils-2026-roadmap-how-prividium-and-airbender-are-reshaping-the-crypto-ecosystem)
- [ZKsync价格、市值与历史最高价（CoinGecko）](https://www.coingecko.com/en/coins/zksync)
