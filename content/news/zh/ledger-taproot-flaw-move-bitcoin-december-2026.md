---
title: 我的Ledger安全吗？Ledger提醒用过Taproot地址转出比特币的用户立即转移资产
description: 我的Ledger安全吗？Ledger比特币应用2.6.0之前的版本存在漏洞：曾从Taproot（bc1p）地址转出BTC的用户，应先升级应用，再把资产转到新账户。
date: 2026-12-12 06:55
tags: bitcoin, hacks
assets: btc
stat: 2.6.0
stat_label: 已修复漏洞的Ledger比特币应用版本
---
大多数Ledger用户是安全的，但有一类人例外：如果你曾用2.6.0之前版本的Ledger比特币应用，从Taproot账户（以**bc1p**开头的地址）**转出**过比特币，Ledger建议把整个账户视为有风险，并尽快转移资产。24个单词的助记词本身不受影响。

> **要点**
> - 受影响：用2.6.0之前版本转出过比特币的Taproot（bc1p）账户。
> - 不受影响：Native SegWit（bc1q）、嵌套SegWit、传统（legacy）地址，以及只收款、从未转出的Taproot账户。
> - 12月1日至10日，22个地址被转走约1.1 BTC；Galaxy Research估计可能暴露的最大规模约1,211 BTC——这是上限，并非实际损失。

## 发生了什么

- **12月10日（周四）：** 比特币开发者Robert Clarke在帮助Taproot地址被清空的用户后，在X上发出警告。
- **12月11日（周五）09:40 UTC：** Ledger确认漏洞，要求受影响用户当天转移资产；11:43 UTC更新了建议。
- **原因：** 旧版本生成Taproot签名所用的一次性随机数（nonce）的方式不够安全，攻击者可能从链上的历史交易推算出私钥。约11月12日发布的2.6.0版本改用了Taproot标准推荐的方法。

## 使用Ledger该怎么做

1. 确认你的比特币账户是否为Taproot（bc1p），以及是否从中转出过币。如果都不是，无需操作。
2. 在Ledger Live中把比特币应用升级到2.6.0（同时更新设备固件）。
3. 把币转到一个**新**账户，例如Native SegWit（bc1q）。转到同一Taproot账户里的另一个地址并不够。老款Nano S用户应把Taproot资产转到Native SegWit账户，并设置足够的手续费以便尽快确认。
4. 谨防假冒"Ledger客服"：Ledger从不打电话、不发私信，也从不索要你的24个助记词。

## 对比特币意味着什么

漏洞出在Ledger的软件上，而不是比特币本身，受威胁的币只占总量的极小一部分。但它恰逢紧张的一周：比特币现报{{price:btc}}，近12个月{{chg1y:btc}}，远低于{{ath:btc}}（{{athd:btc}}）的历史最高。市场情绪可看[恐惧与贪婪指数]({lang}/fear-and-greed/)。过去5年每天定投10美元比特币，共投入{{dcainv:5}}，现值{{dca:btc:5}}（{{dcaroi:btc:5}}）——这是历史数据，不是预测；可在[定投计算器]({lang}/compare/)中查看。

## Sources

- [Bitcoin Magazine — Ledger confirms Taproot flaw, tells users to move funds](https://bitcoinmagazine.com/news/ledger-confirms-flaw-in-older-bitcoin)
- [The Cryptonomist — Ledger Bitcoin Taproot flaw: warning and fix details](https://en.cryptonomist.ch/2026/12/11/ledger-bitcoin-taproot-flaw/)
- [The Block — The Daily, December 12, 2026](https://theblock.co/newsletters/the-daily/2026-12-12-ledger-confirms-bitcoin-app-flaw-bitgo-ceo-a-satoshi-coin-dump-more-crypto-news-455016)
- [Ledger Support — Security update: Bitcoin Taproot](https://support.ledger.com/article/Ledger-security-update-Bitcoin-Taproot)

*不构成投资建议。*
