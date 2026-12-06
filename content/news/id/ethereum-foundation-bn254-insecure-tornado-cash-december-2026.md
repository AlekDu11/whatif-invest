---
title: Apakah Ethereum aman? Foundation: BN254 tidak aman, tarik dana dari Tornado Cash
description: Apakah Ethereum aman? Pada 6 Desember Ethereum Foundation menyebut kurva BN254 tidak aman dan meminta pengguna Tornado Cash menarik dana; dompet ETH aman.
date: 2026-12-06 18:30
tags: ethereum, hacks, defi
assets: eth, torn
---
Ethereum sendiri aman, kata Ethereum Foundation — tetapi satu bagian kriptografi yang dipakai banyak aplikasi di atasnya tidak. Pada Minggu, 6 Desember, peneliti Foundation Justin Drake dan Antonio Sanso menyatakan kurva eliptik BN254 «kini harus dianggap tidak aman», bahkan terhadap komputer biasa, dan meminta pengguna Tornado Cash menarik deposit mereka dengan tenang dalam beberapa minggu ke depan.

## Apa yang terjadi

- **14:12 UTC.** Foundation menerbitkan peringatan keamanan: BN254 (disebut juga alt_bn128), yang dipakai untuk memeriksa bukti zero-knowledge, tidak bisa dipercaya lagi. Belum ada laporan serangan atau dana yang dicuri.
- **Siapa yang terdampak.** Tornado Cash, yang kontraknya tidak bisa diubah, ditambah aplikasi privasi RAILGUN (sekitar $100 juta) dan Privacy Pools. Rollup dan bridge yang memakai bukti BN254 diminta memeriksa ulang pengamannya; Drake mengatakan tidak ada yang ia tinjau yang hanya mengandalkan BN254.
- **Siapa yang tidak.** Rantai utama Ethereum, ETH dan token di dompet biasa, serta sebagian besar aplikasi — tidak perlu melakukan apa pun.
- **Dana bergerak.** Empat pool ETH Tornado Cash menampung sekitar 306.500 ETH (kira-kira $444 juta) sekitar pukul 17:00 UTC; sekitar 5.150 ETH keluar dari dua pool terbesar dalam tiga jam pertama, menurut The Block.

## Apakah ETH saya aman — dan kenapa sekarang?

Jika Anda menyimpan ETH di exchange atau di dompet biasa, menurut Foundation tidak ada yang berubah bagi Anda. Risikonya ada di aplikasi tempat satu bukti palsu bisa membuat penyerang menarik uang yang bukan miliknya. Peringatan ini datang sehari setelah OpenAI dan Anthropic menyatakan bahwa model AI yang belum dirilis menemukan kelemahan lama pada sebagian enkripsi; tidak disebutkan siapa yang menemukan celah BN254, tetapi Drake memperkirakan model AI publik akan mencapai hasil yang sama dalam hitungan bulan. Waspadai situs «Tornado Cash» palsu dan «jasa pemulihan» — jangan pernah membagikan deposit note Anda.

Ether ikut memantul bersama pasar pada hari Minggu: sekitar $1.450 pada pukul 17:00 UTC, kira-kira 10% di atas sehari sebelumnya. Kini harganya {{price:eth}} ({{chg1y:eth}} dalam 12 bulan), jauh di bawah rekornya {{ath:eth}} ({{athd:eth}}) — lihat [halaman jarak dari ATH]({lang}/ath/). Latar belakang: [kenapa bitcoin anjlok]({lang}/news/why-is-bitcoin-crashing-today-quantum-december-2026/).

{{whales:ETH}}

Apa yang dilakukan trader terbesar? Posisi long dan short paus di ETH, langsung: [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/).

## Artinya jika Anda membeli rutin

$10 sehari di ether selama 5 tahun terakhir — total {{dcainv:5}} — kini bernilai {{dca:eth:5}} ({{dcaroi:eth:5}}); rencana yang sama di bitcoin: {{dca:btc:5}} ({{dcaroi:btc:5}}). Itu sejarah, bukan prediksi — bandingkan di [kalkulator DCA]({lang}/compare/).

## Sumber

- [Ethereum Foundation Blog — A security warning about the BN254 curve](https://blog.ethereum.org/2026/12/06/bn254-security-warning)
- [The Block — Ethereum Foundation says widely used cryptography is weak, urges Tornado Cash users to withdraw funds](https://www.theblock.co/news/ecosystems/2026-12-06-ethereum-foundation-says-widely-used-cryptography-is-weak-urges-tornado-cash-users-to-withdraw-funds-450811)
- [crypto.news — Ethereum Foundation declares BN254 insecure](https://crypto.news/ethereum-foundation-bn254-security-warning-tornado/)

*Bukan saran investasi.*
