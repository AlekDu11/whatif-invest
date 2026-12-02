---
title: "Bumagsak ang Bitcoin sa $57,873 dahil sa tsismis na AI ang bumasag sa encryption: ano ang ibig sabihin ng 4 na papel ng Anthropic"
description: Nabasag na ba ng AI ang encryption? Walang tinamaang totoong sistema ang 4 na lattice paper ng Anthropic, pero bumaba ang Bitcoin sa $57,873 at tumaas ang Cloudflare nang 11.8%.
date: 2026-12-02
category: ai
tags: ai, anthropic, encryption, quantum, bitcoin, cybersecurity, lattice cryptography
assets: anthropic, btc, eth, panw, net-etf, crwd, zec, qrl
stat: $57,873
stat_label: Pinakamababang presyo ng Bitcoin sa takot sa AI at encryption, Nobyembre 30
---
Hindi, hindi pa nababasag ng AI ang encryption na nagpoprotekta sa iyong bank account o bitcoin. Noong Nobyembre 30, naglabas ang Anthropic ng apat na teoretikal na research paper, na natuklasan ng mga hindi pa inilalabas na Claude model, na nagpapakita ng mas mabilis na quantum attack sa lattice cryptography, ang matematika sa likod ng mga bagong post-quantum standard ng US. Kailangan ng atakeng ito ng quantum computer na wala pa, at gumagana lang ito sa mga key size na mas malaki nang husto kaysa sa ginagamit ng kahit sino. Gayunman, dahil sa isang weekend ng tsismis, bumaba ang Bitcoin sa $57,873 sa Binance, habang tumalon naman ang mga cybersecurity stock at ang mismong shares ng Anthropic.

> **Mahahalagang punto**
> - Lattice cryptography (ML-KEM at ML-DSA) ang target ng apat na papel ng Anthropic, hindi RSA at hindi ang elliptic-curve signatures na gamit ng Bitcoin at Ethereum; ayon sa Anthropic, wala itong praktikal na epekto sa totoong mundo sa ngayon.
> - Bumaba ang Bitcoin sa $57,873 noong Nobyembre 30 matapos ulitin ni Elon Musk ang tsismis na may AI lab na nakabasag sa RSA-2048, saka umakyat muli sa itaas ng $60,000 noong Disyembre 1.
> - Sa parehong araw, tumaas ang Cloudflare nang 11.8%, ang Palo Alto Networks nang 10.1% at ang Anthropic nang 15.86% sa $106.45, ang pinakamataas nitong pagsasara mula nang ilista ito noong Nobyembre 19.

## Ano talaga ang natuklasan ng Anthropic

Tungkol ang mga papel sa "structured lattices", ang matematika sa ilalim ng ML-KEM at ML-DSA, dalawang pamantayan sa encryption at digital signature na pinal na inaprubahan ng US noong 2024 para protektahan ang data laban sa mga quantum computer sa hinaharap. Inilalarawan ng isang papel ang quantum algorithm na mas mabilis umatake sa mga problemang ito kaysa sa mga dating kilalang paraan, pero sa mga key size lang na lampas na lampas sa ginagamit sa praktika. Sa mga size na gamit ngayon, mas mabagal pa ito kaysa sa mga umiiral na atake.

Sinabi ng Anthropic na hindi naaapektuhan ng mga resulta ang mga security system ngayon at hindi ito magagawang praktikal na banta sa mga malawakang ginagamit na sistema. Sinabi rin nitong binabawasan ng pag-aaral ang pangmatagalang tiwala nito sa structured lattices. Tinawag ng isang panlabas na grupo ng mga cryptographer, ang Cryptography Incident Review Group, na nakakita sa mga resulta mula Nobyembre 16, na "galactic" ang computing power na kailangan ng atake, pero inaasahan nitong gaganda pa ang pamamaraan.

Tinawag ito ng computer scientist na si Scott Aaronson na malaking pag-unlad sa cryptanalysis (ang pag-aaral ng pagbasag ng mga code), pero hindi agarang panganib sa kasalukuyang encryption.

## Paano naging bentahan ang isang tsismis

Isang linggong nabuo ang takot. Noong Nobyembre 25, isinulat ni Aaronson na may mga AI lab umanong may hawak na mga "bombshell" sa cryptography. Noong Nobyembre 26, nagbabala ang Bank of England na puwedeng gamitin ang frontier AI para samantalahin ang mga kahinaan ng encryption. Noong Linggo, Nobyembre 29–30, sumagot si Elon Musk ng "I've heard this from a few people" (narinig ko na ito sa ilang tao) sa isang post na nagsasabing may lab na nakabasag sa 2048-bit RSA, ang encryption sa likod ng malaking bahagi ng online banking.

Ang Bitcoin, na nasa pinakamasamang buwan na nito mula Hunyo 2022, ay bumagsak sa $57,873 sa Binance noong gabi ng Nobyembre 30. Nang lumabas ang mga papel at walang ipinakitang praktikal na banta, nakabawi ito: pagsapit ng Disyembre 1, nasa humigit-kumulang $61,000 na ito, mga 4% na mas mataas mula sa pinakamababa. Ang Zcash, isang privacy coin, ay tumaas nang mga 10% noong araw na iyon.

Ngayon, nasa **{{price:btc}}** ang Bitcoin at nasa **{{price:eth}}** ang Ethereum.

{{whales:BTC}}

Ano ang ginagawa ng pinakamalalaking trader? Mga long at short position ng mga whale sa BTC, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/).

## Bakit hindi apektado ang Bitcoin at Ethereum

Gumagamit ang Bitcoin at Ethereum ng elliptic-curve cryptography (ECDSA, at Schnorr para sa Bitcoin) sa pag-sign ng mga transaksyon, hindi lattice. Sinabi ng Bitcoin Core contributor na si Rob Hamilton na "zero" ang epekto ng mga papel sa Bitcoin. Itinuro naman ng cryptographer na si Dev Ojha ang hindi komportableng kabilang panig: mababasag ng sapat na malakas na quantum computer ang elliptic curves bago pa nito mabasag ang lattices. Iyon ang tunay na pangmatagalang panganib, at wala itong kinalaman sa mga papel na ito.

Kumikilos na ang mga Bitcoin developer. Ang BIP-361, isang panukalang isinumite noong Abril 2026, ay unti-unting papalitan ang kasalukuyang mga signature ng post-quantum signatures. Tinantiya ng isang research paper noong Hunyo 2026 na mga 6 na milyong BTC, halos 30% ng supply, ang nasa mga address na malalantad sa quantum attack. Iginiit ni Vitalik Buterin na kailangan ng industriya ng backup na cryptography. Wala pang makinang lumapit man lang sa pagbasag ng isang Bitcoin key; taon ang sukat ng timeline.

## Sino ang gumalaw sa balita

Itinuring ng merkado ang takot na magandang balita para sa mga kumpanyang nagbebenta ng seguridad. Tumalon ang Cloudflare nang 11.8% at ang Palo Alto Networks nang 10.1% noong Nobyembre 30; iniulat din ng CrowdStrike na lumampas na sa $1 bilyon ang annual recurring revenue ng cloud security business nito. Nagsara ang Anthropic nang 15.86% na mas mataas sa $106.45, na tinulungan din ng pagpasok nito sa mga MSCI index noong Disyembre 1. Noong Disyembre 1, bumaba muna ang Anthropic nang higit 4%, saka bumaliktad sa 1.3% na pagtaas. Ngayon, nasa **{{price:anthropic}}** ito ([pahina ng Anthropic]({lang}/anthropic/)).

{{table:panw,net-etf,crwd,zs,ftnt:1}}

## Dalawang panig ng debate

**"Totoong babala ito."** Nakatuklas ang mga AI model ng bagong matematika na hindi napansin ng mga taong cryptographer. Ang mga pamantayang ipinaaampon ng mga gobyerno sa lahat ay mukhang hindi na kasing-ligtas sa pangmatagalan, at walang malinaw na kapalit kung mabigo ang lattices. Ipinapakita ng babala ng Bank of England na sineseryoso ng mga regulator ang pagbasag ng code gamit ang AI.

**"Takot lang ito."** Walang nabasag na sistemang ginagamit ngayon; teoretikal ang atake at kailangan nito ng hardware na wala pang may hawak. Sinabi ng ilang kritiko na ang tunay na problema ay ang isang linggong katahimikan bago ang pagsisiwalat, na nagbigay-daan sa mga tsismis gaya ng post ni Musk na galawin ang presyo. Payo ng mga eksperto: huwag mag-panic at huwag ipagpaliban ang mga upgrade.

## Ano ang ibig sabihin kung regular kang bumibili

Ang DCA (dollar-cost averaging) ay pagbili ng parehong halaga ayon sa iskedyul, kaya ang pagbaba dahil sa tsismis ay nagiging isa lang sa maraming araw ng pagbili, hindi desisyong ginawa sa ilalim ng stress. Sa loob ng limang taon, ang $10 kada araw ay magiging {{dca:btc:5}} sa Bitcoin ({{dcaroi:btc:5}}), {{dca:panw:5}} sa Palo Alto Networks ({{dcaroi:panw:5}}) at {{dca:spy:5}} sa isang S&P 500 fund ({{dcaroi:spy:5}}), mula sa {{dcainv:5}} na naipuhunan. Totoong pangmatagalang panganib ang tanong sa quantum para sa anumang crypto holding, at babalik ang ganitong mga kuwento; naikakalat ng malawak na halo ng mga asset ang panganib na iyon. Hindi hula ang mga nakaraang resulta.

Gumagalaw din sa mga ganitong headline ang mga coin na ibinebenta bilang "quantum-resistant" kahit walang patunay na kakailanganin sila; sa loob ng 12 buwan, nasa {{chg1y:qrl}} ang Quantum Resistant Ledger at nasa {{chg1y:zec}} ang Zcash.

{{table:btc,eth,zec,qrl,tao:1}}

Tingnan ang lahat ng AI stock at token sa aming [pahina ng AI]({lang}/ai/), kung gaano kalayo ang bawat asset sa tuktok nito sa [all-time highs]({lang}/ath/), at subukan ang sarili mong plano sa [Paghambingin]({lang}/compare/).

## Mga madalas itanong

**Nabasag na ba ng AI ang RSA o ang encryption ng bangko?** Hindi. Hindi tungkol sa RSA ang mga papel ng Anthropic; tungkol ang mga ito sa lattice cryptography, at sinabi ng Anthropic na wala itong praktikal na epekto sa mga sistemang ginagamit ngayon.

**Ligtas ba ang bitcoin ko?** Hindi ginagalaw ng mga papel na ito ang elliptic-curve signatures ng Bitcoin. Ang pangmatagalang panganib ay isang malaking quantum computer, na wala pa; pinag-uusapan ng mga developer ang paglipat sa post-quantum signatures (BIP-361).

**Ano ang post-quantum cryptography?** Encryption na idinisenyo para makatiis sa mga quantum computer sa hinaharap. Gumagamit ng lattices ang mga US standard na ML-KEM at ML-DSA; payo na ngayon ng mga eksperto na gamitin ang pinakamataas na security level at pagsamahin ang mga sistemang nakabatay sa magkakaibang matematika.

## Mga pinagmulan

- [Fortune, Disyembre 1, 2026: matapos ang tsismis ni Musk tungkol sa RSA, sinabi ng Anthropic na isang hindi pa inilalabas na Claude ang nakatuklas ng teoretikal na post-quantum attack](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/)
- [CoinDesk, Nobyembre 30, 2026: cryptography breakthrough ng Claude, sabi ng mga mananaliksik ligtas ang Bitcoin at Ethereum](https://www.coindesk.com/tech/2026/11/30/anthropic-s-claude-discovers-major-cryptography-breakthrough-but-researchers-say-bitcoin-and-ethereum-are-safe)
- [Bitcoin.com News: bumaba ang Bitcoin sa ilalim ng $58K dahil sa isang AI encryption paper na walang binasag na "kahit ano"](https://news.bitcoin.com/market-updates/anthropic-claude-lattice-papers-bitcoin-58k/)
- [Startup Fortune: umakyat muli ang Bitcoin sa itaas ng $60,000 habang humuhupa ang takot sa encryption mula sa Anthropic](https://startupfortune.com/bitcoin-climbs-back-above-60000-after-anthropics-encryption-scare-fades/)
- [AP sa pamamagitan ng Pittsburgh Post-Gazette, Disyembre 1, 2026: tumaas ang Nvidia at iba pang AI stock](https://www.post-gazette.com/business/personal-finance/stock-market-today-december-1-2026-7BCEJEUDVZ6AYBVV6B77RFU2SE/)
- Mga presyo, pagbabago sa 12 buwan at resulta ng $10 kada araw: data ng WhatIfStack, na-update {{date}}.

*Hindi ito payo sa pamumuhunan. Ang nakaraang performance ay hindi garantiya ng resulta sa hinaharap.*
