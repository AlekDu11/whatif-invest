---
title: "Moving averages (MA 50 at MA 200) na ipinaliwanag nang walang jargon"
description: Ang moving average ay average na presyo ng huling N araw bilang linya. MA 50/200 sa 4 na hakbang, golden at death cross, totoong halimbawa.
date: 2026-12-04T03:50:00Z
category: learn
track: trading
step: 6
assets: btc, spy
stat: 14 Abril 2025
stat_label: ang "death cross" ng S&P 500 — pagsapit ng huling bahagi ng Hunyo 2025, nasa record na ulit ang index
---
**Ano ang moving average?** Ito ang average na closing price ng huling N araw (halimbawa 50 o 200), kinukuwenta ulit araw-araw at iginuguhit bilang makinis na linya sa chart. Itinatago nito ang ingay ng bawat araw para makita mo ang direksyon ng trend — pero dahil gawa ito sa mga lumang presyo, laging huli ang reaksyon nito.

> **Mga dapat tandaan**
> - **MA 50** = average ng huling 50 daily close (ang maikling trend). **MA 200** = average ng huling 200 (ang mahabang trend).
> - Kapag ang presyo ay **nasa itaas** ng pataas na MA 200, karaniwang tinatawag itong uptrend; kapag **nasa ibaba** ng pababang MA 200, downtrend.
> - Sikat na signal ang **golden cross** (tumawid ang MA 50 pataas sa MA 200) at **death cross** (tumawid pababa) — pero huli silang dumarating at madalas pumalya. Hindi sila utos na bumili o magbenta.

## Paano ito gumagana, sa isang minuto

Kunin ang huling 5 closing price: 10, 11, 12, 11, 13. Pagsamahin (57) at hatiin sa 5: 11.4 ang 5-day average. Bukas, aalisin mo ang pinakaluma, idaragdag ang pinakabago at kukuwentahin ulit — "gumagalaw" ang average. Isang tuldok bawat araw, at may linya ka na.

Iyan ang **simple moving average (SMA)**. Mayroon ding **exponential moving average (EMA)**, na mas binibigyang-bigat ang mga bagong araw kaya medyo mas mabilis lumiko. Ipinaliliwanag ng Fidelity ang dalawa at sinasabing mas malapit sumunod ang 50-day sa mga bagong galaw, habang pinapakinis ng 200-day ang pangmatagalang trend.

## Hakbang-hakbang: idagdag ang MA 50 at MA 200 sa chart

1. **Hakbang 1 — Magbukas ng chart,** halimbawa [Bitcoin]({lang}/btc/) o ang S&P 500 fund na [SPY]({lang}/spy/), at piliin ang **daily** na timeframe ("1D").
2. **Hakbang 2 — Pindutin ang "Indicators"** sa itaas ng TradingView chart, i-type ang "Moving Average" at piliin ang "Moving Average" (simple). Gawin ito nang dalawang beses.
3. **Hakbang 3 — Itakda ang haba.** I-click ang gear sa tabi ng pangalan ng bawat linya: gawing **50** ang isa at **200** ang isa. Bigyan sila ng magkaibang kulay.
4. **Hakbang 4 — Basahin ang tatlong bagay:**
   - Nasa **itaas o ibaba** ba ng MA 200 ang presyo?
   - Ang MA 200 ba ay **pataas, patag o pababa**?
   - Nasaan ang mga linya **kaugnay ng isa't isa**? Kapag nasa itaas ng MA 200 ang MA 50, karaniwang mas malakas ang kamakailang trend kaysa sa mahaba.
5. **Hakbang 5 — Ituring ang mga linya bilang zone, hindi pader.** Madalas huminto ang presyo malapit sa malaking moving average (puwede itong gumanap na [support o resistance]({lang}/blog/support-and-resistance/)), pero madalas din itong tumatagos nang diretso.

## Totoong halimbawa: ang S&P 500 noong 2025

Noong unang bahagi ng Abril 2025, bumagsak nang husto ang US stocks matapos ianunsyo ang mga bagong taripa. Noong **14 Abril 2025**, tumawid pababa ang 50-day average ng S&P 500 sa 200-day average nito — isang "death cross". Ang sinumang nagbenta sa signal na iyon ay nagbenta matapos mangyari ang karamihan ng pagbagsak: pagsapit ng huling bahagi ng Hunyo 2025, nasa record high na ulit ang index, at malapit nang tumawid pabalik pataas ang 50-day line sa 200-day.

May dalawang panig ang kasaysayan. Lumitaw din ang death cross bago ang bear markets noong 2000 at 2007–2008, at noong Marso 2022 inabot nang mga 11 buwan bago naging golden cross ulit ang isa. Ang isang cross ay nagsasabi kung ano ang *nangyari* sa trend, hindi kung ano ang *mangyayari*.

Presyo ng Bitcoin ngayon: {{price:btc}}. Idagdag ang dalawang linya sa chart nito at tingnan kung nasaan sila ngayon.

Ano ang ginagawa ngayon ng pinakamalalaking trader sa BTC? Mga long at short position ng mga whale, live: [Hyperliquid whale tracker]({lang}/trading/hyperliquid/).

{{whales:BTC}}

> **⚠️ Mag-ingat**
> - **Pag-trade sa bawat cross.** Sa patagilid na merkado, paulit-ulit na tumatawid ang presyo sa mga average — bawat isa ay maliit na lugi plus fees. Pinakamahusay gumana ang moving averages sa malinaw na trend; sa pabago-bagong merkado, maraming maling signal.
> - **Nakakalimutang huli sila.** Ang 200-day line ay tumutugon sa mga nangyari ilang buwan na ang nakalipas. Pagliko nito, madalas tapos na ang malaking bahagi ng galaw.
> - **Gumagamit ng leverage dahil "pataas ang trend".** Ginagawang liquidation ng hiniram na pera ang normal na pagbaba pabalik sa average. Nalaman ng European regulator na ESMA na 74–89% ng retail CFD accounts ang nalugi — karamihan ay gumagamit ng leverage.

## Ano ang ibig sabihin kung regular kang bumibili

Kung naglalagay ka ng parehong halaga bawat buwan, hindi mo kailangan ang mga crossover. Pero puwede pa ring maging kalmadong reality check ang MA 200: kapag malayo sa itaas nito ang presyo, bumibili ka matapos ang malakas na pagtaas; kapag nasa ibaba, bumibili ka sa mahinang panahon — na para sa pangmatagalang regular na bumibili ay nangangahulugang mas maraming units sa parehong pera. Manatili sa plano.

Susunod sa WhatIfStack: tuklasin ang [trading hub]({lang}/trading/), panoorin ang live na posisyon sa [Hyperliquid whale tracker]({lang}/trading/hyperliquid/), idagdag ang mga asset sa iyong [watchlist]({lang}/me/) at hanapin ang lahat ng aralin sa [Learn page]({lang}/learn/).

## Mga pinagkunan

- [Fidelity: How to use moving averages](https://www.fidelity.com/viewpoints/active-investor/moving-averages)
- [Nasdaq / MarketBeat: S&P 500 at Nasdaq-100 nagpakita ng death cross (Abril 2025)](https://www.nasdaq.com/articles/sp-500-and-nasdaq-100-flashed-death-crosses-should-you-worry)
- [ESMA: product intervention measures sa CFDs at binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Hindi ito payo sa pamumuhunan.*
