---
title: "Likuidasi: bagaimana terjadinya dan cara menghitung harga likuidasi Anda"
description: Likuidasi terjadi saat bursa menutup trade leverage Anda karena margin hampir habis. Rumusnya, contoh hitungan, dan 3 kesalahan paling mahal.
date: 2026-12-07T14:20:00Z
category: learn
track: trading
step: 13
assets: btc, eth, hype
stat: $19 miliar
stat_label: posisi kripto ber-leverage yang ditutup paksa pada 10–11 Oktober 2025 dari lebih dari 1,6 juta akun — likuidasi terbesar yang pernah tercatat (data CoinGlass via CoinGecko)
---
**Apa itu likuidasi?** Saat Anda trading dengan [leverage]({lang}/blog/leverage-explained/), bursa meminjamkan sebagian besar posisi Anda. Jika harga bergerak melawan Anda dan uang Anda sendiri (**margin**) turun sampai batas minimum yang kecil, bursa menutup posisi Anda secara paksa. Penutupan paksa itulah **likuidasi** — dan uang yang Anda setor untuk trade itu biasanya hilang.

> **Poin penting**
> - Harga likuidasi Anda sudah ditentukan saat trade dibuka — cek sebelum menekan "Buy" atau "Sell".
> - Makin tinggi leverage, makin dekat harganya: di 10x, turun sekitar 9% bisa menghapus posisi long.
> - [Stop-loss]({lang}/blog/stop-loss-and-take-profit/) menutup posisi lebih awal sesuai keputusan Anda; likuidasi menutupnya di saat terburuk.

## Cara kerja likuidasi

Dua istilah yang perlu Anda tahu:

- **Initial margin** (margin awal) — uang yang Anda setor untuk membuka trade. Di 10x, $1,000 membuka posisi $10,000.
- **Maintenance margin** (margin pemeliharaan) — batas minimum kecil yang harus tetap ada selama trade terbuka. Di Hyperliquid besarnya setengah dari margin awal pada leverage maksimum koin itu: 1,25% untuk koin dengan leverage maksimum 40x. Di Binance besarnya berupa tarif yang naik seiring ukuran posisi.

Saat kerugian menggerus margin sampai batas pemeliharaan, bursa turun tangan. Bursa memakai **mark price** (harga wajar yang disusun dari beberapa bursa), bukan harga transaksi terakhir, jadi satu transaksi aneh seharusnya tidak melikuidasi Anda. Binance mengenakan biaya likuidasi atas jumlah yang dilikuidasi; Hyperliquid menyatakan tidak memungut biaya.

## Rumusnya (isolated margin)

Untuk posisi **isolated** (hanya margin trade ini yang dipertaruhkan), harga likuidasi kira-kira:

- **Long:** Harga masuk × (1 − 1/leverage) ÷ (1 − tarif maintenance margin)
- **Short:** Harga masuk × (1 + 1/leverage) ÷ (1 + tarif maintenance margin)

Biaya dan [pembayaran funding]({lang}/blog/funding-rate-explained/) pelan-pelan mendekatkannya ke harga. Pada margin **cross**, bursa memakai seluruh saldo akun Anda sebagai cadangan — harga likuidasinya lebih jauh, tetapi Anda bisa kehilangan seluruh isi akun, bukan hanya margin satu trade.

## Langkah demi langkah: temukan dan lindungi harga likuidasi Anda

1. **Langkah 1 — Pilih isolated margin** di jendela order (tombol "Cross / Isolated" di dekat pengaturan leverage). Sebagai pemula, Anda ingin risiko tiap trade terbatas.
2. **Langkah 2 — Pasang leverage rendah.** Mulai dari 2–3x, bukan angka maksimum di slider.
3. **Langkah 3 — Baca "Est. liquidation price"** (perkiraan harga likuidasi) di jendela order sebelum konfirmasi. Semua bursa besar menampilkannya.
4. **Langkah 4 — Bandingkan dengan naik-turun harga yang biasa.** Jika koin sering bergerak 5% sehari dan likuidasi Anda hanya 4% jauhnya, trade bisa mati di hari yang biasa saja.
5. **Langkah 5 — Pasang stop-loss jauh sebelumnya.** Stop Anda harus terpicu jauh sebelum likuidasi. Tentukan ukuran trade dengan [aturan 1%]({lang}/blog/position-size-and-the-1-percent-rule/).
6. **Langkah 6 — Pantau margin ratio** setelah posisi terbuka. Binance menyarankan menjaganya di bawah 80%; di 100% likuidasi dimulai. Menambah margin menjauhkan harga likuidasi; menambah posisi yang sedang rugi biasanya justru mendekatkannya.

## Contoh hitungan

Angka bulat untuk hitungan. Anda membuka **long** BTC di **$100,000**, isolated, maintenance margin **1.25%**:

| Leverage | Margin Anda untuk posisi $10,000 | Harga likuidasi | Penurunan yang melikuidasi Anda |
|---|---|---|---|
| 2x | $5,000 | $50,633 | −49.4% |
| 5x | $2,000 | $81,013 | −19.0% |
| 10x | $1,000 | $91,139 | −8.9% |
| 20x | $500 | $96,203 | −3.8% |
| 40x | $250 | $98,734 | −1.3% |

Sekarang sejarah nyata: pada **10 Oktober 2025**, Bitcoin jatuh dari puncak $122,574 ke $104,782 keesokan harinya — sekitar 14,5%. Dalam dua hari itu, lebih dari **$19 miliar** posisi ber-leverage dilikuidasi di seluruh pasar, dari lebih dari 1,6 juta akun (data CoinGlass yang dilaporkan CoinGecko). Siapa pun yang long 10x atau lebih di dekat puncak tersapu habis, padahal Bitcoin sendiri masih di atas $100,000.

Bitcoin saat ini: {{price:btc}}. Di mana harga likuidasi para trader besar? Posisi long dan short paus di BTC, langsung: [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Hati-hati**
> - **Memakai cross margin tanpa memahaminya.** Satu trade buruk bisa menguras seluruh saldo akun, bukan hanya margin trade itu.
> - **"Menambah margin untuk menyelamatkannya."** Menambah dana ke trade yang rugi berulang kali mengubah kerugian kecil menjadi besar. Tentukan titik keluar sebelum masuk.
> - **Leverage tinggi di pasar yang bergerak cepat.** Likuidasi berantai (penjualan paksa yang memicu penjualan paksa berikutnya) menggerakkan harga dalam hitungan menit — lebih cepat dari reaksi Anda.

Sebagian besar trader ritel rugi dengan produk ber-leverage: saat regulator Eropa ESMA membatasi CFD pada 2018, ditemukan 74–89% akun CFD ritel merugi. Likuidasi adalah cara banyak kerugian itu terjadi.

## Artinya jika Anda membeli secara rutin

Jika Anda membeli koin atau ETF sedikit demi sedikit tanpa leverage, **tidak ada harga likuidasi**. Turun 30% memang menyakitkan, tetapi tidak ada yang bisa menjual paksa milik Anda — Anda bisa menunggu pemulihan atau terus membeli. Itulah perbedaan praktis terbesar antara berinvestasi dan trading dengan leverage.

Lanjut di WhatIfStack: lihat paus mana yang dekat dengan likuidasi di [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/), baca [bagian Trading]({lang}/trading/), cek [Bitcoin]({lang}/btc/) dan [Ethereum]({lang}/eth/), bandingkan [bursa]({lang}/exchanges/), dan temukan semua pelajaran di [halaman Belajar]({lang}/learn/).

## Sumber

- [Dokumentasi Hyperliquid: Likuidasi](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- [Binance: Protokol likuidasi futures](https://www.binance.com/en-AE/support/faq/360033525271)
- [CoinGecko: Penjelasan crash kripto 10 Oktober](https://www.coingecko.com/learn/october-10-crypto-crash-explained)
- [ESMA: Langkah intervensi produk untuk CFD dan opsi biner (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Bukan nasihat investasi.*
