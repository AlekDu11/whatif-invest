---
title: "Kripto balinaları kimdir ve Hyperliquid'de nasıl izlenir: adım adım"
description: Balina, fiyatı oynatacak kadar büyük bir sahip ya da trader'dır. Kimler, bahisleri neden Hyperliquid'de görünür, 4 adımda nasıl okunur ve 3 tuzak.
date: 2026-12-08T15:20:00Z
category: learn
track: trading
step: 15
assets: btc, eth, hype
stat: 4 milyon $
stat_label: Hyperliquid'in kendi HLP kasasının 12 Mart 2025'te tek bir balinanın yaklaşık 300 milyon dolarlık ETH long pozisyonunu devralmak zorunda kaldığında kaybettiği tutar (The Block)
---
**Balinalar kimdir?** Kriptoda «balina», alım ya da satımı fiyatı oynatabilecek kadar büyük bir cüzdan veya trader'dır. Çoğu borsada bahislerini göremezsiniz, ama kendi açık blokzinciri üzerinde çalışan bir borsa olan Hyperliquid'de her açık pozisyon görünür; yani herkes en büyük trader'ların ne tuttuğunu izleyebilir. Bu ilginç bir bağlamdır; kopyalanacak bir sinyal değildir, çünkü balinalar da kaybeder, bazen çok büyük ölçüde.

> **Özetle**
> - «Balina»nın tek bir resmi tanımı yok: Glassnode gibi analistler yaklaşık 1.000 BTC veya daha fazlasına sahip olanlara balina diyor; işlem ekranında ise milyonlarca dolarlık pozisyonları olan trader'lar kastedilir.
> - Hyperliquid'de her büyük trader'ın coin'ini, yönünü (long ya da short), büyüklüğünü, kaldıracını ve likidasyon fiyatını görürsünüz — ücretsiz, neredeyse anlık.
> - Büyük olmak haklı olmak demek değil: Mayıs 2025'te ünlü bir Hyperliquid balinası, tek bir kaldıraçlı Bitcoin long pozisyonunda 100 milyon dolardan fazla kaybetti (The Block).

## Balinalar kimdir

Her balina çok şanslı biri değildir. Büyük cüzdanlar genelde şunlara aittir:

- **Erken sahipler** — yıllar önce bitcoin veya başka coin'leri çok ucuza almış kişiler.
- **Şirketler ve fonlar** — Glassnode, «balina» gruplarının Strategy (eski adıyla MicroStrategy) gibi fonları ve şirketleri de kapsadığını belirtiyor.
- **Borsalar ve piyasa yapıcılar** (her zaman alış ve satış fiyatı sunmaları için ücret alan firmalar) — müşterileri ve işlemler için büyük miktarlar tutarlar.
- **Büyük trader'lar** — vadeli işlemlerde büyük kaldıraçlı bahisler yapan kişi veya firmalar; Hyperliquid'de gördükleriniz bunlardır.

Neden önemliler: büyük bir satış emri fiyatı herkes için aşağı itebilir; büyük bir kaldıraçlı pozisyonun [likide edilmesi]({lang}/blog/liquidation-explained/) (teminat bittiğinde zorla kapatılması) ise zincirleme zorunlu satışları ya da alımları tetikleyebilir.

## Nasıl izlenir: 4 adım

**Adım 1 — Takipçiyi açın.** [Hyperliquid balina takipçimize]({lang}/trading/hyperliquid/) gidin. Kayıt gerekmez: veriler Hyperliquid'in ücretsiz açık API'sinden gelir ve birkaç dakikada bir yenilenir.

**Adım 2 — Long/short dengesini okuyun.** Üst kısımda her coin için izlenen balinaların parasının ne kadarının yükselişe ([long]({lang}/blog/long-and-short-explained/)), ne kadarının düşüşe (short) oynadığını görürsünüz. Dolarların yanındaki pozisyon sayısına mutlaka bakın: «400 milyon $ long · 3» üç trader demektir, bir kalabalık değil.

**Adım 3 — Büyük bir pozisyonu okuyun.** «En büyük açık pozisyonlar» bölümünde dört sütuna bakın: büyüklük (borç alınan para dahil), [kaldıraç]({lang}/blog/leverage-explained/), likidasyon fiyatı ve «likidasyona kalan» (zorla kapatılmadan önce fiyatın aleyhlerine ne kadar hareket etmesi gerektiği). Likidasyona %2 uzaklıktaki 40x'lik bir pozisyon pamuk ipliğine bağlıdır.

**Adım 4 — «Balina hareketleri»ni okuyun, sonra durun.** Bu akış yeni büyük pozisyonları, büyük kapanışları ve tahmini likidasyonları gösterir. Not alın, sonra coin'in fiyat grafiğine dönün — örneğin [Bitcoin]({lang}/btc/) — aynı balina kutusu orada grafiğin yanında durur. Sırf bir balina açtı diye işlem açmayın.

Bitcoin için canlı kutu:

{{whales:BTC}}

En büyük trader'lar ne yapıyor? Balinaların BTC'deki long ve short pozisyonları, canlı: [Hyperliquid balina takipçisi]({lang}/trading/hyperliquid/). Her sütunun ayrıntılı açıklaması için [balina takipçisi rehberini]({lang}/blog/hyperliquid-whale-tracker-explained/) okuyun.

## Rakamlarla bir örnek: kaybeden iki balina

**12 Mart 2025.** Bir trader yaklaşık 15 milyon dolar yatırdı ve yaklaşık 160.000 ETH'ye — kabaca 307 milyon dolara — ulaşan bir Ether long pozisyonu kurdu. Fiyat aleyhine dönünce pozisyon piyasanın kaldıramayacağı kadar büyüktü; bu yüzden Hyperliquid'in topluluk kasası (HLP) pozisyonu devraldı ve yaklaşık 4 milyon dolar kaybetti, trader ise yaklaşık 1,8 milyon dolar kâr çekti (The Block). Ardından Hyperliquid azami kaldıracı BTC'de 40x'e, ETH'de 25x'e düşürdü.

**30 Mayıs 2025.** Trader James Wynn, 40x kaldıraçla yaklaşık 1,25 milyar dolarlık bir Bitcoin long pozisyonu kurmuştu. Fiyattaki düşüş kısmi likidasyonları tetikledi ve sonunda 100 milyon dolardan fazla zararda kaldı (The Block).

Yeni başlayan için ders: balinalar sizin tamamını göremediğiniz para, kaldıraç ve risk seviyeleri kullanır. Onları takip etmek, onların bilgisi ve çıkış planı olmadan onların riskini almak demektir.

> **⚠️ Dikkat**
> - **Bir balinayı kopyalamak.** Hyperliquid'deki bir balina short'u, başka yerde tuttuğu coin'ler için bir hedge (koruma) olabilir. Hesabının yalnızca bir tarafını, birkaç dakika gecikmeyle görürsünüz.
> - **«Balina sinyali» kanalları ve botları.** «Akıllı parayı takip edin» diyerek garantili kâr vaat eden ücretli gruplar yaygın bir dolandırıcılıktır. Gerçek balina verileri ücretsiz ve herkese açıktır.
> - **Balinalar yapıyor diye yüksek kaldıraç kullanmak.** Kaldıraç kullanan bireysel trader'ların çoğu para kaybeder: ESMA'nın 2018'de incelediği verilerde bireysel CFD hesaplarının %74–89'u zarardaydı. Kaldıraçsız başlayın ya da hiç başlamayın.

## Düzenli alım yapıyorsanız bunun anlamı

Her ay biraz alıyorsanız, balinalar izlenecek bir şeydir, takip edilecek değil. Bahisleri saatten saate değişir; düzenli alım tam da saati görmezden geldiği için işe yarar. 5 yıl boyunca her gün Bitcoin'e 10 $ koyan biri {{dcainv:5}} yatırdı ve bugün {{dca:btc:5}} sahibi ({{dcaroi:btc:5}}) — hiç kaldıraç olmadan; yine de bitcoin daha önce bir zirveden %70'ten fazla düştü ve bunu yeniden yapabilir.

WhatIfStack'te sırada: balinaları, köpekbalıklarını ve yunusları yan yana görmek için [Trading merkezini]({lang}/trading/) açın, [Hyperliquid balina takipçisini]({lang}/trading/hyperliquid/) izleyin, [Ethereum]({lang}/eth/) ve [HYPE]({lang}/hype/) sayfalarına bakın ve tüm dersleri [Öğren sayfasında]({lang}/learn/) bulun.

## Kaynaklar

- [Glassnode: Bitcoin balinaları için kapsamlı rehber (Eylül 2023)](https://research.glassnode.com/content/the-ultimate-guide-to-bitcoin-whales-2/)
- [The Block: Balina likidasyonu sonrası HLP kasasının 4 milyon dolarlık kaybıyla HYPE düştü (12 Mart 2025)](https://www.theblock.co/news/markets/2025-03-12-hype-drop-hlp-vault-loss-hyperliquid-whale-liquidation-345866)
- [The Block: James Wynn 100 milyon dolardan fazla kaybetti (30 Mayıs 2025)](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [Hyperliquid Dokümanları: info endpoint (perpetual'lar)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals)
- [ESMA: ESMA, bireysel yatırımcıları korumak için ikili opsiyonları yasaklamayı ve CFD'leri kısıtlamayı kabul etti (Mart 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Yatırım tavsiyesi değildir.*
