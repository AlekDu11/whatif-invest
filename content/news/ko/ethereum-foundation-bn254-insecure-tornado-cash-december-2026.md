---
title: 이더리움 안전한가? Ethereum Foundation "BN254 안전하지 않다"…Tornado Cash 출금 권고
description: 이더리움 안전한가? Ethereum Foundation은 12월 6일 BN254 곡선이 안전하지 않다며 Tornado Cash 사용자에게 출금을 권고했고, 일반 지갑의 ETH는 조치가 필요 없다고 밝혔다.
date: 2026-12-06 18:30
tags: ethereum, hacks, defi
assets: eth, torn
---
Ethereum Foundation에 따르면 이더리움 자체는 안전하다. 하지만 그 위에서 돌아가는 많은 앱이 쓰는 암호 기술 하나는 그렇지 않다. 12월 6일 일요일, 재단 연구원 Justin Drake와 Antonio Sanso는 BN254 타원곡선을 "이제 안전하지 않은 것으로 취급해야 한다"고 밝혔다. 일반 컴퓨터를 상대로도 마찬가지라는 것이다. 이들은 Tornado Cash 사용자들에게 앞으로 몇 주에 걸쳐 침착하게 예치금을 출금하라고 요청했다.

## 무슨 일이 있었나

- **14:12 UTC.** 재단이 보안 경고를 발표했다. 영지식 증명 검증에 쓰이는 BN254(alt_bn128이라고도 함)를 더는 신뢰할 수 없다는 내용이다. 공격이나 자금 도난은 보고되지 않았다.
- **영향을 받는 곳.** 컨트랙트를 바꿀 수 없는 Tornado Cash, 그리고 프라이버시 앱 RAILGUN(약 1억 달러)과 Privacy Pools. BN254 증명을 쓰는 롤업과 브리지에는 안전장치를 다시 점검하라는 권고가 나왔다. Drake는 자신이 검토한 곳 중 BN254에만 의존하는 곳은 없었다고 말했다.
- **영향을 받지 않는 곳.** 이더리움 메인 체인, 일반 지갑에 든 ETH와 토큰, 대부분의 앱 — 아무 조치도 필요 없다.
- **자금 이동.** The Block에 따르면 Tornado Cash의 ETH 풀 4개에는 17:00 UTC 무렵 약 306,500 ETH(약 4억 4,400만 달러)가 있었고, 처음 3시간 동안 가장 큰 두 풀에서 약 5,150 ETH가 빠져나갔다.

## 내 ETH는 안전할까? 왜 지금일까?

거래소나 일반 지갑에 ETH를 갖고 있다면 달라지는 것은 없다고 재단은 말한다. 위험은 위조된 증명 하나로 공격자가 남의 돈을 인출할 수 있는 앱에 있다. 이번 경고는 OpenAI와 Anthropic이 미공개 AI 모델이 일부 암호화에서 오래된 약점을 찾아냈다고 밝힌 지 하루 만에 나왔다. BN254의 결함을 누가 찾았는지는 밝혀지지 않았지만, Drake는 공개 AI 모델도 몇 달 안에 같은 결과에 도달할 것으로 본다. 가짜 "Tornado Cash" 사이트와 "자금 복구 서비스"가 나타날 수 있으니 예치 노트(deposit note)는 절대 누구에게도 알려 주지 말자.

이더는 일요일 시장 전체와 함께 반등했다. 17:00 UTC 기준 약 1,450달러로 하루 전보다 약 10% 높았다. 지금은 {{price:eth}}(12개월 {{chg1y:eth}})에 거래되며, 사상 최고가 {{ath:eth}}({{athd:eth}})보다 한참 아래다 — [최고가 대비 페이지]({lang}/ath/)를 참고하자. 배경: [비트코인 폭락 이유]({lang}/news/why-is-bitcoin-crashing-today-quantum-december-2026/).

{{whales:ETH}}

큰손 트레이더들은 무엇을 하고 있을까? ETH 고래의 롱·숏 포지션 실시간: [Hyperliquid 고래 추적기]({lang}/trading/hyperliquid/).

## 정기적으로 사는 사람에게 주는 의미

지난 5년 동안 매일 10달러씩 이더를 샀다면 총 {{dcainv:5}}를 넣었고, 오늘 가치는 {{dca:eth:5}}({{dcaroi:eth:5}})다. 같은 방식으로 비트코인을 샀다면 {{dca:btc:5}}({{dcaroi:btc:5}}). 이것은 과거 기록이지 예측이 아니다 — [적립식 계산기]({lang}/compare/)에서 비교해 보자.

## 출처

- [Ethereum Foundation Blog — A security warning about the BN254 curve](https://blog.ethereum.org/2026/12/06/bn254-security-warning)
- [The Block — Ethereum Foundation says widely used cryptography is weak, urges Tornado Cash users to withdraw funds](https://www.theblock.co/news/ecosystems/2026-12-06-ethereum-foundation-says-widely-used-cryptography-is-weak-urges-tornado-cash-users-to-withdraw-funds-450811)
- [crypto.news — Ethereum Foundation declares BN254 insecure](https://crypto.news/ethereum-foundation-bn254-security-warning-tornado/)

*투자 조언이 아닙니다.*
