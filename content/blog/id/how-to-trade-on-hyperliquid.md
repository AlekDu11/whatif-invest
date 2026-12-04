---
title: "Cara trading di Hyperliquid untuk pemula: 7 langkah dan biaya 0,045%"
description: Cara trading di Hyperliquid: siapa yang boleh, pasang wallet, deposit USDC, transaksi pertama dengan leverage rendah, likuidasi, biaya, penarikan.
date: 2026-12-04 11:00
category: guides
tags: hyperliquid, trading
assets: hype, btc
stat: 0,045%
stat_label: Biaya taker Hyperliquid untuk perpetual, tier dasar (dicek 2.12.2026)
---
Untuk trading di Hyperliquid, Anda menghubungkan wallet kripto (atau masuk dengan e-mail), menyetor minimal 5 USDC, lalu membuka posisi long atau short di kontrak perpetual — tanpa formulir pendaftaran dan tanpa verifikasi identitas. Cepat dan murah, tetapi produk utamanya adalah trading dengan leverage, jadi pelajaran jujur pertama adalah cara agar tidak terlikuidasi.

> **Poin penting**
> - Biaya dasar Hyperliquid untuk perpetual futures adalah 0,045% untuk market order dan 0,015% untuk limit order yang menunggu di order book (halaman biaya, dicek 2 Desember 2026).
> - Setoran minimal 5 USDC; menurut dokumen resmi, setoran lewat wallet di bawah jumlah itu hilang selamanya.
> - Ketentuan Hyperliquid melarang pengguna dari Amerika Serikat, Ontario (Kanada) dan wilayah yang terkena sanksi.

## Apa itu Hyperliquid

Hyperliquid adalah bursa terdesentralisasi (DEX) yang berjalan di blockchain-nya sendiri. Produk paling terkenalnya adalah **perpetual futures** ("perps"): kontrak yang mengikuti harga BTC, ETH, HYPE dan banyak koin lain tanpa tanggal jatuh tempo. Anda bisa bertaruh harga naik (long) atau turun (short) dan memakai leverage — eksposur pinjaman yang melipatgandakan untung sekaligus rugi. Ada juga pasar spot untuk sekadar membeli dan menyimpan token.

Karena DEX, tidak ada pihak yang memegang akun Anda. Wallet adalah login Anda, dan setiap transaksi tercatat on-chain. Itulah sebabnya posisi para whale terbuka untuk publik — Anda bisa memantaunya langsung di [pelacak whale Hyperliquid]({lang}/trading/hyperliquid/) kami.

{{whales:BTC}}

## Siapa yang boleh memakainya, dan bagaimana di Indonesia

Ketentuan penggunaan Hyperliquid (versi 15 Juni 2026) menyebut penduduk **Amerika Serikat**, provinsi **Ontario** di Kanada, serta wilayah di bawah sanksi atau kontrol ekspor (misalnya Kuba, Iran, Korea Utara, Suriah, serta Krimea, Donetsk dan Luhansk yang diduduki) sebagai «orang yang dibatasi». Indonesia tidak ada di daftar itu. Namun sejak Januari 2025, aset kripto di Indonesia diawasi OJK, dan OJK menerbitkan daftar putih (whitelist) pedagang aset kripto yang berizin dan terdaftar. Hyperliquid tidak ada di daftar tersebut, sehingga tidak ada perlindungan konsumen. Karena itu panduan ini kami berikan sebagai informasi edukasi saja, tanpa tautan mitra, dan kami tidak menjelaskan cara menghindari pembatasan. Cek dulu posisi hukum Anda sendiri sebelum memutuskan.

## Langkah demi langkah: transaksi pertama Anda

1. **Pilih cara masuk.** Wallet EVM (dokumen menyarankan Rabby; MetaMask, Coinbase Wallet dan WalletConnect juga bisa) atau alamat e-mail. Jika memakai wallet, tulis frasa pemulihan di kertas dan jangan pernah dibagikan: siapa pun yang memegangnya memegang uang Anda.
2. **Siapkan USDC.** Untuk login dengan wallet, Anda butuh USDC di jaringan **Arbitrum** plus sedikit ETH di Arbitrum untuk gas. Akun e-mail juga bisa menyetor USDC dari Ethereum, Base atau Polygon.
3. **Buka aplikasinya dan klik Connect.** Pengguna e-mail memasukkan kode 6 digit yang diterima. Pengguna wallet menyetujui koneksi, lalu klik **Enable Trading** dan tanda tangan — tanda tangan ini tidak memakan biaya gas.
4. **Setor.** Masukkan jumlah dan konfirmasi di wallet. Menurut dokumen, dana masuk dalam waktu kurang dari satu menit. Kirim minimal 5 USDC dan hanya USDC di jaringan yang didukung — selain itu bisa tidak pernah sampai.
5. **Atur leverage dan mode margin dulu.** Sebelum order, klik tombol leverage dan pilih **1x–3x**. Pilih margin **Isolated**, agar transaksi yang rugi hanya bisa menghabiskan margin yang Anda taruh di situ, bukan seluruh akun (bawaannya cross).
6. **Pasang order kecil.** Pilih koin, pilih Long atau Short, isi ukuran. Margin yang dibutuhkan = ukuran posisi dibagi leverage — posisi $300 dengan 3x mengunci $100. Limit order (harga Anda, menunggu di order book) lebih murah daripada market order.
7. **Pasang stop-loss dan tahu jalan keluarnya.** Langsung pasang stop-loss, dan perhatikan harga likuidasi yang tampil di samping posisi. Untuk mencairkan, tutup posisi lalu pakai **Withdraw**; menurut dokumen, USDC tiba di wallet Arbitrum Anda dalam sekitar 3–4 menit, dan aplikasi menampilkan biaya kecil sebelum Anda konfirmasi.

## Cara kerja likuidasi

Setiap posisi punya harga likuidasi. Saat ekuitas Anda turun di bawah maintenance margin — setengah dari margin awal pada leverage maksimum koin itu — Hyperliquid mulai menutup posisi Anda di harga pasar. Jika belum cukup, likuidasi cadangan (backstop) menyerahkan posisi ke vault likuidator protokol, dan menurut dokumen sisa margin tidak dikembalikan. Likuidasi memakai **mark price**, gabungan harga dari bursa-bursa besar dengan order book Hyperliquid sendiri, jadi bisa terkena meski harga transaksi terakhir di layar terlihat aman.

Dengan angka sederhana: pada leverage 10x, pergerakan sekitar 10% melawan Anda menghabiskan margin; pada 2x dibutuhkan kira-kira 50%. Leverage rendah memberi ruang untuk salah.

## Berapa biayanya

| Biaya (tier dasar, dicek 2 Desember 2026) | Perpetual | Spot |
|---|---|---|
| Taker (market order) | 0,045% | 0,070% |
| Maker (limit order di order book) | 0,015% | 0,040% |

Untuk posisi $1.000 yang dibuka dan ditutup dengan market order, biaya trading sekitar $0,90. Ditambah **funding payment** antara long dan short selama posisi terbuka, yang bisa menjadi biaya atau pemasukan tergantung pasar. Staking HYPE memberi diskon biaya mulai 5% (di atas 10 HYPE) hingga 40%, dan halaman biaya menyebut diskon referral berlaku untuk volume $25 juta pertama pengguna. Token Hyperliquid sendiri saat ini diperdagangkan di {{price:hype}}.

## Hati-hati

- **Sebagian besar trader leverage rugi.** Saat regulator UE (ESMA) membatasi produk leverage serupa untuk nasabah ritel pada 2018, data pengawas nasional menunjukkan 74–89% akun ritel merugi. Karena itu pula leverage CFD kripto dibatasi 2x.
- **Tidak ada penjaminan simpanan, tidak ada layanan pelanggan yang bisa membatalkan kesalahan.** Salah jaringan atau situs phishing bisa berarti dana hilang. Ketik sendiri alamatnya atau pakai bookmark tersimpan.
- **Situs palsu «airdrop Hyperliquid» dan «claim»** banyak beredar. Aplikasi asli tidak pernah meminta frasa pemulihan Anda.
- **Meniru whale bukan strategi.** Mereka bisa punya posisi lain di tempat lain, dan likuidasi yang mereka sanggup tanggung belum tentu sanggup Anda tanggung.

## Artinya jika Anda membeli rutin

Leverage dan pembelian rutin (DCA) bergerak berlawanan. Membeli jumlah tetap setiap bulan berhasil karena Anda tidak perlu menebak waktu; transaksi leverage gagal jika Anda salah beberapa jam saja. Sebagai perbandingan: orang yang menaruh $10 sehari di Bitcoin selama 5 tahun menginvestasikan {{dcainv:5}} dan kini memiliki {{dca:btc:5}} ({{dcaroi:btc:5}}), tanpa harga likuidasi sama sekali — meski Bitcoin pernah jatuh lebih dari 70% dari puncaknya. Jika mencoba Hyperliquid, batasi pada porsi kecil yang siap hilang seluruhnya, dan uji rencana Anda di [kalkulator Bitcoin]({lang}/btc/#calc).

## Tanya jawab

**Apakah perlu KYC untuk trading di Hyperliquid?** Tidak. Anda menghubungkan wallet atau masuk dengan e-mail; tidak ada verifikasi identitas. Artinya juga, tidak ada yang bisa memulihkan wallet yang hilang.

**Berapa setoran minimalnya?** 5 USDC. Lewat wallet, setoran lebih kecil hilang; akun e-mail mendapat pengembalian untuk setoran 1–5 USDC.

**Leverage berapa untuk pemula?** Anda bisa memilih angka bulat hingga maksimum tiap koin. Mulailah dengan 1x–3x dan margin isolated; 1x pada perpetual mirip memegang koinnya, dikurangi funding.

**Apakah Hyperliquid legal di Indonesia?** Ketentuannya melarang AS, Ontario dan wilayah sanksi. Di Indonesia, OJK hanya mengakui pedagang kripto di whitelist-nya, dan Hyperliquid tidak termasuk. Cek aturan yang berlaku bagi Anda.

## Sumber

- [Hyperliquid Docs: cara mulai trading](https://hyperliquid.gitbook.io/hyperliquid-docs/onboarding/how-to-start-trading) (dicek 2.12.2026)
- [Hyperliquid Docs: biaya](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees) (dicek 2.12.2026)
- [Hyperliquid Docs: likuidasi](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations) dan [margin](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/margining)
- [Hyperliquid Docs: USDC yang disetor](https://hyperliquid.gitbook.io/hyperliquid-docs/support/faq/deposit-or-transfer-issues-missing-lost/deposited-usdc.md)
- [Datawallet: negara yang didukung dan dibatasi Hyperliquid](https://www.datawallet.com/crypto/hyperliquid-supported-and-restricted-countries) (ringkasan ketentuan 15 Juni 2026)
- [ESMA: pembatasan CFD untuk investor ritel, 27 Maret 2018](https://www.esma.europa.eu/node/84933)
- [OJK: whitelist penyelenggara perdagangan aset kripto berizin dan terdaftar](https://ojk.go.id/en/berita-dan-kegiatan/siaran-pers/Pages/OJK-Licensed-Registered-Digital-Financial-Assets-and-Crypto-Assets-Trading-Operators-Whitelist.aspx)

Simpan WhatIfStack di bookmark untuk memantau whale secara langsung, dan bergabunglah dengan [channel Telegram kami](https://t.me/WhatIfStack).

*Bukan nasihat investasi. Trading dengan leverage bisa menghabiskan seluruh setoran dengan cepat; hasil masa lalu tidak menjamin hasil di masa depan. Panduan berbahasa Indonesia ini tidak memuat tautan mitra.*
