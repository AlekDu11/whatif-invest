---
title: "Leverage dalam trading: apa itu dan mengapa kebanyakan orang rugi karenanya"
description: Leverage berarti trading dengan uang pinjaman — 10x mengubah gerak 5% jadi 50% uang Anda. Cara kerjanya, contoh, data rugi dari regulator, dan 3 kesalahan.
date: 2026-12-06T13:45:00Z
category: learn
track: trading
step: 10
assets: btc, eth, spy
stat: 74–89%
stat_label: akun CFD ritel yang rugi dalam data yang ditinjau ESMA sebelum membatasi leverage pada 2018
---
**Apa itu leverage?** Leverage berarti trading dengan **uang pinjaman** di atas uang Anda sendiri. Dengan leverage 10x, uang Anda $100 mengendalikan posisi $1.000. Setiap gerakan harga lalu memukul **uang Anda** 10 kali lebih keras — baik untung maupun rugi. Jika kerugian menghabiskan setoran Anda, bursa menutup transaksi secara otomatis (**likuidasi**) dan uangnya hilang.

> **Poin penting**
> - Leverage melipatgandakan hasil, bukan kemampuan Anda: pada 10x, gerakan 5% yang berlawanan menghabiskan 50% uang Anda, dan gerakan ~10% bisa menghapus semuanya.
> - Regulator menemukan bahwa sebagian besar trader biasa yang memakai produk ber-leverage merugi; karena itu Eropa membatasi leverage ritel menjadi 2:1 untuk CFD kripto.
> - Biaya dan funding dihitung dari **seluruh** posisi, bukan dari uang Anda sendiri — jadi ikut membesar bersama leverage.

## Idenya dalam satu menit

Uang Anda sendiri dalam transaksi ber-leverage disebut **margin** (setoran yang menjamin pinjaman). Bursa atau broker meminjamkan sisanya. "10x" atau "10:1" berarti posisinya 10 kali margin Anda.

- Posisi **+10%** pada 10x → margin Anda **+100%**.
- Posisi **−10%** pada 10x → margin Anda **−100%** — terlikuidasi, biasanya bahkan sedikit lebih awal, karena bursa menyimpan sedikit cadangan pengaman.

Leverage muncul dengan berbagai nama: **margin trading** (meminjam dari broker untuk membeli lebih banyak saham), **futures dan kontrak perpetual** di bursa kripto, serta **CFD** (contract for difference — taruhan pada harga, dijual oleh broker). Di AS, broker biasanya bisa meminjamkan paling banyak 50% dari pembelian saham (jadi sekitar 2x), dan bisa menjual saham Anda tanpa bertanya jika saldo akun turun terlalu rendah, menurut situs investor SEC. Bursa kripto sering menawarkan 50x, 100x, atau lebih.

Pada 2018 regulator Eropa ESMA membatasi leverage untuk klien ritel pada CFD: **30:1** untuk pasangan mata uang utama, **20:1** untuk emas dan indeks utama, **5:1** untuk saham individual, dan **2:1** untuk mata uang kripto, ditambah penutupan otomatis saat margin Anda turun ke separuh dari jumlah yang disyaratkan dan perlindungan agar tidak rugi melebihi setoran Anda.

## Langkah demi langkah: sebelum Anda memakai leverage

1. **Langkah 1 — Cari pengaturan leverage.** Di layar futures biasanya berupa tombol seperti "10x" atau "Cross 20x" di samping formulir order. Turunkan ke **1x–2x** sebelum hal lain; banyak aplikasi mulai dengan angka bawaan yang tinggi.
2. **Langkah 2 — Pilih margin "isolated".** Isolated berarti hanya uang dalam transaksi ini yang bisa hilang; "cross" bisa memakai seluruh saldo akun Anda untuk mempertahankan transaksi yang sedang rugi.
3. **Langkah 3 — Baca harga likuidasi.** Formulir order menampilkan "Liq. price" sebelum Anda konfirmasi. Tanyakan: seberapa jauh dari harga hari ini? Jika ayunan harian biasa bisa mencapainya, transaksinya terlalu besar.
4. **Langkah 4 — Tentukan ukuran dari stop, bukan dari leverage.** Putuskan di mana Anda keluar (lihat [stop-loss dan take-profit]({lang}/blog/stop-loss-and-take-profit/)) dan jaga kerugian di stop itu sekitar 1% dari akun Anda ([aturan 1%]({lang}/blog/position-size-and-the-1-percent-rule/)).
5. **Langkah 5 — Cek biayanya.** Lihat biaya trading dan funding rate (pembayaran rutin antara trader long dan short pada kontrak perpetual). Keduanya dikenakan pada seluruh posisi.

## Contoh hitungan

Anda punya **$1.000** dan Bitcoin diperdagangkan di $100.000 (angka bulat agar mudah dihitung).

| | Tanpa leverage | Leverage 10x |
|---|---|---|
| Ukuran posisi | $1.000 | $10.000 |
| Bitcoin **+5%** | +$50 (+5%) | +$500 (+50%) |
| Bitcoin **−5%** | −$50 (−5%) | −$500 (−50%) |
| Bitcoin **−10%** | −$100 (−10%) | sekitar −$1.000 — **terlikuidasi** |
| Biaya 0,05% untuk membuka + 0,05% untuk menutup | $1 | $10 |

Tanpa leverage, penurunan 10% hanyalah hari yang buruk dan Anda bisa menunggu. Dengan 10x, penurunan yang sama mengakhiri transaksi — bahkan jika harga pulih sepenuhnya keesokan paginya.

Seberapa besar gerakan nyata? Bitcoin saat ini: {{price:btc}}, {{fromath:btc}} dari rekornya. Ayunan harian 5–10% sudah terjadi berkali-kali dalam sejarahnya.

Apa yang sedang dilakukan trader terbesar dengan leverage saat ini? Posisi long dan short para paus di BTC, live: [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Hati-hati**
> - **Iklan "100x".** Leverage maksimum yang tinggi hanyalah angka pemasaran. Pada 100x, gerakan 1% yang berlawanan bisa melikuidasi posisi.
> - **Menambah uang untuk menyelamatkan transaksi yang rugi.** Menambah margin untuk menghindari likuidasi sering hanya membuat kerugian akhirnya lebih besar.
> - **Menyalin "sinyal" dan guru leverage.** Tangkapan layar transaksi +500% menyembunyikan akun-akun yang terlikuidasi. Tidak ada yang bisa menjanjikan untung kepada Anda.

## Artinya jika Anda membeli secara rutin

Jika Anda membeli sedikit setiap bulan dan menyimpannya — misalnya [Bitcoin]({lang}/btc/) atau [reksa dana S&P 500]({lang}/spy/) — Anda sama sekali tidak butuh leverage. Tanpa leverage Anda tidak bisa dilikuidasi: kejatuhan harga memang menyakitkan, tapi Anda tetap memiliki apa yang Anda beli dan bisa menunggu. Leverage mengubah rencana jangka panjang menjadi balapan melawan waktu. Jika ingin belajar trading, mulailah dengan dana kecil yang terpisah dan 1x.

Lanjut di WhatIfStack: lihat bagaimana posisi ber-leverage milik trader besar dibuka dan ditutup di [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/), baca [bagian Trading]({lang}/trading/), bandingkan [bursa]({lang}/exchanges/), pantau uang Anda di [portofolio Anda]({lang}/me/), dan temukan semua pelajaran di [halaman Belajar]({lang}/learn/).

## Sumber

- [ESMA: ESMA sepakat melarang opsi biner dan membatasi CFD untuk melindungi investor ritel (Maret 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [ESMA: ESMA menetapkan langkah intervensi produk final untuk CFD dan opsi biner (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)
- [Investor.gov (SEC): buletin investor — memahami akun margin](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-understanding-margin-accounts)
- [FINRA: akun margin — topik utama](https://www.finra.org/rules-guidance/key-topics/margin-accounts)

*Bukan nasihat investasi.*
