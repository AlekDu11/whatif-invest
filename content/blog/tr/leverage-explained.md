---
title: "Trading'de kaldıraç: nedir ve neden çoğu kişi onunla kaybeder"
description: Kaldıraç, borç parayla işlem yapmaktır — 10x'te %5'lik hareket paranızın %50'si eder. Nasıl çalışır, rakamlı örnek, düzenleyici verileri ve 3 hata.
date: 2026-12-06T13:45:00Z
category: learn
track: trading
step: 10
assets: btc, eth, spy
stat: 74–89%
stat_label: ESMA'nın 2018'de kaldıracı sınırlamadan önce incelediği verilerde para kaybeden bireysel CFD hesaplarının oranı
---
**Kaldıraç nedir?** Kaldıraç, kendi paranızın üstüne **borç parayla** işlem yapmak demektir. 10x kaldıraçla 100 $'lık paranız 1.000 $'lık bir pozisyonu kontrol eder. Bu durumda her fiyat hareketi **sizin** paranızı 10 kat sert vurur — kazançlarda da, kayıplarda da. Zarar teminatınızı yerse borsa işlemi otomatik olarak kapatır (buna **likidasyon** denir) ve para gider.

> **Özetle**
> - Kaldıraç yeteneğinizi değil sonucu çarpar: 10x'te aleyhinize %5'lik bir hareket paranızın %50'sine mal olur, ~%10'luk bir hareket ise hepsini silebilir.
> - Düzenleyiciler, kaldıraçlı ürün kullanan sıradan yatırımcıların çoğunun para kaybettiğini tespit etti; Avrupa bu yüzden kripto CFD'lerinde bireysel yatırımcılar için kaldıracı 2:1 ile sınırladı.
> - Komisyonlar ve fonlama, kendi paranız üzerinden değil **tüm** pozisyon üzerinden alınır — yani onlar da kaldıraçla birlikte büyür.

## Bir dakikada fikir

Kaldıraçlı bir işlemdeki kendi paranıza **teminat** (marjin — borcu güvenceye alan depozito) denir. Kalanını borsa ya da aracı kurum borç verir. "10x" ya da "10:1", pozisyonun teminatınızın 10 katı olduğu anlamına gelir.

- 10x'te pozisyon **+%10** → teminatınız **+%100**.
- 10x'te pozisyon **−%10** → teminatınız **−%100** — likidasyon; genelde biraz daha erken bile olur, çünkü borsa küçük bir güvenlik payı tutar.

Kaldıraç farklı adlarla karşınıza çıkar: **kredili işlem / marjin ticareti** (daha çok hisse almak için aracı kurumdan borç almak), kripto borsalarındaki **vadeli ve süresiz (perpetual) kontratlar** ve **CFD'ler** (fark sözleşmeleri — aracı kurumların sattığı, bir fiyat üzerine bahisler). SEC'in yatırımcı sitesine göre ABD'de bir aracı kurum genelde hisse alımınızın en fazla %50'sini borç verebilir (yani yaklaşık 2x) ve hesabınız çok düşerse hisselerinizi size sormadan satabilir. Kripto borsaları ise sık sık 50x, 100x ya da daha fazlasını sunar.

Avrupa düzenleyicisi ESMA 2018'de bireysel müşteriler için CFD kaldıracını sınırladı: büyük döviz çiftlerinde **30:1**, altın ve büyük endekslerde **20:1**, tekil hisselerde **5:1** ve kripto paralarda **2:1**; ayrıca teminatınız gereken tutarın yarısına düştüğünde otomatik kapanış ve yatırdığınızdan fazlasını kaybetmeye karşı koruma getirdi.

## Adım adım: kaldıraç kullanmadan önce

1. **Adım 1 — Kaldıraç ayarını bulun.** Vadeli işlem ekranında genelde emir formunun yanında "10x" ya da "Cross 20x" gibi bir düğmedir. Her şeyden önce onu **1x–2x**'e indirin; birçok uygulama yüksek bir varsayılanla başlar.
2. **Adım 2 — "İzole" (isolated) teminatı seçin.** İzole, yalnızca bu işlemdeki paranın kaybedilebileceği anlamına gelir; "cross" ise zarardaki bir işlemi açık tutmak için tüm hesap bakiyenizi kullanabilir.
3. **Adım 3 — Likidasyon fiyatını okuyun.** Emir formu, onaylamadan önce "Liq. price" değerini gösterir. Kendinize sorun: bugünkü fiyattan ne kadar uzakta? Normal günlük dalgalanmalar ona ulaşabiliyorsa işlem çok büyüktür.
4. **Adım 4 — Büyüklüğü kaldıraçtan değil stoptan hesaplayın.** Nereden çıkacağınıza karar verin (bkz. [stop-loss ve take-profit]({lang}/blog/stop-loss-and-take-profit/)) ve o stoptaki zararı hesabınızın yaklaşık %1'inde tutun ([%1 kuralı]({lang}/blog/position-size-and-the-1-percent-rule/)).
5. **Adım 5 — Maliyetleri kontrol edin.** İşlem komisyonuna ve fonlama oranına (funding rate — süresiz kontratlarda long ve short taraflar arasındaki düzenli ödeme) bakın. Bunlar tüm pozisyon üzerinden alınır.

## Rakamlarla bir örnek

**1.000 $**'ınız var ve Bitcoin 100.000 $'dan işlem görüyor (hesap kolay olsun diye yuvarlak sayı).

| | Kaldıraçsız | 10x kaldıraç |
|---|---|---|
| Pozisyon büyüklüğü | 1.000 $ | 10.000 $ |
| Bitcoin **+%5** | +50 $ (+%5) | +500 $ (+%50) |
| Bitcoin **−%5** | −50 $ (−%5) | −500 $ (−%50) |
| Bitcoin **−%10** | −100 $ (−%10) | yaklaşık −1.000 $ — **likidasyon** |
| Açılışta %0,05 + kapanışta %0,05 komisyon | 1 $ | 10 $ |

Kaldıraçsız, %10'luk bir düşüş kötü bir gündür ve bekleyebilirsiniz. 10x'te aynı düşüş işlemi bitirir — fiyat ertesi sabah tamamen toparlansa bile.

Gerçek hareketler ne kadar büyük? Bitcoin şu anda: {{price:btc}}, rekorundan {{fromath:btc}}. Tarihinde %5–10'luk günlük dalgalanmalar defalarca yaşandı.

En büyük trader'lar şu anda kaldıraçla ne yapıyor? Balinaların BTC'deki long ve short pozisyonları, canlı: [Hyperliquid balina takipçisi]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Dikkat**
> - **"100x" reklamları.** Yüksek maksimum kaldıraç bir pazarlama rakamıdır. 100x'te aleyhinize %1'lik bir hareket pozisyonu likide edebilir.
> - **Zarardaki işlemi kurtarmak için para eklemek.** Likidasyondan kaçmak için teminat eklemek çoğu zaman yalnızca nihai zararı büyütür.
> - **"Sinyalleri" ve kaldıraç gurularını kopyalamak.** +%500'lük işlemlerin ekran görüntüleri likide olan hesapları gizler. Kimse size kâr vaat edemez.

## Düzenli alım yapıyorsanız bunun anlamı

Her ay biraz alıp tutuyorsanız — örneğin [Bitcoin]({lang}/btc/) ya da bir [S&P 500 fonu]({lang}/spy/) — kaldıraca hiç ihtiyacınız yok. Kaldıraç olmadan likide edilemezsiniz: bir çöküş canınızı yakar ama aldığınız şey hâlâ sizindir ve bekleyebilirsiniz. Kaldıraç uzun vadeli bir planı zamana karşı bir yarışa çevirir. Trading öğrenmek istiyorsanız küçük, ayrı bir kasa ve 1x ile başlayın.

WhatIfStack'te devam edin: büyük trader'ların kaldıraçlı pozisyonlarının nasıl açılıp kapandığını [Hyperliquid balina takipçisinde]({lang}/trading/hyperliquid/) görün, [Trading merkezini]({lang}/trading/) okuyun, [borsaları]({lang}/exchanges/) karşılaştırın, paranızı [portföyünüzde]({lang}/me/) takip edin ve tüm dersleri [Öğren sayfasında]({lang}/learn/) bulun.

## Kaynaklar

- [ESMA: ESMA, bireysel yatırımcıları korumak için ikili opsiyonları yasaklama ve CFD'leri kısıtlama kararı aldı (Mart 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [ESMA: ESMA, CFD'ler ve ikili opsiyonlar için nihai ürün müdahale önlemlerini kabul etti (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)
- [Investor.gov (SEC): yatırımcı bülteni — kredili (marjin) hesapları anlamak](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-understanding-margin-accounts)
- [FINRA: kredili (marjin) hesaplar — temel konular](https://www.finra.org/rules-guidance/key-topics/margin-accounts)

*Yatırım tavsiyesi değildir.*
