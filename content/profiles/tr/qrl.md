---
title: Quantum Resistant Ledger (QRL) sade dille: 2018'den beri hash tabanlı imzalar ve en fazla 105 milyon coin
description: QRL sade dille: kuantuma dayanıklı imzaları nasıl çalışır, coin ne işe yarar, QRL 2.0 ile hisse ispatına geçiş, hikâyesi, rakipleri ve başlıca riskler.
date: 2026-12-04
kind: analysis
---
**Quantum Resistant Ledger (QRL)**, ilk günden geleceğin kuantum bilgisayarlarının saldırılarına dayanacak şekilde tasarlanmış bir blokzincirdir. Ana ağı, "kuantum sonrası" kavramı moda olmadan yıllar önce, Haziran 2018'de devreye girdi; coin'in toplam piyasa değeri bugün {{mcap:qrl}} (kripto paralar arasında {{rank:qrl}}). Yatırımcılar onu, kuantum bilgisayarların bir gün bitcoin ve diğer coinlerin çoğunu koruyan kriptografiyi kıracağına dair bir bahis olarak izliyor.

> **Öne çıkanlar**
> - QRL her işlemi, Bitcoin ve Ethereum'un kullandığı eliptik eğri imzaları yerine, IETF tarafından standartlaştırılmış (RFC 8391) hash tabanlı bir şema olan XMSS ile imzalar.
> - Hiçbir zaman 105 milyondan fazla QRL olmayacak; yeni coinler yaklaşık iki yüzyıla yayılarak yavaşça piyasaya çıkıyor.
> - QRL 2.0 ("Project Zond") ağı akıllı sözleşmeli hisse ispatına (proof of stake) taşıyor; ikinci test ağı 2026'nın başında açıldı, ana ağ ise güvenlik denetimlerini bekliyor.
> - Rekor fiyatı {{ath:qrl}} ({{athd:qrl}}); bugün fiyat ondan {{fromath:qrl}} uzakta — kuantum haberleriyle sert hareket eden küçük bir coin.

## Nasıl çalışır

Çoğu blokzincir, coinlerin size ait olduğunu eliptik eğri imzalarıyla kanıtlar. Shor algoritmasını çalıştıran yeterince büyük bir kuantum bilgisayar, teoride açık anahtardan özel anahtarı hesaplayıp coinleri çalabilir. QRL bunu, yalnızca hash fonksiyonlarından oluşan ve kuantum bilgisayarların kırabildiği bilinmeyen bir imza olan XMSS ile önler. Bunun bedeli: her XMSS adresi sınırlı sayıda işlem imzalayabilir ve imzalar çok daha büyüktür. Bugünkü QRL ağı (sürüm 1), sıradan bilgisayar işlemcileriyle madencilik yapılabilen iş ispatı (proof of work) ile korunuyor. QRL 2.0 bunun yerine hisse ispatını getiriyor, blokları ML-DSA-87 (NIST tarafından standartlaştırılan, eski adı Dilithium olan algoritma) ile imzalıyor ve Ethereum'unkinden çatallanmış bir sanal makine ekliyor; böylece geliştiriciler akıllı sözleşmeleri tanıdık araçlarla çalıştırabilecek.

## Coin ne işe yarar

QRL işlem ücretlerini öder, bugün ağı koruyan madencileri ödüllendirir ve QRL 2.0'dan sonra doğrulayıcılar tarafından stake edilecek. Değeri tek bir fikre dayanıyor: kuantum tehdidi gerçeğe dönüşürse, zaten kuantuma dayanıklı olan bir zincir eski zincirlerden ayrılan parayı ve uygulamaları çekebilir. Bu fikir, Google araştırmacıları Mart 2026'daki bir makalede QRL'yi kuantum sonrası güvenliğe zaten sahip bir blokzincir olarak andığında dışarıdan destek buldu.

## Şu anki rakamlar

- Bugünkü fiyat: {{price:qrl}}
- Rekor: {{ath:qrl}} ({{athd:qrl}}), ondan {{fromath:qrl}}
- Piyasa değeri: {{mcap:qrl}} (kripto paralar arasında {{rank:qrl}})
- 12 aylık fiyat değişimi: {{chg1y:qrl}}
- 3 yıl boyunca günde 10 $: {{dca:qrl:3}}, yatırılan {{dcainv:3}} ({{dcaroi:qrl:3}})

## Hikâyesi

QRL, Peter Waterland tarafından kuruldu ve ilk tokenlarını 2017'deki bir kitlesel satışta (crowdsale) sattı. Ocak 2018'deki kripto patlamasında token, kendi ağı daha ortada yokken neredeyse 4 $'a ulaştı; ana ağ Haziran 2018'de açıldı. Ardından ilgi söndü ve fiyat %95'ten fazla değer kaybederek Aralık 2023'te yaklaşık 0,04 $'a kadar indi. QRL 2.0 üzerindeki çalışmalar sürdü: 2022'de herkese açık bir devnet, 2024'te beta test ağı, 2025 başında Testnet V1 ve 2026 başında Testnet V2; aynı yıl bağımsız denetimler başladı. 3 Aralık 2026'da, ABD kurumlarının kuantuma dayanıklı şifrelemeye daha hızlı geçilmesi çağrısının ardından QRL bir günde neredeyse %40 yükseldi.

## Alternatifler

Aynı "kuantum güvenli" hikâye için birkaç proje yarışıyor. [Algorand]({lang}/algo/) state proof'larında halihazırda kuantum sonrası Falcon imzalarını kullanıyor; [Starknet]({lang}/strk/) ise Aralık 2026'da kendi kuantuma dayanıklı blokzincirini duyurdu. En büyük zincirler [Bitcoin]({lang}/btc/) ve [Ethereum]({lang}/eth/) kendi yükseltmeleri üzerinde araştırma yapıyor — başarılı olurlarsa QRL'nin erken başlama avantajı daha az önem taşır.

## Başlıca riskler

- **Büyük dalgalanmalar:** küçük piyasa değeri, birkaç günde %30–50'lik hareketler demek; bunları çoğu zaman haber başlıkları tetikliyor.
- **Likidite:** QRL az sayıda borsada işlem görüyor, bu yüzden büyük bir tutarı almak ya da satmak fiyatı oynatabilir.
- **Teslimat:** QRL 2.0'ın ana ağı için henüz bir tarih yok; gecikmeler ya da denetim bulguları güveni sarsabilir.
- **Rekabet:** Bitcoin ve Ethereum kuantuma dayanıklı imzalar eklerse QRL'yi tutmanın ana nedeni zayıflar.
- **Küçük ekip ve topluluk:** geliştirme sınırlı sayıda kişiye ve fona bağlı.

## Düzenli alım yapıyorsanız bu ne anlama geliyor

QRL, tek bir teknoloji temasına yapılan dar ve yüksek riskli bir bahis. Düzenli olarak sabit bir tutarla almak giriş fiyatınızı zamana yayar, ancak proje başarısız olursa ya da tema gözden düşerse sizi korumaz. Bu tür coinlere yatırım yapmak isteyenlerin çoğu, onları kripto portföyünün çok küçük bir dilimiyle sınırlı tutar. Geçmiş getiriler gelecekteki kazancı garanti etmez.

*Yatırım tavsiyesi değildir.*

## Kaynaklar

- [The Quantum Resistant Ledger — resmi site ve QRL 2.0 (theqrl.org)](https://www.theqrl.org/2/)
- [Celebrating 8 years of QRL — yol haritası ve denetim durumu (theqrl.org, Haziran 2026)](https://www.theqrl.org/blog/celebrating-8-years/)
- [RFC 8391: XMSS — eXtended Merkle Signature Scheme (IETF)](https://www.rfc-editor.org/rfc/rfc8391)
- [Quantum Resistant Ledger fiyatı ve geçmişi (CoinGecko)](https://www.coingecko.com/en/coins/quantum-resistant-ledger)
