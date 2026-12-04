---
title: "Hareketli ortalamalar (MA 50 ve MA 200) jargonsuz anlatım"
description: Hareketli ortalama, son N günün ortalama fiyatının çizgi hâlidir. 4 adımda MA 50/200 ekleme, altın kesişim ve ölüm kesişimi, gerçek bir örnek, 3 hata.
date: 2026-12-04T03:50:00Z
category: learn
track: trading
step: 6
assets: btc, spy
stat: 14 Nisan 2025
stat_label: S&P 500'ün "ölüm kesişimi" — Haziran 2025 sonunda endeks yine rekordaydı
---
**Hareketli ortalama nedir?** Son N günün (örneğin 50 ya da 200) ortalama kapanış fiyatıdır; her gün yeniden hesaplanır ve grafiğin üstünde yumuşak bir çizgi olarak çizilir. Günlük gürültüyü gizler, böylece trendin yönünü görürsünüz — ama geçmiş fiyatlardan oluştuğu için her zaman geç tepki verir.

> **Öne çıkanlar**
> - **MA 50** = son 50 günlük kapanışın ortalaması (kısa trend). **MA 200** = son 200'ün ortalaması (uzun trend).
> - Fiyatın yükselen bir MA 200'ün **üstünde** olmasına genelde yükseliş trendi, düşen bir MA 200'ün **altında** olmasına düşüş trendi denir.
> - **Altın kesişim** (MA 50, MA 200'ü yukarı keser) ve **ölüm kesişimi** (aşağı keser) ünlü sinyallerdir — ama geç gelir ve sık sık yanılır. Alım ya da satım emri değildir.

## Nasıl çalışır, bir dakikada

Son 5 kapanış fiyatını alın: 10, 11, 12, 11, 13. Toplayın (57) ve 5'e bölün: 5 günlük ortalama 11,4. Yarın en eski fiyatı çıkarır, en yenisini ekler ve yeniden hesaplarsınız — ortalama "hareket eder". Her gün bir nokta koyarsanız bir çizgi elde edersiniz.

Bu bir **basit hareketli ortalamadır (SMA)**. Bir de son günlere daha çok ağırlık veren ve bu yüzden biraz daha hızlı dönen **üstel hareketli ortalama (EMA)** vardır. Fidelity ikisini de anlatır ve 50 günlüğün son hareketleri daha yakından izlediğini, 200 günlüğün ise uzun vadeli trendi yumuşattığını belirtir.

## Adım adım: grafiğe MA 50 ve MA 200 ekleyin

1. **Adım 1 — Bir grafik açın,** örneğin [Bitcoin]({lang}/btc/) ya da S&P 500 fonu [SPY]({lang}/spy/), ve **günlük** zaman dilimini ("1D") seçin.
2. **Adım 2 — TradingView grafiğinin üstündeki "Göstergeler"e basın,** "Moving Average" yazın ve "Moving Average"ı (basit) seçin. Bunu iki kez yapın.
3. **Adım 3 — Uzunluğu ayarlayın.** Her çizginin adının yanındaki dişli simgesine tıklayın: birini **50**, diğerini **200** yapın. Farklı renkler verin.
4. **Adım 4 — Üç şeye bakın:**
   - Fiyat MA 200'ün **üstünde mi altında mı**?
   - MA 200 **yukarı mı bakıyor, yatay mı, aşağı mı**?
   - Çizgiler **birbirine göre** nerede? MA 50'nin MA 200'ün üstünde olması genelde son trendin uzun trendden güçlü olduğu anlamına gelir.
5. **Adım 5 — Çizgileri duvar değil bölge olarak görün.** Fiyat büyük bir hareketli ortalamanın yakınında sık sık duraklar ([destek ya da direnç]({lang}/blog/support-and-resistance/) gibi davranabilir), ama bazen de içinden dümdüz geçer.

## Gerçek bir örnek: 2025'te S&P 500

Nisan 2025 başında yeni gümrük tarifelerinin açıklanmasının ardından ABD hisseleri sert düştü. **14 Nisan 2025**'te S&P 500'ün 50 günlük ortalaması 200 günlüğün altına indi — bir "ölüm kesişimi". Bu sinyalle satanlar, düşüşün büyük kısmı çoktan yaşandıktan sonra sattı: Haziran 2025 sonunda endeks yeniden tarihi zirvesindeydi ve 50 günlük çizgi 200 günlüğün üstüne geri geçmek üzereydi.

Tarih iki yönde de işler. Ölüm kesişimleri 2000 ve 2007–2008 ayı piyasalarından önce de görüldü; Mart 2022'deki ölüm kesişiminin yeniden altın kesişime dönmesi ise yaklaşık 11 ay sürdü. Tek bir kesişim trendde *ne olduğunu* söyler, *ne olacağını* değil.

Bitcoin'in şu anki fiyatı: {{price:btc}}. İki çizgiyi grafiğine ekleyin ve bugün nerede olduklarına bakın.

En büyük traderlar şu an BTC'de ne yapıyor? Balinaların long ve short pozisyonları, canlı: [Hyperliquid balina takipçisi]({lang}/trading/hyperliquid/).

{{whales:BTC}}

> **⚠️ Dikkat**
> - **Her kesişimde işlem açmak.** Yatay bir piyasada fiyat ortalamaları tekrar tekrar keser ve her seferinde küçük bir zarar artı komisyon demektir. Hareketli ortalamalar net trendlerde en iyi çalışır; dalgalı piyasalarda çok sayıda yanlış sinyal verir.
> - **Geciktiklerini unutmak.** 200 günlük çizgi aylar önce olan şeylere tepki verir. Döndüğünde hareketin büyük kısmı çoğu zaman bitmiştir.
> - **"Trend yukarı" diye kaldıraç eklemek.** Borç para, fiyatın ortalamaya normal bir geri dönüşünü likidasyona çevirir. Avrupa düzenleyicisi ESMA, bireysel CFD hesaplarının %74–89'unun para kaybettiğini tespit etti — çoğu kaldıraç kullanarak.

## Düzenli alım yapıyorsanız bunun anlamı

Her ay sabit bir tutar yatırıyorsanız kesişimlere hiç ihtiyacınız yok. Yine de MA 200 sakin bir gerçeklik kontrolü olabilir: fiyatın çok üstünde olması güçlü bir yükselişten sonra aldığınız, altında olması zayıf bir dönemde aldığınız anlamına gelir — bu da uzun vadeli düzenli alıcı için aynı parayla daha çok birim demektir. Plana sadık kalın.

WhatIfStack'te sırada: [trading merkezini]({lang}/trading/) keşfedin, [Hyperliquid balina takipçisinde]({lang}/trading/hyperliquid/) canlı pozisyonları izleyin, varlıkları [izleme listenize]({lang}/me/) ekleyin ve tüm dersleri [Öğren sayfasında]({lang}/learn/) bulun.

## Kaynaklar

- [Fidelity: How to use moving averages](https://www.fidelity.com/viewpoints/active-investor/moving-averages)
- [Nasdaq / MarketBeat: S&P 500 and Nasdaq-100 flashed death crosses (April 2025)](https://www.nasdaq.com/articles/sp-500-and-nasdaq-100-flashed-death-crosses-should-you-worry)
- [ESMA: product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Yatırım tavsiyesi değildir.*
