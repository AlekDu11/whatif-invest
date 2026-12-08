---
title: "Long ve short: düşüşe bahis nasıl işler ve ek riskleri neler?"
description: Long pozisyon fiyat yükselirse, short pozisyon fiyat düşerse kazanır — ama short'ta zararın tavanı yoktur. Açığa satış nasıl işler, örnek ve 3 tuzak.
date: 2026-12-08T14:20:00Z
category: learn
track: trading
step: 14
assets: btc, eth, gme
stat: 53%
stat_label: Melvin Capital hedge fonunun Ocak 2021'de kaybettiği oran; küçük yatırımcıların başlattığı short squeeze sırasında GameStop'a karşı açtığı short bahis ağır vurdu (Bloomberg)
---
**«Long» ve «short» ne demek?** **Long** olmak normal yoldur: alırsınız ve fiyat yükselirse kazanırsınız. **Short** olmak (açığa satış) bunun tersidir: önce ödünç alıp satarsınız, sonra daha ucuza geri almayı umarsınız — fiyat düşerse kazanırsınız. Simetrik görünür ama değildir: long pozisyonda en fazla koyduğunuz kadar kaybedersiniz, short'ta ise daha fazlasını kaybedebilirsiniz, çünkü fiyat yükselmeye devam edebilir.

> **Özetle**
> - Long = fiyat yükselirse kâr, en büyük zarar = paranız. Short = fiyat düşerse kâr, zararın üst sınırı yoktur.
> - Short her gün ek maliyet getirir: hisselerde faiz ya da ödünç alma ücreti, kripto perpetual sözleşmelerde [funding]({lang}/blog/funding-rate-explained/).
> - «Short squeeze» — alıcılar akın ederken short'çuların geri almaya zorlanması — fiyatı çok hızlı yükseltebilir; GameStop bunu Ocak 2021'de gösterdi.

## Short adım adım nasıl işler

**Hisselerde** (aracı kurumda kredili/marjlı hesapla):

1. **Adım 1 — Ödünç alın.** Aracı kurum size elindeki ya da diğer müşterilerden ödünç aldığı hisseleri verir.
2. **Adım 2 — Satın.** Ödünç hisseleri bugünkü fiyattan satarsınız. Para teminat olarak hesabınızda kalır.
3. **Adım 3 — Bekleyin ve ödeyin.** Short açık kaldıkça borca faiz ödersiniz; şirket temettü dağıtırsa bunu hisseyi ödünç verene ödemeniz gerekir (SEC).
4. **Adım 4 — Geri alın.** Sonra aynı sayıda hisseyi alıp iade edersiniz. Fiyat sattığınızdan düşükse → kâr. Yüksekse → zarar.

**Kriptoda** genellikle kendiniz bir şey ödünç almazsınız. Bir [perpetual sözleşmede]({lang}/blog/futures-and-perpetual-contracts/) short açarsınız: işlem ekranında sözleşmeyi seçin (örneğin BTC-USDT perpetual), [kaldıracı]({lang}/blog/leverage-explained/) ayarlayın, miktarı yazın ve **Buy / Long** yerine **Sell / Short**'a basın. Onaylamadan önce iki şeyi kontrol edin: emir penceresinde gösterilen **likidasyon fiyatı** (bkz. [likidasyon]({lang}/blog/liquidation-explained/)) ve güncel funding oranı.

## Rakamlarla bir örnek

Yuvarlak rakamlar, sadece hesap için.

**Hisse short'u.** 10 hisseyi **60 $**'dan short'luyorsunuz (600 $).
- Fiyat 40 $'a düşer → 400 $'a geri alırsınız → **200 $** kâr (faiz ve ücretlerden önce). Bu, SEC'in kendi örneğidir.
- Fiyat 120 $'a çıkar → 1.200 $'a geri alırsınız → **600 $** zarar — tüm pozisyon kadar. 180 $'da zarar 1.200 $, sattığınızın iki katı. Tavan yoktur.

**5x kaldıraçlı kripto short'u.** 5.000 $'lık bir BTC short'una 1.000 $ teminat koyuyorsunuz.
- BTC %10 düşer → yaklaşık **+500 $** (teminata göre +%50).
- BTC %10 yükselir → yaklaşık **−500 $** (−%50).
- BTC yaklaşık %18–20 yükselir → teminat neredeyse biter ve borsa short'u **likide eder**. Kriptoda bir günde bu kadar sert yükselişler olur.

Karşılaştırın: kaldıraçsız 1.000 $'lık düz bir alım en fazla 1.000 $ kaybettirir, o da yalnızca fiyat sıfıra inerse.

## Short squeeze: short'lar birikince

Çok sayıda trader short olduğunda her yükseliş bazılarını zararı durdurmak için geri almaya zorlar. Alımları fiyatı daha da yukarı iter, bu da başka short'ları geri almaya zorlar — bir kısır döngü. Ocak 2021'de hedge fonlarının yoğun şekilde short'ladığı GameStop hissesi, küçük yatırımcıların akınıyla ay başındaki 20 $'ın altından 28 Ocak'ta gün içinde yaklaşık 483 $'a çıktı. En bilinen açığa satıcılardan Melvin Capital o ay yaklaşık %53 kaybetti.

Kriptoda da aynı desen vardır: kaldıraçlı trader'ların çoğu short olduğunda hızlı bir yükseliş short likidasyonu dalgasını tetikleyebilir. En büyük trader'ların şu anda long'a mı short'a mı yaslandığını görebilirsiniz:

{{whales:BTC}}

En büyük trader'lar ne yapıyor? Balinaların BTC'deki long ve short pozisyonları, canlı: [Hyperliquid balina takipçisi]({lang}/trading/hyperliquid/).

> **⚠️ Dikkat**
> - **«Fazla pahalı» bir şeyi short'lamak.** Çılgın görünen bir fiyat daha da çılgınlaşabilir. Erken haklı çıkmak yine de likidasyon demektir.
> - **Tutma maliyetini unutmak.** Faiz, ödünç ücreti ya da funding her gün ödenir; aylarca yatay giden bir short yavaş yavaş para kaybettirir.
> - **Short'ta zarar durdur (stop-loss) koymamak.** Zararın tavanı olmadığından [stop-loss]({lang}/blog/stop-loss-and-take-profit/) olmayan bir short hesabı sıfırlamanın en hızlı yoludur. Kaldıraç kullanan küçük trader'ların çoğu para kaybeder: ESMA'nın 2018'de incelediği verilerde bireysel CFD hesaplarının %74–89'u zarardaydı.

## Düzenli alım yapıyorsanız bunun anlamı

Her ay biraz alıp tutuyorsanız, sadece long'sunuz — borç yok, funding yok, likidasyon fiyatı yok. Short bir trader aracıdır, yeni başlayanın ihtiyaç duyduğu bir adım değildir. Fiyatlar düşerse düzenli alım yapan kişi aynı parayla sadece daha fazla birim alır. Güncel fiyat: Bitcoin {{price:btc}}.

WhatIfStack'te sırada: en büyük trader'ların long ve short pozisyonlarını [Hyperliquid balina takipçisinde]({lang}/trading/hyperliquid/) izleyin, [Trading merkezini]({lang}/trading/) okuyun, [Bitcoin]({lang}/btc/) ve [Ethereum]({lang}/eth/) sayfalarına bakın ve tüm dersleri [Öğren sayfasında]({lang}/learn/) bulun.

## Kaynaklar

- [SEC / Investor.gov: Investor Bulletin — An Introduction to Short Sales](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-introduction-short-sales)
- [Investor.gov glossary: Short squeeze](https://www.investor.gov/introduction-investing/investing-basics/glossary/short-squeeze)
- [Bloomberg: Melvin lost 53% in January, hurt by GameStop, other bets (31 January 2021)](https://www.bloomberg.com/news/articles/2021-01-31/melvin-lost-53-in-january-hurt-by-gamestop-other-bets-dj)
- [Wikipedia: GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Yatırım tavsiyesi değildir.*
