---
title: Convex Finance(CVX) 쉽게 정리: 2021년부터 Curve 부스터, 발행 한도 1억 개와 「Curve Wars」
description: Convex Finance를 쉽게 설명합니다: Curve 보상을 늘리는 원리, CVX와 vlCVX의 용도, Curve Wars, 경쟁자, 주요 위험.
date: 2026-12-03
kind: analysis
---
**Convex Finance**는 Ethereum 위의 DeFi 프로토콜로, 스테이블코인과 비슷한 자산을 거래하는 대형 거래소 Curve에서 더 많이 벌 수 있게 돕습니다. 많은 사용자의 Curve 예치금을 모은 뒤, 자신이 잠가 둔 막대한 양의 Curve 토큰을 이용해 모두의 보상을 끌어올립니다. 토큰 CVX는 Curve의 보상이 어디로 흘러갈지에 대한 발언권을 주는데, 다른 프로젝트들은 이 힘에 돈을 냅니다. 현재 Convex의 시가총액은 {{mcap:cvx-token}}(암호화폐 중 {{rank:cvx-token}})입니다.

> **핵심 요약**
> - Convex는 Curve 위에서 작동합니다. 사용자는 CRV 토큰을 직접 몇 년씩 잠그지 않아도 늘어난 Curve 보상을 받습니다.
> - 투표용으로 잠긴 CRV의 약 절반을 통제해, Curve 보상 투표의 판도를 좌우합니다.
> - CVX는 1억 개를 넘게 발행되지 않으며, 거의 전부가 이미 발행되었습니다.
> - 사상 최고가는 {{ath:cvx-token}}({{athd:cvx-token}})이며, 현재 가격은 그보다 {{fromath:cvx-token}} 수준입니다.

## 작동 원리

[Curve]({lang}/crv/)에서는 CRV를 최대 4년까지 잠근 사람이 'veCRV'를 받습니다. veCRV는 보상을 늘려 주고, 새로 발행되는 CRV를 어느 풀에 줄지 투표할 수 있게 합니다. 하지만 그렇게 오래 잠그려는 사용자는 많지 않습니다. Convex가 대신 해 줍니다. 사용자는 CRV를 맡기고 cvxCRV를 받는데, 이는 Convex가 영구히 잠근 CRV로 뒷받침되는 토큰입니다. 또는 Curve 풀 토큰을 맡기고 Convex의 최대 부스트를 함께 누립니다. Convex는 수확한 보상의 17%를 떼어 cvxCRV 스테이커, CVX 락업 참여자, 자체 금고, 그리고 수확을 실행한 사람들에게 나눕니다.

## 사람들이 가치가 있다고 보는 이유

CVX 보유자는 토큰을 16주 동안 vlCVX로 잠글 수 있습니다. 잠긴 CVX는 Convex가 가진 막대한 veCRV 투표권의 방향을 정하고, 그래서 Curve의 어떤 풀이 가장 많은 보상을 받을지를 결정합니다. 자기 스테이블코인이나 토큰에 깊은 유동성을 원하는 프로젝트는 Votium 같은 마켓플레이스를 통해 vlCVX 보유자에게 '뇌물(bribe)'을 지급합니다. 이 표 경쟁이 'Curve Wars'로 알려지게 되었습니다. 락업 참여자는 프로토콜 수수료도 나눠 받습니다. 따라서 CVX는 독립된 화폐라기보다 Curve 안에서의 영향력과 현금 흐름에 대한 권리입니다.

## 지금의 숫자

- 현재 가격: {{price:cvx-token}}
- 사상 최고가: {{ath:cvx-token}}({{athd:cvx-token}}), 최고가 대비 {{fromath:cvx-token}}
- 시가총액: {{mcap:cvx-token}}(암호화폐 중 {{rank:cvx-token}})
- 12개월 가격 변화: {{chg1y:cvx-token}}
- 3년간 매일 10달러: 투자금 {{dcainv:3}}이 {{dca:cvx-token:3}}로 ({{dcaroi:cvx-token:3}})

## 지금까지의 이야기

Convex는 2021년 5월 17일, C2tP라는 이름으로 알려진 익명의 개발자가 출시했습니다. 몇 달 만에 전체 veCRV의 절반 이상을 확보했고, 'Curve Wars'가 절정이던 2022년 초에는 예치금이 약 200억 달러에 달했습니다. CVX는 2021년에서 2022년으로 넘어가는 무렵 60달러 가까이 올랐습니다. 2022년 폭락과 Terra UST의 붕괴로 DeFi에서 자금이 빠져나갔고, CVX는 이후 몇 년 동안 90% 넘게 떨어졌습니다. 2023년 7월에는 일부 Curve 풀의 버그로 약 7,300만 달러의 손실이 발생했고 예치금이 급감했습니다. 그 뒤 Convex는 레이어 2 네트워크로 확장했지만, 투표는 여전히 Ethereum에서 이뤄집니다.

## 대안

가장 가까운 경쟁자는 Stake DAO와 Yearn 같은 다른 Curve '래퍼'입니다. Convex의 운명은 [Curve DAO]({lang}/crv/) 자체와 묶여 있어서, 많은 투자자가 둘을 직접 비교합니다. DeFi 전반에 투자하고 싶다면 [Aave]({lang}/aave/) 같은 대출 프로토콜이나 [Uniswap]({lang}/uni/) 같은 거래소를 살펴봅니다.

## 주요 위험

- **큰 가격 변동:** CVX는 고점 대비 90% 넘게 떨어졌고, DeFi 토큰은 몇 년씩 계속 하락할 수 있습니다.
- **Curve 의존:** Curve의 사용자나 보상이 줄면 Convex의 사업도 함께 줄어듭니다.
- **스마트 계약 위험:** 2023년 7월의 해킹처럼 Convex나 Curve의 버그로 사용자가 돈을 잃을 수 있습니다.
- **락업:** vlCVX는 16주 동안 잠기고, cvxCRV는 CRV로 바로 되돌릴 수 없어 시장 가격에 팔아야만 합니다.
- **거버넌스와 규제:** 관리자 권한을 가진 익명 팀, 그리고 여러 나라에서 아직 불분명한 DeFi 규정.

## 적립식으로 산다면

CVX는 DeFi의 한 영역에 거는 베팅이며, 그 역사는 빠른 호황 뒤에 긴 하락이 이어졌음을 보여 줍니다. 일정 금액을 꾸준히 사면 바닥을 맞히려 하지 않고도 좋은 달과 나쁜 달에 매수를 나눌 수 있지만, 손실 위험이 사라지지는 않습니다. 많은 사람이 이런 토큰은 크게 떨어져도 감당할 수 있는 저축의 작은 일부로만 둡니다. 과거 수익이 미래 수익을 보장하지 않습니다.

*투자 조언이 아닙니다.*

## 출처

- [Convex Finance documentation (docs.convexfinance.com)](https://docs.convexfinance.com/)
- [What is Convex Finance? CVX and Curve booster guide (DEXTools, 2026)](https://www.dextools.io/news/what-is-convex-finance-cvx-curve-booster-defi-guide-2026)
- [Convex Finance price, market cap and all-time high (CoinGecko)](https://www.coingecko.com/en/coins/convex-finance)
