---
title: "암호화폐 고래란? 하이퍼리퀴드에서 고래를 지켜보는 법: 단계별 안내"
description: 고래는 가격을 움직일 만큼 큰 보유자나 트레이더입니다. 고래는 누구인지, 왜 하이퍼리퀴드에서 베팅이 보이는지, 4단계 읽는 법과 함정 3가지.
date: 2026-12-08T15:20:00Z
category: learn
track: trading
step: 15
assets: btc, eth, hype
stat: $4M
stat_label: 2025년 3월 12일, 고래 한 명의 약 3억 달러 규모 ETH 롱을 떠안아야 했던 하이퍼리퀴드 자체 HLP 볼트의 손실(The Block)
---
**고래는 누구일까?** 암호화폐에서 «고래»는 사고파는 것만으로 가격을 움직일 수 있을 만큼 큰 지갑이나 트레이더를 말합니다. 대부분의 거래소에서는 그들의 베팅이 보이지 않습니다. 하지만 하이퍼리퀴드(Hyperliquid, 자체 공개 블록체인에서 돌아가는 거래소)에서는 모든 미결제 포지션이 공개되어, 누구나 가장 큰 트레이더들이 무엇을 들고 있는지 볼 수 있습니다. 흥미로운 참고 정보이지만 따라 할 신호는 아닙니다. 고래도 잃습니다. 때로는 아주 크게요.

> **핵심 정리**
> - «고래»에는 공식 정의가 없습니다. Glassnode 같은 분석가는 약 1,000 BTC 이상을 가진 비트코인 보유자를 고래라고 부르고, 거래 화면에서는 수백만 달러 규모 포지션을 가진 트레이더를 뜻합니다.
> - 하이퍼리퀴드에서는 큰 트레이더마다 코인, 방향(롱 또는 숏), 규모, 레버리지, 청산 가격을 무료로, 거의 실시간으로 볼 수 있습니다.
> - 크다고 옳은 건 아닙니다. 2025년 5월, 유명한 하이퍼리퀴드 고래는 레버리지를 쓴 비트코인 롱 하나로 1억 달러 넘게 잃었습니다(The Block).

## 고래는 누구인가

모든 고래가 그저 운 좋은 사람은 아닙니다. 큰 지갑의 주인은 보통 이렇습니다.

- **초기 보유자** — 몇 년 전 비트코인이나 다른 코인을 아주 싸게 산 사람들.
- **기업과 펀드** — Glassnode에 따르면 자사의 «고래» 그룹에는 펀드와 Strategy(옛 MicroStrategy) 같은 기업 보유자도 포함됩니다.
- **거래소와 마켓 메이커**(항상 매수·매도 호가를 내놓는 대가로 돈을 받는 회사) — 고객과 거래를 위해 많은 양을 보유합니다.
- **대형 트레이더** — 선물에서 큰 레버리지 베팅을 하는 개인이나 회사. 하이퍼리퀴드에서 보이는 건 바로 이들입니다.

왜 중요할까: 큰 매도 주문은 모두의 가격을 끌어내릴 수 있고, 큰 레버리지 포지션이 [청산]({lang}/blog/liquidation-explained/)(증거금이 바닥나 강제로 정리됨)되면 강제 매도나 매수가 줄줄이 이어질 수 있습니다.

## 지켜보는 법: 4단계

**1단계 — 트래커 열기.** 저희 [하이퍼리퀴드 고래 트래커]({lang}/trading/hyperliquid/)로 가세요. 가입은 필요 없습니다. 데이터는 하이퍼리퀴드의 무료 공개 API에서 가져오며 몇 분마다 갱신됩니다.

**2단계 — 롱/숏 균형 읽기.** 맨 위에는 추적 중인 고래들의 돈 가운데 코인별로 상승([롱]({lang}/blog/long-and-short-explained/))과 하락(숏)에 건 비율이 나옵니다. 금액 옆의 포지션 수를 꼭 확인하세요. «롱 4억 달러 · 3»은 트레이더 3명이지 많은 사람이 아닙니다.

**3단계 — 큰 포지션 하나 읽기.** «가장 큰 미결제 포지션»에서 네 개의 열을 보세요. 규모(빌린 돈 포함), [레버리지]({lang}/blog/leverage-explained/), 청산 가격, 그리고 «청산까지»(강제로 정리되기 전까지 가격이 반대로 얼마나 움직여야 하는지). 청산까지 2% 남은 40배 포지션은 벼랑 끝에 서 있는 셈입니다.

**4단계 — «고래 움직임»을 읽고, 거기서 멈추기.** 이 피드는 새로운 큰 포지션, 큰 청산·정리, 추정 청산을 보여 줍니다. 확인한 뒤에는 코인 가격 차트로 돌아가세요. 예를 들어 [비트코인]({lang}/btc/) 페이지에는 같은 고래 박스가 차트 옆에 있습니다. 고래가 거래했다고 해서 거래를 시작하지 마세요.

비트코인 실시간 박스입니다.

{{whales:BTC}}

가장 큰 트레이더들은 무엇을 하고 있을까? BTC 고래들의 롱과 숏 포지션을 실시간으로: [하이퍼리퀴드 고래 트래커]({lang}/trading/hyperliquid/). 각 열에 대한 자세한 설명은 [고래 트래커 가이드]({lang}/blog/hyperliquid-whale-tracker-explained/)를 읽어 보세요.

## 실제 예시: 잃은 고래 두 명

**2025년 3월 12일.** 한 트레이더가 약 1,500만 달러를 입금하고 이더 롱을 약 16만 ETH, 대략 3억 700만 달러까지 키웠습니다. 가격이 반대로 움직이자 포지션이 시장이 감당하기엔 너무 커서, 하이퍼리퀴드 커뮤니티 볼트(HLP)가 이를 떠안았고 약 400만 달러를 잃었습니다. 반면 그 트레이더는 약 180만 달러의 수익을 인출했습니다(The Block). 이후 하이퍼리퀴드는 최대 레버리지를 BTC 40배, ETH 25배로 낮췄습니다.

**2025년 5월 30일.** 트레이더 제임스 윈(James Wynn)은 40배 레버리지로 약 12억 5,000만 달러 규모의 비트코인 롱을 쌓았습니다. 가격 하락으로 부분 청산이 시작됐고, 결국 1억 달러 넘게 손실을 봤습니다(The Block).

초보자를 위한 교훈: 고래는 여러분이 전부 볼 수 없는 돈, 레버리지, 위험 수준을 씁니다. 그들을 따라가는 건 그들의 정보나 탈출 계획 없이 그들의 위험만 떠안는 것입니다.

> **⚠️ 주의**
> - **고래 카피 트레이딩.** 하이퍼리퀴드에서 고래의 숏은 다른 곳에 가진 코인에 대한 헤지(보호 장치)일 수 있습니다. 여러분은 장부의 한쪽만, 그것도 몇 분 늦게 봅니다.
> - **«고래 신호» 채널과 봇.** «스마트 머니를 따라가면» 확실히 돈을 번다고 약속하는 유료 그룹은 흔한 사기입니다. 진짜 고래 데이터는 무료로 공개되어 있습니다.
> - **고래가 하니까 큰 레버리지 쓰기.** 레버리지를 쓰는 개인 트레이더 대부분은 돈을 잃습니다. ESMA가 2018년에 검토한 데이터에서는 개인 CFD 계좌의 74~89%가 손실을 봤습니다. 레버리지 없이 시작하거나 아예 쓰지 마세요.

## 꾸준히 사는 사람에게 주는 의미

매달 조금씩 산다면 고래는 지켜볼 대상이지 따라갈 대상이 아닙니다. 그들의 베팅은 시간 단위로 바뀝니다. 꾸준한 매수가 통하는 건 바로 그 시간 단위를 무시하기 때문입니다. 5년 동안 매일 10달러씩 비트코인에 넣은 사람은 {{dcainv:5}}를 투자했고 지금 {{dca:btc:5}}({{dcaroi:btc:5}})를 갖고 있습니다. 레버리지는 전혀 없이요. 다만 비트코인은 과거에 고점에서 70% 넘게 떨어진 적이 있고, 다시 그럴 수 있습니다.

WhatIfStack에서 다음 단계: [트레이딩 허브]({lang}/trading/)에서 고래, 상어, 돌고래를 나란히 보고, [하이퍼리퀴드 고래 트래커]({lang}/trading/hyperliquid/)를 지켜보고, [이더리움]({lang}/eth/)과 [HYPE]({lang}/hype/)를 확인하고, [배우기 페이지]({lang}/learn/)에서 모든 강의를 찾아보세요.

## 출처

- [Glassnode: The ultimate guide to Bitcoin whales (September 2023)](https://research.glassnode.com/content/the-ultimate-guide-to-bitcoin-whales-2/)
- [The Block: HYPE drops amid $4 million HLP vault loss after whale liquidation (12 March 2025)](https://www.theblock.co/news/markets/2025-03-12-hype-drop-hlp-vault-loss-hyperliquid-whale-liquidation-345866)
- [The Block: James Wynn hit with over $100 million loss (30 May 2025)](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [Hyperliquid Docs: info endpoint (perpetuals)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*투자 조언이 아닙니다.*
