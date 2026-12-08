---
title: "Siapa paus kripto, dan cara memantau mereka di Hyperliquid: langkah demi langkah"
description: Paus adalah pemegang atau trader yang cukup besar untuk menggerakkan harga. Siapa mereka, kenapa taruhannya terlihat di Hyperliquid, 4 langkah dan 3 jebakan.
date: 2026-12-08T15:20:00Z
category: learn
track: trading
step: 15
assets: btc, eth, hype
stat: $4M
stat_label: kerugian vault HLP milik Hyperliquid pada 12 Maret 2025 saat harus mengambil alih posisi long ETH seorang paus senilai sekitar $300 juta (The Block)
---
**Siapa para paus itu?** Di kripto, «paus» (whale) adalah dompet atau trader yang begitu besar sehingga aksi beli atau jualnya bisa menggerakkan harga. Di sebagian besar bursa, taruhan mereka tidak terlihat. Tapi di Hyperliquid — bursa yang berjalan di blockchain publiknya sendiri — setiap posisi terbuka bisa dilihat, jadi siapa pun bisa memantau apa yang dipegang trader terbesar. Itu konteks yang menarik, bukan sinyal untuk ditiru, karena paus juga bisa rugi, kadang besar sekali.

> **Poin penting**
> - «Paus» tidak punya satu definisi resmi: analis seperti Glassnode menyebut pemegang bitcoin dengan sekitar 1.000 BTC atau lebih sebagai paus; di layar trading, artinya trader dengan posisi bernilai jutaan dolar.
> - Di Hyperliquid Anda bisa melihat koin, arah (long atau short), ukuran, leverage, dan harga likuidasi setiap trader besar — gratis, hampir real time.
> - Besar tidak berarti benar: pada Mei 2025 seorang paus terkenal di Hyperliquid rugi lebih dari $100 juta di satu posisi long Bitcoin dengan leverage (The Block).

## Siapa saja para paus

Tidak semua paus adalah orang yang sekadar beruntung. Dompet besar biasanya milik:

- **Pemegang awal** — orang yang membeli bitcoin atau koin lain bertahun-tahun lalu dengan harga sangat murah.
- **Perusahaan dan dana investasi** — Glassnode mencatat bahwa kelompok «paus» mereka juga mencakup dana dan pemegang korporat seperti Strategy (dulu MicroStrategy).
- **Bursa dan market maker** (perusahaan yang dibayar untuk selalu menawarkan harga beli dan jual) — mereka memegang jumlah besar untuk klien dan untuk trading.
- **Trader besar** — orang atau perusahaan yang memasang taruhan besar dengan leverage di futures; merekalah yang Anda lihat di Hyperliquid.

Kenapa mereka penting: order jual yang besar bisa menekan harga untuk semua orang, dan posisi leverage besar yang [dilikuidasi]({lang}/blog/liquidation-explained/) (ditutup paksa saat margin habis) bisa memicu rentetan jual atau beli paksa.

## Cara memantau mereka: 4 langkah

**Langkah 1 — Buka pelacaknya.** Buka [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/) kami. Tidak perlu daftar: datanya berasal dari API publik gratis Hyperliquid dan diperbarui setiap beberapa menit.

**Langkah 2 — Baca keseimbangan long/short.** Di bagian atas terlihat berapa bagian uang para paus yang dilacak bertaruh pada kenaikan ([long]({lang}/blog/long-and-short-explained/)) dibanding penurunan (short) untuk tiap koin. Selalu cek jumlah posisi di sebelah angka dolarnya: «$400 juta long · 3» berarti tiga trader, bukan orang banyak.

**Langkah 3 — Baca satu posisi besar.** Di «Posisi terbuka terbesar» lihat empat kolom: ukuran (termasuk uang pinjaman), [leverage]({lang}/blog/leverage-explained/), harga likuidasi, dan «Jarak ke likuidasi» (seberapa jauh harga harus bergerak melawan mereka sebelum ditutup paksa). Posisi 40x yang berjarak 2% dari likuidasi sedang berdiri di tepi jurang.

**Langkah 4 — Baca «Gerakan paus», lalu berhenti.** Feed ini menampilkan posisi besar baru, penutupan besar, dan perkiraan likuidasi. Catat, lalu kembali ke grafik harga koin — misalnya [Bitcoin]({lang}/btc/) — di mana kotak paus yang sama ada di samping grafik. Jangan membuka trade hanya karena paus melakukannya.

Ini kotak langsung untuk Bitcoin:

{{whales:BTC}}

Apa yang dilakukan trader terbesar? Posisi long dan short para paus di BTC, langsung: [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/). Untuk penjelasan rinci setiap kolom, baca [panduan pelacak paus]({lang}/blog/hyperliquid-whale-tracker-explained/).

## Contoh hitungan: dua paus yang rugi

**12 Maret 2025.** Seorang trader menyetor sekitar $15 juta dan membangun posisi long Ether yang membesar hingga sekitar 160.000 ETH — kira-kira $307 juta. Saat harga bergerak melawannya, posisi itu terlalu besar untuk diserap pasar, sehingga vault komunitas Hyperliquid (HLP) mengambil alihnya dan rugi sekitar $4 juta, sementara si trader menarik sekitar $1,8 juta keuntungan (The Block). Setelah itu Hyperliquid menurunkan leverage maksimum menjadi 40x untuk BTC dan 25x untuk ETH.

**30 Mei 2025.** Trader James Wynn membangun posisi long Bitcoin sekitar $1,25 miliar dengan leverage 40x. Penurunan harga memicu likuidasi sebagian, dan akhirnya ia rugi lebih dari $100 juta (The Block).

Pelajaran untuk pemula: paus memakai uang, leverage, dan tingkat risiko yang tidak bisa Anda lihat seluruhnya. Mengikuti mereka berarti menanggung risiko mereka tanpa informasi mereka dan tanpa rencana keluar mereka.

> **⚠️ Hati-hati**
> - **Meniru trade paus.** Posisi short paus di Hyperliquid bisa jadi hedge (perlindungan) untuk koin yang mereka pegang di tempat lain. Anda hanya melihat satu sisi buku mereka, dengan jeda beberapa menit.
> - **Channel dan bot «sinyal paus».** Grup berbayar yang menjanjikan «ikuti smart money» dengan untung pasti adalah penipuan yang umum. Data paus yang asli itu gratis dan publik.
> - **Memakai leverage besar karena paus juga begitu.** Sebagian besar trader ritel yang memakai leverage kehilangan uang: dalam data yang ditinjau ESMA pada 2018, 74–89% akun CFD ritel merugi. Mulailah tanpa leverage, atau jangan sama sekali.

## Artinya jika Anda membeli secara rutin

Jika Anda membeli sedikit setiap bulan, paus adalah sesuatu untuk diamati, bukan diikuti. Taruhan mereka berubah tiap jam; pembelian rutin berhasil justru karena mengabaikan jam-jaman itu. Orang yang menaruh $10 sehari ke Bitcoin selama 5 tahun telah menginvestasikan {{dcainv:5}} dan sekarang punya {{dca:btc:5}} ({{dcaroi:btc:5}}) — tanpa leverage sama sekali, walau bitcoin pernah jatuh lebih dari 70% dari puncaknya dan bisa terulang lagi.

Berikutnya di WhatIfStack: buka [hub Trading]({lang}/trading/) untuk melihat paus, hiu, dan lumba-lumba berdampingan, pantau [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/), cek [Ethereum]({lang}/eth/) dan [HYPE]({lang}/hype/), dan temukan semua pelajaran di [halaman Belajar]({lang}/learn/).

## Sumber

- [Glassnode: The ultimate guide to Bitcoin whales (September 2023)](https://research.glassnode.com/content/the-ultimate-guide-to-bitcoin-whales-2/)
- [The Block: HYPE drops amid $4 million HLP vault loss after whale liquidation (12 Maret 2025)](https://www.theblock.co/news/markets/2025-03-12-hype-drop-hlp-vault-loss-hyperliquid-whale-liquidation-345866)
- [The Block: James Wynn hit with over $100 million loss (30 Mei 2025)](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [Hyperliquid Docs: info endpoint (perpetuals)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (Maret 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Bukan nasihat investasi.*
