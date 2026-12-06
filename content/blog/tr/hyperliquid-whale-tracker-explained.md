---
title: "Hyperliquid balina takibi: balinaların long ve short pozisyonları 5 adımda nasıl okunur"
description: Hyperliquid balina takibi nasıl okunur: long ve short dengesi, pozisyon büyüklüğü, kaldıraç, likidasyon fiyatı ve balina pozisyonlarının söylemedikleri.
date: 2026-12-06 10:45
category: guides
tags: hyperliquid, trading
assets: btc, hype
stat: 10 milyon $+
stat_label: takipçimizin «balina» dediği hesap büyüklüğü (köpekbalıkları 1–10 milyon $, yunuslar 100 bin–1 milyon $)
---
Hyperliquid balina takibi, Hyperliquid'deki en büyük cüzdanların açık pozisyonlarını gösterir: hangi coin, long mu short mu, ne büyüklükte, kaç kat kaldıraçla ve likidasyona ne kadar uzak. Bunu görebiliyoruz çünkü bu borsada her pozisyon kendi blok zincirinde herkese açıktır. Büyük paranın ve büyük riskin şu an nerede durduğunu görmek için işe yarar; ama kopyalanacak bir sinyal değildir, çünkü bir balinanın pozisyonu bir korunma (hedge), bir kumar ya da düpedüz bir hata olabilir.

> **Öne çıkanlar**
> - Takipçimiz, Hyperliquid'in ücretsiz açık API'sinden en aktif yaklaşık 200 büyük cüzdanı okur ve birkaç dakikada bir yenilenir.
> - «Balina hareketleri» 1 milyon $ ve üzeri yeni pozisyonları, 500 bin $ ve üzeri kapanışları gösterir; likidasyon bizim tahminimizdir (pozisyon likidasyon fiyatında kayboldu).
> - 30 Mayıs 2025'te ünlü bir Hyperliquid balinası, 40 kat kaldıraçlı Bitcoin long pozisyonu kısmen likide edilince 100 milyon $'dan fazla kaybetti: büyük olmak haklı olmak demek değil.

## Balinaların pozisyonları neden görülebiliyor

Normal bir borsada pozisyonlarınızı dışarıdan kimse göremez. Hyperliquid ise kendi zinciri olan merkeziyetsiz bir borsa ve herkes onun açık «info» uç noktasından bir cüzdanın açık pozisyonlarını, teminatını ve likidasyon fiyatlarını giriş yapmadan sorgulayabilir. Hyperliquid ayrıca hesapların günlük, haftalık, aylık ve tüm zamanlar kârını gösteren bir liderlik tablosu yayımlar.

[Hyperliquid balina takipçimiz]({lang}/trading/hyperliquid/) bu tablodan aktif büyük cüzdanları seçer (bu hafta işlem yapan en büyük hesaplar, hacimce en aktifler ve ayın ve günün en iyileri), pozisyonlarını okur ve sade tablolarla gösterir. İsimleri trader'lar kendileri seçer; çoğu 0xb317… gibi adreslerden ibarettir.

{{whales:BTC}}

## 1. adım: «Balinalar ne tutuyor» — long/short dengesi

Üstteki halka, takip edilen tüm balina pozisyonlarının dolar olarak ne kadarının long (fiyat yükselir bahsi), ne kadarının short (fiyat düşer bahsi) olduğunu gösterir. Altında her coin için bir kart vardır: iki taraftaki tutar ve pozisyon sayısı, fiyat ve 24 saatlik değişim.

Nasıl okunur: BTC'de %70 long, takip edilen büyük cüzdanların yükselişe düşüşten daha fazla dolar bağladığı anlamına gelir. Hepsi bu. 300 milyon $'lık tek bir pozisyon bütün çubuğu tek tarafa yatırabilir; bu yüzden tutarın yanındaki pozisyon sayısına mutlaka bakın: «Longlar 400 M $ · 3» üç kişidir, «Longlar 400 M $ · 45» bir kalabalıktır.

## 2. adım: «En büyük açık pozisyonlar» — büyüklük, giriş, kaldıraç, likidasyon

Her satır bir pozisyondur. Önemli sütunlar:

- **Pozisyon** — borç alınan para dahil toplam büyüklük. 10 kat kaldıraçlı 50 milyon $'lık pozisyon için trader'ın kendi teminatı yaklaşık 5 milyon $'dır.
- **Giriş** ve **Kâr / zarar** — trader'ın nereden girdiği ve pozisyonun şu an ne kadar kârda ya da zararda olduğu (gerçekleşmemiş, henüz realize edilmemiş).
- **Kaldıraç** — pozisyonun arkasındaki teminatın kaç katı olduğu.
- **Likidasyon** ve **Likidasyona** — Hyperliquid'in pozisyonu zorla kapatmaya başlayacağı fiyat ve güncel fiyatın ona uzaklığı. Günde %5 oynayan bir coin'de likidasyona %3 kalmış pozisyon tam kenarda yaşıyordur.

Bir trader'a tıklayınca sayfası açılır: tüm açık pozisyonları ve son işlemleri. Böylece büyük bir BTC short'unun tek başına mı durduğunu, yoksa aynı hesapta büyük bir long'un yanında mı olduğunu görürsünüz.

## 3. adım: «Balina hareketleri» — ne değişti

Bu akış her anlık görüntüyü bir öncekiyle karşılaştırır. 1 milyon $ ve üzeri açılan pozisyonlar, yarıdan fazla (ve 1 milyon $'dan fazla) büyüyen pozisyonlar ve 500 bin $ ve üzeri kapanan pozisyonlar burada görünür. Fiyat likidasyon fiyatına yaklaşık %1,5 yakınken bir pozisyon kaybolduysa onu «likide edildi» diye işaretleriz; bu, açık verilerden yaptığımız bir tahmindir, resmi bir bildirim değildir.

## 4. adım: «En iyi trader'lar» ve «En büyük hesaplar» — kim kazanıyor

En iyi trader'lar tablosu gün, hafta, ay ve tüm zamanlar arasında; en çok kazananlar ve en çok kaybedenler arasında geçiş yapar. Hesaplar tablosu cüzdanları hesap büyüklüğüne göre sıralar ve her birinin buna göre ne kadar pozisyon taşıdığını gösterir. [Trading sayfamızda]({lang}/trading/) aynı cüzdanlar büyüklüğe göre gruplanır: balinalar (10 milyon $ ve üzeri hesap), köpekbalıkları (1–10 milyon $), yunuslar (100 bin–1 milyon $) ve balıklar (100 bin $'ın altı); her grubun kendi long/short çubuğu vardır. Balinalar short'ta, yunuslar long'taysa iki grup aynı fikirde değildir ve bu sık olur.

## 5. adım: fiyat grafiğiyle yan yana koyun — ve orada durun

Coin'in sayfasını açın (örneğin [Bitcoin]({lang}/btc/)) ve grafiğin yanındaki balina kutusuna bakın: long/short çubuğu, en büyük pozisyon ve likidasyona yakın (%15'ten az) kaç büyük pozisyon olduğu. Bu bir bağlamdır: fiyat hızlı hareket ederse büyük zorunlu satış ya da alımların nerede olabileceğini gösterir. Tahmin değildir.

## Balina pozisyonlarının size söylemedikleri

- **Yalnızca tek bir borsayı görürsünüz.** Hyperliquid'deki bir balina short'u, başka bir borsada ya da soğuk cüzdanda tutulan Bitcoin için bir korunma olabilir. Takipçi bunu göremez.
- **Büyük olmak haklı olmak değildir.** The Block'un aktardığına göre James Wynn Mayıs 2025'te yaklaşık 1,25 milyar $'lık bir BTC long'u kurdu; 30 Mayıs'ta 40 kat kaldıraçla kısmi likidasyonlar onu 100 milyon $'dan fazla zarara soktu.
- **Şanslı zamanlama strateji değildir.** 10 Ekim 2025'te bir cüzdan, ABD'nin gümrük vergisi açıklamasından dakikalar önce BTC ve ETH short'ları açtı ve haberlere göre 150 milyon $'dan fazla kazandı; 10–11 Ekim'de piyasa genelinde 19 milyar $'dan fazla kaldıraçlı pozisyon likide edildi (CoinGecko'nun aktardığı CoinGlass verisi). Mayıs 2026'ya gelindiğinde aynı cüzdanın, büyük ETH long'ları ters gidince toplamda yaklaşık 128 milyon $ zararda olduğu bildirildi.
- **Olduktan sonra görürsünüz.** Pozisyonlar birkaç dakikalık anlık görüntülerdir. Bir hareket akışta göründüğünde fiyat çoğu zaman çoktan gitmiştir.
- **Likidasyon kümeleri işlem hedefi değildir.** Fiyat bazen gerçekten onlara doğru gider, ama bir likidasyon şelalesi önce kopyalayanları vurur.

Hyperliquid'in nasıl çalıştığını merak ediyorsanız adım adım rehberimiz [Hyperliquid nasıl kullanılır]({lang}/blog/how-to-trade-on-hyperliquid/) yazısını okuyun. Türkiye'de 7518 sayılı Kanun, SPK izni olmayan yabancı kripto platformlarının Türkiye'de yaşayanlara yönelik faaliyetini yasaklıyor ve Hyperliquid SPK listesinde yok; bu yüzden bu rehberde Hyperliquid'e ortaklık bağlantısı vermiyoruz. Balina takipçisini izlemek ise yalnızca açık veri okumaktır.

## Düzenli alım yapıyorsanız bu ne anlama gelir

Her ay sabit bir tutarla alım yapan biri için balina takipçisi bir penceredir, direksiyon değil. Balinaların pozisyonları saatten saate değişir; düzenli alım tam da saati umursamadığı için işe yarar. 5 yıl boyunca her gün Bitcoin'e 10 $ yatıran kişi toplam {{dcainv:5}} yatırdı ve bugün elinde {{dca:btc:5}} var ({{dcaroi:btc:5}}); hiç kaldıraçlı pozisyon açmadan. Yine de Bitcoin geçmişte zirvesinden %70'ten fazla düştü ve yine düşebilir. Başka dönemlerin rakamları [Bitcoin hesaplayıcısında]({lang}/btc/#calc).

## Sık sorulan sorular

**Başkalarının pozisyonlarına bakmak yasal mı?** Evet. Bunları Hyperliquid'in kendisi yayımlıyor; takipçi yalnızca açık blok zinciri verisini okur. Trader'ların gerçek kimlikleri, kendileri açıklamadıkça bilinmez.

**Balinalar genelde kazanır mı?** Hayır. En iyi trader'lar tablosunda «En çok kaybedenler» düğmesi boşuna yok: her gün en büyük hesapların bazıları en büyük zararları yazar.

**«Likidasyona %5» ne demek?** Fiyatın pozisyonun aleyhine yalnızca %5 gitmesi, Hyperliquid'in pozisyonu zorla kapatmaya başlaması ve trader'ın teminatını kaybetmesi için yeterli.

**Bir balinanın işlemini kopyalamalı mıyım?** Kimseyi kopyalamanızı önermiyoruz. Onun diğer pozisyonlarını, çıkış planını ve risk sınırını bilmiyorsunuz; onun likidasyon fiyatı sizinki değil.

## Kaynaklar

- [Hyperliquid Docs: info endpoint (perpetuals, clearinghouseState)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals) (6.12.2026'da kontrol edildi)
- [Hyperliquid Docs: likidasyon](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- [The Block: James Wynn 100 milyon $'dan fazla kaybetti, 30 Mayıs 2025](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [The Block: short ile 150 milyon $ kazanan Hyperliquid balinası, 12 Ekim 2025](https://www.theblock.co/post/374290/hyperliquid-whale-who-made-150-million-with-short-bet-opens-new-160-million-short)
- [crypto.news: balinayla ilişkilendirilen trader 128 milyon $ zararda, 25 Mayıs 2026](https://crypto.news/trader-linked-to-whale-now-down-128-million-after-eth-wipeout/)
- [CoinGecko: 10 Ekim çöküşü](https://www.coingecko.com/learn/october-10-crypto-crash-explained)

Balinaları canlı izlemek için WhatIfStack'i yer imlerine ekleyin ve [Telegram kanalımıza](https://t.me/WhatIfStack) katılın.

*Yatırım tavsiyesi değildir. Kaldıraçlı işlem tüm teminatı hızla eritebilir; balina pozisyonları sinyal değildir. Bu yazıda ortaklık bağlantısı yoktur.*
