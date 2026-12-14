---
title: "Walrus（WAL）通俗解读：基于Sui的去中心化数据存储、50亿枚上限、2025年起主网运行"
description: "用大白话看Walrus：基于Sui的存储网络如何运作、WAL代币有什么用、1.4亿美元融资、发展历程、竞争对手以及主要风险。"
date: 2026-12-14
kind: analysis
---
**Walrus**是一个用于存储大文件的去中心化网络——视频、图片、AI数据集乃至整个网站都可以存放在上面。它由开发[Sui]({lang}/sui/)区块链的公司Mysten Labs打造。它的代币**WAL**用于支付存储费用，并通过质押保护网络安全。Walrus主网于2025年3月上线，目前WAL的总市值为{{mcap:wal}}（在加密货币中排名{{rank:wal}}）。

> **要点**
> - Walrus把数据分散存放在许多独立的存储节点上，并用Sui记录谁存了什么、谁付了费。
> - WAL总量最多50亿枚；项目方表示，其中60%以上通过空投、补贴和储备分配给社区。
> - 历史最高价为{{ath:wal}}（{{athd:wal}}）；当前价格距离该高点{{fromath:wal}}。
> - 上线前，Walrus基金会通过由Standard Crypto领投的私募代币销售募集了1.4亿美元，a16z crypto也参与其中。

## 它如何运作

把文件（"blob"）上传到Walrus时，文件不会被完整复制到每台电脑上，而是被切成许多小块并附加用于恢复的冗余数据——这种技术叫纠删码；Walrus使用自研的二维版本，名为Red Stuff。这些小块分布在各个存储节点上，即使很大一部分节点离线，文件依然可以复原。这样既比存完整副本更便宜，又能保持可靠。Sui区块链充当控制层：记录存储合约和付款，并把每个文件变成链上对象，供应用和智能合约使用、续期或删除。

## WAL代币有什么用

WAL有三项用途。第一，支付存储费用：用户按选定的期限预先付款，这笔钱随时间逐步分配给存储节点及向其质押的人。第二，保护网络：WAL持有者把代币委托给存储节点，质押越多的节点存储的数据越多、获得的奖励也越多。第三，按质押量对协议参数进行投票。因此，代币需求取决于人们愿意付费存储多少真实数据。

## 最新数据

- 当前价格：{{price:wal}}
- 历史最高价：{{ath:wal}}（{{athd:wal}}），距高点{{fromath:wal}}
- 市值：{{mcap:wal}}（在加密货币中排名{{rank:wal}}）
- 12个月价格变化：{{chg1y:wal}}
- 每天10美元、坚持1年：投入{{dcainv:1}}，变成{{dca:wal:1}}（{{dcaroi:wal:1}}）

## 一路走来

Mysten Labs由曾参与Meta旗下Diem项目的前工程师创立，于2024年6月发布Walrus，并在2024年底前运行公开测试网。2025年3月，新成立的Walrus基金会宣布通过私募代币销售募集了1.4亿美元；2025年3月27日主网上线，首日流通量约为12.5亿枚WAL。同一天，WAL开始在多家大型交易平台交易。2025年10月，Binance上线WAL，并配套3250万枚代币的HODLer空投。与2025年发行的许多代币一样，WAL此后失去了大部分价值，同期加密市场整体也大幅下跌。

## 替代选择

Walrus与其他加密存储网络竞争：[Filecoin]({lang}/fil-crypto/)是最大的存储租用市场，[Arweave]({lang}/ar-crypto/)以一次性付费提供永久存储，[Storj]({lang}/storj/)提供类似S3的云存储。Walrus的特点是与Sui的智能合约深度结合。不过它最大的竞争者仍是亚马逊、谷歌和微软等传统云服务。

## 主要风险

- **大幅波动：** 像WAL这样的新代币可能很快失去大部分价值，WAL在2025年高点之后就是如此。
- **代币解锁：** 50亿枚总量中很大一部分仍处于锁定状态，将在未来几年陆续释放，带来抛压。
- **依赖Sui：** Walrus依托Sui区块链和Mysten Labs生态，那里出现问题也会波及Walrus。
- **需求：** 与传统云相比，存储使用量仍然很小；补贴有助于早期增长，但长期价值需要付费客户。
- **监管：** 各国对代币及上架代币的交易平台的规定不同，而且可能变化。

## 对定投者意味着什么

WAL的历史很短，而且大部分时间在下跌，可用于判断长期结果的数据很少。定期投入固定金额可以把买入分散在不同时间、不必去猜底部，但无法防范一个持续下跌的币。像WAL这样的新代币风险远高于比特币，所以很多人只把加密资产中很小的一部分放在这类币上，甚至完全不碰。过往表现不代表未来收益。

*不构成投资建议。*

## 资料来源

- [Introducing WAL — token utility and supply (walrus.xyz)](https://www.walrus.xyz/wal-token)
- [Walrus whitepaper (docs.wal.app)](https://docs.wal.app/walrus.pdf)
- [Walrus Foundation raises $140 million to bolster the decentralized data storage protocol Walrus (The Block, March 2025)](https://www.theblock.co/post/347334)
- [Walrus (WAL) research report (Binance Research, October 2025)](https://www.binance.com/en/research/projects/walrus)
