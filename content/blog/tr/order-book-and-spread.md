---
title: "Emir defteri ve spread: nasıl okunur, adım adım"
description: Alım-satım ekranındaki yeşil ve kırmızı listeler ne anlama gelir, spread ve sığ emir defteri size nasıl para kaybettirir — örnek ve 3 hata.
date: 2026-12-02T15:25:00Z
category: learn
track: trading
step: 3
assets: btc, aapl
stat: 5%
stat_label: küçük bir coinin spreadi 0,095 / 0,100 iken 100 $'lık al-sat işleminde anında kaybedilen
---
**Emir defteri nedir?** Her fiyat seviyesinde almak için bekleyen herkesin (alış teklifleri, bid, genelde yeşil) ve satmak için bekleyen herkesin (satış teklifleri, ask, genelde kırmızı) canlı listesidir. **Spread**, en iyi alış teklifi ile en iyi satış teklifi arasındaki farktır — piyasa fiyatından her alıp sattığınızda ödediğiniz gizli bir maliyet.

> **Key takeaways**
> - En iyi ask, şu anda alabileceğiniz en düşük fiyattır; en iyi bid, şu anda satabileceğiniz en yüksek fiyattır.
> - Spread bir maliyettir: büyük bir coinde ya da büyük bir hissede çok küçüktür, küçük bir coinde %5 veya daha fazla olabilir.
> - Büyük bir piyasa emri defterdeki birkaç fiyat seviyesini "yer", bu yüzden ortalama fiyat ekranda gördüğünüzden kötü olur (kayma, slippage).

## Ekran, sade bir dille

Herhangi bir borsanın ya da aracı kurumun işlem ekranını açın, iki sütun sayı göreceksiniz:

- **Ask (kırmızı, üstte):** satıcıların fiyatları ve miktarları. En düşüğü **en iyi ask**.
- **Bid (yeşil, altta):** alıcıların fiyatları ve miktarları. En yükseği **en iyi bid**.
- **Ortadaki satır:** son işlem fiyatı — çoğu uygulamanın "fiyat" diye gösterdiği.
- **Derinlik** (her seviyede ne kadar bekliyor): uzun çubuk = çok emir, kısa çubuk = az emir. Birçok uygulama bir de **derinlik grafiği** çizer — iki "tepe" ve aralarındaki boşluk spreaddir.

Her **limit emri** (emir türleriyle ilgili önceki derse bakın) biri kabul edene kadar bu defterde bekler. **Piyasa emri** ise zaten bekleyen en iyi emirleri alır.

## Hesaplı örnek (örnek rakamlar)

Bir coinin emir defterinin şöyle olduğunu düşünün:

| Taraf | Fiyat | Miktar |
|---|---|---|
| Ask | 100.050 $ | 0,5 |
| Ask | 100.010 $ | 0,2 |
| Ask (en iyi) | 100.000 $ | 0,1 |
| Bid (en iyi) | 99.990 $ | 0,3 |
| Bid | 99.950 $ | 0,6 |

- **Spread:** 100.000 $ − 99.990 $ = **10 $**, yaklaşık %0,01. Derin ve likit bir piyasa.
- **Piyasa fiyatından 0,5 al'a basıyorsunuz.** Emir 0,1'i 100.000 $'dan (10.000 $), 0,2'yi 100.010 $'dan (20.002 $) ve kalan 0,2'yi 100.050 $'dan (20.010 $) alır. Toplam **50.012 $**, ortalama **100.024 $** — gördüğünüz "fiyattan" 24 $ fazla, komisyon hariç. İşte bu **kayma**dır.
- **Küçük bir coinde ise:** en iyi bid 0,095 $, en iyi ask 0,100 $. 100 $'lık alırsınız → 1.000 token. Hemen geri satarsınız → 95 $. Fiyat hiç kıpırdamadan sadece spread yüzünden **%5** kaybettiniz.

Gerçek varlıklarda daima canlı deftere bakın: Bitcoin şu anda {{price:btc}} seviyesinde işlem görüyor ve büyük bir borsada spreadi genelde yüzde birin çok küçük bir kesridir; [Apple]({lang}/aapl/) gibi büyük bir hisse de normal seans saatlerinde benzerdir. Küçük coinler ve küçük şirketler çok farklı olabilir.

## Adım adım: işlem yapmadan önce defteri okuyun

1. **Adım 1 — İşlem ekranını açın** ve "Emir defteri" / "Order book" sekmesini bulun (telefonda çoğu zaman küçük bir "Book" ya da liste simgesinin arkasında gizlidir).
2. **Adım 2 — En iyi bid ve en iyi ask'ı bulun** — orta satıra en yakın iki sayı.
3. **Adım 3 — Spreadi % olarak hesaplayın:** (ask − bid) ÷ ask × 100. %0,1'in altı yeni başlayan için iyidir; %1'in üstü pahalıdır; %3'ün üstü — iki kez düşünün.
4. **Adım 4 — Vuracağınız taraftaki derinliğe bakın:** alıyorsanız, ask tarafındaki miktarları emrinizi karşılayana kadar toplayın. Emriniz birçok seviyeden geçiyorsa ortalama fiyat kötüleşir.
5. **Adım 5 — Sığ defterlerde limit emri kullanın:** fiyatınızı en iyi ask'a ya da hemen üstüne koyun; planladığınızdan fazlasını asla ödemezsiniz.
6. **Adım 6 — Yoğun saatlerde tekrar bakın.** Spreadler gece, bazı piyasalarda hafta sonu, borsa saatleri dışında ve büyük haberlerde açılır.

> **⚠️ Dikkat**
> - **Küçük coinlerde piyasa emri.** Sığ bir defter ve geniş bir spread tek tıkla %5–20'ye mal olabilir. Limit emri kullanın.
> - **"Duvar"a güvenmek.** Defterdeki dev bir emir bir saniyede iptal edilebilir (bazı trader'lar sahte duvar koyar; buna spoofing denir ve düzenlenmiş piyasalarda yasaktır). Defter niyetleri gösterir, sözleri değil.
> - **Hesapta spreadi unutmak.** Komisyon + spread + kayma her alışta ve her satışta ödenir. Sık işlem bunları katlar — ESMA gibi düzenleyicilerin kaldıraçlı CFD işlemi yapan bireysel hesapların çoğunun para kaybettiğini tespit etmesinin nedenlerinden biri budur.

## Düzenli alım yapıyorsanız bunun anlamı

Her ay biraz alıp tutuyorsanız, büyük varlıklarda spread küçük ve tek seferlik bir maliyettir — her gün girip çıkan birine göre çok daha düşüktür. Likit varlıklarda kalın, sığ piyasalarda piyasa emrinden kaçının; spread neredeyse önemsiz hale gelir. Örneğin 3 yıl boyunca her gün Bitcoin'e 10 $ yatırılsaydı, yatırılan {{dcainv:3}} bugün {{dca:btc:3}} ederdi — geçmiş sonuçlar, tahmin değil.

WhatIfStack'te: en büyük trader'ların nasıl pozisyon aldığını [Hyperliquid balina takipçisinde]({lang}/trading/hyperliquid/) izleyin, [trading merkezine]({lang}/trading/) göz atın, [borsaları]({lang}/exchanges/) komisyon ve hacme göre karşılaştırın ve tüm dersleri [Öğren sayfasında]({lang}/learn/) bulun.

## Kaynaklar

- [Investor.gov (SEC): alış-satış farkı (bid-ask spread)](https://www.investor.gov/introduction-investing/investing-basics/glossary/bid-ask-spread)
- [Binance Destek: emir defteri ve piyasa derinliği](https://www.binance.com/en/support/faq/detail/da311403b10347f09ff783a2525c8aa6)
- [Coinbase Learn: emir defteri nedir?](https://www.coinbase.com/learn/advanced-trading/what-is-an-order-book)
- [ESMA: ikili opsiyon yasağı ve CFD kısıtlamaları (2018)](https://www.esma.europa.eu/node/84933)

*Yatırım tavsiyesi değildir.*
