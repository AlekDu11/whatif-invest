---
title: Railgun (RAIL) explained: a privacy system for Ethereum apps, live since 2022, with at most 100 million RAIL
description: Railgun in plain language: how shielded balances work, what the RAIL token is for, the 0.25% fee that goes to stakers, rivals like Zcash and Monero, the main risks and tips for regular buyers.
date: 2026-12-13
kind: analysis
---
**Railgun** is a set of smart contracts that lets people hold, send and trade tokens on Ethereum and similar networks privately: outsiders can see that someone used Railgun, but not who sent what to whom. People care about it because ordinary blockchains are completely public, and Railgun adds privacy without leaving the apps they already use. Its governance token RAIL is worth {{mcap:rail}} in total today ({{rank:rail}} among cryptocurrencies).

> **Key takeaways**
> - Railgun works on Ethereum, Polygon, BNB Chain and Arbitrum; it is not a separate blockchain.
> - There will never be more than 100 million RAIL; holders who stake it vote on the protocol and share its fees.
> - Every shield and unshield costs 0.25% of the amount, and those fees are passed to RAIL stakers over time.
> - Its record high is {{ath:rail}} ({{athd:rail}}); today the price is {{fromath:rail}} from it.

## How it works

You "shield" tokens by depositing them into Railgun's contract. From then on they sit in a private balance tied to a special Railgun address, and every transfer, swap or app interaction is checked with zero-knowledge proofs (zk-SNARKs): the network confirms the move is valid without learning the amounts or the parties. Optional helpers called broadcasters can send transactions for you, so even the wallet paying the gas is not linked to you. A system called Private Proofs of Innocence checks that tokens entering Railgun are not on lists of known stolen funds before they can be used privately.

## What the token is used for

RAIL is a governance token. Holders stake it in the Railgun DAO to vote on upgrades and treasury decisions, and stakers receive a share of the 0.25% fee charged when tokens are shielded or unshielded. So demand for RAIL depends on how much money flows through Railgun and on whether people want a say in the protocol. You do not need RAIL to use Railgun itself — fees are paid in the token you shield.

## The numbers right now

- Price today: {{price:rail}}
- Record high: {{ath:rail}} ({{athd:rail}}), {{fromath:rail}} from it
- Market value: {{mcap:rail}} ({{rank:rail}} among cryptocurrencies)
- Price change over 12 months: {{chg1y:rail}}
- $10 a day for 1 year: {{dca:rail:1}} from {{dcainv:1}} invested ({{dcaroi:rail:1}})

## Its story so far

The project formed in 2021 around developer Kieran Mesquita and a small group of cryptography researchers, and went live on Ethereum in January 2022, followed by Polygon and BNB Chain later that year. In August 2022 the US sanctioned the mixer Tornado Cash, which made privacy tools a legal flashpoint. In January 2023 the FBI said North Korean hackers had used Railgun to launder about $60 million in ETH stolen from the Harmony bridge; Railgun then added its Private Proofs of Innocence checks, upgraded to a second version in 2024. In 2024 Ethereum co-founder Vitalik Buterin was seen shielding ETH through Railgun, and Arbitrum support was added.

## Alternatives

For private payments the best-known rivals are [Zcash]({lang}/zec/) and [Monero]({lang}/xmr/), which are whole blockchains built for privacy. [Secret]({lang}/scrt/) offers private smart contracts on its own network. Railgun's difference is that it adds privacy on top of [Ethereum]({lang}/eth/) and its apps instead of asking users to move to a new chain.

## Main risks

- **Regulation:** governments treat privacy tools with suspicion; sanctions like those on Tornado Cash could hit Railgun or the exchanges listing RAIL.
- **Small market:** RAIL trades in much smaller volumes than large coins, so prices can jump or fall fast.
- **Concentration:** a large share of RAIL is held by early holders and the treasury, and a few big stakers can sway votes.
- **Technology:** bugs in smart contracts or zero-knowledge circuits could put shielded funds at risk.
- **Fee dependence:** stakers' income comes only from fees; if usage falls, so does the reason to hold RAIL.

## What it means if you buy regularly

Buying a fixed amount regularly spreads your purchases over highs and lows, so you do not have to guess the right moment. But RAIL is a small, specialised token whose value rests on one protocol and on how regulators treat privacy, and a regular plan can still end up worth less than you put in. Many people keep tokens like RAIL to a very small part of their savings. Past results do not guarantee future returns.

*Not investment advice.*

## Sources

- [RAILGUN fees and deductions (Railgun docs)](https://docs.railgun.org/wiki/learn/railgun-fees)
- [What is Railgun? A guide to the EVM privacy protocol (BeInCrypto)](https://beincrypto.com/learn/railgun-defi-explainer/)
- [FBI says North Korean hackers used Railgun to launder Harmony funds (TechCrunch, 24 January 2023)](https://techcrunch.com/2023/01/24/north-korea-fbi-harmony-horizon-crypto)
- [Railgun price, market cap and all-time high (CoinGecko)](https://www.coingecko.com/en/coins/railgun)
