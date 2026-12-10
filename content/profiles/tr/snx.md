---
title: Synthetix (SNX) sade dille: Ethereum'da vadeli işlem borsası, 2018'de Havven adıyla kuruldu, gelirle token geri alımı
description: Synthetix sade dille: sürekli vadeli işlem borsası nasıl çalışır, SNX staking ne işe yarar, sUSD'nin sabitliğini kaybetmesi ve kapatılması, riskler ve düzenli alım.
date: 2026-12-10
kind: analysis
---
**Synthetix**, sürekli vadeli işlemler (perpetual futures) için merkeziyetsiz bir borsadır: bu sözleşmeler, vadesi olmadan ve kaldıraçla bitcoin, ether ve diğer varlıkların fiyatı üzerine pozisyon açmayı sağlar. Proje 2018'de kriptoyla teminatlandırılmış stablecoin sistemi Havven olarak başladı ve birkaç kez yeniden kurulduktan sonra bugün Ethereum üzerinde kendi emir defterli borsasını işletiyor. Tüm **SNX** token'larının bugünkü piyasa değeri {{mcap:snx}} (kripto paralar arasında {{rank:snx}}).

> **Öne çıkanlar**
> - Synthetix'i Avustralyalı geliştirici Kain Warwick kurdu; token satışı, henüz Havven adıyla, Şubat 2018'de yapıldı.
> - Aralık 2025'ten beri vadeli işlem borsası doğrudan Ethereum ana ağında çalışıyor ve işlem gelirleri SNX geri alımına gidiyor.
> - Projenin kendi stablecoin'i sUSD Nisan 2025'te yaklaşık 0,68 dolara düştü; 2026 ortasında yönetişim onu kapatmaya ve sahiplerine kilitli SNX ödemeye karar verdi.
> - Rekor: {{ath:snx}} ({{athd:snx}}); bugün fiyat ondan {{fromath:snx}}.

## Nasıl çalışır

Synthetix ilk başta bir "sentetik varlık" protokolüydü: kullanıcılar SNX'i teminat olarak kilitleyip doların, altının, hisselerin ya da kripto paraların fiyatını izleyen sUSD ve başka token'lar basıyordu. Zamanla işlemler sürekli vadeli sözleşmelere kaydı; önce Optimism ağında Kwenta gibi ortak uygulamalar üzerinden, sonra Base ve Arbitrum'da da. Ekip 2025'te Kwenta ve TLX'i satın aldı, eski sürümleri kapattı ve Ethereum ana ağına geri döndü. 18 Aralık 2025'te kapalı beta olarak açılan yeni borsa, hız için emirleri merkezi bir borsa gibi zincir dışında eşleştiriyor; işlemlerin takası ve kullanıcı fonları ise Ethereum'da kalıyor.

## Token ne işe yarar

SNX sahipleri sistemi desteklemek için token'larını stake eder ve seçilmiş konseyler aracılığıyla yönetişime katılır. 2026 yol haritasına göre tüm işlem gelirleri geri alıma gidiyor — önce SNX ile sUSD arasında paylaştırılıyor, sonra yalnızca SNX'e —, yani token'ın değeri borsanın ne kadar işlem çektiğine bağlı. Bitcoin'in aksine SNX'in sabit bir arz sınırı yok: 2019–2023 arasında staking ödülleri arzı 100 milyondan yaklaşık 260 milyona çıkardı, sUSD'yi kapatma planı da sahiplere zamanla açılan yeni SNX'lerle ödeme yapıyor.

## Şu anki rakamlar

- Bugünkü fiyat: {{price:snx}}
- Rekor: {{ath:snx}} ({{athd:snx}}), ondan {{fromath:snx}}
- Piyasa değeri: {{mcap:snx}} (kripto paralar arasında {{rank:snx}})
- 12 aylık fiyat değişimi: {{chg1y:snx}}
- 5 yıl boyunca günde 10 $: {{dca:snx:5}}, yatırılan {{dcainv:5}} ({{dcaroi:snx:5}})

## Hikâyesi

Havven, Şubat 2018'de bir token satışıyla para topladı ve aynı yıl adını Synthetix olarak değiştirdi. 2019'da sentetik varlıklar için ilk zincir üstü borsalardan birini açtı; 2020–2021 DeFi patlamasında SNX en bilinen DeFi token'larından biri oldu ve rekorunu Şubat 2021'de kırdı. Protokolün 3. sürümü Şubat 2023'te geldi. 2025'te SIP-420 adlı değişiklik sUSD basmak için gereken teminatı düşürdü ve staker'ların borcunu ortak bir havuzda topladı; sUSD dolara sabitliğini kaybetti ve 18 Nisan 2025'te yaklaşık 0,68 dolara indi. Haziran 2026'da kurucular SIP-423'ü önerdi: sUSD'yi dondurmak ve sahiplerine her sUSD için 4 SNX vermek — bir yıl kilitli, ardından bir yıl boyunca kademeli açılan; yönetişim bunu onayladı. Aralık 2026'da SNX, 2021 rekorunun %99'dan fazla altında işlem görüyordu.

## Alternatifler

Zincir üstü sürekli vadeli işlemler kalabalık bir pazar. Kendi blokzinciri olan [Hyperliquid]({lang}/hype/) en büyüklerden biri; [Aster]({lang}/aster/), [dYdX]({lang}/dydx/) ve [GMX]({lang}/gmx/) aynı yatırımcılar için yarışıyor, vadeli işlem hacminin çoğu ise hâlâ merkezi borsalarda. Kriptoyla teminatlandırılmış dolarlar arasında [Sky]({lang}/sky/) (eski adıyla MakerDAO) ve [Ethena]({lang}/ena/), sUSD'nin hiçbir zaman ulaşamadığı büyüklükte.

## Başlıca riskler

- **Sert dalgalanmalar:** SNX 2021 zirvesinden %99'dan fazla değer kaybetti; küçük DeFi token'ları bitcoin'den daha derin ve hızlı düşebilir.
- **Rekabet:** zincir üstü hacmin çoğu Hyperliquid ve diğer rakiplerde; yatırımcı yoksa geri alım için gelir de olmaz.
- **Sulanma:** SNX'in sabit bir tavanı yok ve sUSD ödemesi, kilit süresi bitince açılacak token'lar ekliyor.
- **Tasarım ve kod riski:** SIP-420 gibi değişiklikler sUSD'nin sabitliğini zaten bozdu; hatalar ya da kötü ayarlar kullanıcılara para kaybettirebilir.
- **Düzenleme:** kaldıraçlı türev ürünler birçok ülkede sıkı denetleniyor ve DeFi borsaları için kurallar hızla değişebilir.

## Düzenli alım yapıyorsanız bu ne anlama geliyor

SNX grafiği büyük bir DeFi patlamasının, ardından gelen uzun bir düşüşün ve projenin birkaç kez yeniden kuruluşunun hikâyesi. Düzenli olarak sabit tutarda almak giriş fiyatınızı ortalar, ama arkasındaki iş yatırımcı kazanamazsa token'ı kurtaramaz. Birçok kişi SNX gibi token'ları, sert düşüşünü kaldırabileceği küçük bir kripto portföy payıyla sınırlar. Geçmiş sonuçlar gelecekteki getirilerin garantisi değildir.

*Yatırım tavsiyesi değildir.*

## Kaynaklar

- [Introducing Synthetix Perps on Ethereum Mainnet (Synthetix blogu, Aralık 2025)](https://blog.synthetix.io/synthetix-perps-on-ethereum-mainnet/)
- [Synthetix 2026 yol haritası (Synthetix blogu)](https://blog.synthetix.io/2026-roadmap/)
- [SIP-423: sUSD'nin kapatılması ve staking reformu (Synthetix)](https://sips.synthetix.io/sips/sip-423/)
- [Synthetix fiyatı, piyasa değeri ve rekoru (CoinGecko)](https://www.coingecko.com/en/coins/havven)
