---
title: "做多和做空：押注下跌是怎么回事，有哪些额外风险"
description: 做多是价格上涨才赚钱，做空是价格下跌才赚钱——但做空的亏损没有上限。做空的原理、算例和3个陷阱。
date: 2026-12-08T14:20:00Z
category: learn
track: trading
step: 14
assets: btc, eth, gme
stat: 53%
stat_label: 对冲基金Melvin Capital在2021年1月的亏损幅度，散户引发的轧空中，它做空游戏驿站（GameStop）遭受重创（Bloomberg）
---
**“做多”和“做空”是什么意思？** **做多**是普通的做法：买入，价格上涨就赚钱。**做空**正好相反：先借来卖掉，希望以后更便宜地买回——价格下跌才赚钱。听起来对称，其实不然：做多最多亏掉投入的钱，而做空可能亏得比投入的还多，因为价格可以一直涨。

> **要点**
> - 做多 = 上涨赚钱，最大亏损 = 你的本金。做空 = 下跌赚钱，亏损没有上限。
> - 做空每持有一天都有额外成本：股票是利息或借券费，加密货币永续合约是[资金费率]({lang}/blog/funding-rate-explained/)。
> - “轧空”（买盘涌入，空头被迫买回）会让价格急涨，2021年1月的游戏驿站就是例子。

## 一步一步看做空怎么运作

**股票**（通过券商的融资融券/保证金账户）：

1. **第1步 —— 借。** 券商把自己持有或从其他客户那里借来的股票借给你。
2. **第2步 —— 卖。** 你按今天的价格卖出借来的股票，所得现金留在账户里作为担保。
3. **第3步 —— 等待并付费。** 持有空头期间要支付借款利息；如果公司派息，你还要把股息付给出借方（SEC）。
4. **第4步 —— 买回。** 之后买回同样数量的股票还回去。比卖出价低 → 赚钱；比卖出价高 → 亏钱。

**加密货币**通常不需要自己借任何东西。你在[永续合约]({lang}/blog/futures-and-perpetual-contracts/)上开空单：在交易界面选择合约（例如BTC-USDT永续），设置[杠杆]({lang}/blog/leverage-explained/)，输入数量，按 **Sell / Short（卖出/做空）** 而不是 **Buy / Long（买入/做多）**。按下之前检查两件事：下单窗口显示的**强平价格**（见[强制平仓]({lang}/blog/liquidation-explained/)）和当前的资金费率。

## 算一笔账

整数只为方便计算。

**股票做空。** 你以每股**60美元**做空10股（600美元）。
- 跌到40美元 → 用400美元买回 → 赚**200美元**（未计利息和费用）。这正是SEC自己举的例子。
- 涨到120美元 → 用1,200美元买回 → 亏**600美元**，等于整个仓位。涨到180美元时亏1,200美元，是卖出金额的两倍。没有上限。

**用5倍杠杆做空加密货币。** 你用1,000美元保证金开5,000美元的BTC空单。
- BTC跌10% → 约**+500美元**（保证金+50%）。
- BTC涨10% → 约**−500美元**（−50%）。
- BTC涨约18%–20% → 保证金几乎耗尽，交易所**强平**你的空单。加密市场一天之内就可能涨这么多。

对比一下：不加杠杆用1,000美元做多，最多亏1,000美元，而且只有价格归零时才会这样。

## 轧空：空头扎堆时会发生什么

当很多交易者都在做空时，任何上涨都会迫使其中一些人买回止损。他们的买入把价格推得更高，又迫使更多空头买回——形成循环。2021年1月，被对冲基金大量做空的游戏驿站股价，从月初不到20美元，在散户蜂拥买入下于1月28日盘中冲到约483美元。知名做空机构Melvin Capital当月亏损约53%。

加密货币也有同样的规律：当大多数杠杆交易者做空时，一次快速上涨可能引发一波空头强平。你可以在这里看到大户现在偏多还是偏空：

{{whales:BTC}}

最大的交易者们在做什么？BTC巨鲸的多空仓位实时数据：[Hyperliquid巨鲸追踪]({lang}/trading/hyperliquid/)。

> **⚠️ 注意**
> - **做空“太高”的东西。** 看起来离谱的价格可能变得更离谱。判断对了但太早，照样会被强平。
> - **忘记持仓成本。** 利息、借券费或资金费率每天都在付；一个横盘几个月的空单会慢慢亏钱。
> - **做空不设止损。** 因为亏损没有上限，不设[止损]({lang}/blog/stop-loss-and-take-profit/)的空单是最快亏光账户的方式。使用杠杆的散户大多亏钱：在ESMA于2018年审查的数据中，74%–89%的散户CFD账户亏损。

## 如果你定期买入，这意味着什么

如果你每月买一点并长期持有，你就只是在做多——没有借款、没有资金费率、也没有强平价格。做空是交易者的工具，不是新手需要迈出的一步。价格下跌时，定期买入的人只是用同样的钱买到更多份额。当前价格：比特币 {{price:btc}}。

在WhatIfStack上接下来可以做：在[Hyperliquid巨鲸追踪]({lang}/trading/hyperliquid/)查看大户的多空仓位，阅读[交易中心]({lang}/trading/)，查看[比特币]({lang}/btc/)和[以太坊]({lang}/eth/)，在[学习页面]({lang}/learn/)找到所有课程。

## 资料来源

- [SEC / Investor.gov: Investor Bulletin — An Introduction to Short Sales](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-introduction-short-sales)
- [Investor.gov glossary: Short squeeze](https://www.investor.gov/introduction-investing/investing-basics/glossary/short-squeeze)
- [Bloomberg: Melvin lost 53% in January, hurt by GameStop, other bets (31 January 2021)](https://www.bloomberg.com/news/articles/2021-01-31/melvin-lost-53-in-january-hurt-by-gamestop-other-bets-dj)
- [Wikipedia: GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*不构成投资建议。*
