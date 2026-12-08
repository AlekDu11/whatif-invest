---
title: "暗号資産のクジラとは？Hyperliquidで動きを見る方法をステップごとに"
description: クジラとは価格を動かせるほど大きな保有者やトレーダーのこと。どんな人たちか、なぜHyperliquidで賭けが見えるのか、4ステップの読み方と3つの落とし穴。
date: 2026-12-08T15:20:00Z
category: learn
track: trading
step: 15
assets: btc, eth, hype
stat: $4M
stat_label: 2025年3月12日、約3億ドルのETHロングを1頭のクジラから引き取ることになったHyperliquid自身のHLP保管庫が失った額（The Block）
---
**クジラとは？** 暗号資産の「クジラ」とは、売り買いで価格を動かせるほど大きなウォレットやトレーダーのことです。多くの取引所では彼らの賭けは見えません。でもHyperliquid（独自の公開ブロックチェーン上で動く取引所）では、すべての建玉（オープンポジション）が見えるので、誰でも大口トレーダーが何を持っているかを確認できます。これは興味深い参考情報ですが、まねするためのシグナルではありません。クジラも負けます。ときには派手に。

> **ポイント**
> - 「クジラ」に公式の定義はありません。Glassnodeなどのアナリストは約1,000 BTC以上を持つビットコイン保有者をクジラと呼び、取引画面では数百万ドル規模のポジションを持つトレーダーを指します。
> - Hyperliquidでは、大口トレーダーごとの銘柄、方向（ロングかショートか）、規模、レバレッジ、清算価格が、無料でほぼリアルタイムに見られます。
> - 大きいからといって正しいわけではありません。2025年5月、有名なHyperliquidのクジラは、レバレッジをかけたビットコインのロング1つで1億ドル以上を失いました（The Block）。

## クジラはどんな人たち？

クジラはただ運のいい人とは限りません。大きなウォレットの持ち主はたいてい次のどれかです。

- **初期の保有者** — 何年も前に、ビットコインなどをとても安く買った人たち。
- **企業やファンド** — Glassnodeによると、同社の「クジラ」グループにはファンドや、Strategy（旧MicroStrategy）のような企業保有者も含まれます。
- **取引所とマーケットメイカー**（常に買値と売値を出すことで報酬を得る会社） — 顧客のためや取引のために大量に保有しています。
- **大口トレーダー** — 先物で大きなレバレッジ取引をする個人や会社。Hyperliquidで見えるのはこの人たちです。

なぜ重要なのか：大きな売り注文はみんなの価格を押し下げることがあり、大きなレバレッジポジションが[清算]({lang}/blog/liquidation-explained/)される（証拠金が尽きて強制的に決済される）と、強制的な売りや買いの連鎖が起きることがあります。

## 見方：4つのステップ

**ステップ1 — トラッカーを開く。** 当サイトの[Hyperliquidクジラトラッカー]({lang}/trading/hyperliquid/)へ。登録は不要です。データはHyperliquidの無料公開APIから取得し、数分ごとに更新されます。

**ステップ2 — ロングとショートのバランスを読む。** 一番上に、追跡しているクジラの資金のうち、各銘柄で上昇（[ロング]({lang}/blog/long-and-short-explained/)）に賭けている割合と下落（ショート）に賭けている割合が出ます。金額の横にあるポジション数も必ず確認しましょう。「ロング4億ドル · 3」は3人のトレーダーで、大勢ではありません。

**ステップ3 — 大きなポジションを1つ読む。** 「最大のオープンポジション」で4つの列を見ます。規模（借りたお金を含む）、[レバレッジ]({lang}/blog/leverage-explained/)、清算価格、そして「清算まで」（強制決済されるまでに価格が逆方向にどれだけ動けばいいか）。清算まで2%しかない40倍のポジションは、崖っぷちにいます。

**ステップ4 — 「クジラの動き」を読んだら、そこでやめる。** このフィードには、新しい大口ポジション、大きな決済、推定の清算が表示されます。確認したら、コインの価格チャートに戻りましょう。たとえば[ビットコイン]({lang}/btc/)のページでは、同じクジラボックスがチャートの横にあります。クジラが取引したからといって、自分も取引を始めないでください。

ビットコインのライブボックスはこちら：

{{whales:BTC}}

大口トレーダーは何をしている？BTCでのクジラのロングとショートをライブで：[Hyperliquidクジラトラッカー]({lang}/trading/hyperliquid/)。各列の詳しい説明は[クジラトラッカーのガイド]({lang}/blog/hyperliquid-whale-tracker-explained/)を読んでください。

## 数字で見る例：負けた2頭のクジラ

**2025年3月12日。** あるトレーダーが約1,500万ドルを入金し、イーサのロングを約16万ETH、およそ3億700万ドルまで積み上げました。価格が逆に動いたとき、ポジションは市場が吸収するには大きすぎたため、Hyperliquidのコミュニティ保管庫（HLP）が引き取り、約400万ドルを失いました。一方トレーダーは約180万ドルの利益を引き出しました（The Block）。その後Hyperliquidは最大レバレッジをBTCで40倍、ETHで25倍に引き下げました。

**2025年5月30日。** トレーダーのジェームズ・ウィン氏は、40倍レバレッジで約12億5,000万ドルのビットコインのロングを積み上げていました。価格の下落で部分的な清算が始まり、最終的に1億ドル以上の損失となりました（The Block）。

初心者への教訓：クジラは、あなたには全体が見えない資金、レバレッジ、リスク水準で動いています。彼らについていくことは、彼らの情報も出口戦略もないまま、彼らのリスクだけを負うことです。

> **⚠️ 注意**
> - **クジラのコピートレード。** Hyperliquidでのクジラのショートは、ほかの場所で持っているコインのヘッジ（保険）かもしれません。あなたに見えるのは帳簿の片側だけで、しかも数分遅れです。
> - **「クジラシグナル」のチャンネルやボット。** 「スマートマネーについていけば確実にもうかる」とうたう有料グループはよくある詐欺です。本物のクジラデータは無料で公開されています。
> - **クジラがやっているから高いレバレッジを使う。** レバレッジを使う個人トレーダーの大半はお金を失います。ESMAが2018年に調べたデータでは、個人のCFD口座の74〜89%が損失を出していました。レバレッジなしで始めるか、そもそも使わないことです。

## 毎月コツコツ買う人にとっての意味

毎月少しずつ買うなら、クジラは眺めるもので、ついていくものではありません。彼らの賭けは1時間ごとに変わります。定期的な購入がうまくいくのは、その1時間を無視するからです。5年間毎日10ドルずつビットコインを買った人は {{dcainv:5}} を投資し、今は {{dca:btc:5}}（{{dcaroi:btc:5}}）を持っています。レバレッジは一切なしです。ただしビットコインは過去にピークから70%以上下落したことがあり、また起こりえます。

WhatIfStackで次にできること：[トレーディングハブ]({lang}/trading/)でクジラ、サメ、イルカを並べて見る、[Hyperliquidクジラトラッカー]({lang}/trading/hyperliquid/)を見る、[イーサリアム]({lang}/eth/)と[HYPE]({lang}/hype/)をチェックする、そして[学ぶページ]({lang}/learn/)ですべてのレッスンを見る。

## 出典

- [Glassnode: The ultimate guide to Bitcoin whales (September 2023)](https://research.glassnode.com/content/the-ultimate-guide-to-bitcoin-whales-2/)
- [The Block: HYPE drops amid $4 million HLP vault loss after whale liquidation (12 March 2025)](https://www.theblock.co/news/markets/2025-03-12-hype-drop-hlp-vault-loss-hyperliquid-whale-liquidation-345866)
- [The Block: James Wynn hit with over $100 million loss (30 May 2025)](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [Hyperliquid Docs: info endpoint (perpetuals)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*投資助言ではありません。*
