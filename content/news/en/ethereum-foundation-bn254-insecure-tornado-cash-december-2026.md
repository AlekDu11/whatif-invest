---
title: Is Ethereum safe? Foundation calls BN254 insecure, tells Tornado Cash users to withdraw
description: Is Ethereum safe? The Ethereum Foundation said on December 6 that the BN254 curve is insecure and urged Tornado Cash users to withdraw; ETH wallets need no action.
date: 2026-12-06 18:30
tags: ethereum, hacks, defi
assets: eth, torn
---
Ethereum itself is safe, the Ethereum Foundation says — but a piece of cryptography used by many apps built on it is not. On Sunday, December 6, Foundation researchers Justin Drake and Antonio Sanso said the BN254 elliptic curve «should now be treated as insecure», even against ordinary computers, and asked Tornado Cash users to calmly withdraw their deposits over the coming weeks.

## What happened

- **14:12 UTC.** The Foundation published a security warning: BN254 (also called alt_bn128), used to check zero-knowledge proofs, can no longer be trusted. No attack or stolen funds have been reported.
- **Who is affected.** Tornado Cash, whose contracts cannot be changed, plus the privacy apps RAILGUN (about $100 million) and Privacy Pools. Rollups and bridges that use BN254 proofs were told to re-check their safeguards; Drake said none he reviewed relied on BN254 alone.
- **Who is not.** Ethereum's main chain, ETH and tokens in ordinary wallets, and most apps — no action needed.
- **Money moving.** Tornado Cash's four ETH pools held about 306,500 ETH (roughly $444 million) around 17:00 UTC; about 5,150 ETH left the two largest pools in the first three hours, per The Block.

## Is my ETH safe — and why now?

If you hold ETH on an exchange or in a normal wallet, the Foundation says nothing changes for you. The risk sits in apps where one forged proof could let an attacker withdraw money that isn't theirs. The warning came a day after OpenAI and Anthropic said that unreleased AI models had found long-standing weaknesses in some encryption; it is not stated who found the BN254 flaw, but Drake expects public AI models to reach the same results within months. Expect fake «Tornado Cash» sites and «recovery services» — never share your deposit note.

Ether rebounded with the rest of the market on Sunday: about $1,450 at 17:00 UTC, roughly 10% above a day earlier. Now it trades at {{price:eth}} ({{chg1y:eth}} over 12 months), far below its record of {{ath:eth}} ({{athd:eth}}) — see the [from-ATH page]({lang}/ath/). Background: [why bitcoin is crashing]({lang}/news/why-is-bitcoin-crashing-today-quantum-december-2026/).

{{whales:ETH}}

What are the biggest traders doing? Whales' long and short positions on ETH, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/).

## What it means if you buy regularly

$10 a day in ether over the last 5 years — {{dcainv:5}} in total — is worth {{dca:eth:5}} today ({{dcaroi:eth:5}}); the same plan in bitcoin: {{dca:btc:5}} ({{dcaroi:btc:5}}). That is history, not a forecast — compare in the [DCA calculator]({lang}/compare/).

## Sources

- [Ethereum Foundation Blog — A security warning about the BN254 curve](https://blog.ethereum.org/2026/12/06/bn254-security-warning)
- [The Block — Ethereum Foundation says widely used cryptography is weak, urges Tornado Cash users to withdraw funds](https://www.theblock.co/news/ecosystems/2026-12-06-ethereum-foundation-says-widely-used-cryptography-is-weak-urges-tornado-cash-users-to-withdraw-funds-450811)
- [crypto.news — Ethereum Foundation declares BN254 insecure](https://crypto.news/ethereum-foundation-bn254-security-warning-tornado/)

*Not investment advice.*
