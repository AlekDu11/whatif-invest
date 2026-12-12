---
title: 自分のLedgerは安全？Taprootでビットコインを送金した人は今すぐ資金移動を
description: 自分のLedgerは安全？Bitcoinアプリ2.6.0より前のバージョンに不具合。Taproot（bc1p）アドレスからBTCを送ったことがある人は、更新して資金を移すよう求められています。
date: 2026-12-12 06:55
tags: bitcoin, hacks
assets: btc
stat: 2.6.0
stat_label: 修正済みのLedger Bitcoinアプリのバージョン
---
Ledgerの利用者の大半は安全ですが、例外があります。バージョン2.6.0より前のLedger Bitcoinアプリで、Taprootアカウント（**bc1p**で始まるアドレス）からビットコインを一度でも**送金**したことがある場合、Ledgerはそのアカウント全体を危険とみなし、すぐにコインを移すよう呼びかけています。24単語のリカバリーフレーズ自体は影響を受けていません。

> **ポイント**
> - 対象：2.6.0より前のBitcoinアプリで送金したことのあるTaproot（bc1p）アカウント。
> - 対象外：Native SegWit（bc1q）、Nested SegWit、レガシーアドレス、受け取りだけのTaprootアカウント。
> - 12月1〜10日に22のアドレスから約1.1 BTCが抜き取られた。Galaxy Researchは危険にさらされうる最大額を約1,211 BTCと推計（上限であり、実際の損失ではない）。

## 何が起きたか

- **12月10日（木）:** ビットコイン開発者のロバート・クラーク氏が、Taprootアドレスを空にされた人たちを手助けした後、Xで警告。
- **12月11日（金）09:40 UTC:** Ledgerが不具合を認め、対象者に当日中の資金移動を要請。11:43 UTCに案内を更新した。
- **原因:** 古いバージョンは、Taproot署名に使う使い捨ての乱数（ナンス）の作り方が弱く、攻撃者がブロックチェーン上の過去の取引から秘密鍵を割り出せるおそれがあった。11月12日ごろ公開の2.6.0で、Taproot規格が推奨する方式に切り替えられた。

## Ledgerを使っている人がすべきこと

1. 自分のビットコインアカウントがTaproot（bc1p）か、そこから送金したことがあるかを確認する。どちらでもなければ対応は不要。
2. Ledger LiveでBitcoinアプリを2.6.0に更新する（本体のファームウェアも）。
3. コインを**新しい**アカウント、たとえばNative SegWit（bc1q）に移す。同じTaprootアカウント内の別アドレスへの送金では不十分。旧型Nano Sの利用者は、すぐ承認される程度の手数料でNative SegWitアカウントに移すとよい。
4. 偽の「Ledgerサポート」に注意。Ledgerが電話やDMをしたり、24単語を尋ねたりすることはありません。

## ビットコインにとっての意味

不具合はLedgerのソフトウェアにあり、ビットコインそのものではありません。危険にさらされたコインも供給量のごく一部です。それでも神経質な週に重なりました。ビットコインは{{price:btc}}、12か月で{{chg1y:btc}}、過去最高値{{ath:btc}}（{{athd:btc}}）を大きく下回っています。

{{whales:BTC}}

大口トレーダーは何をしている？BTCのクジラのロング・ショートをリアルタイムで：[Hyperliquidクジラトラッカー]({lang}/trading/hyperliquid/)。市場心理は[恐怖・強欲指数]({lang}/fear-and-greed/)で。5年間毎日10ドルずつビットコインを買った人の投資額は{{dcainv:5}}、評価額は{{dca:btc:5}}（{{dcaroi:btc:5}}）。過去の結果で予測ではありません。[積立シミュレーター]({lang}/compare/)もどうぞ。

## Sources

- [Bitcoin Magazine — Ledger confirms Taproot flaw, tells users to move funds](https://bitcoinmagazine.com/news/ledger-confirms-flaw-in-older-bitcoin)
- [The Cryptonomist — Ledger Bitcoin Taproot flaw: warning and fix details](https://en.cryptonomist.ch/2026/12/11/ledger-bitcoin-taproot-flaw/)
- [The Block — The Daily, December 12, 2026](https://theblock.co/newsletters/the-daily/2026-12-12-ledger-confirms-bitcoin-app-flaw-bitgo-ceo-a-satoshi-coin-dump-more-crypto-news-455016)
- [Ledger Support — Security update: Bitcoin Taproot](https://support.ledger.com/article/Ledger-security-update-Bitcoin-Taproot)

*投資助言ではありません。*
