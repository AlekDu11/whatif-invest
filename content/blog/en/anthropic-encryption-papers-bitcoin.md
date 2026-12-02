---
title: "Bitcoin fell to $57,873 on an AI encryption rumour: what Anthropic's 4 papers mean"
description: Did AI crack encryption? Anthropic's 4 lattice papers hit no real system, yet Bitcoin dipped to $57,873 and Cloudflare jumped 11.8%. What it means for you.
date: 2026-12-02
category: ai
tags: ai, anthropic, encryption, quantum, bitcoin, cybersecurity, lattice cryptography
assets: anthropic, btc, eth, panw, net-etf, crwd, zec, qrl
stat: $57,873
stat_label: Bitcoin's low on the AI encryption scare, 30 November
---
No, AI has not cracked the encryption that protects your bank or your bitcoin. On 30 November Anthropic published four theoretical papers, found with unreleased Claude models, showing a faster quantum attack on lattice cryptography, the maths behind the new US post-quantum standards. The attack needs a quantum computer that does not exist and works only at key sizes far larger than anyone uses. Still, a weekend of rumours pushed Bitcoin down to $57,873 on Binance, while cybersecurity stocks and Anthropic's own shares jumped.

> **Key takeaways**
> - Anthropic's four papers target lattice cryptography (ML-KEM and ML-DSA), not RSA and not the elliptic-curve signatures that Bitcoin and Ethereum use; Anthropic says they have no practical real-world consequences today.
> - Bitcoin printed a low of $57,873 on 30 November after Elon Musk repeated a rumour that an AI lab had broken RSA-2048, then climbed back above $60,000 on 1 December.
> - The same day Cloudflare rose 11.8%, Palo Alto Networks 10.1% and Anthropic 15.86% to $106.45, its highest close since its 19 November listing.

## What Anthropic actually found

The papers deal with "structured lattices", the maths under ML-KEM and ML-DSA, two encryption and signature standards the US finalised in 2024 to protect data against future quantum computers. One paper describes a quantum algorithm that attacks these problems faster than previously known methods, but only at key sizes far beyond those used in practice. At the sizes used today it is slower than existing attacks.

Anthropic said the results do not affect today's security systems and cannot be turned into a practical threat to widely deployed schemes. It also said the work lowers its long-term confidence in structured lattices. An outside group of cryptographers, the Cryptography Incident Review Group, which saw the results from 16 November, called the computing power the attack needs "galactic" but expects the method to improve.

Computer scientist Scott Aaronson called it a major development in cryptanalysis (the study of breaking codes), but not an imminent danger to current encryption.

## How a rumour became a sell-off

The scare built over a week. On 25 November Aaronson wrote that AI labs were reportedly sitting on cryptography "bombshells". On 26 November the Bank of England warned that frontier AI could be used to exploit weaknesses in encryption. On Sunday 29–30 November Elon Musk replied "I've heard this from a few people" to a post claiming a lab had cracked 2048-bit RSA, the encryption behind much of online banking.

Bitcoin, already in its worst month since June 2022, fell to $57,873 on Binance late on 30 November. When the papers came out and showed nothing practical, it recovered: by 1 December it traded around $61,000, up about 4% from the low. Zcash, a privacy coin, rose about 10% that day.

Today Bitcoin trades at **{{price:btc}}** and Ethereum at **{{price:eth}}**.

{{whales:BTC}}

What are the biggest traders doing? Whales' long and short positions on BTC, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/).

## Why Bitcoin and Ethereum are not affected

Bitcoin and Ethereum sign transactions with elliptic-curve cryptography (ECDSA, and Schnorr for Bitcoin), not lattices. Bitcoin Core contributor Rob Hamilton said the papers have "zero impact" on Bitcoin. Cryptographer Dev Ojha pointed out the uncomfortable flip side: a powerful enough quantum computer would break elliptic curves before it broke lattices. That is the real long-term risk, and it has nothing to do with these papers.

Bitcoin developers are already working on it. BIP-361, a proposal submitted in April 2026, would phase out today's signatures in favour of post-quantum ones. A June 2026 research paper estimated that about 6 million BTC, roughly 30% of supply, sits in addresses that would be exposed to a quantum attack. Vitalik Buterin argued that the industry needs backup cryptography. No machine has come close to cracking a Bitcoin key; the timeline is measured in years.

## Who moved on the news

The market treated the scare as good news for companies that sell security. Cloudflare jumped 11.8% and Palo Alto Networks 10.1% on 30 November; CrowdStrike also reported that its cloud security business passed $1 billion in annual recurring revenue. Anthropic closed up 15.86% at $106.45, helped also by its entry into MSCI indexes on 1 December. On 1 December Anthropic first fell more than 4%, then turned to a 1.3% gain. Today it trades at **{{price:anthropic}}** ([Anthropic page]({lang}/anthropic/)).

{{table:panw,net-etf,crwd,zs,ftnt:1}}

## Both sides of the debate

**"It's a real warning."** AI models found new mathematics that human cryptographers had missed. Standards that governments asked everyone to adopt now look less safe in the long run, and there is no obvious replacement if lattices fail. The Bank of England's warning shows regulators take AI-driven code-breaking seriously.

**"It's a scare."** Nothing deployed today was broken; the attack is theoretical and needs hardware nobody has. Some critics said the real problem was the week of silence before disclosure, which let rumours such as Musk's post move prices. Experts advised not to panic and not to delay upgrades.

## What it means if you buy regularly

DCA (dollar-cost averaging) means buying a fixed amount on a schedule, so a rumour-driven dip simply becomes one of many buying days rather than a decision under stress. Over five years, $10 a day would have grown to {{dca:btc:5}} in Bitcoin ({{dcaroi:btc:5}}), {{dca:panw:5}} in Palo Alto Networks ({{dcaroi:panw:5}}) and {{dca:spy:5}} in an S&P 500 fund ({{dcaroi:spy:5}}), on {{dcainv:5}} invested. The quantum question is a real long-term risk for any crypto holding, and stories like this will return; a broad mix of assets spreads that risk. Past results are not a forecast.

Coins marketed as "quantum-resistant" also trade on these headlines with no proof that they will be needed; over 12 months Quantum Resistant Ledger is at {{chg1y:qrl}} and Zcash at {{chg1y:zec}}.

{{table:btc,eth,zec,qrl,tao:1}}

See all AI stocks and tokens on our [AI page]({lang}/ai/), how far each asset is from its peak on [all-time highs]({lang}/ath/), and test your own plan in [Compare]({lang}/compare/).

## FAQ

**Did AI crack RSA or bank encryption?** No. Anthropic's papers are not about RSA; they concern lattice cryptography, and Anthropic says they have no practical effect on systems in use today.

**Is my bitcoin safe?** These papers do not touch Bitcoin's elliptic-curve signatures. The long-term risk is a large quantum computer, which does not exist yet; developers are discussing a move to post-quantum signatures (BIP-361).

**What is post-quantum cryptography?** Encryption designed to resist future quantum computers. The US standards ML-KEM and ML-DSA use lattices; experts now advise using the highest security levels and combining schemes built on different maths.

## Sources

- [Fortune, 1 December 2026: after Musk's RSA rumour, Anthropic says unreleased Claude found a theoretical post-quantum attack](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/)
- [CoinDesk, 30 November 2026: Claude cryptography breakthrough, researchers say Bitcoin and Ethereum are safe](https://www.coindesk.com/tech/2026/11/30/anthropic-s-claude-discovers-major-cryptography-breakthrough-but-researchers-say-bitcoin-and-ethereum-are-safe)
- [Bitcoin.com News: Bitcoin fell below $58K over an AI encryption paper that broke "nothing"](https://news.bitcoin.com/market-updates/anthropic-claude-lattice-papers-bitcoin-58k/)
- [Startup Fortune: Bitcoin climbs back above $60,000 after Anthropic's encryption scare fades](https://startupfortune.com/bitcoin-climbs-back-above-60000-after-anthropics-encryption-scare-fades/)
- [AP via Pittsburgh Post-Gazette, 1 December 2026: Nvidia and other AI stocks rise](https://www.post-gazette.com/business/personal-finance/stock-market-today-december-1-2026-7BCEJEUDVZ6AYBVV6B77RFU2SE/)
- Prices, 12-month changes and $10-a-day results: WhatIfStack data, updated {{date}}.

*Not investment advice. Past performance does not guarantee future results.*
