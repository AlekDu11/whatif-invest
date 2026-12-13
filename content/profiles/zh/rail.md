---
title: Railgun（RAIL）通俗解读：为以太坊应用提供隐私的系统，2022年上线，总量最多1亿枚RAIL
description: 用大白话看Railgun：隐私余额如何运作、RAIL代币有什么用、分给质押者的0.25%手续费、Zcash和门罗币等竞争对手、主要风险，以及定投者需要了解的事。
date: 2026-12-13
kind: analysis
---
**Railgun**是一组智能合约，让人们可以在以太坊及类似网络上私密地持有、转账和兑换代币：外人能看到有人用了Railgun，却看不到是谁把什么转给了谁。之所以受关注，是因为普通区块链完全公开，而Railgun在不离开常用应用的前提下增加了隐私。其治理代币RAIL当前总市值{{mcap:rail}}（在加密货币中排名{{rank:rail}}）。

> **要点**
> - Railgun运行在以太坊、Polygon、BNB Chain和Arbitrum上，它本身不是一条独立的区块链。
> - RAIL总量永远不会超过1亿枚；质押RAIL的持有者可以对协议事务投票，并分享协议的手续费。
> - 每次"屏蔽"（存入隐私余额）和解除屏蔽都要收取金额的0.25%，这部分手续费会随时间分配给RAIL质押者。
> - 历史最高价为{{ath:rail}}（{{athd:rail}}）；当前价格距离该高点{{fromath:rail}}。

## 它如何运作

你把代币存入Railgun合约，就完成了"屏蔽"。此后，代币存放在与一个特殊Railgun地址绑定的隐私余额中，每一次转账、兑换或应用操作都用零知识证明（zk-SNARK）来验证：网络能确认操作有效，却不知道金额和参与方。可选的"广播者"可以替你发送交易，这样连支付Gas费的钱包都与你无关。一套名为"隐私无罪证明"（Private Proofs of Innocence）的系统会先检查进入Railgun的代币是否在已知被盗资金名单上，通过后才能私密使用。

## 代币有什么用

RAIL是治理代币。持有者在Railgun DAO中质押RAIL，对升级和金库事务进行投票，质押者还能分到屏蔽和解除屏蔽时收取的0.25%手续费。因此，对RAIL的需求取决于有多少资金流经Railgun，以及人们是否想在协议中拥有话语权。使用Railgun本身并不需要RAIL——手续费以你屏蔽的那种代币支付。

## 最新数据

- 当前价格：{{price:rail}}
- 历史最高价：{{ath:rail}}（{{athd:rail}}），距高点{{fromath:rail}}
- 市值：{{mcap:rail}}（在加密货币中排名{{rank:rail}}）
- 12个月价格变化：{{chg1y:rail}}
- 每天10美元、坚持1年：投入{{dcainv:1}}，变成{{dca:rail:1}}（{{dcaroi:rail:1}}）

## 一路走来

该项目于2021年围绕开发者Kieran Mesquita和一小群密码学研究人员成形，2022年1月在以太坊上线，同年晚些时候扩展到Polygon和BNB Chain。2022年8月，美国制裁了混币器Tornado Cash，隐私工具由此成为法律争议的焦点。2023年1月，美国联邦调查局（FBI）表示，朝鲜黑客通过Railgun洗白了约6000万美元从Harmony跨链桥盗取的ETH；此后Railgun加入了"隐私无罪证明"检查，并于2024年升级到第二版。2024年，以太坊联合创始人维塔利克·布特林（Vitalik Buterin）被发现通过Railgun屏蔽ETH，网络也新增了对Arbitrum的支持。

## 替代选择

在隐私支付领域，最知名的对手是[Zcash（大零币）]({lang}/zec/)和[门罗币（Monero）]({lang}/xmr/)，它们是专为隐私打造的独立区块链。[Secret]({lang}/scrt/)在自己的网络上提供隐私智能合约。Railgun的不同之处在于，它是在[以太坊]({lang}/eth/)及其应用之上增加隐私，而不是要求用户迁移到新链。

## 主要风险

- **监管：** 各国政府对隐私工具普遍抱有疑虑；类似Tornado Cash那样的制裁可能波及Railgun或上线RAIL的交易平台。
- **市场小：** RAIL的交易量远小于大型币种，价格可能快速暴涨暴跌。
- **集中度：** 大量RAIL掌握在早期持有者和金库手中，少数大额质押者可以左右投票。
- **技术：** 智能合约或零知识电路中的漏洞，可能危及隐私余额中的资金。
- **依赖手续费：** 质押者的收入只来自手续费；如果使用量下降，持有RAIL的理由也会减弱。

## 对定投者意味着什么

定期投入固定金额，可以把买入分散在高点和低点之间，不必去猜时机。但RAIL是一个小而专的代币，其价值取决于单一协议以及监管机构对隐私的态度，即使坚持定投，最后的价值也可能低于投入的本金。很多人只把RAIL这类代币控制在储蓄中很小的一部分。过往表现不代表未来收益。

*不构成投资建议。*

## 资料来源

- [RAILGUN fees and deductions (Railgun docs)](https://docs.railgun.org/wiki/learn/railgun-fees)
- [What is Railgun? A guide to the EVM privacy protocol (BeInCrypto)](https://beincrypto.com/learn/railgun-defi-explainer/)
- [FBI says North Korean hackers used Railgun to launder Harmony funds (TechCrunch, 2023年1月24日)](https://techcrunch.com/2023/01/24/north-korea-fbi-harmony-horizon-crypto)
- [Railgun price, market cap and all-time high (CoinGecko)](https://www.coingecko.com/en/coins/railgun)
