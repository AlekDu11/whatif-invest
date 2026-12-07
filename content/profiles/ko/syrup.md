---
title: Maple Finance(SYRUP) 쉽게 정리: 기관 대상 온체인 대출, 2024년부터 거버넌스·수익 공유 토큰
description: Maple Finance 쉽게 정리: 기관 대상 암호화폐 대출 구조, SYRUP과 stSYRUP의 쓰임새, 2022년 손실, 경쟁자, 주요 위험과 적립식 매수 시 알아둘 점.
date: 2026-12-07
kind: analysis
---
**Maple Finance**는 암호화폐 대출 플랫폼입니다. 투자자가 USDC 같은 스테이블코인을 맡기면, Maple은 그 돈을 심사를 통과한 기업 — 트레이딩 회사, 마켓메이커, 기타 암호화폐 기업 — 에 주로 비트코인이나 이더를 담보로 빌려줍니다. 차입자가 내는 이자는 예치자에게 돌아갑니다. SYRUP은 Maple의 토큰으로, 현재 시가총액은 {{mcap:syrup}}(암호화폐 중 {{rank:syrup}})입니다. 대출이 은행에서 블록체인으로 옮겨 가는 '온체인 신용'에 거는 대표적인 종목 중 하나로 꼽힙니다.

> **핵심 요약**
> - Maple은 2019년 시드니에서 Sid Powell과 Joe Flanagan이 세웠고, 첫 대출 풀은 2021년 5월 Ethereum에서 시작됐습니다.
> - 2024~2025년 옛 토큰 MPL이 1 MPL = 100 SYRUP 비율로 SYRUP으로 전환돼 보유자 지분은 희석되지 않았습니다.
> - 스테이킹한 SYRUP(stSYRUP)은 프로토콜 수익의 일부와 거버넌스 투표권을 받습니다.
> - 사상 최고가는 {{ath:syrup}}({{athd:syrup}})이며, 현재 가격은 최고가 대비 {{fromath:syrup}}입니다.

## 작동 원리

Maple은 대출 풀을 운영합니다. 대출자는 스테이블코인을 예치하고, 이자가 쌓일수록 가치가 오르는 풀 토큰(예: syrupUSDC)을 받습니다. Maple 팀과 신용 파트너가 차입자를 하나하나 심사해 조건을 정하며, 현재 대부분의 풀은 대출금보다 큰 담보를 온체인 에스크로에 맡기도록 요구합니다. 차입자가 갚지 못하면 담보를 팔아 대출금을 회수할 수 있습니다. 풀은 Ethereum에서 시작해 Solana, Base 등 다른 네트워크로 넓어졌고, syrupUSDC는 Aave, Pendle, Morpho 같은 다른 DeFi 앱에서도 쓰입니다.

## 토큰의 쓰임새

SYRUP은 Maple 생태계의 거버넌스 겸 보상 토큰입니다. 보유자는 이를 스테이킹해 stSYRUP을 받고, 수수료 사용 방식 같은 제안에 투표하며 Maple이 대출 수수료로 버는 수익의 일부를 받습니다. SYRUP은 Syrup 풀 예치자에게 'Drips' 보상으로도 지급됐습니다. 따라서 가치는 Maple을 거치는 대출 규모, 그 수익 중 토큰 보유자에게 돌아가는 몫, 그리고 공급 일정에 따라 새로 풀리는 SYRUP에 달려 있습니다.

## 지금의 숫자

- 현재 가격: {{price:syrup}}
- 사상 최고가: {{ath:syrup}}({{athd:syrup}}), 최고가 대비 {{fromath:syrup}}
- 시가총액: {{mcap:syrup}}(암호화폐 중 {{rank:syrup}})
- 12개월 가격 변화: {{chg1y:syrup}}
- 1년간 매일 10달러: 투자금 {{dcainv:1}}이 {{dca:syrup:1}}로 ({{dcaroi:syrup:1}})

## 지금까지의 이야기

Maple은 2021년 5월 트레이딩 회사에 대한 무담보 대출로 출발해 2021년 호황기에 빠르게 성장했습니다. 이 모델은 2022년 말 무너졌습니다. 2022년 11월 FTX가 무너진 뒤, Maple을 통해 돈을 빌린 트레이딩 회사 Orthogonal Trading이 상환하지 못했고 해당 풀의 대출자들은 약 3,600만 달러를 잃었습니다. Maple은 초과 담보 대출 중심으로 재정비해 2024년 5월 Syrup 플랫폼과 토큰을 출시했습니다. 2024년 말 보유자들은 MPL을 1:100으로 SYRUP으로 전환하기로 의결했고, 전환 기간은 2025년 5월에 끝났습니다. SYRUP은 2025년 6월 약 0.65달러까지 올랐다가 다시 하락했습니다.

## 대안

대출 플랫폼 중에서는 [Aave]({lang}/aave/), [Morpho]({lang}/morpho/), [Compound]({lang}/comp/)가 가장 큰 온체인 경쟁자지만, 이들은 주로 차입자를 확인하지 않고 암호화폐 담보만 있으면 누구에게나 빌려줍니다. 토큰화된 신용과 실물자산 분야에서는 [Ondo]({lang}/ondo/)와도 경쟁합니다. 암호화폐 밖에서는 일반 은행과 신용 펀드가 경쟁 상대입니다.

## 주요 위험

- **차입자 부도:** 2022년처럼 큰 차입자가 무너지면 꼼꼼히 심사했더라도 대출자가 손실을 볼 수 있습니다.
- **큰 변동성:** SYRUP은 작은 토큰이며 이미 고점 가치의 대부분을 잃었습니다.
- **토큰 공급:** 새로운 SYRUP이 계속 풀리고 있으며, 대형 보유자·초기 투자자·팀이 큰 비중을 갖고 있습니다.
- **암호화폐 사이클 의존:** 트레이딩 회사의 대출 수요는 시장과 함께 오르내리고, Maple의 수익도 마찬가지입니다.
- **규제:** 기관 대출은 당국이 면밀히 지켜보며, 암호화폐 대출에 대한 새 규정이 사업을 제한할 수 있습니다.

## 적립식으로 산다면

SYRUP의 짧은 역사에도 이미 급등과 깊은 하락이 모두 있었습니다. 정해진 금액을 꾸준히 사면 매수 가격이 시간에 따라 분산되지만, 토큰 뒤의 사업이 줄어든다면 손실을 막아 주지는 못합니다. SYRUP 같은 작은 토큰은 잃어도 괜찮은 저축의 아주 작은 부분으로만 두는 사람이 많습니다. 과거 성과가 미래 수익을 보장하지 않습니다.

*투자 조언이 아닙니다.*

## 출처

- [MPL 토큰 마이그레이션 (Maple 문서)](https://docs.maple.finance/maple-for-token-holders/mpl-token/mpl-token-migration)
- [암호화폐 대출업체 Maple Finance, Syrup 플랫폼과 보상 토큰 공개 (CoinDesk/Yahoo, 2024년 5월)](https://malaysia.news.yahoo.com/crypto-lending-firm-maple-finance-130000247.html)
- [Maple Finance 부활의 비결: 기관 유치 (DL News)](https://dlnews.com/articles/defi/maple-finance-courting-institutions-key-to-revival-ceo-says)
