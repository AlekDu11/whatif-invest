---
title: イーサリアムは安全？財団がBN254を「安全でない」と警告、Tornado Cash利用者に引き出し要請
description: イーサリアムは安全？Ethereum Foundationは12月6日、BN254曲線は安全でないとしてTornado Cash利用者に資金の引き出しを呼びかけました。通常のウォレットのETHは対応不要です。
date: 2026-12-06 18:30
tags: ethereum, hacks, defi
assets: eth, torn
---
Ethereum Foundationによると、イーサリアム自体は安全です。ただし、その上に作られた多くのアプリが使う暗号技術の一部は安全ではなくなりました。12月6日（日）、財団の研究者Justin DrakeとAntonio Sansoは、楕円曲線BN254は普通のコンピューターに対しても「もはや安全でないとみなすべきだ」と述べ、Tornado Cashの利用者に今後数週間で落ち着いて預け入れ資金を引き出すよう求めました。

## 何が起きたのか

- **14:12 UTC。** 財団がセキュリティ警告を公開：ゼロ知識証明の検証に使われるBN254（alt_bn128とも呼ばれる）は、もはや信頼できないとしました。攻撃や資金の盗難は報告されていません。
- **影響を受けるもの。** コントラクトを変更できないTornado Cashに加え、プライバシーアプリのRAILGUN（約1億ドル）とPrivacy Pools。BN254の証明を使うロールアップやブリッジには安全策の再確認が求められました。Drakeによると、確認した中でBN254だけに頼っているものはなかったといいます。
- **影響を受けないもの。** イーサリアムのメインチェーン、通常のウォレットにあるETHやトークン、ほとんどのアプリ — 対応は不要です。
- **資金の動き。** 17:00 UTCごろ、Tornado Cashの4つのETHプールには約30万6500ETH（約4億4400万ドル）がありました。The Blockによると、最初の3時間で最大の2プールから約5150ETHが流出しました。

## 自分のETHは安全？なぜ今なのか？

取引所や通常のウォレットでETHを保有しているなら、財団によるとあなたにとって何も変わりません。リスクがあるのは、偽造された証明1つで攻撃者が他人のお金を引き出せてしまうアプリです。警告は、OpenAIとAnthropicが未公開のAIモデルが一部の暗号に長年存在する弱点を見つけたと発表した翌日に出ました。BN254の欠陥を誰が見つけたかは明らかにされていませんが、Drakeは公開されているAIモデルも数カ月以内に同じ結果に到達するとみています。偽の「Tornado Cash」サイトや「資金回復サービス」に注意し、deposit noteは決して他人に教えないでください。

日曜日、イーサリアムは市場全体とともに反発しました。17:00 UTCに約1450ドルと、前日より約10%高い水準です。現在の価格は{{price:eth}}（12カ月で{{chg1y:eth}}）で、過去最高値{{ath:eth}}（{{athd:eth}}）を大きく下回っています — [最高値からの距離ページ]({lang}/ath/)をご覧ください。背景：[ビットコインはなぜ暴落しているのか]({lang}/news/why-is-bitcoin-crashing-today-quantum-december-2026/)。

{{whales:ETH}}

大口トレーダーは何をしている？ETHのクジラのロング・ショートポジションをリアルタイムで：[Hyperliquidクジラトラッカー]({lang}/trading/hyperliquid/)。

## 積立で買う人にとっての意味

過去5年間、イーサリアムに1日10ドル — 合計{{dcainv:5}} — を積み立てていれば、今日の価値は{{dca:eth:5}}（{{dcaroi:eth:5}}）です。同じプランをビットコインで行えば{{dca:btc:5}}（{{dcaroi:btc:5}}）。これは過去の実績で、予測ではありません — [DCA計算機]({lang}/compare/)で比較できます。

## 出典

- [Ethereum Foundation Blog — A security warning about the BN254 curve](https://blog.ethereum.org/2026/12/06/bn254-security-warning)
- [The Block — Ethereum Foundation says widely used cryptography is weak, urges Tornado Cash users to withdraw funds](https://www.theblock.co/news/ecosystems/2026-12-06-ethereum-foundation-says-widely-used-cryptography-is-weak-urges-tornado-cash-users-to-withdraw-funds-450811)
- [crypto.news — Ethereum Foundation declares BN254 insecure](https://crypto.news/ethereum-foundation-bn254-security-warning-tornado/)

*投資助言ではありません。*
