---
title: "Hyperliquid nasıl kullanılır: 7 adımda ilk işlem ve %0,045 komisyon"
description: Hyperliquid adım adım: kimler kullanabilir, cüzdan, USDC yatırma, düşük kaldıraçla ilk işlem, likidasyon, komisyonlar ve Türkiye'deki kurallar.
date: 2026-12-02 10:45
category: guides
tags: hyperliquid, trading
assets: hype, btc
stat: %0,045
stat_label: Hyperliquid vadeli işlemlerde taker komisyonu, temel kademe (2.12.2026)
---
Hyperliquid'de işlem yapmak için bir kripto cüzdan bağlarsınız (ya da e-postayla girersiniz), en az 5 USDC yatırırsınız ve vadesiz bir vadeli kontratta uzun ya da kısa pozisyon açarsınız; hesap formu ve kimlik doğrulaması yoktur. Hızlı ve ucuzdur, ama ana ürün kaldıraçlı işlemdir. Bu yüzden ilk dürüst ders: likidasyondan nasıl kaçınılır.

> **Öne çıkanlar**
> - Hyperliquid'in vadesiz vadelilerdeki temel komisyonu piyasa emirlerinde %0,045, emir defterinde bekleyen limit emirlerde %0,015'ti (komisyon sayfası, 2 Aralık 2026'da kontrol edildi).
> - En düşük yatırım tutarı 5 USDC'dir; resmi belgelere göre cüzdandan daha az gönderilirse para kaybolur.
> - Türkiye'de 7518 sayılı Kanun, SPK izni olmayan yabancı kripto platformlarının Türkiye'de yaşayanlara yönelik faaliyetini yasaklıyor. Bu yüzden bu rehberde Hyperliquid'e ortaklık bağlantısı vermiyoruz.

## Hyperliquid nedir

Hyperliquid, kendi blokzincirinde çalışan merkeziyetsiz bir borsadır (DEX). En bilinen ürünü **vadesiz vadeli kontratlardır** (perpetual, «perps»): BTC, ETH, HYPE ve birçok başka coinin fiyatını takip eden, vade tarihi olmayan sözleşmeler. Yükselişe (long) ya da düşüşe (short) pozisyon alabilir ve kaldıraç kullanabilirsiniz; kaldıraç hem kârı hem zararı katlayan borçlu pozisyondur. Ayrıca token'ları doğrudan aldığınız bir spot piyasa da vardır.

DEX olduğu için hesabınızı kimse sizin adınıza tutmaz: cüzdanınız girişinizdir ve her işlem zincire yazılır. Balinaların pozisyonlarının herkese açık olmasının nedeni budur; bunları [Hyperliquid balina takipçimizde]({lang}/trading/hyperliquid/) canlı izleyebilirsiniz.

{{whales:BTC}}

## Kimler kullanabilir, Türkiye'de durum ne

Hyperliquid'in kullanım şartları (15 Haziran 2026 sürümü) **ABD**, Kanada'nın **Ontario** eyaleti ve yaptırım altındaki bölgelerde (örneğin Küba, İran, Kuzey Kore, Suriye, işgal altındaki Kırım, Donetsk ve Luhansk) yaşayanları «kısıtlı kişi» sayıyor. Türkiye bu listede yok. Ancak Türkiye'de 2024'te yürürlüğe giren 7518 sayılı Kanun ile kripto varlık hizmet sağlayıcıları SPK iznine bağlandı ve izinsiz yabancı platformların Türkiye'de yerleşik kişilere yönelik faaliyeti yasaklandı. Hyperliquid SPK listesinde değil; yatırımcı koruması da yok. Bu yüzden burada «nasıl yapılır» bilgisini eğitim amaçlı veriyoruz, yönlendirme bağlantısı vermiyoruz ve kısıtlamaları aşmanın yollarını anlatmıyoruz. Karar vermeden önce kendi hukuki durumunuzu kontrol edin.

## Adım adım: ilk işlem nasıl yapılır

1. **Giriş yöntemi.** Bir EVM cüzdan (belgeler Rabby'yi öneriyor; MetaMask, Coinbase Wallet ve WalletConnect de çalışır) ya da e-posta. Cüzdanla girerseniz kurtarma ifadesini kâğıda yazın ve kimseyle paylaşmayın: ifade kimdeyse para da ondadır.
2. **USDC edinin.** Cüzdan girişi için **Arbitrum** ağında USDC ve gaz için Arbitrum'da biraz ETH gerekir. E-posta hesapları Ethereum, Base veya Polygon'dan da USDC yatırabilir.
3. **Bağlanın.** Uygulamada Connect'e basın. E-postayla girişte gelen 6 haneli kodu yazın. Cüzdanla bağlantıyı onaylayın, sonra **Enable Trading**'e basıp imzalayın; bu imza gaz ücreti gerektirmez.
4. **Yatırın.** Tutarı girip cüzdanda onaylayın. Belgelere göre para bir dakikadan kısa sürede gelir. En az 5 USDC ve yalnızca desteklenen ağda USDC gönderin.
5. **Önce kaldıraç ve marj modu.** Emirden önce kaldıraç düğmesine basıp **1x–3x** seçin. **Isolated** (izole marj) seçin: zarar eden bir işlem yalnızca kendi marjını kaybettirir, tüm hesabı değil (varsayılan cross'tur).
6. **Küçük bir emir girin.** Coin'i, Long ya da Short'u ve büyüklüğü seçin. Gereken marj = pozisyon büyüklüğü / kaldıraç: 3x ile 300 $'lık pozisyon 100 $ bağlar. Limit emir (sizin fiyatınız, defterde bekler) piyasa emrinden ucuzdur.
7. **Zarar-durdur ve çıkış planı.** Hemen bir zarar-durdur (stop-loss) koyun ve pozisyonun yanındaki likidasyon fiyatına bakın. Parayı çekmek için pozisyonu kapatıp **Withdraw**'u kullanın; belgelere göre USDC Arbitrum cüzdanınıza yaklaşık 3–4 dakikada ulaşır, küçük ücreti uygulama onaydan önce gösterir.

## Likidasyon nasıl işler

Her pozisyonun bir likidasyon fiyatı vardır. Sermayeniz sürdürme marjının (o coinin en yüksek kaldıracındaki başlangıç marjının yarısı) altına düşünce Hyperliquid pozisyonu piyasa emriyle kapatmaya başlar. Bu yetmezse pozisyon protokolün likidatör kasasına geçer ve belgelere göre kalan marj iade edilmez. Likidasyon, büyük borsaların fiyatlarıyla Hyperliquid emir defterini birleştiren **işaret fiyatına** (mark price) göre tetiklenir; ekrandaki son işlem normal görünse bile gerçekleşebilir.

Basit rakamlarla: 10x kaldıraçta aleyhinize yaklaşık %10'luk hareket marjı siler, 2x'te bunun için %50 civarı gerekir. Düşük kaldıraç hata payı bırakır.

## Maliyeti ne kadar

| Komisyon (temel kademe, 2 Aralık 2026) | Vadesiz vadeli | Spot |
|---|---|---|
| Taker (piyasa emri) | %0,045 | %0,070 |
| Maker (defterdeki limit emir) | %0,015 | %0,040 |

Piyasa emriyle açılıp kapatılan 1.000 $'lık pozisyon yaklaşık 0,90 $ komisyon tutar. Buna pozisyon açıkken long ve short'lar arasında el değiştiren **fonlama ödemeleri** (funding) eklenir; piyasaya göre ödersiniz ya da alırsınız. HYPE stake etmek %5'ten (10 HYPE üzeri) %40'a kadar indirim sağlar. Borsanın kendi token'ı şu anda {{price:hype}}.

## Dikkat edilmesi gerekenler

- **Kaldıraçlı işlem yapanların çoğu kaybeder.** Avrupa düzenleyicisi ESMA 2018'de benzer kaldıraçlı ürünleri (CFD) bireysel yatırımcılar için kısıtladığında, ulusal denetçilerin verileri bireysel hesapların %74–89'unun para kaybettiğini gösteriyordu. Kripto CFD'lerde kaldıraç da bu yüzden 2x ile sınırlandı.
- **Mevduat güvencesi yok, hatayı geri alan yok.** Yanlış ağ ya da sahte site, para gider. Uygulamayı yalnızca kendi yer iminizden açın.
- **Sahte «Hyperliquid airdrop» ve «claim» siteleri** çok yaygın. Gerçek uygulama asla kurtarma ifadenizi istemez.
- **Balinaları kopyalamak strateji değildir.** Başka yerde ters pozisyonları olabilir; onların riski sizin riskiniz değildir.

## Düzenli alım yapıyorsanız bunun anlamı

Kaldıraç ve düzenli alım ters yönlere çeker. Her ay sabit bir tutar almak işe yarar çünkü zamanlamayı tutturmanız gerekmez; kaldıraçlı işlem ise birkaç saat yanılırsanız başarısız olur. Karşılaştırma için: 5 yıl boyunca her gün Bitcoin'e 10 $ yatıran kişi toplam {{dcainv:5}} yatırdı ve bugün elinde {{dca:btc:5}} var ({{dcaroi:btc:5}}); hiçbir likidasyon fiyatı olmadan. Yine de Bitcoin geçmişte zirveden %70'ten fazla düştü. Planınızı [Bitcoin hesaplayıcısında]({lang}/btc/#calc) deneyin; SPK listesindeki platformların kampanyaları için [bonuslar sayfamıza]({lang}/bonuses/) bakın.

## Sık sorulan sorular

**Hyperliquid'de kimlik doğrulama (KYC) var mı?** Hayır. Cüzdan bağlarsınız ya da e-postayla girersiniz. Bu, kaybolan bir cüzdanı kimsenin kurtaramayacağı anlamına da gelir.

**En az ne kadar yatırılır?** 5 USDC. Cüzdandan daha azı kaybolur; e-posta hesaplarında 1–5 USDC arası tutarlar iade edilir.

**Yeni başlayan hangi kaldıracı kullanmalı?** Hyperliquid her coin için azami seviyeye kadar her tam sayıya izin verir. 1x–3x ve izole marjla başlayın; vadeli kontratta 1x, fonlama hariç coin'i tutmaya yakındır.

**Hyperliquid Türkiye'de yasal mı?** Kullanım şartları Türkiye'yi yasaklamıyor, ancak 7518 sayılı Kanun izinsiz yabancı platformların Türkiye'deki yatırımcılara yönelik faaliyetini yasaklıyor ve Hyperliquid SPK listesinde yok. Kesin değerlendirme için bir hukukçuya danışın.

## Kaynaklar

- [Hyperliquid Docs: işleme nasıl başlanır](https://hyperliquid.gitbook.io/hyperliquid-docs/onboarding/how-to-start-trading) (2.12.2026'da kontrol edildi)
- [Hyperliquid Docs: komisyonlar](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees) (2.12.2026'da kontrol edildi)
- [Hyperliquid Docs: likidasyon](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations) ve [marj](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/margining)
- [Datawallet: Hyperliquid'in desteklediği ve kısıtladığı ülkeler](https://www.datawallet.com/crypto/hyperliquid-supported-and-restricted-countries) (15.06.2026 şartlarının özeti)
- [ESMA: bireysel yatırımcılar için CFD kısıtlamaları, 27.03.2018](https://www.esma.europa.eu/node/84933)

WhatIfStack'i yer imlerine ekleyin, balinaları canlı takip edin ve [Telegram kanalımıza](https://t.me/WhatIfStack) katılın.

*Yatırım tavsiyesi değildir. Kaldıraçlı işlem tüm yatırdığınız parayı hızla kaybettirebilir; geçmiş getiriler gelecekteki sonuçları garanti etmez. Bu Türkçe rehberde ortaklık bağlantısı yoktur.*
