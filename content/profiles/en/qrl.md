---
title: Quantum Resistant Ledger (QRL) explained: hash-based signatures since 2018, 105 million max supply
description: QRL in plain language: how its quantum-safe signatures work, what the coin is for, the move to QRL 2.0 proof of stake, its story, rivals and the main risks.
date: 2026-12-04
kind: analysis
---
**Quantum Resistant Ledger (QRL)** is a blockchain built from day one to withstand attacks by future quantum computers. Its main network went live in June 2018, years before "post-quantum" became a buzzword, and the whole market value of its coin is {{mcap:qrl}} today ({{rank:qrl}} among cryptocurrencies). People watch it as a bet that quantum computers will one day break the cryptography that protects bitcoin and most other coins.

> **Key takeaways**
> - QRL signs every transaction with XMSS, a hash-based scheme standardised by the IETF (RFC 8391), instead of the elliptic-curve signatures bitcoin and Ethereum use.
> - There will never be more than 105 million QRL; new coins are released slowly over about two centuries.
> - QRL 2.0 ("Project Zond") moves the network to proof of stake with smart contracts; its second testnet went live in early 2026, and mainnet waits for security audits.
> - Its record high is {{ath:qrl}} ({{athd:qrl}}); today the price is {{fromath:qrl}} from it — a small coin that moves violently on quantum news.

## How it works

Most blockchains prove that you own coins with elliptic-curve signatures. A large enough quantum computer running Shor's algorithm could, in theory, work out a private key from a public key and steal the coins. QRL avoids this by using XMSS, a signature built only from hash functions, which quantum computers are not known to break. The trade-off: each XMSS address can sign a limited number of transactions, and signatures are much larger. Today's QRL network (version 1) is secured by proof of work that ordinary computer processors can mine. QRL 2.0 replaces it with proof of stake, signs blocks with ML-DSA-87 (the NIST-standardised algorithm formerly called Dilithium) and adds a virtual machine forked from Ethereum's, so developers can run smart contracts with familiar tools.

## What the coin is used for

QRL pays transaction fees, rewards the miners who secure the network today and, after QRL 2.0, will be staked by validators. Its value rests on one idea: if the quantum threat becomes real, a chain that is already quantum-safe could attract money and apps that leave older chains. That idea got outside support when Google researchers named QRL as an already post-quantum secure blockchain in a paper in March 2026.

## The numbers right now

- Price today: {{price:qrl}}
- Record high: {{ath:qrl}} ({{athd:qrl}}), {{fromath:qrl}} from it
- Market value: {{mcap:qrl}} ({{rank:qrl}} among cryptocurrencies)
- Price change over 12 months: {{chg1y:qrl}}
- $10 a day for 3 years: {{dca:qrl:3}} from {{dcainv:3}} invested ({{dcaroi:qrl:3}})

## Its story so far

QRL was founded by Peter Waterland and sold its first tokens in a 2017 crowdsale. In the crypto boom of January 2018 the token reached almost $4, before its own network even existed; the mainnet launched in June 2018. Interest then faded and the price lost more than 95%, touching about $0.04 in December 2023. Work on QRL 2.0 continued: a public devnet in 2022, a beta testnet in 2024, Testnet V1 in early 2025 and Testnet V2 in early 2026, with third-party audits started the same year. On 3 December 2026, after US agencies urged a faster move to quantum-resistant encryption, QRL jumped almost 40% in a day.

## Alternatives

Several projects compete for the same "quantum-safe" story. [Algorand]({lang}/algo/) already uses post-quantum Falcon signatures for its state proofs, and [Starknet]({lang}/strk/) announced its own quantum-resistant blockchain in December 2026. The biggest chains, [Bitcoin]({lang}/btc/) and [Ethereum]({lang}/eth/), are researching upgrades of their own — if they succeed, QRL's head start matters less.

## Main risks

- **Big swings:** a small market value means moves of 30–50% in days, often driven by headlines.
- **Liquidity:** QRL trades on few exchanges, so buying or selling a larger amount can move the price.
- **Delivery:** QRL 2.0 has no mainnet date yet; delays or audit findings could hurt confidence.
- **Competition:** if bitcoin and Ethereum add quantum-safe signatures, the main reason to own QRL weakens.
- **Small team and community:** development depends on a limited group of people and funds.

## What it means if you buy regularly

QRL is a narrow, high-risk bet on one technology theme. Buying a fixed amount regularly spreads your entry price over time, but it cannot protect you if the project fails or the theme fades. If you want exposure, many people keep coins like this to a very small slice of a crypto portfolio. Past results do not guarantee future returns.

*Not investment advice.*

## Sources

- [The Quantum Resistant Ledger — official site and QRL 2.0 (theqrl.org)](https://www.theqrl.org/2/)
- [Celebrating 8 years of QRL — roadmap and audit status (theqrl.org, June 2026)](https://www.theqrl.org/blog/celebrating-8-years/)
- [RFC 8391: XMSS — eXtended Merkle Signature Scheme (IETF)](https://www.rfc-editor.org/rfc/rfc8391)
- [Quantum Resistant Ledger price and history (CoinGecko)](https://www.coingecko.com/en/coins/quantum-resistant-ledger)
