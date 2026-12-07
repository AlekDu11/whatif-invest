---
title: "Fonlama oranı: süresiz kontrat tutarken neden ödersiniz ya da kazanırsınız"
description: Fonlama oranı, long ve short'lar arasında birkaç saatte bir yapılan küçük bir ödemedir. Nasıl çalışır, nerede görülür, örnek ve 3 pahalı hata.
date: 2026-12-07T02:25:00Z
category: learn
track: trading
step: 12
assets: btc, eth, hype
stat: %10,95
stat_label: yılda — Binance'in varsayılan fonlama oranı olan 8 saatte bir %0,01'in, 365 gün boyunca her ödemede ödenirse ulaştığı toplam (Binance fonlama kuralları)
---
**Fonlama oranı nedir?** Bir [süresiz kontratın]({lang}/blog/futures-and-perpetual-contracts/) trader'larının birkaç saatte bir birbirine yaptığı küçük bir ödemedir. Oran **pozitif** olduğunda yükselişe oynayanlar (**long'lar**) düşüşe oynayanlara (**short'lara**) öder; **negatif** olduğunda short'lar long'lara öder. Borsa bunu, perp fiyatını gerçek (spot) fiyata yakın tutmak için kullanır.

> **Özetle**
> - Fonlama, yatırdığınız teminat üzerinden değil, **pozisyonun tamamı** üzerinden hesaplanır — [kaldıraçla]({lang}/blog/leverage-explained/) teminatınızı hızla eritebilir.
> - Fonlamayı yalnızca fonlama anında pozisyonunuz açıksa ödersiniz ya da alırsınız.
> - Çok yüksek bir fonlama oranı, bir tarafın kalabalıklaştığını gösterir — bu bir uyarıdır, işlem sinyali değil.

## Fonlama neden var

Normal bir vadeli kontratın bitiş tarihi vardır, bu yüzden o gün fiyatı gerçek fiyatla buluşmak zorundadır. Süresiz kontrat hiç bitmez, bu yüzden başka bir "mıknatısa" ihtiyaç duyar. O mıknatıs fonlamadır:

- Çok fazla alıcı → perp spot fiyatın **üzerinde** işlem görür → fonlama pozitife döner → long'lar short'lara öder → long tutmak pahalılaşır ve fiyat aşağı çekilir.
- Çok fazla satıcı → perp spot fiyatın **altında** işlem görür → fonlama negatife döner → short'lar long'lara öder.

## Rakamlar nasıl işler

Binance vadeli işlemlerinde fonlama varsayılan olarak her **8 saatte** bir ödenir (00:00, 08:00 ve 16:00 UTC). Oranın iki parçası vardır: günde %0,03'lük (8 saatte %0,01) sabit bir **faiz kısmı** ve bir **prim** — perp fiyatının endeks fiyatından ne kadar uzak olduğu. Sakin piyasalarda oran çoğu zaman tam %0,01'de durur. Oran üst sınırına ulaştığında Binance aralığı 1 saate indirebilir. Hyperliquid'de fonlama **her saat** ödenir.

Gerçekten ihtiyacınız olan formül basit:

**Fonlama ödemesi = pozisyon büyüklüğü × fonlama oranı**

Borsa fonlamadan komisyon almaz — para bir trader grubundan diğerine geçer.

## Adım adım: işlem açmadan önce fonlamayı kontrol etmek

1. **Adım 1 — Fonlama satırını bulun**; perp ekranında fiyatın yanında: örneğin "Funding / Countdown 0.0100% 03:12:45". Geri sayım, bir sonraki ödemeye kalan süreyi gösterir.
2. **Adım 2 — İşarete bakın.** Artı = long'lar öder. Eksi = short'lar öder. Long açmayı planlıyorsanız ve fonlama + ise, ödeyen sizsiniz.
3. **Adım 3 — Aralığı kontrol edin.** 8 saat mi, 4 saat mi, 1 saat mi? Birçok uygulama bunu "Kontrat detayları" bölümünde gösterir. Saatte %0,01, 8 saatte %0,01'in sekiz katıdır.
4. **Adım 4 — Planınız için hesap yapın.** Pozisyon büyüklüğü × oran × pozisyonu tuttuğunuz süredeki ödeme sayısı. Sonucu pozisyonla değil, teminatınızla karşılaştırın.
5. **Adım 5 — Geçmişe bakın.** Çoğu borsa fonlama geçmişini grafikle gösterir. Fonlama normalin çok üzerine fırladıysa piyasa bir tarafta kalabalıklaşmıştır ve o tarafa karşı sert hareketler (ve likidasyonlar) daha olasıdır.

## Rakamlarla bir örnek

**1.000 $** teminatla (10x) **10.000 $** değerinde bir **long** BTC perp açıyorsunuz. Hesap kolay olsun diye yuvarlak sayılar.

| Fonlama oranı (8 saatte bir) | Ödeme başına | Günlük (3 ödeme) | 30 gün | 1.000 $ teminatınızdaki payı |
|---|---|---|---|---|
| +%0,01 (sakin piyasa) | 1 $ | 3 $ | 90 $ | **%9** |
| +%0,05 (coşkulu piyasa) | 5 $ | 15 $ | 450 $ | **%45** |
| −%0,01 (short'lar öder) | size +1 $ | +3 $ | +90 $ | +%9 |

Sakin bir piyasada bile bir ay tutulan 10x long, yalnızca fonlamada teminatınızın yaklaşık %9'una mal olur — işlem komisyonlarından önce ve fiyat hiç oynamadan. Bir yılda 8 saatte bir %0,01, pozisyonun tamamının %10,95'ine ulaşır.

Bitcoin şu anda: {{price:btc}}. En büyük trader'lar perp'lerde ne yapıyor? Balinaların BTC'deki long ve short pozisyonları, canlı: [Hyperliquid balina takipçisi]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Dikkat**
> - **Çarpanı unutmak.** %0,01 çok küçük görünür, ama pozisyonun tamamı üzerinden alınır. 10x kaldıraçta bu, her ödemede paranızın %0,1'i demektir.
> - **Negatif fonlamayı körü körüne "toplamak".** Short pozisyonda fonlama almak, fiyat size karşı %10 sıçrarsa hiçbir işe yaramaz. Fiyat riski ödemeden çok daha büyüktür.
> - **Yüksek fonlamayı işlem sinyali saymak.** Yönü değil, kalabalığı gösterir. Kalabalık bir piyasa, teminatınızın dayanabileceğinden daha uzun süre öyle kalabilir. Her işlemin büyüklüğünü [%1 kuralıyla]({lang}/blog/position-size-and-the-1-percent-rule/) belirleyin ve bir [zarar durdur]({lang}/blog/stop-loss-and-take-profit/) koyun.

Bireysel trader'ların çoğu kaldıraçlı ürünlerde para kaybeder — Avrupa düzenleyicisi ESMA, 2018'de bu ürünleri kısıtlarken bireysel CFD hesaplarının %74–89'unun para kaybettiğini tespit etti. Fonlama bunun üzerine eklenen bir maliyettir.

## Düzenli alım yapıyorsanız bunun anlamı

Spot piyasada her ay biraz coin alıyorsanız hiçbir zaman fonlama ödemezsiniz: kontrat yok, vade yok, likidasyon yok. Fonlama yalnızca süresiz kontratlarla işlem yapanlar için bir maliyettir. Piyasanın havasını anlamak istiyorsanız fonlamaya bakmak yine de faydalıdır — sadece bilgi olarak.

WhatIfStack'te devam edin: balinaların daha çok long mu short mu olduğunu [Hyperliquid balina takipçisinde]({lang}/trading/hyperliquid/) görün, [Trading merkezini]({lang}/trading/) okuyun, [borsaları]({lang}/exchanges/) karşılaştırın, [Bitcoin]({lang}/btc/) sayfasına bakın ve tüm dersleri [Öğren sayfasında]({lang}/learn/) bulun.

## Kaynaklar

- [Binance: Introduction to Binance Futures funding rates](https://www.binance.com/en/support/faq/360033525031)
- [Hyperliquid docs: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [CFTC: Crypto asset perpetual contracts — one-pager](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [ESMA: Product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Yatırım tavsiyesi değildir.*
