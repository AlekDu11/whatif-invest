---
title: "Moving average (MA 50 dan MA 200) dijelaskan tanpa istilah rumit"
description: Moving average = rata-rata harga N hari terakhir dalam bentuk garis. Cara memasang MA 50/200 dalam 4 langkah, golden dan death cross, contoh nyata, 3 kesalahan.
date: 2026-12-04T03:50:00Z
category: learn
track: trading
step: 6
assets: btc, spy
stat: 14 April 2025
stat_label: "death cross" S&P 500 — akhir Juni 2025 indeks kembali ke rekor
---
**Apa itu moving average?** Ini rata-rata harga penutupan N hari terakhir (misalnya 50 atau 200), dihitung ulang setiap hari dan digambar sebagai garis halus di atas grafik. Garis ini menyembunyikan gerakan kecil harian agar Anda bisa melihat arah tren — tapi karena dibuat dari harga masa lalu, ia selalu bereaksi terlambat.

> **Poin penting**
> - **MA 50** = rata-rata 50 penutupan harian terakhir (tren pendek). **MA 200** = rata-rata 200 terakhir (tren panjang).
> - Harga **di atas** MA 200 yang naik biasanya disebut tren naik; harga **di bawah** MA 200 yang turun, tren turun.
> - **Golden cross** (MA 50 memotong ke atas MA 200) dan **death cross** (memotong ke bawah) adalah sinyal terkenal — tapi datang terlambat dan sering gagal. Itu bukan perintah beli atau jual.

## Cara kerjanya dalam satu menit

Ambil 5 harga penutupan terakhir: 10, 11, 12, 11, 13. Jumlahkan (57) lalu bagi 5: rata-rata 5 hari adalah 11,4. Besok, buang harga tertua, tambahkan yang terbaru dan hitung lagi — rata-ratanya "bergerak". Gambar satu titik per hari dan jadilah sebuah garis.

Itu **simple moving average (SMA)**. Ada juga **exponential moving average (EMA)** yang memberi bobot lebih pada hari-hari terbaru, sehingga berbelok sedikit lebih cepat. Fidelity menjelaskan keduanya dan mencatat bahwa MA 50 lebih dekat mengikuti gerakan terbaru, sementara MA 200 menghaluskan tren jangka panjang.

## Langkah demi langkah: pasang MA 50 dan MA 200 di grafik

1. **Langkah 1 — Buka grafik,** misalnya [Bitcoin]({lang}/btc/) atau dana S&P 500 [SPY]({lang}/spy/), dan pilih timeframe **harian** ("1D").
2. **Langkah 2 — Tekan "Indicators"** di bagian atas grafik TradingView, ketik "Moving Average" dan pilih "Moving Average" (simple). Lakukan dua kali.
3. **Langkah 3 — Atur panjangnya.** Klik ikon roda gigi di samping nama setiap garis: atur satu ke **50** dan yang lain ke **200**. Beri warna berbeda.
4. **Langkah 4 — Baca tiga hal:**
   - Apakah harga **di atas atau di bawah** MA 200?
   - Apakah MA 200 **mengarah naik, datar atau turun**?
   - Bagaimana **posisi kedua garis**? MA 50 di atas MA 200 biasanya berarti tren terbaru lebih kuat dari tren panjang.
5. **Langkah 5 — Anggap garis sebagai zona, bukan tembok.** Harga sering berhenti di dekat moving average besar (bisa berfungsi seperti [support atau resistance]({lang}/blog/support-and-resistance/)), tapi juga sering menembusnya begitu saja.

## Contoh nyata: S&P 500 pada 2025

Awal April 2025 saham AS jatuh tajam setelah pengumuman tarif baru. Pada **14 April 2025** MA 50 S&P 500 memotong ke bawah MA 200 — sebuah "death cross". Siapa pun yang menjual karena sinyal itu menjual setelah sebagian besar penurunan sudah terjadi: akhir Juni 2025 indeks kembali ke rekor tertinggi, dengan MA 50 hampir memotong kembali ke atas MA 200.

Sejarah menunjukkan dua sisi. Death cross juga muncul sebelum pasar bearish 2000 dan 2007–2008, dan pada Maret 2022 butuh sekitar 11 bulan untuk berubah lagi menjadi golden cross. Satu persilangan memberi tahu apa yang *sudah* terjadi pada tren, bukan apa yang *akan* terjadi.

Harga Bitcoin sekarang: {{price:btc}}. Pasang dua garis itu di grafiknya dan lihat posisinya hari ini.

Apa yang sedang dilakukan trader terbesar di BTC? Posisi long dan short para whale, live: [pelacak whale Hyperliquid]({lang}/trading/hyperliquid/).

{{whales:BTC}}

> **⚠️ Hati-hati**
> - **Trading di setiap persilangan.** Di pasar sideways harga memotong rata-rata berulang kali, setiap kali rugi kecil ditambah biaya. Moving average bekerja paling baik saat tren jelas; di pasar berombak ia memberi banyak sinyal palsu.
> - **Lupa bahwa ia terlambat.** Garis 200 hari bereaksi terhadap hal yang terjadi berbulan-bulan lalu. Saat garis berbelok, sebagian besar pergerakan sering sudah selesai.
> - **Memakai leverage karena "trennya naik".** Uang pinjaman mengubah koreksi biasa ke garis rata-rata menjadi likuidasi. Regulator Eropa ESMA menemukan 74–89% akun CFD ritel merugi — kebanyakan memakai leverage.

## Artinya jika Anda membeli secara rutin

Jika Anda berinvestasi jumlah tetap setiap bulan, Anda sama sekali tidak butuh persilangan. MA 200 tetap bisa jadi patokan tenang: harga jauh di atasnya berarti Anda membeli setelah kenaikan kuat, harga di bawahnya berarti Anda membeli di masa lemah — yang bagi pembeli rutin jangka panjang hanya berarti lebih banyak unit untuk uang yang sama. Tetap pada rencana.

Selanjutnya di WhatIfStack: jelajahi [hub trading]({lang}/trading/), pantau posisi live di [pelacak whale Hyperliquid]({lang}/trading/hyperliquid/), tambahkan aset ke [watchlist]({lang}/me/) dan temukan semua pelajaran di [halaman Belajar]({lang}/learn/).

## Sumber

- [Fidelity: How to use moving averages](https://www.fidelity.com/viewpoints/active-investor/moving-averages)
- [Nasdaq / MarketBeat: S&P 500 and Nasdaq-100 flashed death crosses (April 2025)](https://www.nasdaq.com/articles/sp-500-and-nasdaq-100-flashed-death-crosses-should-you-worry)
- [ESMA: product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Bukan nasihat investasi.*
