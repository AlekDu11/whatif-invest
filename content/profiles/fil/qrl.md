---
title: Quantum Resistant Ledger (QRL) sa simpleng paliwanag: hash-based na pirma mula 2018, maximum na 105 milyong coin
description: QRL sa simpleng salita: paano gumagana ang quantum-safe na pirma nito, para saan ang coin, proof of stake sa QRL 2.0, kasaysayan, karibal at panganib.
date: 2026-12-04
kind: analysis
---
Ang **Quantum Resistant Ledger (QRL)** ay isang blockchain na idinisenyo mula pa sa unang araw para makayanan ang mga atake ng mga quantum computer sa hinaharap. Naging live ang main network nito noong Hunyo 2018, ilang taon bago naging uso ang salitang "post-quantum", at {{mcap:qrl}} ang kabuuang halaga sa merkado ng coin nito ngayon ({{rank:qrl}} sa mga cryptocurrency). Binabantayan ito ng mga tao bilang taya na balang araw ay mabubuwag ng mga quantum computer ang cryptography na nagpoprotekta sa bitcoin at sa karamihan ng ibang coin.

> **Mahahalagang punto**
> - Pinipirmahan ng QRL ang bawat transaksyon gamit ang XMSS, isang hash-based na scheme na ginawang pamantayan ng IETF (RFC 8391), sa halip na ang elliptic-curve na pirma na gamit ng bitcoin at Ethereum.
> - Hindi kailanman lalampas sa 105 milyon ang QRL; dahan-dahang inilalabas ang mga bagong coin sa loob ng mga dalawang siglo.
> - Inililipat ng QRL 2.0 ("Project Zond") ang network sa proof of stake na may smart contract; naging live ang ikalawang testnet nito noong unang bahagi ng 2026, at hinihintay pa ng mainnet ang mga security audit.
> - Ang pinakamataas na presyo nito ay {{ath:qrl}} ({{athd:qrl}}); ngayon, {{fromath:qrl}} ang presyo mula roon — isang maliit na coin na marahas gumalaw kapag may balita tungkol sa quantum.

## Paano ito gumagana

Karamihan sa mga blockchain ay nagpapatunay na sa iyo ang mga coin gamit ang elliptic-curve na pirma. Sa teorya, ang isang sapat na laking quantum computer na nagpapatakbo ng algorithm ni Shor ay makakakuha ng private key mula sa public key at makakanakaw ng mga coin. Iniiwasan ito ng QRL sa pamamagitan ng XMSS, isang pirmang binuo lang mula sa mga hash function, na wala pang kilalang paraan para mabasag ng mga quantum computer. Ang kapalit: limitado ang bilang ng transaksyong kayang pirmahan ng bawat XMSS address, at mas malaki nang husto ang mga pirma. Ang kasalukuyang QRL network (bersyon 1) ay pinoprotektahan ng proof of work na puwedeng i-mine gamit ang karaniwang processor ng computer. Papalitan ito ng QRL 2.0 ng proof of stake, pipirmahan ang mga block gamit ang ML-DSA-87 (ang algorithm na ginawang pamantayan ng NIST, na dating tinawag na Dilithium) at magdadagdag ng virtual machine na na-fork mula sa virtual machine ng Ethereum, para makapagpatakbo ang mga developer ng smart contract gamit ang mga pamilyar na tool.

## Para saan ang coin

Ginagamit ang QRL pambayad ng transaction fee, pang-gantimpala sa mga miner na nagbabantay sa network ngayon, at pagkatapos ng QRL 2.0 ay ise-stake ito ng mga validator. Nakasandal ang halaga nito sa isang ideya: kung magkatotoo ang banta ng quantum, ang isang chain na quantum-safe na ay puwedeng humatak ng pera at mga app na aalis sa mga lumang chain. Nakakuha ng suporta mula sa labas ang ideyang iyon nang banggitin ng mga mananaliksik ng Google ang QRL bilang blockchain na post-quantum secure na, sa isang papel noong Marso 2026.

## Ang mga numero ngayon

- Presyo ngayon: {{price:qrl}}
- Pinakamataas na presyo: {{ath:qrl}} ({{athd:qrl}}), {{fromath:qrl}} mula roon
- Halaga sa merkado: {{mcap:qrl}} ({{rank:qrl}} sa mga cryptocurrency)
- Pagbabago ng presyo sa loob ng 12 buwan: {{chg1y:qrl}}
- $10 kada araw sa loob ng 3 taon: {{dca:qrl:3}} mula sa {{dcainv:3}} na inilagay ({{dcaroi:qrl:3}})

## Ang kuwento nito hanggang ngayon

Itinatag ang QRL ni Peter Waterland at ibinenta nito ang mga unang token sa isang crowdsale noong 2017. Sa crypto boom noong Enero 2018, umabot ang token sa halos $4, bago pa man umiral ang sarili nitong network; inilunsad ang mainnet noong Hunyo 2018. Pagkatapos noon ay humina ang interes at nawalan ang presyo ng mahigit 95%, at sumayad sa mga $0.04 noong Disyembre 2023. Nagpatuloy ang trabaho sa QRL 2.0: isang pampublikong devnet noong 2022, isang beta testnet noong 2024, Testnet V1 noong unang bahagi ng 2025 at Testnet V2 noong unang bahagi ng 2026, kasabay ng mga third-party audit na sinimulan din sa taong iyon. Noong Disyembre 3, 2026, matapos manawagan ang mga ahensiya ng US na bilisan ang paglipat sa quantum-resistant na encryption, tumalon ang QRL nang halos 40% sa loob ng isang araw.

## Mga alternatibo

Ilang proyekto ang nag-aagawan sa iisang kuwentong "quantum-safe". Gumagamit na ang [Algorand]({lang}/algo/) ng post-quantum na Falcon na pirma para sa mga state proof nito, at inanunsyo ng [Starknet]({lang}/strk/) ang sarili nitong quantum-resistant na blockchain noong Disyembre 2026. Ang pinakamalalaking chain, ang [Bitcoin]({lang}/btc/) at [Ethereum]({lang}/eth/), ay nagsasaliksik ng sarili nilang mga upgrade — kapag nagtagumpay sila, liliit ang halaga ng pagiging nauna ng QRL.

## Pangunahing panganib

- **Malalaking galaw:** dahil maliit ang halaga sa merkado, karaniwan ang galaw na 30–50% sa loob ng ilang araw, kadalasang dahil sa mga headline.
- **Liquidity:** kaunting exchange lang ang may QRL, kaya puwedeng gumalaw ang presyo kapag bumili o nagbenta ng mas malaking halaga.
- **Paghahatid:** wala pang petsa ang mainnet ng QRL 2.0; puwedeng makasira sa tiwala ang mga pagkaantala o mga natuklasan sa audit.
- **Kumpetisyon:** kapag nagdagdag ang bitcoin at Ethereum ng quantum-safe na pirma, hihina ang pangunahing dahilan para humawak ng QRL.
- **Maliit na team at komunidad:** nakasalalay ang development sa limitadong grupo ng tao at pondo.

## Ano ang ibig sabihin nito kung regular kang bumibili

Ang QRL ay isang makitid at mataas ang panganib na taya sa iisang tema ng teknolohiya. Kapag regular kang bumibili ng parehong halaga, naikakalat mo ang presyo ng pagpasok sa paglipas ng panahon, pero hindi ka nito mapoprotektahan kung mabigo ang proyekto o kumupas ang tema. Kung gusto mong magkaroon nito, marami ang naglalagay ng ganitong coin sa napakaliit na bahagi lang ng kanilang crypto portfolio. Hindi garantiya ng kita sa hinaharap ang nakaraang resulta.

*Hindi ito payo sa pamumuhunan.*

## Mga pinagmulan

- [The Quantum Resistant Ledger — opisyal na site at QRL 2.0 (theqrl.org)](https://www.theqrl.org/2/)
- [Celebrating 8 years of QRL — roadmap at estado ng mga audit (theqrl.org, Hunyo 2026)](https://www.theqrl.org/blog/celebrating-8-years/)
- [RFC 8391: XMSS — eXtended Merkle Signature Scheme (IETF)](https://www.rfc-editor.org/rfc/rfc8391)
- [Presyo at kasaysayan ng Quantum Resistant Ledger (CoinGecko)](https://www.coingecko.com/en/coins/quantum-resistant-ledger)
