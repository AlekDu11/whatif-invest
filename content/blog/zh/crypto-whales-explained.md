---
title: "加密货币巨鲸是谁？如何在Hyperliquid上观察它们：一步一步来"
description: 巨鲸是大到能推动价格的持有者或交易者。他们是谁、为什么在Hyperliquid上能看到他们的仓位、4步看懂的方法和3个陷阱。
date: 2026-12-08T15:20:00Z
category: learn
track: trading
step: 15
assets: btc, eth, hype
stat: $4M
stat_label: 2025年3月12日，Hyperliquid自己的HLP金库被迫接手一头巨鲸约3亿美元的ETH多单后的亏损（The Block）
---
**巨鲸是谁？** 在加密货币里，“巨鲸”是指规模大到买卖就能推动价格的钱包或交易者。在大多数交易所，你看不到他们的仓位；但在Hyperliquid——一个运行在自己公开区块链上的交易所——每一笔未平仓头寸都是公开的，任何人都能看到最大的交易者持有什么。这是有意思的参考信息，但不是让你照抄的信号，因为巨鲸也会亏，有时亏得很惨。

> **要点**
> - “巨鲸”没有统一的官方定义：Glassnode等分析机构把持有约1,000枚BTC或以上的比特币持有者叫作巨鲸；在交易界面上，它指持仓达数百万美元的交易者。
> - 在Hyperliquid上，你可以免费、几乎实时地看到每个大交易者的币种、方向（做多或做空）、规模、杠杆和强平价格。
> - 大不等于对：2025年5月，一位知名的Hyperliquid巨鲸在一笔加杠杆的比特币多单上亏了超过1亿美元（The Block）。

## 巨鲸都是谁

不是每头巨鲸都只是运气好的人。大钱包通常属于：

- **早期持有者**——多年前以很低的价格买入比特币或其他币的人。
- **公司和基金**——Glassnode指出，它的“巨鲸”分组里也包括基金和企业持有者，比如Strategy（原MicroStrategy）。
- **交易所和做市商**（靠随时报出买价和卖价来赚钱的公司）——它们为客户和交易持有大量资产。
- **大交易者**——在期货上下大额杠杆赌注的个人或公司；你在Hyperliquid上看到的就是他们。

为什么重要：一笔大卖单可能把所有人的价格都压下去；一个大的杠杆仓位一旦被[强平]({lang}/blog/liquidation-explained/)（保证金耗尽后被强制平仓），可能引发一连串被迫的卖出或买入。

## 怎么观察：4个步骤

**第1步——打开追踪器。** 进入我们的[Hyperliquid巨鲸追踪器]({lang}/trading/hyperliquid/)。不需要注册：数据来自Hyperliquid免费的公开API，每隔几分钟更新一次。

**第2步——看多空对比。** 顶部显示被追踪巨鲸的资金中，每个币种押注上涨（[做多]({lang}/blog/long-and-short-explained/)）和押注下跌（做空）的比例。一定要看金额旁边的仓位数：“做多4亿美元 · 3”是三个交易者，不是一大群人。

**第3步——读懂一个大仓位。** 在“最大未平仓头寸”里看四列：规模（包括借来的钱）、[杠杆]({lang}/blog/leverage-explained/)、强平价格和“距强平”（价格要朝不利方向走多远他们才会被强制平仓）。一个40倍、离强平只有2%的仓位，就是在悬崖边上。

**第4步——看“巨鲸动向”，然后停下来。** 这个信息流显示新开的大仓位、大额平仓和估算的强平。记下来，然后回到币种的价格图表——比如[比特币]({lang}/btc/)页面，同样的巨鲸框就在图表旁边。不要因为巨鲸交易了你就跟着开仓。

这是比特币的实时巨鲸框：

{{whales:BTC}}

最大的交易者在做什么？实时查看BTC巨鲸的多空仓位：[Hyperliquid巨鲸追踪器]({lang}/trading/hyperliquid/)。想详细了解每一列，请阅读[巨鲸追踪器使用指南]({lang}/blog/hyperliquid-whale-tracker-explained/)。

## 真实案例：两头亏钱的巨鲸

**2025年3月12日。** 一位交易者存入约1,500万美元，建立了一笔以太坊多单，后来增长到约16万枚ETH——大约3.07亿美元。当价格朝不利方向走时，这个仓位大到市场无法消化，于是Hyperliquid的社区金库（HLP）接手了它，亏损约400万美元，而这位交易者提走了约180万美元的利润（The Block）。之后Hyperliquid把最大杠杆降到BTC 40倍、ETH 25倍。

**2025年5月30日。** 交易者James Wynn用40倍杠杆建立了约12.5亿美元的比特币多单。价格下跌触发了部分强平，他最终亏损超过1亿美元（The Block）。

给新手的教训：巨鲸使用的资金、杠杆和风险水平，你无法完整看到。跟着他们，就等于承担他们的风险，却没有他们的信息和退出计划。

> **⚠️ 注意**
> - **跟单巨鲸。** 巨鲸在Hyperliquid上的空单，可能是为他们在别处持有的币做的对冲（保护）。你只看到他们账本的一面，而且晚了几分钟。
> - **“巨鲸信号”频道和机器人。** 承诺“跟着聪明钱”稳赚的付费群是常见骗局。真正的巨鲸数据是免费公开的。
> - **因为巨鲸用了就开高杠杆。** 大多数使用杠杆的散户交易者都在亏钱：在ESMA于2018年审查的数据中，74%–89%的散户CFD账户亏损。先从不加杠杆开始，或者干脆不用。

## 如果你定期买入，这意味着什么

如果你每个月买一点，巨鲸是用来看的，不是用来跟的。他们的仓位每小时都在变；定期买入之所以有效，正是因为它不理会这一小时的波动。一个人如果5年来每天往比特币里投10美元，总共投入了 {{dcainv:5}}，现在持有 {{dca:btc:5}}（{{dcaroi:btc:5}}）——完全没用杠杆。不过比特币过去曾从高点下跌超过70%，以后也可能再次发生。

在WhatIfStack上接下来可以：打开[交易中心]({lang}/trading/)并排查看巨鲸、鲨鱼和海豚，关注[Hyperliquid巨鲸追踪器]({lang}/trading/hyperliquid/)，查看[以太坊]({lang}/eth/)和[HYPE]({lang}/hype/)，并在[学习页面]({lang}/learn/)找到所有课程。

## 资料来源

- [Glassnode: The ultimate guide to Bitcoin whales (September 2023)](https://research.glassnode.com/content/the-ultimate-guide-to-bitcoin-whales-2/)
- [The Block: HYPE drops amid $4 million HLP vault loss after whale liquidation (12 March 2025)](https://www.theblock.co/news/markets/2025-03-12-hype-drop-hlp-vault-loss-hyperliquid-whale-liquidation-345866)
- [The Block: James Wynn hit with over $100 million loss (30 May 2025)](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [Hyperliquid Docs: info endpoint (perpetuals)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*不构成投资建议。*
