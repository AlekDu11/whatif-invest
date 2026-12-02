---
title: "How to trade on Hyperliquid step by step: 7 steps and a 0.045% fee"
description: How to trade on Hyperliquid: who can use it, setting up a wallet, depositing USDC, a first low-leverage trade, liquidation, fees and withdrawal.
date: 2026-12-02 10:45
category: guides
tags: hyperliquid, trading
assets: hype, btc
stat: 0.045%
stat_label: Hyperliquid taker fee on perpetuals, base tier (checked 2.12.2026)
---
To trade on Hyperliquid you connect a crypto wallet (or log in with e-mail), deposit at least 5 USDC, and open a long or short position on a perpetual future — no account form, no ID check. It is fast and cheap, but the main product is leveraged trading, so the honest first lesson is how not to get liquidated.

> **Key takeaways**
> - Hyperliquid's base fee on perpetual futures was 0.045% for market orders and 0.015% for limit orders that wait in the book (fee page, checked 2 December 2026).
> - The minimum deposit is 5 USDC; with a wallet, a deposit below that is lost for good, according to the official docs.
> - Hyperliquid's terms bar users from the United States, Ontario (Canada) and sanctioned regions.

## What Hyperliquid is

Hyperliquid is a decentralised exchange (DEX) that runs on its own blockchain. Its best-known product is **perpetual futures** ("perps"): contracts that follow the price of BTC, ETH, HYPE and many other coins with no expiry date. You can bet on a rise (long) or a fall (short) and use leverage — borrowed exposure that multiplies both gains and losses. There is also a spot market where you simply buy and hold tokens.

Because it is a DEX, nobody holds your account for you. Your wallet is your login, and every trade is recorded on-chain. That is why whale positions are public — you can watch them live on our [Hyperliquid whale tracker]({lang}/trading/hyperliquid/).

{{whales:BTC}}

## Who can use it

Hyperliquid's terms of use (version of 15 June 2026) list as "restricted persons" residents of the **United States**, the Canadian province of **Ontario**, and territories under sanctions or export controls (for example Cuba, Iran, North Korea, Syria and the occupied Crimea, Donetsk and Luhansk regions). If you live there, the app is not for you — and we will not tell you how to get around it. Elsewhere, local law on leveraged crypto trading still applies: in Japan, for example, registered firms may offer retail clients only 2x leverage on crypto, and Hyperliquid is not registered with the FSA.

## Step by step: your first trade

1. **Choose how to log in.** Either an EVM wallet (the docs suggest Rabby; MetaMask, Coinbase Wallet and WalletConnect also work) or your e-mail address. With a wallet, write the recovery phrase on paper and never share it: whoever has it has your money.
2. **Get USDC.** Buy USDC on any exchange you already use. For a wallet login you need USDC on the **Arbitrum** network plus a little ETH on Arbitrum for gas. E-mail accounts can also deposit USDC from Ethereum, Base or Polygon.
3. **Open [Hyperliquid](/go/hyperliquid?from=guide-hl&l=en) and click Connect.** E-mail users type the 6-digit code they receive. Wallet users confirm the connection, then click **Enable Trading** and sign — that signature costs no gas.
4. **Deposit.** Enter the amount and confirm it in your wallet. The docs say a deposit arrives in under a minute. Send at least 5 USDC and only USDC on a supported network — anything else may never arrive.
5. **Set leverage and margin mode first.** Before the order, click the leverage button and pick **1x–3x**. Choose **Isolated** margin, so a losing trade can only lose the margin you put into it, not the rest of your account (cross margin is the default).
6. **Place a small order.** Pick a coin, choose Long or Short, enter the size. The margin you need is the position size divided by leverage — a $300 position at 3x locks $100. A limit order (your price, waits in the book) is cheaper than a market order.
7. **Add a stop-loss and know your exit.** Set a stop-loss right away, and look at the liquidation price the app shows next to your position. To cash out, close the position, then use **Withdraw**; the docs say USDC reaches your Arbitrum wallet in about 3–4 minutes, and the app shows any small fee before you confirm.

## How liquidation works

Every position has a liquidation price. When your equity falls below the maintenance margin — half of the initial margin at the coin's maximum leverage — Hyperliquid starts closing your position at market. If that is not enough, a backstop liquidation hands it to the protocol's liquidator vault, and the docs say that remaining margin is not returned. Liquidation uses the **mark price**, which combines prices from big exchanges with Hyperliquid's own order book, so it can be hit even if the last trade on the screen looks fine.

In plain numbers: at 10x leverage a move of about 10% against you wipes out the margin; at 2x it takes roughly a 50% move. Lower leverage gives you room to be wrong.

## What it costs

| Fee (base tier, checked 2 December 2026) | Perpetuals | Spot |
|---|---|---|
| Taker (market order) | 0.045% | 0.070% |
| Maker (limit order in the book) | 0.015% | 0.040% |

On a $1,000 position opened and closed with market orders that is about $0.90 in trading fees. On top come **funding payments** between longs and shorts while a position is open, which can cost or earn you money depending on the market. Staking HYPE gives a fee discount from 5% (over 10 HYPE) up to 40%, and the fee page says referral discounts apply to a user's first $25 million of volume. Hyperliquid's own token trades at {{price:hype}} right now.

## Watch out

- **Most leveraged traders lose.** When EU regulators (ESMA) restricted similar leveraged products for retail clients in 2018, national supervisors' data showed that 74–89% of retail accounts lost money. They also capped crypto CFD leverage at 2x for that reason.
- **No deposit insurance, no support desk to reverse mistakes.** A wrong network or a phishing site can mean lost funds. Type the address yourself or use a saved bookmark.
- **Fake "Hyperliquid airdrop" and "claim" sites** are common. The real app never asks for your recovery phrase.
- **Copying whales is not a strategy.** They can have other positions elsewhere, and their liquidation is not yours to survive.

## What it means if you buy regularly

Leverage and regular buying pull in opposite directions. Buying a fixed sum every month works because you don't have to time anything; a leveraged trade fails if you are wrong for a few hours. For comparison: someone who put $10 a day into Bitcoin for 5 years invested {{dcainv:5}} and has {{dca:btc:5}} today ({{dcaroi:btc:5}}), with no liquidation price at all — though Bitcoin has fallen more than 70% from a peak in the past. If you try Hyperliquid, keep it to a small slice you can lose entirely, and test your plan in the [Bitcoin calculator]({lang}/btc/#calc). Other platforms and their sign-up offers are on our [bonuses page]({lang}/bonuses/).

## FAQ

**Do I need ID (KYC) to trade on Hyperliquid?** No. You connect a wallet or log in with e-mail; there is no identity check. That also means no one can recover a lost wallet for you.

**What is the minimum deposit?** 5 USDC. With a wallet, smaller deposits are lost; e-mail accounts get deposits between 1 and 5 USDC returned.

**What leverage should a beginner use?** Hyperliquid lets you choose any whole number up to each coin's maximum. Start with 1x–3x and isolated margin; 1x on a perpetual is close to holding the coin, minus funding.

**Is Hyperliquid available in my country?** Its terms bar the US, Ontario and sanctioned regions. Elsewhere, check your own country's rules on crypto derivatives.

## Sources

- [Hyperliquid Docs: how to start trading](https://hyperliquid.gitbook.io/hyperliquid-docs/onboarding/how-to-start-trading) (checked 2.12.2026)
- [Hyperliquid Docs: fees](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees) (checked 2.12.2026)
- [Hyperliquid Docs: liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations) and [margining](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/margining)
- [Hyperliquid Docs: deposited USDC](https://hyperliquid.gitbook.io/hyperliquid-docs/support/faq/deposit-or-transfer-issues-missing-lost/deposited-usdc.md)
- [Datawallet: Hyperliquid supported and restricted countries](https://www.datawallet.com/crypto/hyperliquid-supported-and-restricted-countries) (summary of the 15 June 2026 terms)
- [ESMA: restrictions on CFDs for retail investors, 27 March 2018](https://www.esma.europa.eu/node/84933)

Bookmark WhatIfStack to watch the whales live, and join [our Telegram channel](https://t.me/WhatIfStack).

*Not investment advice. Leveraged trading can lose your whole deposit quickly; past results don't guarantee future returns. The Hyperliquid link is a partner link and doesn't change your fees.*
