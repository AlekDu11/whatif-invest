---
title: "Pozisyon büyüklüğü ve %1 kuralı: bir işlemde ne kadar risk almalı"
description: %1 kuralı: işlem kötü giderse hesabınızın en fazla %1'ini kaybedersiniz. Pozisyon büyüklüğünü 5 adımda hesaplama, örnek ve en büyük 3 hata.
date: 2026-12-05T03:50:00Z
category: learn
track: trading
step: 8
assets: btc, spy
stat: −9.6%
stat_label: her birinde %1 riskle arka arkaya 10 zararlı işlemden sonra hesap — işlem başına %10'da −%65 olurdu
---
**Bir işlemde ne kadar risk almalısınız?** Pek çok trading rehberi **%1 kuralını** kullanır: işlem ters gider ve zarar durdurma (stop-loss) emriniz çalışırsa, tüm trading hesabınızın en fazla %1'ini kaybedersiniz. **Pozisyon büyüklüğü** (ne kadar aldığınız) bu sınırdan hesaplanır — ne kadar emin hissettiğinizden değil.

> **Özetle**
> - **Risk ≠ pozisyon büyüklüğü.** Risk, stop-loss çalışırsa kaybedeceğiniz miktardır; pozisyonun kendisi hesabın %1'inden çok daha büyük olabilir.
> - **Formül:** pozisyon büyüklüğü = (hesap × %1) ÷ (giriş fiyatı − stop fiyatı).
> - İşlem başına küçük risk, kötü bir seriyi atlatmanızı sağlar: %1 ile arka arkaya 10 kayıp hesabın yaklaşık %9,6'sına; %10 ile yaklaşık %65'ine mal olur.

Önce dürüst olalım: trading yapanların çoğu para kaybeder. Avrupa düzenleyicisi ESMA, bireysel CFD hesaplarının (CFD: fiyat üzerine kaldıraçlı bahis) %74–89'unun zarar ettiğini tespit etti. %1 kuralı sizi kârlı yapmaz — yalnızca tek bir kötü fikrin hesabınızı silmesini engeller.

## Bir dakikada fikir

**Stop-loss** (fiyat seçtiğiniz seviyeye düşerse otomatik satan emir), yanıldığınızı nerede kabul edeceğinizi belirler. Alış fiyatınızla stop arasındaki **mesafe**, coin ya da hisse başına ne kadar kaybedeceğinizi gösterir. Kaybetmeyi kabul ettiğiniz parayı bu mesafeye bölün; kaç coin ya da hisse alacağınızı bulursunuz.

Geniş stop → daha küçük pozisyon. Dar stop → daha büyük pozisyon. Riskteki para aynı kalır.

## Adım adım: pozisyon büyüklüğünü hesaplayın

1. **Adım 1 — Trading hesabınızın büyüklüğünü yazın.** Yalnızca trading için ayırdığınız para, birikiminiz değil. Örnek: **2.000 $**.
2. **Adım 2 — İşlem başına riskinizi seçin.** %1 yaygındır; yeni başlayanlar çoğu zaman %0,5 kullanır. 2.000 $'ın %1'i = **20 $**. Bu işlemde kaybetmeyi kabul ettiğiniz en fazla para budur.
3. **Adım 3 — Stop-loss'u almadan önce belirleyin.** Fikrinizin açıkça yanlış çıktığı yere koyun; örneğin grafikteki bir [destek seviyesinin]({lang}/blog/support-and-resistance/) hemen altına — rastgele yuvarlak bir sayıya değil.
4. **Adım 4 — Mesafeyi ölçün:** giriş fiyatından stopa kadar, coin ya da hisse başına.
5. **Adım 5 — Bölün:** riskteki para ÷ mesafe = kaç adet alınacağı. Sonra emri **ve stop-loss'u aynı anda** girin; hesabınız büyüdükçe ya da küçüldükçe %1'i yeniden hesaplayın.

## Rakamlarla bir örnek

2.000 $'ınız var ve **50 $**'dan işlem gören bir coin almak istiyorsunuz. Stopunuz **46 $**'da, fiyatın iki kez sekip döndüğü bir seviyenin altında.

| | Tutar |
|---|---|
| İşlem başına risk (2.000 $'ın %1'i) | 20 $ |
| Stopa mesafe (50 $ − 46 $) | coin başına 4 $ |
| Pozisyon büyüklüğü (20 $ ÷ 4 $) | **5 coin** |
| Kullanılan para (5 × 50 $) | 250 $ (hesabın %12,5'i) |

Fiyat 46 $'a düşerse 5 × 4 $ = 20 $ kaybedersiniz — tam %1 (artı küçük bir komisyon). **2.000 $'ın tamamını** aynı stopla aynı işleme koyan biri, tek bir fikirde 160 $, yani %8 kaybederdi.

Şimdi kayıp serisi. İyi trader'lar bile arka arkaya 10 kez kaybedebilir:

| İşlem başına risk | Arka arkaya 10 kayıptan sonra | Sadece geri dönmek için gereken kazanç |
|---|---|---|
| %1 | 0,99¹⁰ ≈ %90,4 kalır (−%9,6) | yaklaşık +%10,6 |
| %10 | 0,9¹⁰ ≈ %34,9 kalır (−%65) | yaklaşık +%187 |

Kuralın bütün amacı bu: kayıp ne kadar derinse, geri kazanmak o kadar zordur.

**Kaldıraç** (borç parayla işlem) risk hesabını değiştirmez: 10× kaldıraçla aynı 5 coinlik pozisyon için yalnızca 25 $ kendi paranız gerekir, ama stop çalışırsa yine 20 $ kaybedersiniz. Tehlike şu: çok fazla kaldıraçta borsa pozisyonunuzu stopunuzdan **önce** kapatabilir (likide edebilir). Gerçek trader'larda bunun nasıl göründüğünü [Hyperliquid balina takipçisinde]({lang}/trading/hyperliquid/) görün.

> **⚠️ Dikkat**
> - **Büyüklüğü hisle belirlemek.** «Çok eminim, büyük gireyim» — tek bir işlemin aylarca emeği silmesi tam böyle olur. Büyüklüğü stop mesafesi belirler, özgüveniniz değil.
> - **Fiyat yaklaşınca stopu uzaklaştırmak.** %1'iniz sessizce %3'e ya da %5'e dönüşür. Stopu almadan önce belirleyin ve dokunmayın.
> - **Stopun hep sizin fiyatınızdan çalışacağına inanmak.** ABD düzenleyicisinin yatırımcı sitesi uyarıyor: stop emri piyasa emrine dönüşür. Hızlı bir düşüşte ya da fiyat boşluğunda (gap) stopunuzun epey altında satılabilirsiniz. Buna pay bırakın.

## Düzenli alım yapıyorsanız bunun anlamı

Her ay biraz alıp tutuyorsanız — örneğin geniş bir [S&P 500 fonu]({lang}/spy/) ya da [Bitcoin]({lang}/btc/) — trading değil yatırım yapıyorsunuz: stop-loss da pozisyon formülü de yoktur; «risk kontrolünüz» yıllarca dokunmadan bırakabileceğiniz kadarını almaktır. %1 kuralı, kısa vadeli işlemler için ayırdığınız ayrı kasa içindir. İkisini birbirinden ayrı tutun.

WhatIfStack'te devam edin: büyük trader'ların pozisyonlarını nasıl büyüttüğünü ve kaybettiğini [Hyperliquid balina takipçisinde]({lang}/trading/hyperliquid/) görün, [Trading bölümünü]({lang}/trading/) okuyun, pozisyonlarınızı [portföyünüzde]({lang}/me/) izleyin ve tüm dersleri [Öğren sayfasında]({lang}/learn/) bulun.

## Kaynaklar

- [ESMA: CFD'ler ve ikili opsiyonlara yönelik ürün müdahalesi tedbirleri (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Investor.gov (SEC): Investor bulletin — stop, stop-limit and trailing stop orders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [FINRA: Frequent intraday trading — understanding the basics](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Yatırım tavsiyesi değildir.*
