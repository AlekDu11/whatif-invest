---
title: deBridge（DBR）通俗解读：无需共享资金池的跨链转账、总量100亿枚DBR、用收入回购
description: 用大白话看deBridge：资金如何在区块链之间转移、DBR有什么用、用收入回购、主要风险，以及定投者需要了解的事。
date: 2026-12-06
kind: analysis
---
**deBridge**是区块链之间的“桥”：它能在几秒内把代币从一条链转到另一条链——比如从以太坊转到Solana——也能让应用跨链发送消息。其代币**DBR**于2024年10月推出，目前总市值为{{mcap:dbr}}（在加密货币中排名{{rank:dbr}}）。

> **要点**
> - deBridge于2022年上线；核心产品deBridge Liquidity Network（DLN）处理跨链订单时，不需要保留一个可能被黑客盯上的大型锁仓资金池。
> - DBR总量永远不会超过100亿枚；上线时流通约18亿枚，其余逐步解锁。
> - 历史最高价为{{ath:dbr}}（{{athd:dbr}}），当前价格距高点{{fromath:dbr}}。
> - 自2025年6月起，一个储备基金把协议的全部收入用于在公开市场买入DBR。

## 它如何运作

很多跨链桥在每条链上都放着巨大的币池，这些币池曾是加密行业几起最大黑客事件的目标。DLN的做法不同。比如有人想把以太坊上的USDC换成Solana上的SOL，他先下单并在原链上锁定资金。独立的做市商用自己的钱竞相在Solana上交付SOL；deBridge的验证者确认交付后，做市商即可领取被锁定的资金。由于没有资金沉淀在共享池里，可被盗的金额少得多，转账通常几秒内完成。钱包和交易所接入deBridge后，就能在自己的应用里提供跨链兑换。

## 代币有什么用

DBR是deBridge的治理代币：持有人投票决定协议和金库的发展方向。项目还计划让确认跨链消息的验证者质押DBR作为担保。用户每次转账都要付手续费，自2025年6月起，deBridge基金会的储备基金把这部分收入100%用于购买DBR；到2025年7月底已回购约占总供应量1.3%的代币。

## 最新数据

- 当前价格：{{price:dbr}}
- 历史最高价：{{ath:dbr}}（{{athd:dbr}}），距高点{{fromath:dbr}}
- 市值：{{mcap:dbr}}（在加密货币中排名{{rank:dbr}}）
- 12个月价格变化：{{chg1y:dbr}}
- 每天10美元、坚持1年：投入{{dcainv:1}}，变成{{dca:dbr:1}}（{{dcaroi:dbr:1}}）

## 一路走来

deBridge由Alex Smirnov和Dmitry Romanov创立，2021年从投资者处融资550万美元，2022年上线。DLN于2023年推出，到2024年10月，仅Solana与以太坊之间经它转移的资金就超过33亿美元。DBR于2024年10月17日在Solana上开始交易，并向约49.1万名早期用户空投。它在2024年12月21日创下约0.055美元的最高价，此后随着更多代币解锁，在2025年和2026年持续下跌，尽管有回购，仍在2026年12月初创下新低。

## 替代选择

其他在链间转移资产和消息的方式包括[LayerZero]({lang}/zro/)、[Wormhole]({lang}/w/)、[Axelar]({lang}/axl/)以及[Chainlink]({lang}/link/)的跨链协议。[THORChain]({lang}/rune/)提供包括比特币在内的原生跨链兑换。对很多人来说，中心化交易所仍是最简单的途径。

## 主要风险

- **大幅波动：** DBR已从2024年12月的高点大幅下跌，还可能继续下跌。
- **代币解锁：** 截至2026年底，100亿枚DBR中约三分之一尚未流通；新增供应可能压过回购。
- **安全：** 跨链桥是黑客最爱的目标；代码漏洞或验证者故障都可能让用户亏钱并冲击代币。
- **竞争：** 跨链转账市场十分拥挤，对手可能压低手续费。
- **监管：** 各国对加密转账和相关服务的规则不同，而且可能很快变化。

## 对定投者意味着什么

DBR的历史很短：一个早期高点，接着是漫长下跌。定期定额买入可以分散成本，但对这么年轻的代币来说，关键在于真实使用和回购能否超过解锁量。很多人只把DBR这类代币控制在加密资产中很小、即使大跌也能承受的一部分。过往表现不代表未来收益。

*不构成投资建议。*

## 资料来源

- [deBridge官网（debridge.finance）](https://debridge.finance/)
- [deBridge代币上线，DBR空投给49.1万个钱包（CoinDesk，2024年10月17日）](https://www.coindesk.com/markets/2024/10/17/debridge-token-goes-live-with-dbr-airdropped-to-491k-wallets)
- [deBridge设立储备基金，用全部收入回购DBR（The Block）](https://www.theblock.co/post/364097/debridge-dbr-token-buyback)
- [deBridge价格、市值与历史最高价（CoinGecko）](https://www.coingecko.com/en/coins/debridge)
