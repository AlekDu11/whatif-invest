---
title: Is my Ledger safe? Ledger tells Taproot bitcoin users to move funds now
description: Is my Ledger safe? Ledger found a flaw in Bitcoin app versions before 2.6.0: anyone who sent BTC from a Taproot (bc1p) address should update and move funds now.
date: 2026-12-12 06:55
tags: bitcoin, hacks
assets: btc
stat: 2.6.0
stat_label: Ledger Bitcoin app version with the fix
---
Most Ledger owners are safe, but one group is not: if you ever **sent** bitcoin from a Taproot account (addresses starting with **bc1p**) using a Ledger Bitcoin app older than version 2.6.0, Ledger says to treat that whole account as at risk and move the coins right away. The 24-word recovery phrase itself is not affected.

> **Key takeaways**
> - Affected: Taproot (bc1p) accounts that sent bitcoin with Bitcoin app versions before 2.6.0.
> - Not affected: Native SegWit (bc1q), nested SegWit, legacy addresses, and Taproot accounts that only received coins.
> - About 1.1 BTC was taken from 22 addresses on Dec 1–10; Galaxy Research puts the most that could be exposed at about 1,211 BTC — an upper limit, not a loss.

## What happened

- **Thursday, Dec 10:** bitcoin developer Robert Clarke warned on X after helping people whose Taproot addresses had been emptied.
- **Friday, Dec 11, 09:40 UTC:** Ledger confirmed the flaw and told affected users to move funds the same day; it updated the advice at 11:43 UTC.
- **The cause:** older app versions created the one-time random numbers used in Taproot signatures (nonces) in a weak way, so an attacker could work out the private key from past transactions on the blockchain. Version 2.6.0, released around November 12, switched to the method the Taproot standard recommends.

## What to do if you use a Ledger

1. Check whether your bitcoin account is Taproot (bc1p) and whether you ever sent from it. If not, you do not need to act.
2. Update the Bitcoin app to 2.6.0 (and the device firmware) in Ledger Live.
3. Move the coins to a **new** account — for example a Native SegWit (bc1q) one. Sending to another address inside the same Taproot account is not enough. Old Nano S owners should move Taproot funds to a Native SegWit account with a fee high enough for quick confirmation.
4. Beware of fake «Ledger support»: Ledger never calls, never sends direct messages and never asks for your 24 words.

## What it means for bitcoin

The bug is in Ledger's software, not in bitcoin itself, and the coins at risk are a tiny share of the supply. It still lands in a nervous week: bitcoin trades at {{price:btc}}, {{chg1y:btc}} over 12 months, well below its record of {{ath:btc}} ({{athd:btc}}).

{{whales:BTC}}

What are the biggest traders doing? Whales' long and short positions on BTC, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/). Market mood: [Fear & Greed Index]({lang}/fear-and-greed/). Someone who bought $10 of bitcoin a day for 5 years has put in {{dcainv:5}} and now holds {{dca:btc:5}} ({{dcaroi:btc:5}}) — history, not a forecast; see the [DCA calculator]({lang}/compare/).

## Sources

- [Bitcoin Magazine — Ledger confirms Taproot flaw, tells users to move funds](https://bitcoinmagazine.com/news/ledger-confirms-flaw-in-older-bitcoin)
- [The Cryptonomist — Ledger Bitcoin Taproot flaw: warning and fix details](https://en.cryptonomist.ch/2026/12/11/ledger-bitcoin-taproot-flaw/)
- [The Block — The Daily, December 12, 2026](https://theblock.co/newsletters/the-daily/2026-12-12-ledger-confirms-bitcoin-app-flaw-bitgo-ceo-a-satoshi-coin-dump-more-crypto-news-455016)
- [Ledger Support — Security update: Bitcoin Taproot](https://support.ledger.com/article/Ledger-security-update-Bitcoin-Taproot)

*Not investment advice.*
