---
title: "롱과 숏: 하락에 베팅하는 방법과 그 추가 위험"
description: 롱은 가격이 오르면, 숏은 가격이 내리면 돈을 법니다. 하지만 숏의 손실에는 한도가 없습니다. 숏의 원리, 계산 예시, 함정 3가지.
date: 2026-12-08T14:20:00Z
category: learn
track: trading
step: 14
assets: btc, eth, gme
stat: 53%
stat_label: 헤지펀드 멜빈 캐피털이 2021년 1월에 잃은 비율. 개인 투자자들의 숏 스퀴즈 속에서 게임스톱 공매도가 큰 타격을 줬다(Bloomberg)
---
**«롱»과 «숏»은 무슨 뜻일까?** **롱**은 평범한 방식입니다. 사고 나서 가격이 오르면 돈을 법니다. **숏**(공매도)은 반대입니다. 먼저 빌려서 팔고, 나중에 더 싸게 사서 갚기를 노립니다. 가격이 내리면 돈을 법니다. 대칭처럼 들리지만 그렇지 않습니다. 롱은 최대 넣은 돈만큼만 잃지만, 숏은 넣은 돈보다 더 잃을 수 있습니다. 가격은 계속 오를 수 있기 때문입니다.

> **핵심 정리**
> - 롱 = 오르면 수익, 최대 손실 = 내 돈. 숏 = 내리면 수익, 손실에 상한 없음.
> - 숏은 들고 있는 동안 매일 추가 비용이 듭니다. 주식은 이자나 대차 수수료, 암호화폐 무기한 선물은 [펀딩비]({lang}/blog/funding-rate-explained/).
> - «숏 스퀴즈»(매수가 몰리고 숏 포지션들이 강제로 되사면서 생기는 급등)는 가격을 빠르게 밀어 올립니다. 2021년 1월 게임스톱이 그 예입니다.

## 숏은 이렇게 작동합니다

**주식의 경우**(증권사 신용·마진 계좌에서):

1. **1단계 — 빌린다.** 증권사가 보유하거나 다른 고객에게서 빌린 주식을 빌려줍니다.
2. **2단계 — 판다.** 빌린 주식을 오늘 가격에 팝니다. 판 돈은 담보로 계좌에 남습니다.
3. **3단계 — 기다리며 낸다.** 숏을 들고 있는 동안 대출 이자를 내고, 회사가 배당을 주면 그만큼을 빌려준 사람에게 줘야 합니다(SEC).
4. **4단계 — 되산다.** 나중에 같은 수의 주식을 사서 돌려줍니다. 판 가격보다 싸면 이익, 비싸면 손실입니다.

**암호화폐에서는** 보통 직접 무언가를 빌릴 필요가 없습니다. [무기한 선물 계약]({lang}/blog/futures-and-perpetual-contracts/)에서 숏을 엽니다. 거래 화면에서 계약(예: BTC-USDT 무기한)을 고르고, [레버리지]({lang}/blog/leverage-explained/)를 정하고, 수량을 입력한 뒤 **Buy / Long** 대신 **Sell / Short**을 누릅니다. 누르기 전에 두 가지를 확인하세요. 주문 창에 표시되는 **청산 가격**([청산]({lang}/blog/liquidation-explained/) 참고)과 현재 펀딩비입니다.

## 계산 예시

계산용 어림수입니다.

**주식 숏.** 주당 **60달러**에 10주를 숏(600달러).
- 40달러로 하락 → 400달러에 되삼 → 이익 **200달러**(이자·수수료 전). SEC가 직접 드는 예시입니다.
- 120달러로 상승 → 1,200달러에 되삼 → 손실 **600달러**. 포지션 전체만큼입니다. 180달러면 손실은 1,200달러로, 판 금액의 두 배. 상한이 없습니다.

**레버리지 5배로 암호화폐 숏.** 증거금 1,000달러로 5,000달러어치 BTC 숏.
- BTC 10% 하락 → 약 **+500달러**(증거금 대비 +50%).
- BTC 10% 상승 → 약 **−500달러**(−50%).
- BTC 약 18~20% 상승 → 증거금이 거의 사라지고 거래소가 숏을 **청산**합니다. 암호화폐는 하루 만에 이만큼 오르기도 합니다.

비교해 보세요. 레버리지 없이 1,000달러로 롱을 잡으면 최대 1,000달러를 잃고, 그것도 가격이 0이 될 때뿐입니다.

## 숏 스퀴즈: 숏이 쌓이면 생기는 일

많은 트레이더가 숏일 때는 조금만 올라도 일부가 손실을 막으려고 되사야 합니다. 그 매수가 가격을 더 올리고, 더 많은 숏이 되사게 되는 순환이 생깁니다. 2021년 1월, 헤지펀드들이 대거 공매도했던 게임스톱 주가는 월초 20달러 미만에서 개인 투자자 매수가 몰린 1월 28일 장중 약 483달러까지 치솟았습니다. 유명 공매도 펀드 멜빈 캐피털은 그달 약 53%를 잃었습니다.

암호화폐도 같은 패턴이 있습니다. 레버리지 트레이더 대부분이 숏일 때 급등이 오면 숏 청산이 연쇄적으로 일어날 수 있습니다. 큰손들이 지금 롱과 숏 중 어느 쪽에 기울어 있는지 여기서 볼 수 있습니다:

{{whales:BTC}}

가장 큰 트레이더들은 지금 무엇을 하고 있을까? BTC 고래들의 롱·숏 포지션 실시간: [Hyperliquid 고래 추적기]({lang}/trading/hyperliquid/).

> **⚠️ 주의**
> - **«너무 비싸 보이는» 것을 숏하기.** 말도 안 돼 보이는 가격은 더 말도 안 되게 갈 수 있습니다. 너무 일찍 맞는 것도 청산이면 끝입니다.
> - **보유 비용 잊기.** 이자, 대차 수수료, 펀딩비는 매일 나갑니다. 몇 달씩 횡보하는 숏은 조금씩 돈을 잃습니다.
> - **숏에 손절 없이 들어가기.** 손실에 상한이 없으므로 [손절(스톱로스)]({lang}/blog/stop-loss-and-take-profit/) 없는 숏은 계좌를 잃는 가장 빠른 길입니다. 레버리지를 쓰는 개인 트레이더 대부분은 돈을 잃습니다. ESMA가 2018년에 검토한 데이터에서 개인 CFD 계좌의 74~89%가 손실이었습니다.

## 꾸준히 사는 사람에게 주는 의미

매달 조금씩 사서 들고 있다면 당신은 그냥 «롱»입니다. 대출도, 펀딩비도, 청산 가격도 없습니다. 숏은 트레이더의 도구이지, 초보자에게 필요한 단계가 아닙니다. 가격이 내리면 꾸준히 사는 사람은 같은 돈으로 더 많은 수량을 살 뿐입니다. 현재 가격: 비트코인 {{price:btc}}.

WhatIfStack에서 다음 단계: [Hyperliquid 고래 추적기]({lang}/trading/hyperliquid/)에서 큰손들의 롱·숏을 보고, [트레이딩 허브]({lang}/trading/)를 읽고, [비트코인]({lang}/btc/)과 [이더리움]({lang}/eth/)을 확인하고, [배우기 페이지]({lang}/learn/)에서 모든 강의를 찾아보세요.

## 출처

- [SEC / Investor.gov: Investor Bulletin — An Introduction to Short Sales](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-introduction-short-sales)
- [Investor.gov glossary: Short squeeze](https://www.investor.gov/introduction-investing/investing-basics/glossary/short-squeeze)
- [Bloomberg: Melvin lost 53% in January, hurt by GameStop, other bets (31 January 2021)](https://www.bloomberg.com/news/articles/2021-01-31/melvin-lost-53-in-january-hurt-by-gamestop-other-bets-dj)
- [Wikipedia: GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*투자 조언이 아닙니다.*
