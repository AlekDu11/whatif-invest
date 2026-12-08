---
title: "Long dan short: cara bertaruh pada penurunan harga dan risiko tambahannya"
description: Long berarti untung jika harga naik; short berarti untung jika harga turun — tapi kerugiannya tak terbatas. Cara kerja short, contoh, dan 3 jebakan.
date: 2026-12-08T14:20:00Z
category: learn
track: trading
step: 14
assets: btc, eth, gme
stat: 53%
stat_label: kerugian hedge fund Melvin Capital pada Januari 2021, terpukul oleh taruhan short terhadap GameStop saat short squeeze ritel (Bloomberg)
---
**Apa arti «long» dan «short»?** **Long** adalah cara biasa: Anda membeli, dan untung jika harga naik. **Short** kebalikannya: Anda meminjam dan menjual lebih dulu, berharap membeli kembali lebih murah nanti — untung jika harga turun. Kedengarannya simetris, padahal tidak: long paling banyak kehilangan uang yang Anda setor, sedangkan short bisa rugi lebih dari itu, karena harga bisa terus naik.

> **Poin penting**
> - Long = untung jika harga naik, rugi maksimal = uang Anda. Short = untung jika harga turun, kerugian tidak punya batas atas.
> - Short ada biaya tambahan setiap hari: bunga atau biaya pinjam untuk saham, [funding]({lang}/blog/funding-rate-explained/) untuk kontrak perpetual kripto.
> - «Short squeeze» — pembeli menyerbu sementara pemegang short terpaksa membeli kembali — bisa mendorong harga naik cepat, seperti GameStop pada Januari 2021.

## Cara kerja short, langkah demi langkah

**Di saham** (lewat akun margin broker):

1. **Langkah 1 — Pinjam.** Broker meminjamkan saham yang dimilikinya atau dipinjam dari klien lain.
2. **Langkah 2 — Jual.** Anda menjual saham pinjaman itu di harga hari ini. Uangnya tetap di akun sebagai jaminan.
3. **Langkah 3 — Tunggu dan bayar.** Selama short terbuka Anda membayar bunga pinjaman, dan jika perusahaan membagi dividen, Anda harus membayarnya ke pemberi pinjaman (SEC).
4. **Langkah 4 — Beli kembali.** Nanti Anda membeli jumlah saham yang sama dan mengembalikannya. Harga lebih rendah dari harga jual → untung. Lebih tinggi → rugi.

**Di kripto** biasanya Anda tidak meminjam sendiri. Anda membuka short di [kontrak perpetual]({lang}/blog/futures-and-perpetual-contracts/): di layar trading pilih kontraknya (misalnya BTC-USDT perpetual), atur [leverage]({lang}/blog/leverage-explained/), ketik ukurannya dan tekan **Sell / Short** alih-alih **Buy / Long**. Cek dua hal sebelum menekan: **harga likuidasi** di jendela order (lihat [likuidasi]({lang}/blog/liquidation-explained/)) dan funding rate saat ini.

## Contoh hitungan

Angka bulat, hanya untuk hitungan.

**Short saham.** Anda short 10 saham di **$60** ($600).
- Harga turun ke $40 → Anda beli kembali $400 → untung **$200** (sebelum bunga dan biaya). Ini contoh dari SEC sendiri.
- Harga naik ke $120 → beli kembali $1.200 → rugi **$600** — sebesar seluruh posisi. Di $180 ruginya $1.200, dua kali harga jual Anda. Tidak ada batas atas.

**Short kripto dengan leverage 5x.** Anda menaruh margin $1.000 untuk short BTC senilai $5.000.
- BTC turun 10% → sekitar **+$500** (+50% dari margin).
- BTC naik 10% → sekitar **−$500** (−50%).
- BTC naik sekitar 18–20% → margin hampir habis dan bursa **melikuidasi** short Anda. Lonjakan besar seperti itu bisa terjadi di kripto dalam sehari.

Bandingkan: long biasa tanpa leverage senilai $1.000 paling banyak rugi $1.000, dan hanya jika harga jatuh ke nol.

## Short squeeze: ketika posisi short menumpuk

Saat banyak trader short, kenaikan sekecil apa pun memaksa sebagian dari mereka membeli kembali untuk menghentikan rugi. Pembelian itu mendorong harga lebih tinggi, memaksa lebih banyak short membeli — sebuah lingkaran. Pada Januari 2021 saham GameStop, yang banyak di-short hedge fund, melonjak dari di bawah $20 di awal bulan ke puncak intraday sekitar $483 pada 28 Januari saat pembeli ritel menyerbu. Melvin Capital, salah satu short seller paling terkenal, rugi sekitar 53% bulan itu.

Kripto punya pola yang sama: saat sebagian besar trader berleverage sedang short, kenaikan cepat bisa memicu gelombang likuidasi short. Anda bisa melihat apakah trader terbesar condong long atau short sekarang:

{{whales:BTC}}

Apa yang sedang dilakukan trader terbesar? Posisi long dan short whale di BTC, live: [pelacak whale Hyperliquid]({lang}/trading/hyperliquid/).

> **⚠️ Hati-hati**
> - **Short sesuatu karena «terlalu mahal».** Harga yang terlihat gila bisa makin gila. Benar tapi terlalu cepat tetap berarti likuidasi.
> - **Lupa biaya menahan posisi.** Bunga, biaya pinjam atau funding dibayar tiap hari; short yang harganya datar berbulan-bulan pelan-pelan merugi.
> - **Short tanpa stop-loss.** Karena rugi tidak berbatas, short tanpa [stop-loss]({lang}/blog/stop-loss-and-take-profit/) adalah cara tercepat menghabiskan akun. Sebagian besar trader ritel yang memakai leverage merugi: dalam data yang ditinjau ESMA pada 2018, 74–89% akun CFD ritel kehilangan uang.

## Artinya jika Anda membeli secara rutin

Jika Anda membeli sedikit setiap bulan dan menahannya, Anda sekadar long — tanpa pinjaman, tanpa funding, tanpa harga likuidasi. Short adalah alat trader, bukan langkah yang dibutuhkan pemula. Jika harga turun, pembeli rutin justru mendapat lebih banyak unit dengan uang yang sama. Harga saat ini: Bitcoin {{price:btc}}.

Berikutnya di WhatIfStack: pantau posisi long dan short trader terbesar di [pelacak whale Hyperliquid]({lang}/trading/hyperliquid/), baca [pusat Trading]({lang}/trading/), cek [Bitcoin]({lang}/btc/) dan [Ethereum]({lang}/eth/) dan temukan semua pelajaran di [halaman Belajar]({lang}/learn/).

## Sumber

- [SEC / Investor.gov: Investor Bulletin — An Introduction to Short Sales](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-introduction-short-sales)
- [Investor.gov glossary: Short squeeze](https://www.investor.gov/introduction-investing/investing-basics/glossary/short-squeeze)
- [Bloomberg: Melvin lost 53% in January, hurt by GameStop, other bets (31 January 2021)](https://www.bloomberg.com/news/articles/2021-01-31/melvin-lost-53-in-january-hurt-by-gamestop-other-bets-dj)
- [Wikipedia: GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Bukan nasihat investasi.*
