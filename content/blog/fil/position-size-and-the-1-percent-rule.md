---
title: "Laki ng posisyon at ang 1% rule: magkano ang dapat itaya sa bawat trade"
description: Ang 1% rule: kapag pumalya ang trade, hanggang 1% lang ng account ang mawawala. Paano kalkulahin ang laki ng posisyon sa 5 hakbang, halimbawa at 3 malaking pagkakamali.
date: 2026-12-05T03:50:00Z
category: learn
track: trading
step: 8
assets: btc, spy
stat: −9.6%
stat_label: account pagkatapos ng 10 sunod-sunod na talong trade na tig-1% ang risk — kung tig-10% ay −65%
---
**Magkano ang dapat mong itaya sa bawat trade?** Maraming gabay sa trading ang gumagamit ng **1% rule**: kapag mali ang takbo ng trade at tumama ang stop-loss mo, hindi ka mawawalan ng higit sa 1% ng buong trading account mo. Ang **laki ng posisyon** (gaano karami ang bibilhin) ay kinukuwenta mula sa limitasyong iyon — hindi sa kung gaano ka kasigurado.

> **Mahahalagang punto**
> - **Risk ≠ laki ng posisyon.** Ang risk ay ang mawawala kapag tumama ang stop-loss; puwedeng mas malaki nang husto ang posisyon kaysa 1% ng account.
> - **Formula:** laki ng posisyon = (account × 1%) ÷ (presyo ng pasok − presyo ng stop).
> - Maliit na risk kada trade ang nagpapanatili sa iyo sa laro sa sunod-sunod na talo: 10 sunod na talo sa 1% ay mga 9.6% ng account; sa 10% ay mga 65%.

Una, tapat tayo: karamihan ng nagte-trade ay nalulugi. Natuklasan ng regulator sa Europa na ESMA na 74–89% ng retail CFD account (ang CFD ay pustahan sa presyo na may leverage) ay nalugi. Hindi ka pagkakakitaan ng 1% rule — pinipigilan lang nito na maubos ang account mo dahil sa isang maling ideya.

## Ang ideya sa isang minuto

Ang **stop-loss** (order na awtomatikong nagbebenta kapag bumagsak ang presyo sa antas na pinili mo) ang nagtatakda kung saan mo aaminin na mali ka. Ang **layo** ng presyo ng bili at ng stop ang nagsasabi kung magkano ang mawawala kada coin o share. Hatiin ang perang handa mong mawala sa layong iyon, at malalaman mo kung ilang coin o share ang bibilhin.

Malapad na stop → mas maliit na posisyon. Masikip na stop → mas malaking posisyon. Pareho pa rin ang perang nakataya.

## Hakbang-hakbang: kalkulahin ang laki ng posisyon

1. **Hakbang 1 — Isulat ang laki ng trading account mo.** Pera lang na nakalaan sa trading, hindi ang ipon mo. Halimbawa: **$2,000**.
2. **Hakbang 2 — Piliin ang risk kada trade.** Karaniwan ang 1%; madalas 0.5% ang gamit ng mga baguhan. Ang 1% ng $2,000 = **$20**. Ito ang pinakamalaking handa mong mawala sa trade na ito.
3. **Hakbang 3 — Itakda ang stop-loss bago bumili.** Ilagay kung saan malinaw nang mali ang ideya mo, halimbawa bahagyang nasa ilalim ng [support level]({lang}/blog/support-and-resistance/) sa chart — hindi sa basta bilog na numero.
4. **Hakbang 4 — Sukatin ang layo** mula sa presyo ng pasok hanggang sa stop, kada coin o share.
5. **Hakbang 5 — Hatiin:** perang nakataya ÷ layo = ilang unit ang bibilhin. Pagkatapos, ilagay ang order **at ang stop-loss nang sabay**, at kuwentahin ulit ang 1% tuwing lumalaki o lumiliit ang account.

## Halimbawang may numero

May $2,000 ka at gusto mong bumili ng coin na nasa **$50**. Ang stop mo ay nasa **$46**, sa ilalim ng antas na dalawang beses nang tumalbog ang presyo.

| | Halaga |
|---|---|
| Risk kada trade (1% ng $2,000) | $20 |
| Layo hanggang stop ($50 − $46) | $4 kada coin |
| Laki ng posisyon ($20 ÷ $4) | **5 coin** |
| Perang ginamit (5 × $50) | $250 (12.5% ng account) |

Kung bumaba ang presyo sa $46, mawawalan ka ng 5 × $4 = $20 — eksaktong 1% (dagdag ang maliit na fee). Ang naglagay naman ng **buong $2,000** sa parehong trade na may parehong stop ay mawawalan ng $160, o 8%, sa iisang ideya.

Ngayon, ang sunod-sunod na talo. Kahit magagaling na trader ay puwedeng matalo nang 10 beses nang sunod:

| Risk kada trade | Pagkatapos ng 10 sunod na talo | Kitang kailangan para lang makabawi |
|---|---|---|
| 1% | 0.99¹⁰ ≈ natira 90.4% (−9.6%) | mga +10.6% |
| 10% | 0.9¹⁰ ≈ natira 34.9% (−65%) | mga +187% |

Iyan ang buong punto ng rule: habang lumalalim ang lugi, mas mahirap itong mabawi.

Hindi binabago ng **leverage** (pagte-trade gamit ang hiniram na pera) ang kuwenta ng risk: sa 10× leverage, $25 lang na sariling pera ang kailangan ng parehong 5-coin na posisyon, pero kapag tumama ang stop, $20 pa rin ang mawawala. Ang panganib: kapag sobra ang leverage, puwedeng isara (i-liquidate) ng exchange ang posisyon mo **bago** pa umabot sa stop. Tingnan kung paano ito nangyayari sa totoong mga trader sa [Hyperliquid whale tracker]({lang}/trading/hyperliquid/).

> **⚠️ Mag-ingat**
> - **Pagpili ng laki batay sa pakiramdam.** «Sigurado ako, todo na» — ganito binubura ng isang trade ang ilang buwang pinaghirapan. Ang layo ng stop ang nagpapasya sa laki, hindi ang kumpiyansa mo.
> - **Paglayo ng stop** kapag papalapit na ang presyo. Tahimik na nagiging 3% o 5% ang 1% mo. Itakda ang stop bago bumili at huwag nang galawin.
> - **Paniniwalang laging tatama ang stop sa presyo mo.** Nagbababala ang investor site ng regulator ng US na nagiging market order ang stop order: sa mabilis na bagsak o sa gap, puwede kang maibenta nang mas mababa nang husto sa stop. Maglaan ng palugit.

## Ano ang ibig sabihin kung regular kang bumibili

Kung bumibili ka lang ng kaunti buwan-buwan at hinahawakan ito, halimbawa ang malawak na [S&P 500 fund]({lang}/spy/) o [Bitcoin]({lang}/btc/), nag-iinvest ka, hindi nagte-trade: walang stop-loss at walang formula ng laki, at ang «pagkontrol sa risk» mo ay bumili lang ng kayang iwan nang ilang taon. Ang 1% rule ay para sa hiwalay na pondong gamit mo sa mga panandaliang trade. Paghiwalayin ang dalawa.

Susunod sa WhatIfStack: tingnan kung paano bumubuo at nawawalan ng posisyon ang malalaking trader sa [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), basahin ang [seksyong Trading]({lang}/trading/), subaybayan ang mga posisyon mo sa [iyong portfolio]({lang}/me/), at hanapin ang lahat ng aralin sa [pahina ng Matuto]({lang}/learn/).

## Mga pinagmulan

- [ESMA: mga hakbang ng product intervention sa CFD at binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Investor.gov (SEC): Investor bulletin — stop, stop-limit and trailing stop orders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [FINRA: Frequent intraday trading — understanding the basics](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Hindi ito payo sa pamumuhunan.*
