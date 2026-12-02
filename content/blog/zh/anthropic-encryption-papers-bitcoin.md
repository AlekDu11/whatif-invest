---
title: "AI破解加密的传言让比特币跌至57,873美元：Anthropic的4篇论文意味着什么"
description: AI破解了加密吗？Anthropic关于格子密码的4篇论文并未攻破任何实际系统，比特币却一度跌到57,873美元，Cloudflare大涨11.8%。本文讲清这对你意味着什么。
date: 2026-12-02
category: ai
tags: ai, anthropic, encryption, quantum, bitcoin, cybersecurity, lattice cryptography
assets: anthropic, btc, eth, panw, net-etf, crwd, zec, qrl
stat: $57,873
stat_label: AI加密恐慌中比特币的低点（11月30日）
---
没有，AI并没有破解保护你银行账户和比特币的加密。11月30日，Anthropic发布了四篇理论论文，这些成果是借助尚未发布的Claude模型发现的，展示了一种针对格子密码的更快的量子攻击——格子密码正是美国新一代后量子标准背后的数学。但这种攻击需要一台目前并不存在的量子计算机，而且只在远大于实际使用的密钥长度下才有效。尽管如此，一个周末的传言仍让比特币在币安一度跌至57,873美元，而网络安全股和Anthropic自身的股价则大幅上涨。

> **要点**
> - Anthropic的四篇论文针对的是格子密码（ML-KEM和ML-DSA），既不是RSA，也不是比特币和以太坊使用的椭圆曲线签名；Anthropic表示，目前它们在现实中没有实际影响。
> - 埃隆·马斯克转述了“某AI实验室已破解RSA-2048”的传言后，比特币于11月30日创下57,873美元的低点，12月1日重回60,000美元上方。
> - 同一天，Cloudflare上涨11.8%，派拓网络（Palo Alto Networks）上涨10.1%，Anthropic上涨15.86%至106.45美元，创下11月19日上市以来的最高收盘价。

## Anthropic到底发现了什么

这些论文研究的是“结构化格”，它是ML-KEM和ML-DSA背后的数学。这两项加密和签名标准由美国在2024年最终确定，用来防范未来量子计算机对数据的威胁。其中一篇论文描述了一种量子算法，能比以往已知的方法更快地攻击这类问题，但仅限于远超实际使用的密钥长度。在今天使用的长度下，它反而比现有攻击更慢。

Anthropic表示，这些结果不会影响当前的安全系统，也无法转化为对广泛部署方案的实际威胁。同时它也表示，这项工作降低了它对结构化格的长期信心。一个外部密码学家小组“密码事件审查组”（Cryptography Incident Review Group）自11月16日起就看过这些结果，他们形容这种攻击所需的算力是“天文级”（galactic）的，但预计该方法还会改进。

计算机科学家斯科特·阿伦森（Scott Aaronson）称其为密码分析（研究如何破解密码的学科）领域的重大进展，但并不会对现有加密构成迫在眉睫的危险。

## 传言如何演变成抛售

恐慌在一周内逐渐升温。11月25日，阿伦森写道，据传多家AI实验室手握密码学方面的“重磅发现”。11月26日，英格兰银行警告，前沿AI可能被用来利用加密中的弱点。11月29日至30日的周日，有帖子声称某实验室破解了2048位RSA（大量网上银行所依赖的加密），埃隆·马斯克回复称“我从好几个人那里听说过”。

本就处于2022年6月以来最差月份的比特币，在11月30日晚些时候于币安跌至57,873美元。论文发布后，人们发现并无实际威胁，价格随之回升：到12月1日，比特币在61,000美元左右交易，较低点上涨约4%。隐私币Zcash当天上涨约10%。

目前比特币报 **{{price:btc}}**，以太坊报 **{{price:eth}}**。

{{whales:BTC}}

大户在做什么？实时查看BTC巨鲸的多空仓位：[Hyperliquid巨鲸追踪]({lang}/trading/hyperliquid/)。

## 为什么比特币和以太坊不受影响

比特币和以太坊用椭圆曲线密码（ECDSA，比特币还使用Schnorr签名）来签署交易，而不是格子密码。比特币核心（Bitcoin Core）贡献者罗布·汉密尔顿（Rob Hamilton）表示，这些论文对比特币的影响为“零”。密码学家德夫·奥贾（Dev Ojha）指出了一个令人不安的反面：一台足够强大的量子计算机会先破解椭圆曲线，然后才轮到格子密码。这才是真正的长期风险，而且与这几篇论文无关。

比特币开发者已经在着手应对。2026年4月提交的提案BIP-361，计划逐步淘汰现有签名，改用后量子签名。2026年6月的一篇研究论文估计，约600万枚BTC（约占总供应量的30%）存放在可能暴露于量子攻击的地址中。维塔利克·布特林（Vitalik Buterin）认为，行业需要备用密码方案。目前还没有任何机器接近破解比特币私钥，时间表要以年来计算。

## 哪些资产因这条新闻而波动

市场把这场恐慌视为利好安全厂商的消息。11月30日，Cloudflare大涨11.8%，派拓网络上涨10.1%；CrowdStrike也宣布其云安全业务的年度经常性收入突破10亿美元。Anthropic收涨15.86%，报106.45美元，12月1日被纳入MSCI指数也起到了推动作用。12月1日，Anthropic先是下跌逾4%，随后转为上涨1.3%。目前其股价为 **{{price:anthropic}}**（[Anthropic页面]({lang}/anthropic/)）。

{{table:panw,net-etf,crwd,zs,ftnt:1}}

## 争论的两面

**“这是真正的警告。”** AI模型发现了人类密码学家此前没有注意到的新数学。各国政府要求大家采用的标准，从长期看已不那么安全；而一旦格子密码失守，并没有明显的替代方案。英格兰银行的警告表明，监管机构正认真对待AI驱动的密码破解。

**“这只是一场虚惊。”** 当前部署的系统没有任何一个被攻破；攻击仅停留在理论层面，需要的硬件谁都没有。一些批评者认为，真正的问题在于公开前长达一周的沉默，让马斯克帖子之类的传言有机会左右价格。专家建议不要恐慌，也不要推迟升级。

## 对定期买入者意味着什么

定投（DCA，美元成本平均法）是指按固定时间买入固定金额，这样一次由传言引发的下跌只是众多买入日中的一天，而不是在压力下做出的决定。过去五年，如果每天投入10美元，总投入{{dcainv:5}}，比特币会变成{{dca:btc:5}}（{{dcaroi:btc:5}}），派拓网络会变成{{dca:panw:5}}（{{dcaroi:panw:5}}），标普500基金会变成{{dca:spy:5}}（{{dcaroi:spy:5}}）。量子问题是所有加密资产都面临的真实长期风险，类似的新闻还会再次出现；广泛分散配置资产可以分摊这种风险。过往结果不代表未来预测。

那些以“抗量子”为卖点的币，也在没有证据证明其必要性的情况下随这些新闻标题交易；过去12个月，Quantum Resistant Ledger的涨跌幅为{{chg1y:qrl}}，Zcash为{{chg1y:zec}}。

{{table:btc,eth,zec,qrl,tao:1}}

在我们的[AI页面]({lang}/ai/)查看所有AI股票和代币，在[历史最高价]({lang}/ath/)查看各资产距离峰值有多远，并在[对比]({lang}/compare/)中测试你自己的计划。

## 常见问题

**AI破解了RSA或银行加密吗？** 没有。Anthropic的论文与RSA无关，涉及的是格子密码；Anthropic表示，它们对当前使用的系统没有实际影响。

**我的比特币安全吗？** 这些论文并不涉及比特币的椭圆曲线签名。长期风险在于大型量子计算机，而它目前还不存在；开发者正在讨论转向后量子签名（BIP-361）。

**什么是后量子密码？** 为抵御未来量子计算机而设计的加密。美国标准ML-KEM和ML-DSA基于格子；专家现在建议使用最高安全等级，并组合使用基于不同数学原理的方案。

## 资料来源

- [Fortune，2026年12月1日：马斯克的RSA传言之后，Anthropic称未发布的Claude发现了一种理论上的后量子攻击](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/)
- [CoinDesk，2026年11月30日：Claude取得密码学突破，研究人员称比特币和以太坊是安全的](https://www.coindesk.com/tech/2026/11/30/anthropic-s-claude-discovers-major-cryptography-breakthrough-but-researchers-say-bitcoin-and-ethereum-are-safe)
- [Bitcoin.com News：一篇“什么都没破解”的AI加密论文让比特币跌破5.8万美元](https://news.bitcoin.com/market-updates/anthropic-claude-lattice-papers-bitcoin-58k/)
- [Startup Fortune：Anthropic加密恐慌消退，比特币重回6万美元上方](https://startupfortune.com/bitcoin-climbs-back-above-60000-after-anthropics-encryption-scare-fades/)
- [美联社（经Pittsburgh Post-Gazette刊发），2026年12月1日：英伟达等AI股票上涨](https://www.post-gazette.com/business/personal-finance/stock-market-today-december-1-2026-7BCEJEUDVZ6AYBVV6B77RFU2SE/)
- 价格、12个月涨跌幅和“每天10美元”结果：WhatIfStack数据，更新于{{date}}。

*不构成投资建议。过往表现不代表未来结果。*
