---
title: Espresso（ESP）通俗解读：面向Rollup的最终确认层、权益证明，以及2026年2月推出的代币
description: 用大白话看Espresso：它如何为以太坊Rollup确认区块、ESP有什么用、2026年上线、竞争对手、代币解锁、主要风险，以及定投者需要了解的事。
date: 2026-12-12
kind: analysis
---
**Espresso**是一个网络，帮助以太坊上的"Rollup"——运行在以太坊之上的小型区块链——在几秒内确认交易，并互相信任彼此的区块。它由CEO Ben Fisch带领的Espresso Systems团队开发，代币ESP于2026年2月推出。ESP当前市值{{mcap:esp}}（在加密货币中排名{{rank:esp}}）。人们关注它，是押注众多独立的Rollup将需要一个共享、中立的地方来就"发生了什么"达成一致。

> **要点**
> - Espresso平均约6秒即可确认Rollup区块，而以太坊本身的最终确认需要12分钟或更久。
> - 历史最高价为{{ath:esp}}（{{athd:esp}}），当前价格距高点{{fromath:esp}}。
> - 上线时约有35.9亿枚ESP，质押奖励会随时间增发新代币，因此没有固定的供应上限。
> - 团队和投资者的代币（约占初始供应的42%）自2026年2月起锁定一年，之后在四年内逐步解锁。

## 它如何运作

大多数Rollup依靠一家公司运营的单一"排序器"（sequencer）来排列交易顺序。Espresso在其上增加了一个独立的层：Rollup把交易批次发送过来，Espresso的验证者通过名为HotShot的共识协议对顺序达成一致。一旦达成一致，区块在几秒内就最终确定，其他链可以通过"Espresso Confirmations"信任这一结果。名为Tiramisu的独立数据层确保交易数据可用，而无需每个验证者下载全部数据。首个生产网络于2024年10月上线；用Arbitrum Orbit和Polygon CDK构建的链（如ApeChain）已经接入。

## 代币的用途

ESP用于保障网络安全：验证者需要锁定ESP才能参与，按质押量排名前100的验证者负责运行共识。不运行验证者的持有人可以委托代币并分享奖励。ESP还计划用于支付排序和数据可用性的协议费用，并通过Espresso Foundation对决策进行投票。因此，长期需求取决于有多少Rollup愿意付费使用Espresso。

## 最新数据

- 当前价格：{{price:esp}}
- 历史最高价：{{ath:esp}}（{{athd:esp}}），距高点{{fromath:esp}}
- 市值：{{mcap:esp}}（在加密货币中排名{{rank:esp}}）
- 12个月价格变化：{{chg1y:esp}}
- 自2026年2月起每天10美元：{{dca:esp:1}}（{{dcaroi:esp:1}}）

## 一路走来

Espresso Systems源自斯坦福大学一批研究人员的研究。公司于2022年3月完成由Greylock和Electric Capital领投的3200万美元A轮融资，并于2024年3月完成由a16z crypto领投的2800万美元B轮融资。主网于2024年10月在有限的运营方参与下启动。2026年2月12日，团队推出ESP，并将10%的供应量以完全解锁的方式空投给早期用户。价格在当月下旬创下纪录，随后下跌超过一半。2026年3月，Espresso转为无需许可的权益证明，任何持有足够ESP的人都可以参与运行网络。

## 替代选择

Espresso是为Rollup服务而不是与之竞争，因此最接近的竞争对手是Astria、Radius等其他共享排序和数据项目，以及[Celestia]({lang}/tia/)、[EigenCloud]({lang}/eigen/)这样的数据网络。[Optimism]({lang}/op/)和[POL]({lang}/pol/)等Rollup生态正在打造各自的跨链连接方式。而[以太坊]({lang}/eth/)本身也在研究更快的最终确认，这可能让额外的一层变得不那么必要。

## 主要风险

- **代币很新：** ESP从2026年2月才开始交易，波动大，可供判断的历史很少。
- **代币解锁：** 团队和投资者的代币将从2027年2月开始解锁，质押奖励也在持续增加供应。
- **采用情况：** 如果付费使用Espresso服务的Rollup不多，手续费收入就会很少，ESP的需求将主要来自投机。
- **以太坊的方向：** 社区曾讨论是否偏离以Rollup为中心的路线图；以太坊最终确认加快可能削弱Espresso的作用。
- **集中度与监管：** 少数大型验证者和早期支持者持有大部分质押量，各国对代币的规定不同且可能变化。

## 对定投者意味着什么

ESP是一种新兴的基础设施代币，其价值取决于一个仍在成形的技术细分领域。定期定额买入可以随时间分散买入成本，有助于应对解锁前后的剧烈波动，但如果Rollup始终不采用这项服务，它也无法保护你。很多人只把这类代币控制在储蓄中很小的一部分。过往表现不代表未来收益。

*不构成投资建议。*

## 资料来源

- [Espresso网络推出ESP代币并空投10%（CoinDesk，2026年2月）](https://www.coindesk.com/business/2026/02/12/espresso-network-launches-esp-token-with-10-airdrop-amid-ethereum-layer-2-debate)
- [Espresso Systems详解：ESP、HotShot与融资（FinanceFeeds）](https://financefeeds.com/espresso-systems-explained/)
- [Espresso价格、市值和历史最高价（CoinGecko）](https://www.coingecko.com/en/coins/espresso)
