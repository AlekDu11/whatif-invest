---
title: "Likidasyon: nasıl olur ve likidasyon fiyatınızı nasıl hesaplarsınız"
description: Likidasyon, teminatınız neredeyse bittiği için borsanın kaldıraçlı işleminizi kapatmasıdır. Formül, rakamlarla bir örnek ve 3 pahalı hata.
date: 2026-12-07T14:20:00Z
category: learn
track: trading
step: 13
assets: btc, eth, hype
stat: 19 milyar $
stat_label: değerinde kaldıraçlı kripto pozisyonu 10–11 Ekim 2025'te 1,6 milyondan fazla hesapta zorla kapatıldı — kayıtlardaki en büyük likidasyon (CoinGecko aracılığıyla CoinGlass verileri)
---
**Likidasyon nedir?** [Kaldıraçla]({lang}/blog/leverage-explained/) işlem yaptığınızda pozisyonun büyük kısmını borsa size borç verir. Fiyat aleyhinize gider ve kendi paranız (**teminat**, İngilizcesiyle margin) küçük bir alt sınıra düşerse, borsa pozisyonunuzu zorla kapatır. Bu zorla kapatmaya **likidasyon** denir — ve o işleme koyduğunuz para genellikle gider.

> **Özetle**
> - Likidasyon fiyatınız işlemi açtığınız anda belirlenir — "Al" ya da "Sat"a basmadan önce kontrol edin.
> - Kaldıraç ne kadar yüksekse o kadar yakındır: 10x'te yaklaşık %9'luk bir düşüş bir long'u silebilir.
> - [Zarar durdur (stop-loss)]({lang}/blog/stop-loss-and-take-profit/) sizi daha erken ve kendi şartlarınızla çıkarır; likidasyon ise en kötü anda çıkarır.

## Likidasyon nasıl işler

Bilmeniz gereken iki kavram:

- **Başlangıç teminatı** — işlemi açmak için koyduğunuz para. 10x'te 1.000 $ ile 10.000 $'lık bir pozisyon açılır.
- **Sürdürme teminatı** — işlem açıkken borsanın tutmanızı istediği küçük alt sınır. Hyperliquid'de, coin'in maksimum kaldıracındaki başlangıç teminatının yarısıdır: maksimum kaldıracı 40x olan coin'lerde %1,25. Binance'te ise pozisyon büyüdükçe artan bir orandır.

Zararlar teminatınızı sürdürme seviyesine kadar eritince borsa devreye girer. Son işlemi değil, **işaret fiyatını** (mark price — birkaç borsadan hesaplanan adil fiyat) kullanır; böylece tek bir tuhaf işlem sizi likide etmemelidir. Binance, likide edilen tutar üzerinden bir likidasyon ücreti alır; Hyperliquid ise hiç ücret almadığını söylüyor.

## Formül (izole teminat)

**İzole** bir pozisyon için (yalnızca bu işlemin teminatı risk altındadır) likidasyon fiyatı yaklaşık olarak şöyledir:

- **Long:** giriş fiyatı × (1 − 1/kaldıraç) ÷ (1 − sürdürme teminatı oranı)
- **Short:** giriş fiyatı × (1 + 1/kaldıraç) ÷ (1 + sürdürme teminatı oranı)

Ücretler ve [fonlama ödemeleri]({lang}/blog/funding-rate-explained/) onu yavaş yavaş fiyata yaklaştırır. **Çapraz** (cross) teminatta borsa tüm hesap bakiyenizi yedek olarak kullanır — likidasyon fiyatı daha uzaktır, ama yalnızca bir işlemin teminatını değil, hesaptaki her şeyi kaybedebilirsiniz.

## Adım adım: likidasyon fiyatınızı bulun ve koruyun

1. **Adım 1 — Emir penceresinde izole teminatı seçin** (kaldıraç ayarının yanındaki "Cross / Isolated" anahtarı). Yeni başlayan biri olarak her işlemin riskini sınırlı tutmak istersiniz.
2. **Adım 2 — Kaldıracı düşük tutun.** Kaydırıcının izin verdiği maksimumdan değil, 2–3x'ten başlayın.
3. **Adım 3 — Onaylamadan önce emir penceresindeki "tahmini likidasyon fiyatını"** ("Est. liquidation price") okuyun. Her büyük borsa bunu gösterir.
4. **Adım 4 — Onu normal fiyat dalgalanmalarıyla karşılaştırın.** Coin bir günde sık sık %5 hareket ediyorsa ve likidasyonunuz %4 uzaktaysa, işlem sıradan bir günde bitebilir.
5. **Adım 5 — Çok öncesine bir zarar durdur koyun.** Stop'unuz likidasyondan çok önce çalışmalı. İşlem büyüklüğünü [%1 kuralıyla]({lang}/blog/position-size-and-the-1-percent-rule/) belirleyin.
6. **Adım 6 — Açtıktan sonra teminat oranını** (margin ratio) izleyin. Binance onu %80'in altında tutmayı öneriyor; %100'de likidasyon başlar. Teminat eklemek likidasyon fiyatını uzaklaştırır; zarardaki bir işleme ekleme yapmak ise genellikle yaklaştırır.

## Rakamlarla bir örnek

Hesap için yuvarlak rakamlar. BTC'de **100.000 $**'dan izole bir **long** açıyorsunuz, sürdürme teminatı **%1,25**:

| Kaldıraç | 10.000 $'lık pozisyon için teminatınız | Likidasyon fiyatı | Sizi likide eden düşüş |
|---|---|---|---|
| 2x | 5.000 $ | 50.633 $ | −%49,4 |
| 5x | 2.000 $ | 81.013 $ | −%19,0 |
| 10x | 1.000 $ | 91.139 $ | −%8,9 |
| 20x | 500 $ | 96.203 $ | −%3,8 |
| 40x | 250 $ | 98.734 $ | −%1,3 |

Şimdi gerçek tarih: **10 Ekim 2025**'te Bitcoin 122.574 $'lık zirveden ertesi gün 104.782 $'a düştü — yaklaşık %14,5. Bu iki günde piyasa genelinde 1,6 milyondan fazla hesaptan **19 milyar doları** aşan kaldıraçlı pozisyon likide edildi (CoinGecko'nun aktardığı CoinGlass verileri). Bitcoin hâlâ 100.000 $'ın üzerinde olmasına rağmen, zirveye yakın 10x ya da daha yüksek long açan herkes silindi.

Bitcoin şu anda: {{price:btc}}. Büyük trader'ların likidasyon fiyatları nerede? Balinaların BTC'deki long ve short pozisyonları, canlı: [Hyperliquid balina takipçisi]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Dikkat**
> - **Çapraz teminatı anlamadan kullanmak.** Tek bir kötü işlem, yalnızca o işlemin teminatını değil, tüm hesap bakiyesini boşaltabilir.
> - **"Kurtarmak için teminat eklemek."** Zarardaki bir işleme tekrar tekrar para eklemek küçük bir zararı büyük bir zarara çevirir. Girmeden önce çıkışınıza karar verin.
> - **Hızlı piyasada yüksek kaldıraç.** Likidasyon zincirleri (zorunlu satışların başka zorunlu satışları tetiklemesi) fiyatı dakikalar içinde hareket ettirir — sizin tepki verebileceğinizden daha hızlı.

Bireysel trader'ların çoğu kaldıraçlı ürünlerde para kaybeder: Avrupa düzenleyicisi ESMA 2018'de CFD'leri kısıtladığında, bireysel CFD hesaplarının %74–89'unun para kaybettiğini tespit etti. Bu kayıpların büyük kısmı likidasyonla gerçekleşir.

## Düzenli alım yapıyorsanız bunun anlamı

Coin ya da ETF'leri kaldıraçsız, azar azar alıyorsanız **hiçbir likidasyon fiyatı yoktur**. %30'luk bir düşüş canınızı yakar ama sahip olduklarınızı kimse zorla satamaz — toparlanmayı bekleyebilir ya da almaya devam edebilirsiniz. Yatırım yapmakla kaldıraçlı işlem arasındaki en büyük pratik fark budur.

WhatIfStack'te devam edin: hangi balinaların likidasyona yakın olduğunu [Hyperliquid balina takipçisinde]({lang}/trading/hyperliquid/) görün, [Trading merkezini]({lang}/trading/) okuyun, [Bitcoin]({lang}/btc/) ve [Ethereum]({lang}/eth/) sayfalarına bakın, [borsaları]({lang}/exchanges/) karşılaştırın ve tüm dersleri [Öğren sayfasında]({lang}/learn/) bulun.

## Kaynaklar

- [Hyperliquid belgeleri: Liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- [Binance: Vadeli işlemlerde likidasyon kuralları](https://www.binance.com/en-AE/support/faq/360033525271)
- [CoinGecko: 10 Ekim kripto çöküşü açıklandı](https://www.coingecko.com/learn/october-10-crypto-crash-explained)
- [ESMA: CFD'ler ve ikili opsiyonlar için ürün müdahale önlemleri (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Yatırım tavsiyesi değildir.*
