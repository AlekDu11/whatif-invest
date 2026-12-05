---
title: "Stop-loss at take-profit: paano itakda ang mga ito, hakbang-hakbang"
description: Ang stop-loss ay kusang nagbebenta para limitahan ang lugi, ang take-profit para siguraduhin ang kita. Paano itakda sa 5 hakbang, halimbawa at 3 pagkakamali.
date: 2026-12-05T13:45:00Z
category: learn
track: trading
step: 9
assets: btc, spy
stat: "1 : 2"
stat_label: halimbawa ng risk-to-reward — itaya ang $20 para tumarget ng $40; puwede kang magkamali sa 2 sa 3 trade at break even pa rin (bago ang fees)
---
**Ano ang stop-loss at take-profit?** Ang **stop-loss** ay order na awtomatikong nagbebenta kapag bumaba ang presyo sa level na pinili mo, para ang isang palpak na trade ay magastos lang ng halagang pinlano mo. Ang **take-profit** ay order na awtomatikong nagbebenta kapag umakyat ang presyo sa target mo, para masiguro ang kita kahit hindi ka nakabantay sa screen. Itakda ang dalawa **sa mismong pagbukas mo ng trade**, hindi mamaya.

> **Mahahalagang punto**
> - Ilagay ang stop kung saan malinaw nang mali ang ideya mo (halimbawa bahagyang nasa ilalim ng support level), hindi sa basta bilog na numero o sa halagang "masakit na".
> - Ginagarantiya ng stop-loss ang **pagbebenta**, hindi ang **presyo**: sa gap o crash, puwede itong mapunan nang mas mababa nang husto sa level mo.
> - Ikumpara ang layo hanggang take-profit sa layo hanggang stop. Sa 1 : 2, itinataya mo ang $1 para tumarget ng $2.

Una, ang tapat na bahagi: karamihan ng nagte-trade ay nalulugi. Natuklasan ng ESMA, ang regulator sa Europe, na 74–89% ng retail account na nagte-trade ng CFD (mga leveraged na taya sa presyo) ang nalugi. Hindi ka pakikitain ng stop at target — pinapanatili nilang maliit ang lugi at planado ang mga desisyon.

## Ang ideya sa isang minuto

Kapag bumibili ka, tatlong presyo ang mahalaga:

- **Entry** — kung saan ka bumili.
- **Stop-loss** — mas mababa sa entry. "Kapag umabot dito ang presyo, mali ang ideya ko; ibenta."
- **Take-profit** — mas mataas sa entry. "Kapag umabot dito ang presyo, masaya na ako; ibenta."

Ipinapaliwanag ng investor site ng US regulator na nagiging **market order** ang stop order kapag naabot ang stop price — nagbebenta ito sa susunod na available na presyo. Ang **stop-limit** order naman ay nagiging limit order: hindi ito kailanman magbebenta nang mas mababa sa limit mo, pero sa mabilis na pagbagsak baka hindi ito makabenta. Ang **trailing stop** ay umaakyat kasabay ng presyo (halimbawa laging 10% sa ilalim ng pinakamataas na presyo) at hindi kailanman bumababa.

Ikinukumpara ng **risk-to-reward ratio** ang dalawang layo. Stop na $2 ang layo at target na $4 ang layo = 1 : 2.

## Hakbang-hakbang: itakda ang stop-loss at take-profit

1. **Hakbang 1 — Magpasya bago bumili.** Isulat ang entry, stop at target. Kung hindi mo masabi kung saan ka magiging mali, huwag buksan ang trade.
2. **Hakbang 2 — Ilagay ang stop sa makatwirang level:** bahagyang nasa ilalim ng huling low o ng [support level]({lang}/blog/support-and-resistance/) kung saan tumalbog ang presyo dati. Mag-iwan ng kaunting puwang para hindi ito tamaan ng karaniwang paggalaw.
3. **Hakbang 3 — Kuwentahin ang laki ng posisyon mula sa stop.** Gamitin ang [1% rule]({lang}/blog/position-size-and-the-1-percent-rule/): perang handa mong mawala ÷ layo hanggang stop = gaano karami ang bibilhin.
4. **Hakbang 4 — Itakda ang target.** Pumili ng level na kahit doble ang layo kaysa sa stop (1 : 2), mas mainam kung malapit sa resistance level kung saan lumitaw ang mga seller dati. Kung mas malapit pa roon ang pinakamalapit na resistance, baka hindi talaga sulit ang trade.
5. **Hakbang 5 — Ilagay ang dalawang order sa app.** Sa karamihan ng exchange at broker, buksan ang order form at hanapin ang "TP/SL", "Stop-loss / Take-profit" o "bracket order"; ilagay ang trigger prices, saka tingnan ang listahan ng open orders para matiyak na naroon talaga ang dalawa. Sa Hyperliquid, halimbawa, nagti-trigger ang TP/SL sa **mark price** (isang patas na reference price), at tumatanggap ang market TP/SL orders ng hanggang 10% na slippage, ayon sa docs nito.

## Halimbawang may numero

May trading account kang $2,000 at nagtataya ka ng 1% = **$20** kada trade. Nasa **$50** ang isang coin; dalawang beses itong tumalbog malapit sa $47.

| | Presyo | Layo | Resulta para sa 5 coin |
|---|---|---|---|
| Entry | $50 | — | $250 ang nagamit |
| Stop-loss | $46 | $4 pababa | **−$20** (1% ng account) |
| Take-profit | $58 | $8 pataas | **+$40** (2% ng account) |

Risk $4, reward $8 → **1 : 2**. Ngayon ang kuwentang nagpapahalaga rito: sa 1 : 2, nalulugi ka ng $20 kapag mali at kumikita ng $40 kapag tama. Sa 3 trade, 2 talo (−$40) at 1 panalo (+$40) = break even bago ang fees. Hindi mo kailangang tumama nang madalas — pero itinutulak pataas ng fees at slippage (pagkakuha ng mas pangit na presyo kaysa plano) ang break-even point.

At ang babala sa numero: kung may masamang balita magdamag at nagbukas ang coin sa **$42**, ang simpleng stop sa $46 ay magbebenta malapit sa $42. Ang lugi mo ay 5 × $8 = $40, doble ng plano. Kaya habang nag-aaral, panatilihing maliit ang posisyon at iwasan ang leverage.

Para sa paghahambing, Bitcoin ngayon: {{price:btc}}, {{fromath:btc}} mula sa record nito — ang ganyang laki ng galaw ang dahilan kung bakit dapat itakda ang stop bago, hindi pagkatapos.

> **⚠️ Mag-ingat**
> - **Pagbaba sa stop** kapag lumalapit na ang presyo ("tatalbog din iyan"). Ginagawa nitong 5% o higit pa ang planadong 1% na lugi. Puwede lang ilipat ang stop **pataas** (papunta sa kita), hindi kailanman pababa.
> - **Masyadong dikit ang stop.** Ang stop na 0.5% ang layo sa coin na gumagalaw nang 5% araw-araw ay tatamaan ng karaniwang ingay. Tingnan muna kung gaano kalaki karaniwang gumalaw ang presyo bago pumili.
> - **Walang stop habang naka-leverage.** Kapag hiram na pera, puwedeng isara (i-liquidate) ng exchange ang posisyon mo bago ka pa makatugon. Tingnan kung paano ito nangyayari sa totoong mga trader sa [Hyperliquid whale tracker]({lang}/trading/hyperliquid/).

## Ano ang ibig sabihin kung regular kang bumibili

Kung bumibili ka nang kaunti buwan-buwan at hinahawakan nang maraming taon — malawak na [S&P 500 fund]({lang}/spy/) o [Bitcoin]({lang}/btc/) — kadalasan **hindi** mo kailangan ng stop-loss: ilalabas ka ng stop sa pangmatagalang plano sa bawat karaniwang pagbaba. Ang stop at target ay mga kasangkapan para sa hiwalay at maliit na pondo na ginagamit mo sa panandaliang trade. Panatilihing magkahiwalay ang dalawang pondo.

Susunod sa WhatIfStack: tingnan kung paano naisasara ang mga posisyon ng malalaking trader sa [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), basahin ang [seksyong Trading]({lang}/trading/), subaybayan ang mga posisyon mo sa [iyong portfolio]({lang}/me/), at hanapin ang lahat ng aralin sa [pahina ng Matuto]({lang}/learn/).

## Mga pinagmulan

- [Investor.gov (SEC): Investor bulletin — stop, stop-limit and trailing stop orders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [ESMA: mga hakbang ng product intervention sa CFD at binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Hyperliquid Docs: take profit at stop loss orders (TP/SL)](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/take-profit-and-stop-loss-orders-tp-sl)
- [FINRA: Frequent intraday trading — understanding the basics](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Hindi ito payo sa pamumuhunan.*
