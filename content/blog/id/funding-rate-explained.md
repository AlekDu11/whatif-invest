---
title: "Funding rate: kenapa Anda membayar atau dibayar saat memegang perpetual"
description: Funding rate adalah pembayaran kecil antara long dan short setiap beberapa jam. Cara kerjanya, tempat melihatnya, contoh hitungan, dan 3 kesalahan paling mahal.
date: 2026-12-07T02:25:00Z
category: learn
track: trading
step: 12
assets: btc, eth, hype
stat: 10,95%
stat_label: per tahun — total funding rate default Binance 0,01% setiap 8 jam jika dibayar di setiap pembayaran selama 365 hari (aturan funding Binance)
---
**Apa itu funding rate?** Ini adalah pembayaran kecil yang dilakukan para trader [kontrak perpetual]({lang}/blog/futures-and-perpetual-contracts/) satu sama lain setiap beberapa jam. Saat **positif**, yang bertaruh harga naik (**long**) membayar yang bertaruh harga turun (**short**); saat **negatif**, short membayar long. Bursa memakainya agar harga perp tetap dekat dengan harga riil (spot).

> **Poin penting**
> - Funding dihitung dari **seluruh posisi**, bukan dari setoran Anda — dengan [leverage]({lang}/blog/leverage-explained/) funding bisa cepat menggerus margin Anda.
> - Anda membayar atau menerimanya hanya jika memegang posisi tepat pada waktu funding.
> - Funding rate yang sangat tinggi berarti satu sisi terlalu ramai — itu peringatan, bukan sinyal untuk trading.

## Kenapa funding ada

Kontrak futures biasa punya tanggal berakhir, jadi harganya harus bertemu harga riil pada hari itu. Perpetual tidak pernah berakhir, jadi butuh "magnet" lain. Magnet itu adalah funding:

- Terlalu banyak pembeli → perp diperdagangkan **di atas** spot → funding jadi positif → long membayar short → memegang long jadi lebih mahal, dan harga tertarik turun.
- Terlalu banyak penjual → perp diperdagangkan **di bawah** spot → funding jadi negatif → short membayar long.

## Cara kerja angkanya

Di Binance futures, funding secara default dibayar setiap **8 jam** (00.00, 08.00, dan 16.00 UTC). Tarifnya punya dua bagian: **bagian bunga** tetap 0,03% per hari (0,01% per 8 jam) dan **premi** — seberapa jauh harga perp dari harga indeks. Saat pasar tenang, tarifnya sering tepat 0,01%. Binance bisa memperpendek intervalnya menjadi 1 jam saat tarif menyentuh batas atasnya. Di Hyperliquid, funding dibayar **setiap jam**.

Rumus yang benar-benar Anda perlukan sederhana:

**Pembayaran funding = ukuran posisi × funding rate**

Bursa tidak mengambil biaya dari funding — uangnya berpindah dari satu kelompok trader ke kelompok lain.

## Langkah demi langkah: mengecek funding sebelum membuka posisi

1. **Langkah 1 — Cari baris funding** di layar perp, dekat harga: misalnya "Funding / Countdown 0.0100% 03:12:45". Hitung mundurnya menunjukkan waktu sampai pembayaran berikutnya.
2. **Langkah 2 — Baca tandanya.** Plus = long yang membayar. Minus = short yang membayar. Jika Anda berencana long dan funding bertanda +, Anda yang membayar.
3. **Langkah 3 — Cek intervalnya.** 8 jam, 4 jam, atau 1 jam? Banyak aplikasi menampilkannya di "Contract details". 0,01% per jam itu delapan kali lebih besar dari 0,01% per 8 jam.
4. **Langkah 4 — Hitung untuk rencana Anda.** Ukuran posisi × tarif × jumlah pembayaran selama Anda memegang posisi. Bandingkan hasilnya dengan margin Anda, bukan dengan posisinya.
5. **Langkah 5 — Lihat riwayatnya.** Kebanyakan bursa menampilkan grafik riwayat funding. Jika funding melonjak jauh di atas normal, pasar terlalu ramai di satu sisi, dan gerakan tajam melawan sisi itu (serta likuidasi) lebih mungkin terjadi.

## Contoh hitungan

Anda membuka **long** BTC perp senilai **$10.000** dengan margin **$1.000** (10x). Angka dibulatkan agar mudah dihitung.

| Funding rate (setiap 8 jam) | Per pembayaran | Per hari (3 pembayaran) | 30 hari | Porsi dari margin $1.000 Anda |
|---|---|---|---|---|
| +0,01% (pasar tenang) | $1 | $3 | $90 | **9%** |
| +0,05% (pasar sedang euforia) | $5 | $15 | $450 | **45%** |
| −0,01% (short membayar) | +$1 untuk Anda | +$3 | +$90 | +9% |

Bahkan di pasar tenang, long 10x yang dipegang sebulan menghabiskan sekitar 9% setoran Anda hanya untuk funding — belum termasuk biaya trading dan sebelum harga bergerak sama sekali. Dalam setahun, 0,01% setiap 8 jam berjumlah 10,95% dari seluruh posisi.

Bitcoin saat ini: {{price:btc}}. Apa yang dilakukan trader terbesar di perp? Posisi long dan short paus di BTC, langsung: [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Hati-hati**
> - **Lupa pengalinya.** 0,01% terdengar kecil, tetapi dikenakan pada seluruh posisi. Dengan leverage 10x, itu 0,1% dari uang Anda setiap pembayaran.
> - **"Memanen" funding negatif tanpa berpikir.** Mengumpulkan funding sebagai short tidak ada artinya jika harga melonjak 10% melawan Anda. Risiko harga jauh lebih besar daripada pembayarannya.
> - **Menganggap funding tinggi sebagai sinyal trading.** Funding menunjukkan keramaian, bukan arah. Pasar yang ramai bisa tetap ramai lebih lama daripada daya tahan margin Anda. Tentukan ukuran setiap trade dengan [aturan 1%]({lang}/blog/position-size-and-the-1-percent-rule/) dan pasang [stop-loss]({lang}/blog/stop-loss-and-take-profit/).

Kebanyakan trader ritel kehilangan uang dengan produk ber-leverage — regulator Eropa ESMA menemukan 74–89% akun CFD ritel merugi saat membatasi produk tersebut pada 2018. Funding adalah satu biaya tambahan di atas itu.

## Artinya jika Anda membeli secara rutin

Jika Anda membeli koin di pasar spot sedikit setiap bulan, Anda tidak pernah membayar funding: tidak ada kontrak, tidak ada jatuh tempo, dan tidak ada likuidasi. Funding hanya menjadi biaya bagi orang yang trading perpetual. Jika ingin memahami suasana pasar, funding tetap berguna untuk dilihat — sekadar sebagai informasi.

Lanjut di WhatIfStack: lihat apakah paus kebanyakan long atau short di [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/), baca [bagian Trading]({lang}/trading/), bandingkan [bursa]({lang}/exchanges/), cek [Bitcoin]({lang}/btc/), dan temukan semua pelajaran di [halaman Belajar]({lang}/learn/).

## Sumber

- [Binance: pengenalan funding rate Binance Futures](https://www.binance.com/en/support/faq/360033525031)
- [Dokumentasi Hyperliquid: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [CFTC: kontrak perpetual aset kripto — ringkasan satu halaman](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [ESMA: langkah intervensi produk untuk CFD dan opsi biner (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Bukan nasihat investasi.*
