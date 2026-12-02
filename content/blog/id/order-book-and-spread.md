---
title: "Order book dan spread: cara membacanya, langkah demi langkah"
description: Arti daftar hijau dan merah di layar trading, bagaimana spread dan order book yang tipis membuat Anda rugi, dengan contoh hitungan dan 3 kesalahan.
date: 2026-12-02T15:25:00Z
category: learn
track: trading
step: 3
assets: btc, aapl
stat: 5%
stat_label: hilang seketika saat beli-jual kembali $100 jika spread koin kecil 0,095 / 0,100
---
**Apa itu order book?** Order book adalah daftar langsung semua orang yang menunggu untuk membeli (bid, biasanya hijau) dan semua yang menunggu untuk menjual (ask, biasanya merah) di setiap harga. **Spread** adalah selisih antara bid terbaik dan ask terbaik — biaya tersembunyi yang Anda bayar setiap kali membeli atau menjual pada harga pasar.

> **Poin penting**
> - Ask terbaik adalah harga termurah untuk membeli saat ini; bid terbaik adalah harga tertinggi untuk menjual saat ini.
> - Spread adalah biaya: pada koin atau saham besar nilainya sangat kecil, pada koin kecil bisa 5% atau lebih.
> - Market order yang besar "memakan" beberapa level harga di order book, sehingga harga rata-ratanya lebih buruk daripada harga di layar (slippage).

## Layarnya, dengan bahasa sederhana

Buka layar trading di bursa atau broker mana pun, Anda akan melihat dua kolom angka:

- **Ask (merah, atas):** harga dan jumlah dari penjual. Yang terendah adalah **ask terbaik**.
- **Bid (hijau, bawah):** harga dan jumlah dari pembeli. Yang tertinggi adalah **bid terbaik**.
- **Garis tengah:** harga transaksi terakhir — yang ditampilkan kebanyakan aplikasi sebagai "harga".
- **Kedalaman (depth)** — berapa banyak yang menunggu di tiap level: batang panjang berarti banyak order, batang pendek berarti sedikit. Banyak aplikasi juga menggambar **grafik kedalaman** — dua "bukit" dengan celah di antaranya, yaitu spread.

Setiap **limit order** (lihat pelajaran sebelumnya tentang jenis order) menunggu di daftar ini sampai ada yang menerimanya. **Market order** mengambil order terbaik yang sudah menunggu.

## Contoh hitungan (angka ilustrasi)

Bayangkan order book sebuah koin seperti ini:

| Sisi | Harga | Jumlah |
|---|---|---|
| Ask | $100.050 | 0,5 |
| Ask | $100.010 | 0,2 |
| Ask (terbaik) | $100.000 | 0,1 |
| Bid (terbaik) | $99.990 | 0,3 |
| Bid | $99.950 | 0,6 |

- **Spread:** $100.000 − $99.990 = **$10**, sekitar 0,01%. Itu pasar yang dalam dan likuid.
- **Anda menekan Market buy 0,5.** Order mengambil 0,1 di $100.000 ($10.000), 0,2 di $100.010 ($20.002) dan sisa 0,2 di $100.050 ($20.010). Total **$50.012**, rata-rata **$100.024** — $24 di atas "harga" yang Anda lihat, belum termasuk biaya. Itulah **slippage**.
- **Kalau koinnya kecil:** bid terbaik $0,095, ask terbaik $0,100. Beli $100 → 1.000 token. Langsung jual lagi → $95. Anda kehilangan **5%** hanya karena spread, padahal harganya tidak bergerak.

Untuk aset nyata, selalu lihat order book langsung: Bitcoin saat ini diperdagangkan di {{price:btc}}, dan di bursa besar spread-nya biasanya hanya sepersekian persen yang sangat kecil; saham besar seperti [Apple]({lang}/aapl/) pada jam bursa normal juga mirip. Koin kecil dan perusahaan kecil bisa sangat berbeda.

## Langkah demi langkah: baca order book sebelum trading

1. **Langkah 1 — Buka layar trading** dan cari tab "Order book" (di ponsel sering tersembunyi di balik ikon kecil "Book" atau ikon daftar).
2. **Langkah 2 — Temukan bid terbaik dan ask terbaik** — dua angka yang paling dekat dengan garis tengah.
3. **Langkah 3 — Hitung spread dalam %:** (ask − bid) ÷ ask × 100. Di bawah 0,1% wajar untuk pemula; di atas 1% mahal; di atas 3% — pikir dua kali.
4. **Langkah 4 — Periksa kedalaman** di sisi yang akan Anda ambil: jika membeli, jumlahkan amount di sisi ask sampai menutupi order Anda. Jika order Anda butuh banyak level, harga rata-ratanya makin buruk.
5. **Langkah 5 — Pakai limit order** di order book yang tipis: pasang harga di ask terbaik atau sedikit di atasnya, supaya Anda tidak pernah membayar lebih dari rencana.
6. **Langkah 6 — Periksa lagi saat jam ramai dan sepi.** Spread melebar di malam hari, di akhir pekan untuk sebagian pasar, di luar jam bursa saham, dan saat ada berita besar.

> **⚠️ Hati-hati**
> - **Market order di koin kecil.** Order book tipis ditambah spread lebar bisa membuat Anda rugi 5–20% dalam satu klik. Gunakan limit order.
> - **Percaya pada "tembok".** Order raksasa di order book bisa dibatalkan dalam sedetik (ada trader yang memasang tembok palsu, disebut spoofing, yang ilegal di pasar teregulasi). Order book menunjukkan niat, bukan janji.
> - **Lupa memasukkan spread dalam hitungan.** Biaya + spread + slippage dibayar di setiap beli dan setiap jual. Trading yang sering melipatgandakannya — salah satu alasan regulator seperti ESMA menemukan bahwa sebagian besar akun ritel yang trading CFD dengan leverage merugi.

## Artinya jika Anda membeli secara rutin

Jika Anda membeli sedikit setiap bulan lalu menyimpannya, spread pada aset besar hanyalah biaya kecil sekali bayar — jauh lebih kecil dibanding orang yang keluar-masuk setiap hari. Pilih aset yang likuid, hindari market order di pasar tipis, dan spread hampir tidak berpengaruh. Misalnya, $10 sehari ke Bitcoin selama 3 tahun sekarang bernilai {{dca:btc:3}} dari modal {{dcainv:3}} — hasil masa lalu, bukan ramalan.

Selanjutnya di WhatIfStack: lihat posisi trader terbesar di [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/), jelajahi [hub trading]({lang}/trading/), bandingkan [bursa]({lang}/exchanges/) berdasarkan biaya dan volume, dan temukan semua pelajaran di [halaman Belajar]({lang}/learn/).

## Sumber

- [Investor.gov (SEC): Bid-ask spread](https://www.investor.gov/introduction-investing/investing-basics/glossary/bid-ask-spread)
- [Binance Support: Memahami order book dan kedalaman pasar](https://www.binance.com/en/support/faq/detail/da311403b10347f09ff783a2525c8aa6)
- [Coinbase Learn: Apa itu order book?](https://www.coinbase.com/learn/advanced-trading/what-is-an-order-book)
- [ESMA: Kesepakatan melarang opsi biner dan membatasi CFD (2018)](https://www.esma.europa.eu/node/84933)

*Bukan saran investasi.*
