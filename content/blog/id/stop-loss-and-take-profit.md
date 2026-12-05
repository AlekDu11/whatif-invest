---
title: "Stop-loss dan take-profit: cara memasangnya, langkah demi langkah"
description: Stop-loss menjual otomatis untuk membatasi rugi, take-profit untuk mengunci untung. Cara memasang keduanya dalam 5 langkah, contoh, dan 3 kesalahan terbesar.
date: 2026-12-05T13:45:00Z
category: learn
track: trading
step: 9
assets: btc, spy
stat: "1 : 2"
stat_label: contoh rasio risiko-imbalan — risiko $20 untuk mengincar $40; Anda boleh salah 2 dari 3 transaksi dan tetap impas (sebelum biaya)
---
**Apa itu stop-loss dan take-profit?** **Stop-loss** adalah order yang menjual otomatis jika harga turun ke level pilihan Anda, sehingga transaksi buruk hanya merugikan sebesar yang Anda rencanakan. **Take-profit** adalah order yang menjual otomatis saat harga naik ke target Anda, sehingga untung terkunci tanpa Anda harus menatap layar. Pasang keduanya **saat Anda membuka transaksi**, bukan nanti.

> **Poin penting**
> - Taruh stop di titik di mana ide Anda jelas salah (misalnya sedikit di bawah level support), bukan di angka bulat sembarangan atau di jumlah yang "terasa sakit".
> - Stop-loss menjamin **penjualan**, bukan **harga**: saat harga melompat (gap) atau anjlok, order bisa terisi jauh di bawah level Anda.
> - Bandingkan jarak ke take-profit dengan jarak ke stop. Pada 1 : 2, Anda mempertaruhkan $1 untuk mengincar $2.

Pertama, jujur saja: kebanyakan orang yang trading kehilangan uang. Regulator Eropa ESMA mendapati 74–89% akun ritel yang trading CFD (taruhan harga dengan leverage) merugi. Stop dan target tidak membuat Anda untung — keduanya menjaga kerugian tetap kecil dan keputusan tetap terencana.

## Idenya dalam satu menit

Saat Anda membeli, ada tiga harga yang penting:

- **Harga masuk** — tempat Anda membeli.
- **Stop-loss** — di bawah harga masuk. "Kalau harga sampai sini, ide saya salah; jual."
- **Take-profit** — di atas harga masuk. "Kalau harga sampai sini, saya puas; jual."

Situs investor regulator AS menjelaskan bahwa stop order berubah menjadi **market order** begitu harga stop tercapai — ia menjual di harga berikutnya yang tersedia. **Stop-limit** order malah berubah menjadi limit order: tidak pernah menjual di bawah limit Anda, tetapi saat harga jatuh cepat bisa saja tidak terjual sama sekali. **Trailing stop** ikut naik saat harga naik (misalnya selalu 10% di bawah harga tertinggi) dan tidak pernah turun.

**Rasio risiko-imbalan** membandingkan kedua jarak itu. Stop berjarak $2 dan target berjarak $4 = 1 : 2.

## Langkah demi langkah: pasang stop-loss dan take-profit

1. **Langkah 1 — Putuskan sebelum membeli.** Tulis harga masuk, stop dan target. Jika Anda tidak bisa menyebut di mana Anda salah, jangan buka transaksi.
2. **Langkah 2 — Taruh stop di level yang logis:** sedikit di bawah titik terendah terakhir atau [level support]({lang}/blog/support-and-resistance/) tempat harga pernah memantul. Beri sedikit jarak supaya goyangan biasa tidak menyentuhnya.
3. **Langkah 3 — Hitung ukuran posisi dari stop.** Pakai [aturan 1%]({lang}/blog/position-size-and-the-1-percent-rule/): uang yang rela Anda hilangkan ÷ jarak ke stop = berapa yang dibeli.
4. **Langkah 4 — Tentukan target.** Pilih level setidaknya dua kali lebih jauh dari stop (1 : 2), idealnya dekat level resistance tempat penjual pernah muncul. Jika resistance terdekat lebih dekat dari itu, transaksinya mungkin memang tidak sepadan.
5. **Langkah 5 — Masukkan kedua order di aplikasi.** Di kebanyakan bursa dan broker, buka formulir order dan cari "TP/SL", "Stop-loss / Take-profit" atau "bracket order"; isi harga pemicunya, lalu cek daftar order terbuka untuk memastikan keduanya benar-benar ada. Di Hyperliquid, misalnya, TP/SL terpicu oleh **mark price** (harga acuan yang wajar), dan TP/SL bertipe market menerima slippage hingga 10%, menurut dokumentasinya.

## Contoh dengan angka

Anda punya akun trading $2.000 dan mempertaruhkan 1% = **$20** per transaksi. Sebuah koin diperdagangkan di **$50**; harganya dua kali memantul di dekat $47.

| | Harga | Jarak | Hasil untuk 5 koin |
|---|---|---|---|
| Harga masuk | $50 | — | $250 dipakai |
| Stop-loss | $46 | $4 di bawah | **−$20** (1% akun) |
| Take-profit | $58 | $8 di atas | **+$40** (2% akun) |

Risiko $4, imbalan $8 → **1 : 2**. Sekarang hitungan yang membuat ini berguna: dengan 1 : 2 Anda rugi $20 saat salah dan untung $40 saat benar. Dari 3 transaksi, 2 rugi (−$40) dan 1 untung (+$40) = impas sebelum biaya. Anda tidak harus sering benar — tetapi biaya dan slippage (mendapat harga lebih buruk dari rencana) mendorong titik impas lebih tinggi.

Dan peringatannya dalam angka: jika kabar buruk datang semalam dan koin dibuka di **$42**, stop biasa di $46 akan menjual di sekitar $42. Kerugian Anda jadi 5 × $8 = $40, dua kali rencana. Karena itulah ukuran posisi dijaga kecil dan leverage dihindari selama belajar.

Sebagai perbandingan, Bitcoin saat ini: {{price:btc}}, {{fromath:btc}} dari rekornya — gerakan sebesar itulah alasan stop harus dipasang sebelumnya, bukan sesudahnya.

> **⚠️ Hati-hati**
> - **Menurunkan stop** saat harga mendekat ("nanti juga memantul"). Ini mengubah rugi terencana 1% menjadi 5% atau lebih. Stop hanya boleh digeser **naik** (ke arah untung), tidak pernah turun.
> - **Stop terlalu sempit.** Stop berjarak 0,5% pada koin yang bergerak 5% sehari akan tersentuh oleh gerakan biasa. Lihat seberapa besar harga biasanya bergerak sebelum memilih.
> - **Tanpa stop saat pakai leverage.** Dengan uang pinjaman, bursa bisa menutup (melikuidasi) posisi Anda sebelum Anda sempat bereaksi. Lihat bagaimana itu terjadi pada trader sungguhan di [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/).

## Artinya jika Anda membeli secara rutin

Jika Anda membeli sedikit setiap bulan dan menyimpannya bertahun-tahun — [reksa dana S&P 500]({lang}/spy/) yang luas atau [Bitcoin]({lang}/btc/) — biasanya Anda **tidak** butuh stop-loss: stop akan menjual Anda keluar dari rencana jangka panjang di setiap penurunan biasa. Stop dan target adalah alat untuk "kantong" uang kecil yang terpisah, khusus untuk transaksi jangka pendek. Jaga kedua kantong itu tetap terpisah.

Lanjut di WhatIfStack: lihat bagaimana posisi trader besar ditutup di [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/), baca [bagian Trading]({lang}/trading/), pantau posisi Anda di [portofolio]({lang}/me/), dan temukan semua pelajaran di [halaman Belajar]({lang}/learn/).

## Sumber

- [Investor.gov (SEC): Investor bulletin — stop, stop-limit and trailing stop orders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [ESMA: langkah intervensi produk untuk CFD dan opsi biner (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Hyperliquid Docs: order take profit dan stop loss (TP/SL)](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/take-profit-and-stop-loss-orders-tp-sl)
- [FINRA: Frequent intraday trading — understanding the basics](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Bukan nasihat investasi.*
