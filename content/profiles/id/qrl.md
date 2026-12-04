---
title: Quantum Resistant Ledger (QRL) dijelaskan sederhana: tanda tangan berbasis hash sejak 2018, pasokan maksimum 105 juta
description: QRL dengan bahasa sederhana: cara kerja tanda tangan tahan kuantum, fungsi koinnya, peralihan ke proof of stake QRL 2.0, kisahnya, pesaing dan risiko utama.
date: 2026-12-04
kind: analysis
---
**Quantum Resistant Ledger (QRL)** adalah blockchain yang sejak hari pertama dirancang untuk tahan terhadap serangan komputer kuantum di masa depan. Jaringan utamanya aktif pada Juni 2018, bertahun-tahun sebelum "pascakuantum" menjadi kata populer, dan total nilai pasar koinnya kini {{mcap:qrl}} ({{rank:qrl}} di antara mata uang kripto). Orang memantaunya sebagai taruhan bahwa suatu hari komputer kuantum akan membobol kriptografi yang melindungi bitcoin dan sebagian besar koin lain.

> **Poin penting**
> - QRL menandatangani setiap transaksi dengan XMSS, skema berbasis hash yang distandardisasi IETF (RFC 8391), bukan tanda tangan kurva eliptik seperti yang dipakai bitcoin dan Ethereum.
> - Tidak akan pernah ada lebih dari 105 juta QRL; koin baru dilepas perlahan selama sekitar dua abad.
> - QRL 2.0 ("Project Zond") memindahkan jaringan ke proof of stake dengan kontrak pintar; testnet keduanya aktif pada awal 2026, dan mainnet menunggu audit keamanan.
> - Rekor tertingginya {{ath:qrl}} ({{athd:qrl}}); kini harganya {{fromath:qrl}} dari rekor itu — koin kecil yang bergerak liar setiap ada berita soal kuantum.

## Cara kerjanya

Sebagian besar blockchain membuktikan kepemilikan koin dengan tanda tangan kurva eliptik. Komputer kuantum yang cukup besar dengan algoritma Shor secara teori bisa menghitung kunci privat dari kunci publik lalu mencuri koinnya. QRL menghindari hal ini dengan XMSS, tanda tangan yang dibangun hanya dari fungsi hash, yang sejauh ini tidak diketahui bisa dibobol komputer kuantum. Konsekuensinya: setiap alamat XMSS hanya bisa menandatangani transaksi dalam jumlah terbatas, dan ukuran tanda tangannya jauh lebih besar. Jaringan QRL saat ini (versi 1) diamankan dengan proof of work yang bisa ditambang memakai prosesor komputer biasa. QRL 2.0 menggantinya dengan proof of stake, menandatangani blok dengan ML-DSA-87 (algoritma standar NIST yang dulu bernama Dilithium) dan menambahkan mesin virtual hasil fork dari mesin virtual Ethereum, sehingga pengembang bisa menjalankan kontrak pintar dengan alat yang sudah mereka kenal.

## Kegunaan koinnya

QRL dipakai untuk membayar biaya transaksi, memberi imbalan kepada penambang yang mengamankan jaringan saat ini, dan setelah QRL 2.0 akan di-stake oleh validator. Nilainya bertumpu pada satu gagasan: jika ancaman kuantum menjadi nyata, blockchain yang sudah tahan kuantum bisa menarik dana dan aplikasi yang meninggalkan blockchain lama. Gagasan itu mendapat dukungan dari luar ketika peneliti Google menyebut QRL sebagai blockchain yang sudah aman pascakuantum dalam sebuah makalah pada Maret 2026.

## Angka saat ini

- Harga hari ini: {{price:qrl}}
- Rekor tertinggi: {{ath:qrl}} ({{athd:qrl}}), {{fromath:qrl}} dari rekor itu
- Nilai pasar: {{mcap:qrl}} ({{rank:qrl}} di antara mata uang kripto)
- Perubahan harga dalam 12 bulan: {{chg1y:qrl}}
- $10 per hari selama 3 tahun: {{dca:qrl:3}} dari {{dcainv:3}} yang diinvestasikan ({{dcaroi:qrl:3}})

## Kisahnya sejauh ini

QRL didirikan oleh Peter Waterland dan menjual token pertamanya lewat crowdsale pada 2017. Saat demam kripto Januari 2018, harga tokennya mencapai hampir $4, bahkan sebelum jaringannya sendiri ada; mainnet baru diluncurkan pada Juni 2018. Setelah itu minat memudar dan harganya anjlok lebih dari 95%, menyentuh sekitar $0,04 pada Desember 2023. Pengembangan QRL 2.0 terus berjalan: devnet publik pada 2022, testnet beta pada 2024, Testnet V1 pada awal 2025 dan Testnet V2 pada awal 2026, dengan audit pihak ketiga yang dimulai pada tahun yang sama. Pada 3 Desember 2026, setelah lembaga-lembaga pemerintah AS mendesak percepatan peralihan ke enkripsi tahan kuantum, harga QRL melonjak hampir 40% dalam sehari.

## Alternatif

Beberapa proyek bersaing memperebutkan narasi "aman dari kuantum" yang sama. [Algorand]({lang}/algo/) sudah memakai tanda tangan pascakuantum Falcon untuk state proof-nya, dan [Starknet]({lang}/strk/) mengumumkan blockchain tahan kuantum miliknya sendiri pada Desember 2026. Blockchain terbesar, [Bitcoin]({lang}/btc/) dan [Ethereum]({lang}/eth/), sedang meneliti peningkatan mereka sendiri — jika berhasil, keunggulan awal QRL jadi kurang berarti.

## Risiko utama

- **Fluktuasi besar:** nilai pasar yang kecil membuat pergerakan 30–50% dalam beberapa hari, sering kali dipicu berita utama.
- **Likuiditas:** QRL hanya diperdagangkan di sedikit bursa, jadi membeli atau menjual dalam jumlah besar bisa menggerakkan harga.
- **Realisasi:** QRL 2.0 belum punya tanggal mainnet; penundaan atau temuan audit bisa menggerus kepercayaan.
- **Persaingan:** jika bitcoin dan Ethereum menambahkan tanda tangan tahan kuantum, alasan utama memiliki QRL melemah.
- **Tim dan komunitas kecil:** pengembangan bergantung pada sekelompok kecil orang dan dana yang terbatas.

## Artinya jika Anda membeli secara rutin

QRL adalah taruhan sempit berisiko tinggi pada satu tema teknologi. Membeli dengan jumlah tetap secara rutin menyebar harga masuk Anda dari waktu ke waktu, tetapi tidak bisa melindungi Anda jika proyeknya gagal atau temanya meredup. Jika ingin punya eksposur, banyak orang membatasi koin seperti ini pada porsi yang sangat kecil dari portofolio kripto mereka. Kinerja masa lalu tidak menjamin hasil di masa depan.

*Bukan nasihat investasi.*

## Sumber

- [The Quantum Resistant Ledger — situs resmi dan QRL 2.0 (theqrl.org)](https://www.theqrl.org/2/)
- [Celebrating 8 years of QRL — peta jalan dan status audit (theqrl.org, Juni 2026)](https://www.theqrl.org/blog/celebrating-8-years/)
- [RFC 8391: XMSS — eXtended Merkle Signature Scheme (IETF)](https://www.rfc-editor.org/rfc/rfc8391)
- [Harga dan riwayat Quantum Resistant Ledger (CoinGecko)](https://www.coingecko.com/en/coins/quantum-resistant-ledger)
