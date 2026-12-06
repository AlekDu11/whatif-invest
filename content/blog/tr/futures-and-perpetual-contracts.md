---
title: "Vadeli işlemler ve süresiz (perpetual) kontratlar basitçe"
description: Vadeli kontrat, coinin kendisi değil fiyat üzerine bir sözleşmedir. Süresiz kontratların vadesi yok, fonlama oranı var. Nasıl çalışırlar, örnek ve 3 hata.
date: 2026-12-06T13:55:00Z
category: learn
track: trading
step: 11
assets: btc, eth, hype
stat: 6,4 trilyon $
stat_label: Mayıs 2025'te kripto süresiz kontratlarının aylık işlem hacmi; Ocak 2018'de 35 milyar $ idi (CoinDesk Data, FIA aracılığıyla)
---
**Vadeli işlemler ve süresiz kontratlar nedir?** **Vadeli işlem kontratı** (futures), bir şeyi belirli bir gelecek tarihte belirlenmiş bir fiyattan alma ya da satma anlaşmasıdır. Varlığın kendisiyle değil, **kontratla** işlem yaparsınız. **Süresiz kontrat** ("perp", perpetual) ise kriptoya özgü, **bitiş tarihi olmayan** bir vadeli kontrattır: istediğiniz kadar tutabilirsiniz; **fonlama oranı** (funding rate) denen küçük ve düzenli bir ödeme de fiyatını gerçek (spot) fiyata yakın tutar.

> **Özetle**
> - Vadeli işlemlerde ve perp'lerde coinin ya da bir varil petrolün sahibi olmazsınız — yalnızca fiyat değişiminden kazanır ya da kaybedersiniz.
> - İkisiyle de neredeyse her zaman [kaldıraçla]({lang}/blog/leverage-explained/) işlem yapılır, bu yüzden küçük bir hareket paranızı silebilir (likidasyon).
> - Perp'ler birkaç saatte bir fonlama tahsil eder ya da öder; kalabalık tarafta bu maliyet hızla birikir.

## Bir dakikada vadeli işlemler

Vadeli işlemler çiftçiler ve fabrikalar için icat edildi. Çiftçi baharda buğdayını eylülde bugünkü fiyattan satmayı kabul eder; fırın da almayı. İkisi de belirsizlikten kurtulur. Bugün trader'lar vadeli işlemleri petrol, altın, borsa endeksleri ve Bitcoin fiyatları üzerine pozisyon almak için de kullanıyor.

- Vadeli kontratın bir **vade tarihi** vardır (örneğin ayın ya da çeyreğin sonu). O gün kontrat genellikle nakit olarak kapatılır.
- Vadeden sonra pozisyonu korumak için **"rollover"** yapmanız gerekir: eski kontratı kapatıp bir sonrakini açarsınız — her seferinde komisyon ödeyerek.
- Tüm değeri değil, yalnızca **teminatı** (margin, güvence depozitosu) yatırırsınız. Kaldıraç buradan gelir.

## Bir dakikada süresiz kontratlar

Süresiz kontratlar ilk kez 2016'da kripto borsası BitMEX tarafından piyasaya sürüldü. ABD türev piyasaları düzenleyicisi CFTC, bunları dünyadaki kripto türev işlemlerinin baskın biçimi olarak tanımlıyor.

- **Vade yok.** Pozisyonu siz kapatana kadar — ya da likide olana kadar — tutarsınız.
- **Fonlama oranı.** Birkaç saatte bir, bir taraftaki trader'lar diğer taraftakilere ödeme yapar. Perp spot fiyatın **üstünde** işlem görüyorsa (çok fazla alıcı, "long"), long'lar short'lara öder. **Altında** ise short'lar long'lara öder. Bu, fiyatı spota doğru geri çeker.
- **Ne sıklıkla.** Offshore borsalar fonlamayı genellikle 8 saatte bir öder; Hyperliquid her saat öder. Fonlama yalnızca teminatınız üzerinden değil, **tüm pozisyon** üzerinden hesaplanır.
- **7/24.** Perp'ler hafta sonları dahil günün her saati işlem görür; bu zamanlarda likidite zayıf olabilir.

## Adım adım: bir şeye basmadan önce perp ekranını okumak

1. **Adım 1 — Kontratın adını bulun.** "BTC-USDT Perpetual" ya da "BTC-PERP" gibi bir şey. "Perpetual" vadesiz demektir; bir tarih (örneğin "BTC 0327") vadeli bir kontrat olduğunu gösterir.
2. **Adım 2 — İki fiyatı karşılaştırın.** "Mark price" (likidasyonlarda kullanılır) ve "Index" ya da "Spot". Büyük bir fark, piyasanın tek taraflı olduğu anlamına gelir.
3. **Adım 3 — Fonlama satırını okuyun.** Örneğin "Funding 0.01% / 8h, next in 02:14". Pozitif = long'lar öder. Maliyetinizi görmek için pozisyon büyüklüğüyle çarpın.
4. **Adım 4 — Kaldıracı ve teminat modunu ayarlayın.** Kaldıracı 1x–2x'e indirin ve "isolated" (izole) seçin; böylece yalnızca bu işlemin parası risk altında olur.
5. **Adım 5 — Emir formundaki likidasyon fiyatını** ve çıkış planınızı kontrol edin (bkz. [zarar durdur ve kâr al]({lang}/blog/stop-loss-and-take-profit/)). İşlem büyüklüğünü [%1 kuralıyla]({lang}/blog/position-size-and-the-1-percent-rule/) belirleyin.

## Rakamlarla bir örnek

**1.000 $** teminatla (5x) **5.000 $** değerinde bir **long** BTC süresiz kontratı açıyorsunuz. Fonlama **8 saatte bir +%0,01** (hesap kolay olsun diye yuvarlak sayılar).

| | Tutar |
|---|---|
| Ödeme başına fonlama: 5.000 $ × %0,01 | 0,50 $ |
| Günlük (3 ödeme) | 1,50 $ |
| 30 günde | yaklaşık 45 $ = **1.000 $ teminatınızın %4,5'i** |
| İşlem komisyonları: açılışta %0,05 + kapanışta %0,05 | 5 $ |
| Bitcoin −%10 | −500 $ = **teminatınızın −%50'si** |
| Bitcoin yaklaşık −%20 | teminat bitti — **likidasyon** |

Dikkat: fiyat bir ay boyunca hiç kıpırdamasa bile, sadece fonlama ve komisyonlardan yaklaşık %5 zarardasınız. Piyasa çok heyecanlıyken fonlama birkaç kat daha yüksek olabilir.

Bitcoin şu anda: {{price:btc}}, rekorundan {{fromath:btc}}. En büyük trader'lar perp'lerde ne yapıyor? Balinaların BTC'deki long ve short pozisyonları canlı: [Hyperliquid balina takipçisi]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Dikkat**
> - **Fonlamayı unutmak.** Bir perp'i haftalarca tutmak, işlem komisyonlarından daha pahalıya gelebilir. Bu, birkaç saatte bir ödediğiniz bir kiradır.
> - **Yüksek varsayılan kaldıraç.** Birçok uygulama vadeli işlem ekranını 10x–20x ile açar. İlk emirden önce düşürün.
> - **"Perp, coin almakla aynı şey".** Değil: hiçbir şeye sahip olmazsınız, kısa bir fiyat sıçramasında likide olabilirsiniz ve coini [kendi cüzdanınıza]({lang}/blog/how-to-withdraw-crypto-to-your-own-wallet/) çekemezsiniz.

## Düzenli alım yapıyorsanız bunun anlamı

Her ay biraz alıp tutuyorsanız — örneğin spot piyasada [Bitcoin]({lang}/btc/) — vadeli işlemlere ya da perp'lere ihtiyacınız yok. Spot alımda fonlama, vade ve likidasyon yoktur. Düzenleyiciler, kaldıraçlı ürün kullanan bireysel trader'ların çoğunun para kaybettiği konusunda defalarca uyarıyor; öğrenmek istiyorsanız küçücük, ayrı bir bütçe ve 1x kullanın.

WhatIfStack'te devam edin: büyük trader'ların perp pozisyonlarını nasıl açıp kapattığını [Hyperliquid balina takipçisinde]({lang}/trading/hyperliquid/) izleyin, [Trading merkezini]({lang}/trading/) okuyun, [borsaları]({lang}/exchanges/) karşılaştırın, paranızı [portföyünüzde]({lang}/me/) takip edin ve tüm dersleri [Öğren sayfasında]({lang}/learn/) bulun.

## Kaynaklar

- [CFTC: Crypto asset perpetual contracts — one-pager (Office of Customer Education and Outreach)](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [FIA MarketVoice: Explainer — perpetual futures contracts (24 Eylül 2025)](https://www.fia.org/marketvoice/articles/explainer-perpetual-futures-contracts)
- [Hyperliquid docs: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [ESMA: Product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Yatırım tavsiyesi değildir.*
