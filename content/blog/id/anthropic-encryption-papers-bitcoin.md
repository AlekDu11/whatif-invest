---
title: "Bitcoin jatuh ke $57.873 karena rumor AI membobol enkripsi: arti 4 makalah Anthropic"
description: Benarkah AI membobol enkripsi? 4 makalah lattice Anthropic tak menyentuh sistem nyata, tapi Bitcoin turun ke $57.873 dan Cloudflare naik 11,8%. Artinya bagi Anda.
date: 2026-12-02
category: ai
tags: ai, anthropic, encryption, quantum, bitcoin, cybersecurity, lattice cryptography
assets: anthropic, btc, eth, panw, net-etf, crwd, zec, qrl
stat: $57,873
stat_label: Titik terendah Bitcoin saat kepanikan enkripsi AI, 30 November
---
Tidak, AI belum membobol enkripsi yang melindungi rekening bank atau bitcoin Anda. Pada 30 November Anthropic menerbitkan empat makalah teoretis, hasil temuan model Claude yang belum dirilis, yang menunjukkan serangan kuantum lebih cepat terhadap kriptografi lattice, yaitu matematika di balik standar pascakuantum baru Amerika Serikat. Serangan itu butuh komputer kuantum yang belum ada dan hanya berlaku pada ukuran kunci jauh lebih besar dari yang dipakai siapa pun. Meski begitu, rumor sepanjang akhir pekan menekan Bitcoin hingga $57.873 di Binance, sementara saham keamanan siber dan saham Anthropic sendiri justru melonjak.

> **Poin penting**
> - Empat makalah Anthropic menyasar kriptografi lattice (ML-KEM dan ML-DSA), bukan RSA dan bukan tanda tangan kurva eliptik yang dipakai Bitcoin dan Ethereum; menurut Anthropic, temuan ini tidak berdampak praktis di dunia nyata saat ini.
> - Bitcoin menyentuh titik terendah $57.873 pada 30 November setelah Elon Musk mengulang rumor bahwa sebuah lab AI telah membobol RSA-2048, lalu kembali naik di atas $60.000 pada 1 Desember.
> - Di hari yang sama Cloudflare naik 11,8%, Palo Alto Networks 10,1%, dan Anthropic 15,86% ke $106,45, penutupan tertingginya sejak melantai pada 19 November.

## Apa yang sebenarnya ditemukan Anthropic

Makalah-makalah ini membahas "structured lattices", matematika di balik ML-KEM dan ML-DSA, dua standar enkripsi dan tanda tangan yang difinalkan AS pada 2024 untuk melindungi data dari komputer kuantum masa depan. Salah satu makalah menjelaskan algoritma kuantum yang menyerang masalah ini lebih cepat daripada metode yang dikenal sebelumnya, tetapi hanya pada ukuran kunci yang jauh melampaui praktik nyata. Pada ukuran yang dipakai sekarang, serangan itu malah lebih lambat daripada serangan yang sudah ada.

Anthropic menyatakan hasil ini tidak memengaruhi sistem keamanan saat ini dan tidak bisa diubah menjadi ancaman praktis bagi skema yang banyak digunakan. Anthropic juga mengatakan temuan ini menurunkan keyakinan jangka panjangnya pada structured lattices. Sekelompok kriptografer independen, Cryptography Incident Review Group, yang sudah melihat hasilnya sejak 16 November, menyebut daya komputasi yang dibutuhkan serangan itu "galaktik", tetapi memperkirakan metodenya akan terus membaik.

Ilmuwan komputer Scott Aaronson menyebutnya perkembangan besar dalam kriptanalisis (ilmu memecahkan sandi), tetapi bukan bahaya yang mengancam enkripsi saat ini dalam waktu dekat.

## Bagaimana rumor berubah jadi aksi jual

Kepanikan ini terbangun selama sepekan. Pada 25 November Aaronson menulis bahwa lab-lab AI kabarnya menyimpan "bom" di bidang kriptografi. Pada 26 November Bank of England memperingatkan bahwa AI garis depan bisa dipakai untuk mengeksploitasi kelemahan enkripsi. Pada Minggu, 29–30 November, Elon Musk membalas "I've heard this from a few people" (saya sudah dengar ini dari beberapa orang) pada unggahan yang mengklaim sebuah lab telah membobol RSA 2048-bit, enkripsi di balik sebagian besar perbankan online.

Bitcoin, yang sudah mengalami bulan terburuknya sejak Juni 2022, jatuh ke $57.873 di Binance pada larut malam 30 November. Saat makalahnya terbit dan tidak menunjukkan ancaman praktis apa pun, harganya pulih: pada 1 Desember Bitcoin diperdagangkan di sekitar $61.000, naik sekitar 4% dari titik terendah. Zcash, koin privasi, naik sekitar 10% hari itu.

Hari ini Bitcoin diperdagangkan di **{{price:btc}}** dan Ethereum di **{{price:eth}}**.

{{whales:BTC}}

Apa yang dilakukan trader terbesar? Posisi long dan short paus di BTC, langsung: [pelacak paus Hyperliquid]({lang}/trading/hyperliquid/).

## Mengapa Bitcoin dan Ethereum tidak terdampak

Bitcoin dan Ethereum menandatangani transaksi dengan kriptografi kurva eliptik (ECDSA, dan Schnorr untuk Bitcoin), bukan lattice. Kontributor Bitcoin Core Rob Hamilton mengatakan makalah ini berdampak "nol" pada Bitcoin. Kriptografer Dev Ojha menunjukkan sisi lain yang kurang nyaman: komputer kuantum yang cukup kuat akan membobol kurva eliptik lebih dulu sebelum lattice. Itulah risiko jangka panjang yang sebenarnya, dan tidak ada hubungannya dengan makalah ini.

Para pengembang Bitcoin sudah menggarapnya. BIP-361, proposal yang diajukan pada April 2026, akan menghapus bertahap tanda tangan saat ini dan menggantinya dengan tanda tangan pascakuantum. Sebuah makalah riset Juni 2026 memperkirakan sekitar 6 juta BTC, kira-kira 30% dari pasokan, berada di alamat yang akan rentan terhadap serangan kuantum. Vitalik Buterin berpendapat industri ini butuh kriptografi cadangan. Belum ada mesin yang mendekati kemampuan membobol kunci Bitcoin; garis waktunya diukur dalam tahun.

## Siapa yang bergerak karena berita ini

Pasar memperlakukan kepanikan ini sebagai kabar baik bagi perusahaan penjual keamanan. Cloudflare melonjak 11,8% dan Palo Alto Networks 10,1% pada 30 November; CrowdStrike juga melaporkan bahwa bisnis keamanan cloud-nya melampaui $1 miliar pendapatan berulang tahunan. Anthropic ditutup naik 15,86% di $106,45, juga terbantu masuknya saham ini ke indeks MSCI pada 1 Desember. Pada 1 Desember Anthropic sempat turun lebih dari 4%, lalu berbalik naik 1,3%. Hari ini sahamnya diperdagangkan di **{{price:anthropic}}** ([halaman Anthropic]({lang}/anthropic/)).

{{table:panw,net-etf,crwd,zs,ftnt:1}}

## Dua sisi perdebatan

**"Ini peringatan nyata."** Model AI menemukan matematika baru yang terlewat oleh kriptografer manusia. Standar yang diminta pemerintah untuk diadopsi semua pihak kini terlihat kurang aman dalam jangka panjang, dan tidak ada pengganti yang jelas jika lattice gagal. Peringatan Bank of England menunjukkan regulator serius menyikapi pembobolan sandi berbasis AI.

**"Ini cuma kepanikan."** Tidak ada sistem yang dipakai saat ini yang berhasil dibobol; serangannya teoretis dan butuh perangkat keras yang belum dimiliki siapa pun. Sejumlah kritikus menilai masalah sebenarnya adalah sepekan tanpa penjelasan sebelum pengungkapan, yang membiarkan rumor seperti unggahan Musk menggerakkan harga. Para ahli menyarankan agar tidak panik dan tidak menunda pembaruan sistem.

## Artinya jika Anda membeli secara rutin

DCA (dollar-cost averaging) berarti membeli dengan jumlah tetap sesuai jadwal, sehingga penurunan akibat rumor hanya menjadi salah satu dari banyak hari pembelian, bukan keputusan di bawah tekanan. Dalam lima tahun, $10 per hari akan tumbuh menjadi {{dca:btc:5}} di Bitcoin ({{dcaroi:btc:5}}), {{dca:panw:5}} di Palo Alto Networks ({{dcaroi:panw:5}}), dan {{dca:spy:5}} di reksa dana S&P 500 ({{dcaroi:spy:5}}), dari total {{dcainv:5}} yang diinvestasikan. Pertanyaan soal kuantum adalah risiko jangka panjang yang nyata bagi setiap aset kripto, dan berita seperti ini akan muncul lagi; campuran aset yang luas membantu menyebar risiko itu. Hasil masa lalu bukan ramalan.

Koin yang dipasarkan sebagai "tahan kuantum" juga ikut bergerak karena berita seperti ini tanpa bukti bahwa koin itu akan dibutuhkan; dalam 12 bulan Quantum Resistant Ledger berada di {{chg1y:qrl}} dan Zcash di {{chg1y:zec}}.

{{table:btc,eth,zec,qrl,tao:1}}

Lihat semua saham dan token AI di [halaman AI]({lang}/ai/) kami, seberapa jauh tiap aset dari puncaknya di [rekor tertinggi]({lang}/ath/), dan uji rencana Anda sendiri di [Bandingkan]({lang}/compare/).

## Tanya jawab

**Apakah AI membobol RSA atau enkripsi bank?** Tidak. Makalah Anthropic tidak membahas RSA; makalah itu soal kriptografi lattice, dan Anthropic menyatakan tidak ada dampak praktis pada sistem yang dipakai saat ini.

**Apakah bitcoin saya aman?** Makalah ini tidak menyentuh tanda tangan kurva eliptik Bitcoin. Risiko jangka panjangnya adalah komputer kuantum berskala besar, yang belum ada; para pengembang sedang membahas peralihan ke tanda tangan pascakuantum (BIP-361).

**Apa itu kriptografi pascakuantum?** Enkripsi yang dirancang untuk tahan terhadap komputer kuantum masa depan. Standar AS ML-KEM dan ML-DSA memakai lattice; para ahli kini menyarankan memakai tingkat keamanan tertinggi dan menggabungkan skema yang dibangun di atas matematika berbeda.

## Sumber

- [Fortune, 1 Desember 2026: setelah rumor RSA dari Musk, Anthropic menyebut Claude yang belum dirilis menemukan serangan pascakuantum teoretis](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/)
- [CoinDesk, 30 November 2026: terobosan kriptografi Claude, peneliti menyebut Bitcoin dan Ethereum aman](https://www.coindesk.com/tech/2026/11/30/anthropic-s-claude-discovers-major-cryptography-breakthrough-but-researchers-say-bitcoin-and-ethereum-are-safe)
- [Bitcoin.com News: Bitcoin jatuh di bawah $58 ribu karena makalah enkripsi AI yang tidak membobol "apa pun"](https://news.bitcoin.com/market-updates/anthropic-claude-lattice-papers-bitcoin-58k/)
- [Startup Fortune: Bitcoin kembali di atas $60.000 setelah kepanikan enkripsi Anthropic mereda](https://startupfortune.com/bitcoin-climbs-back-above-60000-after-anthropics-encryption-scare-fades/)
- [AP via Pittsburgh Post-Gazette, 1 Desember 2026: Nvidia dan saham AI lainnya naik](https://www.post-gazette.com/business/personal-finance/stock-market-today-december-1-2026-7BCEJEUDVZ6AYBVV6B77RFU2SE/)
- Harga, perubahan 12 bulan, dan hasil $10 per hari: data WhatIfStack, diperbarui {{date}}.

*Bukan saran investasi. Kinerja masa lalu tidak menjamin hasil di masa depan.*
