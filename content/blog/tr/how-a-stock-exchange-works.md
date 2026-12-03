---
title: "Borsa nasıl çalışır: NYSE, Nasdaq, işlem saatleri ve kodlar"
description: Borsa alıcı ile satıcıyı buluşturur. NYSE ve Nasdaq nasıl çalışır, ABD işlem saatleri (New York saatiyle 9:30–16:00), hisse kodları ve T+1 takas.
date: 2026-12-03T16:10:00Z
category: learn
track: stocks
step: 6
assets: spy, aapl, nvda, msft, toyota
stat: 9:30–16:00
stat_label: NYSE ve Nasdaq'ın normal işlem saatleri, New York saatiyle
---
**Borsa nasıl çalışır?** Borsa, hisse alıcılarının ve satıcılarının buluştuğu bir pazardır. Doğrudan borsada işlem yapmazsınız: aracı kurumunuzun uygulamasında "Al"a basarsınız, aracı kurum emrinizi borsaya gönderir ve bir bilgisayar onu o fiyattan satmak isteyen biriyle eşleştirir. Genellikle saniyenin çok küçük bir kısmında.

> **Öne çıkanlar**
> - Dünyanın en büyük iki borsası New York'tadır: **NYSE** (New York Borsası, 1792'de kuruldu) ve **Nasdaq** (ilk elektronik hisse piyasası, 1971). Neredeyse her ülkenin de kendi borsası vardır.
> - ABD'de normal işlemler **New York saatiyle 9:30–16:00** arasında, pazartesiden cumaya, tatiller hariç yapılır. Bu saatler dışında fiyat bir sonraki açılışta sıçrayabilir.
> - Her şirketin kısa bir kodu vardır: **ticker** ya da hisse kodu (Apple = AAPL). Almadan önce kodu *ve* borsayı kontrol edin, çünkü benzer isimler kolayca karışır.

## Borsa aslında ne yapar

Hisseleri size satan borsanın kendisi değildir. Borsa, katı kuralları olan bir **buluşma yeridir**:

- Şirketleri **kote eder**: hisselerinin işlem görmesini isteyen bir şirket borsanın kurallarına uymalı ve rapor yayımlamalıdır.
- **Emirleri eşleştirir**: alış ve satış emirleri emir defterinde bekler (insanların almak ve satmak istediği tüm fiyatların listesi — [Emir defteri ve spread]({lang}/blog/order-book-and-spread/) dersine bakın). Alıcının fiyatı satıcınınkiyle buluştuğunda işlem gerçekleşir.
- **Fiyatları yayımlar**: her işlem, grafiklerde ve sayfalarımızda gördüğünüz yeni "son fiyat" olur.

**Aracı kurumunuz** (hesabınızın olduğu uygulama ya da banka) aradaki kişidir: paranızı ve hisselerinizi tutar ve emirlerinizi borsaya gönderir.

## Büyük borsalar sade bir dille

- **NYSE** — 17 Mayıs 1792'de, 24 aracının Wall Street'te bir ağacın altında "Buttonwood Anlaşması"nı imzalamasıyla başladı. Pek çok köklü dev burada işlem görür.
- **Nasdaq** — 8 Şubat 1971'de, işlem salonu olmayan dünyanın ilk elektronik hisse piyasası olarak işlemlere başladı. [Apple]({lang}/aapl/), [Nvidia]({lang}/nvda/) ve [Microsoft]({lang}/msft/) gibi pek çok teknoloji şirketi burada işlem görür.
- **Yerel borsanız** — Tokyo, Londra, Frankfurt, Şanghay, Mumbai, São Paulo, İstanbul ve daha birçoğu. Her birinin kendi para birimi, saatleri ve tatilleri vardır. Örnek: [Toyota]({lang}/toyota/) Tokyo'da yen ile işlem görür.

Sıradan bir yatırımcı için NYSE ile Nasdaq arasında neredeyse fark yoktur: aynı aracı kurum uygulaması ikisinde de hisse alır ve fiyat aynıdır.

## İşlem saatleri

NYSE ve Nasdaq'ta normal işlemler ("core hours") **New York saatiyle 9:30–16:00** (ET) arasında, pazartesiden cumaya yapılır. Pek çok aracı kurum ayrıca **piyasa öncesi** (4:00'ten itibaren) ve **piyasa sonrası** (20:00'ye kadar) işlem de sunar. Bu ek saatlerde daha az kişi işlem yapar; bu yüzden alış ve satış fiyatı arasındaki fark daha geniştir ve fiyat daha kolay sıçrar.

Borsalar resmî tatillerde kapalıdır (örneğin ABD'de Noel ve Şükran Günü). Kripto farklıdır: haftanın 7 günü, 24 saat işlem görür.

İpucu: saatleri kendi saat diliminize çevirin. Örneğin New York'ta 9:30, İstanbul'da kışın 17:30, ABD'de yaz saatinde 16:30'dur (Türkiye saatini değiştirmez). Berlin'de yılın büyük bölümünde 15:30, Tokyo'da ise kışın 23:30'dur (ABD yazında 22:30, çünkü Japonya da saatini değiştirmez). Avrupa ile fark, saatler farklı tarihlerde değiştiği için ilkbahar ve sonbaharda birkaç hafta kayar.

## Hisse kodları: kısa isimler

**Ticker** (hisse kodu), bir borsadaki tek bir hissenin kısa kodudur: AAPL Apple, NVDA Nvidia, SPY ise en eski S&P 500 fonudur. Başka ülkelerde kodlar sayı olabilir (Tokyo'da Toyota 7203'tür) ya da borsa eki taşıyabilir (bazı sitelerde "SAP.DE", Almanya'daki SAP demektir). Aynı şirket farklı para birimleriyle birkaç borsada işlem görebilir; bu yüzden her zaman ikisini de kontrol edin.

## Adım adım: bir hissenin telefonunuzdan borsaya yolculuğu

1. **Adım 1 — Şirketi bulun:** WhatIfStack'te örneğin [Apple]({lang}/aapl/). Üstte kodu, borsayı ve para birimini görürsünüz. Şu anki fiyat: {{price:aapl}}.
2. **Adım 2 — Piyasanın açık olup olmadığını kontrol edin.** New York'ta saat 22:00 ise gördüğünüz fiyat son işlem ya da piyasa sonrası fiyattır, normal seansın canlı fiyatı değil.
3. **Adım 3 — Aracı kurum uygulamasına kodu yazın** ve şirket adının ve borsanın tuttuğunu kontrol edin.
4. **Adım 4 — Emir türünü seçin.** Limit emir (yalnızca sizin fiyatınızdan ya da daha ucuza alım) piyasa kapalıyken ya da dalgalıyken sizi korur. Bkz. [Emir türleri: piyasa, limit, stop]({lang}/blog/order-types-market-limit-stop/).
5. **Adım 5 — "Al"a basın.** Aracı kurum emri gönderir, borsa eşleştirir ve işlem tamamlanır.
6. **Adım 6 — Takası bekleyin.** ABD'de 28 Mayıs 2024'ten beri bir işlem **bir iş günü sonra — T+1** "takas edilir" (hisseler ve para resmî olarak el değiştirir). Pazartesi alırsınız, takas salı günü olur. Bu tarihten önce iki gün sürüyordu.

## Bir örnek

Türkiye'de yaşıyorsunuz ve bir Apple hissesi almak istiyorsunuz. Aracı kurum uygulamanızı İstanbul saatiyle 10:00'da açıyorsunuz: ABD piyasası kapalı (kışın İstanbul saatiyle 17:30'da, ABD'de yaz saatinde 16:30'da açılıyor). Şimdi piyasa emri verirseniz, açılış hangi fiyatı getirirse o fiyattan gerçekleşir — belki dünkü kapanıştan daha yüksek. Daha iyisi: ödemeye razı olduğunuz fiyattan limit emir verin ya da açılışı bekleyip canlı fiyata bakın. Bunun yerine tüm büyük ABD şirketlerinden bir parçaya aynı anda sahip olmak isterseniz [SPY]({lang}/spy/) gibi bir ETF'e bakın — [S&P 500 nedir]({lang}/blog/what-is-the-sp-500/) dersinde anlatılıyor.

> **⚠️ Dikkat**
> - **Yanlış kod.** Benzer isimler ve kodlar vardır (dolandırıcı reklamlarda sahte "benzer" şirketler de). "Al"a basmadan önce emir ekranında adı, borsayı ve para birimini kontrol edin.
> - **Piyasa kapalıyken ya da yeni açılırken piyasa emri.** İlk dakikalar ve piyasa öncesi/sonrası işlemler dalgalı olabilir. Limit emir ödeyeceğiniz en yüksek fiyatı belirler.
> - **Döviz ve ücretleri unutmak.** Avrupa'dan ya da Asya'dan bir ABD hissesi almak, çoğu zaman aracı kurum komisyonunun üstüne bir döviz çevirme ücreti demektir. İkisini de aracı kurumun fiyat listesinde kontrol edin.

## Düzenli alım yapıyorsanız bunun anlamı

Her ay biraz alıyorsanız borsa saatleri pek önemli değildir: bir gün seçin, aracı kurum uygulamanızda limit emir ya da düzenli alım talimatı verin ve çalışmaya bırakın. Faydalı alışkanlık, piyasanızın ne zaman açıldığını bilmektir; böylece gece oluşan bir fiyat sıçraması sizi şaşırtmaz.

WhatIfStack'te devam edin: her borsanın en büyük şirketlerini [en büyük şirketler]({lang}/largest-companies/) sayfasında görün, tüm [hisselere]({lang}/stocks/) göz atın, bu hafta kimin bilanço açıkladığını [bilanço takviminde]({lang}/earnings-calendar/) kontrol edin ve tüm dersleri [Öğren]({lang}/learn/) bölümünde bulun.

## Kaynaklar

- [NYSE: işlem bilgileri ve saatler](https://www.nyse.com/trade/trading-information)
- [NYSE: tatiller ve işlem saatleri](https://www.nyse.com/trade/hours-calendars)
- [NYSE: NYSE'nin tarihi (Buttonwood Anlaşması, 1792)](https://www.nyse.com/history-of-nyse)
- [Nasdaq: 50 yıllık piyasa yeniliği (ilk işlemler 8 Şubat 1971)](https://www.nasdaq.com/articles/nasdaq%3A-50-years-of-market-innovation-2021-02-11)
- [SEC / Investor.gov: yeni T+1 takas döngüsü — yatırımcıların bilmesi gerekenler (Mayıs 2024)](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/new-t1-settlement-cycle-what-investors-need-know-investor-bulletin)

*Yatırım tavsiyesi değildir.*
