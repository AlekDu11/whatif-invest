---
title: "Paano magbasa ng candlestick chart: isang kandila muna, saka ang buong chart"
description: Apat na presyo ang ipinapakita ng isang candle: open, high, low, close. Paano basahin ang body at wicks, pumili ng timeframe, at ang 3 pagkakamali ng baguhan.
date: 2026-12-03T15:25:00Z
category: learn
track: trading
step: 4
assets: btc, spy
stat: 4
stat_label: presyo sa bawat candle — open, high, low at close
---
**Paano magbasa ng candlestick chart?** Ipinapakita ng bawat "candle" (kandila) kung ano ang ginawa ng presyo sa isang yugto ng panahon — halimbawa, isang araw: saan ito nagsimula (open), ang pinakamataas at pinakamababang punto (high, low), at saan ito nagtapos (close). Ang berde ay nangangahulugang nagsara nang mas mataas sa open; ang pula, mas mababa. Pagtabi-tabihin ang maraming candle at makikita mo ang kuwento ng market sa isang tingin.

> **Mga dapat tandaan**
> - Isang candle = 4 na presyo: open, high, low, close. Ang makapal na **body** ay mula open hanggang close; ang manipis na **wicks** (anino) ay umaabot sa high at low.
> - Ang **timeframe** ang nagsasabi kung ano ang isang candle: sa "1D" ay isang araw, sa "1h" ay isang oras. Ang parehong market ay puwedeng mukhang kalmado sa isa at magulo sa iba.
> - Inilalarawan ng candles ang nakaraan, hindi hinuhulaan ang hinaharap. Walang garantiya ang mga pattern na may magagarang pangalan — karamihan ng retail traders na nagte-trade sa maiikling chart ay nalulugi.

## Saan nagmula ang candles

Nagsimula ang candlestick charts sa Japan noong ika-18 siglo: pinag-aralan ng mangangalakal ng bigas na si Munehisa Homma kung paano pinagagalaw ng damdamin ng mga negosyante ang presyo ng bigas. Dinala ng Amerikanong analyst na si Steve Nison ang paraang ito sa Kanluran sa librong *Japanese Candlestick Charting Techniques* noong 1991. Ngayon, halos lahat ng exchange, broker at chart site — kasama ang [TradingView charts sa WhatIfStack]({lang}/btc/) — ay candles ang default.

## Isang candle, bahagi-bahagi

- **Body (makapal na bahagi):** mula presyo ng open hanggang presyo ng close.
- **Berde (o puti/hungkag) na body:** ang close ay **mas mataas** sa open — tumaas ang presyo sa panahong iyon.
- **Pula (o itim/puno) na body:** ang close ay **mas mababa** sa open — bumaba ang presyo.
- **Upper wick (anino):** ang manipis na linya hanggang sa **pinakamataas** na presyo.
- **Lower wick:** ang manipis na linya hanggang sa **pinakamababang** presyo.

Setting lang ang kulay, hindi batas. Sa China at South Korea, maraming app ang nagpapakita ng pagtaas sa pula at ng pagbaba sa berde o asul. Laging tingnan ang legend.

## Halimbawang kuwenta (ilustratibong numero)

Isipin ang isang daily candle ng bitcoin:

- Open: $90,000 — presyo sa simula ng araw.
- High: $93,000 — dulo ng upper wick.
- Low: $88,500 — dulo ng lower wick.
- Close: $92,000 — presyo sa pagtatapos ng araw.

Mas mataas ang close ($92,000) kaysa open ($90,000), kaya **berde** ang candle. Ang body ay $2,000 (+2.2%). Sa loob ng araw, bumaba ang presyo nang $1,500 sa ilalim ng open, saka umabot sa $93,000, pero hindi nanatili sa itaas: nagsara ito nang $1,000 na mas mababa. Ang buong range mula low hanggang high ay $4,500 — mga 5% sa isang araw. Mabilis na sukatan ang range na iyan kung gaano kagalaw (volatile) ang market.

Ang totoong presyo ng bitcoin ngayon: {{price:btc}}.

## Hakbang-hakbang: magbasa ng totoong chart sa loob ng 2 minuto

1. **Hakbang 1 — Magbukas ng asset page,** halimbawa [Bitcoin]({lang}/btc/) o ang S&P 500 fund na [SPY]({lang}/spy/), at mag-scroll pababa sa chart.
2. **Hakbang 2 — Lumipat sa candles** kung linya ang nakikita mo: sa TradingView chart, pindutin ang chart-type button (maliit na icon ng kandila) at piliin ang "Candles".
3. **Hakbang 3 — Pumili ng timeframe.** Magsimula sa "1D" (isang candle = isang araw). Ang "1W" (linggo) ay nagpapakita ng malaking larawan; ang "1h" o "15m" ay ingay na nagbabago bawat minuto.
4. **Hakbang 4 — Itapat ang cursor sa isang candle.** Lalabas sa itaas ang O, H, L, C (open, high, low, close). Itugma sa hugis: body = O hanggang C, wicks = H at L.
5. **Hakbang 5 — Basahin ang hanay, hindi isang candle lang.** Mas marami bang berde o pula nitong mga nakaraang linggo? Humahaba ba ang bodies (malalakas na galaw) o umiikli (kumakalma ang market)? Ang mahahabang wick ay nangangahulugang malayo ang narating ng presyo at bumalik — itinulak ito pabalik ng buyers o sellers.
6. **Hakbang 6 — Tingnan ang volume bars** sa ilalim ng chart: ang malaking candle na may malaking volume ay nangangahulugang maraming nag-trade; sa napakaliit na volume, mas kaunti ang ibig sabihin.

> **⚠️ Mag-ingat**
> - **Ituring na signal ang patterns.** Ang "hammer", "doji" o "engulfing" ay naglalarawan ng hugis, hindi pangako. Sinubukan ng isang pag-aaral noong 2006 sa *Journal of Banking & Finance* ang candlestick patterns sa malalaking US stocks (1992–2002) at walang nakitang dagdag na halaga para sa mga investor.
> - **Mag-trade sa 1-minute chart.** Halos puro ingay ang maiikling timeframe, at bawat trade ay may bayad at spread (tingnan ang aralin sa [order book at spread]({lang}/blog/order-book-and-spread/)). Natuklasan ng European regulator na ESMA na 74–89% ng retail accounts ang nalugi sa CFD trading.
> - **Makalimutan ang timeframe.** Ang "napakalaking pulang candle" sa 5-minute chart ay puwedeng maliit na pagbaba lang sa daily chart. Bago kumilos, tingnan kung anong timeframe ang binabasa mo.

## Ano ang ibig sabihin kung regular kang bumibili

Kung kaunti-kaunti kang bumibili buwan-buwan, hindi mo kailangang basahin ang bawat candle. Sapat na ang weekly o monthly chart para makita kung nasaan ang presyo kumpara sa nakaraang taon — at ang pulang candle ay nangangahulugan lang na mas marami nang kaunti ang mabibili ng susunod mong regular na pagbili sa parehong pera. Kasanayan sa pagbasa ang candles, hindi dahilan para mas madalas mag-trade.

Susunod sa WhatIfStack: tingnan kung ano ang ginagawa ng pinakamalalaking crypto traders sa [trading section]({lang}/trading/) at sa live na [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), idagdag ang assets sa iyong [watchlist]({lang}/me/), at hanapin ang lahat ng aralin sa [Matuto]({lang}/learn/).

## Mga pinagkunan

- [CME Group Education: mga uri ng chart — candlestick, line, bar](https://www.cmegroup.com/education/courses/technical-analysis/chart-types-candlestick-line-bar.html)
- [Britannica Money: candlestick charts at patterns](https://britannica.com/money/candlestick-pattern-charts)
- [Marshall, Young & Rose (2006): Candlestick technical trading strategies — can they create value for investors? Journal of Banking & Finance 30(8)](https://ideas.repec.org/a/eee/jbfina/v30y2006i8p2303-2323.html)
- [ESMA: mga hakbang laban sa panganib ng CFDs at binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Hindi ito payo sa pamumuhunan.*
