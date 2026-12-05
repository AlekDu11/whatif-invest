---
title: "Zarar durdur ve kâr al: stop-loss ve take-profit adım adım nasıl kurulur"
description: Stop-loss zararı sınırlamak için, take-profit kârı kilitlemek için otomatik satar. İkisini 5 adımda kurma, rakamlı bir örnek ve en büyük 3 hata.
date: 2026-12-05T13:45:00Z
category: learn
track: trading
step: 9
assets: btc, spy
stat: "1 : 2"
stat_label: risk/getiri örneği — 40 $ hedefleyip 20 $ riske atın; böylece 3 işlemin 2'sinde yanılıp yine başa baş kalabilirsiniz (komisyonlar hariç)
---
**Stop-loss ve take-profit nedir?** **Stop-loss** (zarar durdur), fiyat seçtiğiniz seviyeye düşerse otomatik satan emirdir; kötü bir işlem size yalnızca planladığınız kadara mal olur. **Take-profit** (kâr al), fiyat hedefinize yükseldiğinde otomatik satan emirdir; ekranı izlemeden kâr kilitlenir. İkisini de **işlemi açtığınız anda** kurun, sonra değil.

> **Özetle**
> - Stopu fikrinizin açıkça yanlış çıktığı yere koyun (örneğin bir destek seviyesinin hemen altına); rastgele bir yuvarlak rakama ya da "canınızı yakan" bir tutara değil.
> - Stop-loss bir **satışı** garanti eder, bir **fiyatı** değil: fiyat boşluğunda (gap) ya da çöküşte seviyenizin epey altında gerçekleşebilir.
> - Take-profit'e olan mesafeyi stopa olan mesafeyle karşılaştırın. 1 : 2'de 2 $ hedeflemek için 1 $ riske atarsınız.

Önce dürüst kısım: trading yapanların çoğu para kaybeder. Avrupa düzenleyicisi ESMA, CFD (fiyatlar üzerine kaldıraçlı bahisler) işlemi yapan bireysel hesapların %74–89'unun para kaybettiğini tespit etti. Stoplar ve hedefler sizi kârlı yapmaz — zararları küçük, kararları planlı tutar.

## Bir dakikada fikir

Alım yaptığınızda üç fiyat önemlidir:

- **Giriş** — aldığınız yer.
- **Stop-loss** — girişin altında. "Fiyat buraya gelirse fikrim yanlıştı; satıyorum."
- **Take-profit** — girişin üstünde. "Fiyat buraya gelirse memnunum; satıyorum."

ABD düzenleyicisinin yatırımcı sitesi, stop emrinin tetik fiyatına ulaşıldığında **piyasa emrine** dönüştüğünü açıklar — ilk bulunan fiyattan satar. **Stop-limit** emri ise limitli emre dönüşür: asla limitinizin altında satmaz ama hızlı bir düşüşte hiç satmayabilir. **İzleyen stop** (trailing stop) fiyat yükseldikçe yukarı çıkar (örneğin her zaman en yüksek fiyatın %10 altında) ve asla aşağı inmez.

**Risk/getiri oranı** iki mesafeyi karşılaştırır. Stop 2 $ uzakta, hedef 4 $ uzakta = 1 : 2.

## Adım adım: stop-loss ve take-profit kurun

1. **Adım 1 — Almadan önce karar verin.** Girişi, stopu ve hedefi yazın. Nerede yanılmış olacağınızı söyleyemiyorsanız işlemi açmayın.
2. **Adım 2 — Stopu mantıklı bir seviyeye koyun:** yakın tarihli bir dibin ya da fiyatın daha önce sektiği bir [destek seviyesinin]({lang}/blog/support-and-resistance/) biraz altına. Normal dalgalanmalar tetiklemesin diye küçük bir pay bırakın.
3. **Adım 3 — Pozisyon büyüklüğünü stoptan hesaplayın.** [%1 kuralını]({lang}/blog/position-size-and-the-1-percent-rule/) kullanın: kaybetmeyi kabul ettiğiniz para ÷ stopa mesafe = ne kadar alacağınız.
4. **Adım 4 — Hedefi belirleyin.** Stopun en az iki katı uzaklıkta bir seviye seçin (1 : 2); ideal olarak daha önce satıcıların ortaya çıktığı bir direnç seviyesinin yakınında. En yakın direnç bundan daha yakınsa, işlem buna değmeyebilir.
5. **Adım 5 — İki emri de uygulamaya girin.** Çoğu borsa ve aracı kurumda emir formunu açıp "TP/SL", "Zarar durdur / Kâr al" ya da "bracket emir" seçeneğini arayın; tetik fiyatlarını girin, ardından açık emirler listesinde ikisinin de gerçekten orada olduğunu kontrol edin. Örneğin Hyperliquid'de belgelerine göre TP/SL **mark price** (adil referans fiyat) üzerinden tetiklenir ve piyasa TP/SL emirleri %10'a kadar kaymayı kabul eder.

## Rakamlarla bir örnek

2.000 $'lık bir trading hesabınız var ve işlem başına %1 = **20 $** riske atıyorsunuz. Bir coin **50 $**'dan işlem görüyor; 47 $ civarından iki kez sekti.

| | Fiyat | Mesafe | 5 coin için sonuç |
|---|---|---|---|
| Giriş | 50 $ | — | 250 $ kullanıldı |
| Stop-loss | 46 $ | 4 $ aşağıda | **−20 $** (hesabın %1'i) |
| Take-profit | 58 $ | 8 $ yukarıda | **+40 $** (hesabın %2'si) |

Risk 4 $, getiri 8 $ → **1 : 2**. Şimdi bunu faydalı kılan hesap: 1 : 2'de yanıldığınızda 20 $ kaybeder, haklı çıktığınızda 40 $ kazanırsınız. 3 işlemde 2 zarar (−40 $) ve 1 kazanç (+40 $) = komisyonlardan önce başa baş. Çoğu zaman haklı olmanız gerekmez — ama komisyonlar ve kayma (planlanandan kötü fiyat almak) başa baş noktasını yukarı iter.

Bir de rakamlarla uyarı: gece kötü bir haber gelir ve coin **42 $**'dan açılırsa, 46 $'daki sade bir stop 42 $ civarından satar. O zaman zararınız 5 × 8 $ = 40 $ olur, planın iki katı. Bu yüzden öğrenirken pozisyonu küçük tutun ve kaldıraçtan uzak durun.

Karşılaştırma için Bitcoin şu an: {{price:btc}}, rekoruna göre {{fromath:btc}} — bu büyüklükteki hareketler, stopun sonra değil önceden konması gerektiğinin tam nedenidir.

> **⚠️ Dikkat**
> - Fiyat yaklaşınca **stopu aşağı çekmek** ("nasılsa toparlar"). Bu, planlanan %1'lik zararı %5'e ya da daha fazlasına çevirir. Stop yalnızca **yukarı** (kâra doğru) taşınabilir, asla aşağı değil.
> - **Çok dar stoplar.** Günde %5 oynayan bir coinde %0,5 uzaklıktaki stop normal gürültüyle tetiklenir. Seçmeden önce fiyatın genelde ne kadar oynadığına bakın.
> - **Kaldıraçla stopsuz işlem.** Borç parayla borsa, siz tepki veremeden pozisyonunuzu kapatabilir (likide edebilir). Bunun gerçek trader'ların başına nasıl geldiğini [Hyperliquid balina takipçisinde]({lang}/trading/hyperliquid/) görün.

## Düzenli alım yapıyorsanız bunun anlamı

Her ay biraz alıp yıllarca tutuyorsanız — geniş bir [S&P 500 fonu]({lang}/spy/) ya da [Bitcoin]({lang}/btc/) — genelde stop-loss'a ihtiyacınız **yoktur**: stop, her normal düşüşte sizi uzun vadeli planınızdan çıkarır. Stoplar ve hedefler, kısa vadeli işlemler için ayırdığınız ayrı ve küçük kasanın araçlarıdır. İki kasayı birbirinden ayrı tutun.

WhatIfStack'te devam edin: büyük trader'ların pozisyonlarının nasıl kapandığını [Hyperliquid balina takipçisinde]({lang}/trading/hyperliquid/) izleyin, [Trading merkezini]({lang}/trading/) okuyun, pozisyonlarınızı [portföyünüzde]({lang}/me/) takip edin ve tüm dersleri [Öğren sayfasında]({lang}/learn/) bulun.

## Kaynaklar

- [Investor.gov (SEC): yatırımcı bülteni — stop, stop-limit ve izleyen stop emirleri](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [ESMA: CFD'ler ve ikili opsiyonlara yönelik ürün müdahale önlemleri (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Hyperliquid belgeleri: kâr al ve zarar durdur emirleri (TP/SL)](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/take-profit-and-stop-loss-orders-tp-sl)
- [FINRA: sık gün içi alım satım — temel bilgiler](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Yatırım tavsiyesi değildir.*
