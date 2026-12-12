---
title: Orca（ORCA）通俗解读：2021年起的Solana去中心化交易所、1亿枚代币上限，以及用手续费回购
description: 用大白话看Orca：这个Solana上的DEX和Whirlpools如何运作、ORCA代币有什么用、2025年的销毁与回购、竞争对手、主要风险，以及定投者需要了解的事。
date: 2026-12-12
kind: analysis
---
**Orca**是[Solana]({lang}/sol/)区块链上的一个去中心化交易所（DEX）：一个网站加一套智能合约，人们可以直接用自己的钱包兑换代币，不需要由某家交易所公司保管资金。它于2021年2月上线，成为Solana代币最主要的交易场所之一。它的治理代币**ORCA**当前总市值{{mcap:orca}}（在加密货币中排名{{rank:orca}}）。

> **要点**
> - Orca不是某家公司的账户，而是一组资金池：存入代币的用户能拿到大部分交易手续费。
> - ORCA原计划最多1亿枚；2025年Orca DAO销毁了其中2500万枚，上限因此降至约7500万枚。
> - 历史最高价为{{ath:orca}}（{{athd:orca}}）；当前价格距离该高点{{fromath:orca}}。
> - 自2025年8月起，一项经DAO批准的计划在24个月内用金库资金从市场回购ORCA。

## 它如何运作

Orca不用订单簿，而是用流动性池：两种代币（比如SOL和USDC）放在一个智能合约里，人们与之交易时由公式决定价格。Orca的核心设计**Whirlpools**采用"集中流动性"：流动性提供者自己选择资金发挥作用的价格区间，同样一笔存款就能支撑更多交易。每个池子都有自己的手续费档位，从稳定币交易对的0.01%到风险更高代币的2%不等。每笔手续费的大部分归流动性提供者，协议只留下一小部分，用于开发、金库和回购ORCA。

## 代币有什么用

ORCA主要是治理代币：持有者在Orca DAO中对手续费设置、金库支出和代币销毁等提案投票。持有ORCA并不代表对Orca收入拥有法律上的权利。自2025年起，代币与业务的联系更加直接：协议手续费的一部分用于回购ORCA，回购的代币可以销毁，也可以发放给质押ORCA（即xORCA）的持有者，具体由DAO决定。

## 最新数据

- 当前价格：{{price:orca}}
- 历史最高价：{{ath:orca}}（{{athd:orca}}），距高点{{fromath:orca}}
- 市值：{{mcap:orca}}（在加密货币中排名{{rank:orca}}）
- 12个月价格变化：{{chg1y:orca}}
- 每天10美元、坚持1年：投入{{dcainv:1}}，变成{{dca:orca:1}}（{{dcaroi:orca:1}}）

## 一路走来

Orca于2021年2月上线，正值Solana崛起初期，主打对新手简单易用。ORCA代币在同年晚些时候推出，并在当年的Solana热潮中创下纪录。2022年11月，与Solana生态关系密切的FTX倒闭，Solana代币遭受重创，ORCA失去了大部分价值。随着Solana上的交易在2023至2024年回暖，Orca的Whirlpools成为该网络最活跃的流动性场所之一。2025年DAO销毁了2500万枚ORCA；同年8月又批准一项计划：把金库中的55,000枚SOL拿去质押，并在24个月内用这些SOL加上40万美元USDC回购ORCA，每日回购量限制在交易量的一小部分以内。

## 替代选择

在Solana上，Orca的对手有[Raydium]({lang}/ray/)、[Meteora]({lang}/met/)以及聚合器[Jupiter]({lang}/jup/)，后者会把交易分配到包括Orca在内的多个DEX。在其他区块链上，最知名的对手是以太坊上的[Uniswap]({lang}/uni/)和BNB Chain上的[PancakeSwap]({lang}/cake/)。

## 主要风险

- **大幅波动：**ORCA是小市值代币，曾经失去过绝大部分价值；类似的下跌可能再次发生。
- **竞争：**Solana上的各家DEX激烈争夺同一批交易者，交易量可能很快流向对手。
- **智能合约风险：**Orca合约或Solana本身出现漏洞或遭到攻击，都可能造成损失。
- **治理与集中度：**DAO金库和大户在销毁、回购和支出决策中话语权很大。
- **监管：**各国对DeFi和交易所代币的规则不同，也可能变化，这可能限制谁能使用或上架它。

## 对定投者意味着什么

定期投入固定金额，可以把买入价格分散到不同时间，减轻剧烈波动的影响；但ORCA在我们页面上的价格历史较短，而且依赖单一区块链和一个竞争激烈的市场。定投并不能消除亏损的风险。很多人只把这类代币当作加密资产中很小的一部分，而且只用能够承受大幅下跌的钱。过去的表现不代表未来的收益。

*不构成投资建议。*

## 资料来源

- [Orca官方文档（orca.so）](https://docs.orca.so/)
- [Orca DAO proposes Solana staking and ORCA buybacks（crypto.news，2025年8月）](https://crypto.news/orca-dao-proposes-solana-staking-orca-buybacks-2025/)
- [Orca tokenomics: how Orca burns 20% of Solana DEX fees（Tokenomics.com）](https://tokenomics.com/articles/orca-tokenomics-how-orca-burns-20-of-solana-dex-fees)
- [Orca价格、市值和历史最高价（CoinGecko）](https://www.coingecko.com/en/coins/orca)
