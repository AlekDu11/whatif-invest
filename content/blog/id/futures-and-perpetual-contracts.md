---
title: "Futures dan kontrak perpetual dijelaskan dengan sederhana"
description: Futures adalah kontrak atas harga, bukan koinnya. Perpetual tidak punya jatuh tempo dan memakai funding rate. Cara kerjanya, contoh, dan 3 kesalahan besar.
date: 2026-12-06T13:55:00Z
category: learn
track: trading
step: 11
assets: btc, eth, hype
stat: $6,4 triliun
stat_label: volume bulanan kontrak perpetual kripto pada Mei 2025, naik dari $35 miliar pada Januari 2018 (CoinDesk Data via FIA)
---
**Apa itu futures dan perpetual?** **Kontrak futures** adalah kesepakatan untuk membeli atau menjual sesuatu pada harga tertentu di tanggal tertentu di masa depan. Yang Anda perdagangkan adalah **kontraknya**, bukan asetnya. **Kontrak perpetual** ("perp") adalah futures ala kripto **tanpa tanggal berakhir**: Anda bisa memegangnya selama yang Anda mau, dan pembayaran rutin kecil bernama **funding rate** menjaga harganya tetap dekat dengan harga riil (spot).

> **Poin penting**
> - Dengan futures dan perp Anda tidak pernah memiliki koin atau barel minyaknya — Anda hanya untung atau rugi dari perubahan harga.
> - Keduanya hampir selalu diperdagangkan dengan [leverage]({lang}/blog/leverage-explained/), jadi gerakan kecil bisa menghapus uang Anda (likuidasi).
> - Perp memungut atau membayar funding setiap beberapa jam; di sisi yang ramai, biaya ini cepat menumpuk.

## Futures dalam satu menit

Futures diciptakan untuk petani dan pabrik. Di musim semi, seorang petani sepakat menjual gandum pada bulan September dengan harga hari ini; sebuah toko roti sepakat membelinya. Keduanya menghilangkan ketidakpastian. Kini trader juga memakai futures untuk bertaruh pada harga minyak, emas, indeks saham, dan Bitcoin.

- Futures punya **tanggal jatuh tempo** (misalnya akhir bulan atau kuartal). Pada hari itu kontrak diselesaikan, biasanya secara tunai.
- Untuk mempertahankan posisi setelah jatuh tempo, Anda harus **"roll"**: menutup kontrak lama dan membuka kontrak berikutnya — dengan biaya setiap kali.
- Anda hanya menyetor **margin** (setoran jaminan), bukan nilai penuh. Dari situlah leverage berasal.

## Perpetual dalam satu menit

Kontrak perpetual pertama kali diluncurkan pada 2016 oleh bursa kripto BitMEX. Regulator derivatif AS, CFTC, menyebutnya bentuk dominan perdagangan derivatif kripto di seluruh dunia.

- **Tanpa jatuh tempo.** Anda memegangnya sampai Anda menutupnya — atau sampai Anda dilikuidasi.
- **Funding rate.** Setiap beberapa jam, trader di satu sisi membayar trader di sisi lain. Jika perp diperdagangkan **di atas** harga spot (terlalu banyak pembeli, "long"), long membayar short. Jika **di bawah**, short membayar long. Ini menarik harga kembali ke spot.
- **Seberapa sering.** Bursa offshore sering membayar funding setiap 8 jam; Hyperliquid setiap jam. Funding dihitung dari **seluruh posisi**, bukan hanya dari margin Anda.
- **24/7.** Perp diperdagangkan sepanjang waktu, termasuk akhir pekan, saat likuiditas bisa tipis.

## Langkah demi langkah: membaca layar perp sebelum menekan apa pun

1. **Langkah 1 — Cari nama kontraknya.** Misalnya "BTC-USDT Perpetual" atau "BTC-PERP". "Perpetual" berarti tanpa jatuh tempo; tanggal (misalnya "BTC 0327") berarti futures bertanggal.
2. **Langkah 2 — Bandingkan dua harga.** "Mark price" (dipakai untuk likuidasi) dan "Index" atau "Spot". Selisih yang besar berarti pasar sedang berat sebelah.
3. **Langkah 3 — Baca baris funding.** Misalnya "Funding 0,01% / 8h, next in 02:14". Positif = long yang membayar. Kalikan dengan ukuran posisi untuk melihat biaya Anda.
4. **Langkah 4 — Atur leverage dan mode margin.** Turunkan leverage ke 1x–2x dan pilih "isolated", agar hanya uang transaksi ini yang berisiko.
5. **Langkah 5 — Cek harga likuidasi** yang tampil di formulir order dan titik keluar Anda (lihat [stop-loss dan take-profit]({lang}/blog/stop-loss-and-take-profit/)). Tentukan ukuran transaksi dengan [aturan 1%]({lang}/blog/position-size-and-the-1-percent-rule/).

## Contoh hitungan

Anda membuka posisi **long** perpetual BTC senilai **$5.000** dengan margin **$1.000** (5x). Funding **+0,01% setiap 8 jam** (angka bulat agar mudah dihitung).

| | Jumlah |
|---|---|
| Funding per pembayaran: $5.000 × 0,01% | $0,50 |
| Per hari (3 pembayaran) | $1,50 |
| Per 30 hari | sekitar $45 = **4,5% dari margin $1.000 Anda** |
| Biaya trading, 0,05% saat membuka + 0,05% saat menutup | $5 |
| Bitcoin −10% | −$500 = **−50% dari margin Anda** |
| Bitcoin sekitar −20% | margin habis — **terlikuidasi** |

Perhatikan: meskipun harga tidak ke mana-mana selama sebulan, Anda sudah rugi sekitar 5% hanya dari funding dan biaya. Saat pasar sangat bersemangat, funding bisa beberapa kali lebih tinggi.

Bitcoin saat ini: {{price:btc}}, {{fromath:btc}} dari rekornya. Apa yang dilakukan trader terbesar di perp? Posisi long dan short paus pada BTC, live: [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Hati-hati**
> - **Melupakan funding.** Memegang perp selama berminggu-minggu bisa lebih mahal daripada biaya trading. Ini seperti sewa yang Anda bayar setiap beberapa jam.
> - **Leverage bawaan yang tinggi.** Banyak aplikasi membuka layar futures di 10x–20x. Turunkan sebelum order pertama.
> - **"Perp sama saja dengan membeli koinnya".** Tidak: Anda tidak memiliki apa pun, bisa dilikuidasi oleh lonjakan singkat, dan tidak bisa menarik koinnya ke [dompet Anda sendiri]({lang}/blog/how-to-withdraw-crypto-to-your-own-wallet/).

## Artinya jika Anda membeli secara rutin

Jika Anda membeli sedikit setiap bulan dan menyimpannya — misalnya [Bitcoin]({lang}/btc/) di pasar spot — Anda tidak butuh futures atau perp. Membeli di spot tidak ada funding, tidak ada jatuh tempo, dan tidak ada likuidasi. Regulator berulang kali memperingatkan bahwa sebagian besar trader ritel yang memakai produk ber-leverage merugi; jika ingin belajar, pakai dana kecil yang terpisah dan 1x.

Lanjut di WhatIfStack: lihat bagaimana trader besar membuka dan menutup posisi perp di [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/), baca [bagian Trading]({lang}/trading/), bandingkan [bursa]({lang}/exchanges/), pantau uang Anda di [portofolio Anda]({lang}/me/), dan temukan semua pelajaran di [halaman Belajar]({lang}/learn/).

## Sumber

- [CFTC: kontrak perpetual aset kripto — ringkasan satu halaman (Office of Customer Education and Outreach)](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [FIA MarketVoice: penjelasan kontrak perpetual futures (24 September 2025)](https://www.fia.org/marketvoice/articles/explainer-perpetual-futures-contracts)
- [Dokumentasi Hyperliquid: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [ESMA: langkah intervensi produk untuk CFD dan opsi biner (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Bukan nasihat investasi.*
