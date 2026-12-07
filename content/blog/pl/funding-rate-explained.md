---
title: "Funding rate: dlaczego płacisz albo dostajesz pieniądze za trzymanie perpa"
description: Funding rate to mała płatność między longami a shortami co kilka godzin. Jak działa, gdzie go zobaczyć, przykład z liczbami i 3 najdroższe błędy.
date: 2026-12-07T02:25:00Z
category: learn
track: trading
step: 12
assets: btc, eth, hype
stat: 10,95%
stat_label: rocznie — tyle daje domyślny funding na Binance, 0,01% co 8 godzin, jeśli płacisz go przy każdej płatności przez 365 dni (zasady fundingu Binance)
---
**Czym jest funding rate?** To niewielka płatność, którą traderzy [kontraktu perpetual]({lang}/blog/futures-and-perpetual-contracts/) przekazują sobie nawzajem co kilka godzin. Gdy jest **dodatni**, ci, którzy grają na wzrost (**longi**), płacą tym, którzy grają na spadek (**shortom**); gdy jest **ujemny**, shorty płacą longom. Giełda używa go, żeby cena perpa trzymała się blisko prawdziwej ceny (spot).

> **Najważniejsze**
> - Funding liczy się od **całej pozycji**, a nie od twojego depozytu — przy [dźwigni]({lang}/blog/leverage-explained/) może szybko zjeść twój depozyt.
> - Płacisz albo dostajesz go tylko wtedy, gdy trzymasz pozycję dokładnie w momencie naliczenia fundingu.
> - Bardzo wysoki funding oznacza, że jedna strona jest zatłoczona — to ostrzeżenie, a nie sygnał do transakcji.

## Po co istnieje funding

Zwykły kontrakt futures ma datę wygaśnięcia, więc tego dnia jego cena musi spotkać się z prawdziwą ceną. Perpetual nigdy nie wygasa, więc potrzebuje innego „magnesu”. Tym magnesem jest funding:

- Za dużo kupujących → perp jest notowany **powyżej** spotu → funding robi się dodatni → longi płacą shortom → trzymanie longa drożeje, a cena jest ściągana w dół.
- Za dużo sprzedających → perp jest notowany **poniżej** spotu → funding robi się ujemny → shorty płacą longom.

## Jak działają liczby

Na kontraktach futures Binance funding jest domyślnie płacony co **8 godzin** (00:00, 08:00 i 16:00 UTC). Stawka ma dwie części: stałą **część odsetkową** 0,03% dziennie (0,01% na 8 godzin) i **premię** — o ile cena perpa różni się od ceny indeksu. Na spokojnym rynku stawka często wynosi dokładnie 0,01%. Binance może skrócić interwał do 1 godziny, gdy stawka dojdzie do swojego limitu. Na Hyperliquid funding jest płacony **co godzinę**.

Wzór, którego naprawdę potrzebujesz, jest prosty:

**Płatność fundingu = wielkość pozycji × funding rate**

Giełda nie pobiera opłaty od fundingu — pieniądze przechodzą od jednej grupy traderów do drugiej.

## Krok po kroku: sprawdź funding, zanim otworzysz transakcję

1. **Krok 1 – Znajdź linijkę z fundingiem** na ekranie perpa, przy cenie: np. „Funding / Countdown 0.0100% 03:12:45”. Odliczanie pokazuje czas do następnej płatności.
2. **Krok 2 – Odczytaj znak.** Plus = płacą longi. Minus = płacą shorty. Jeśli planujesz longa, a funding jest na plusie, to ty płacisz.
3. **Krok 3 – Sprawdź interwał.** 8 godzin, 4 godziny czy 1 godzina? Wiele aplikacji pokazuje to w „Szczegółach kontraktu”. 0,01% na godzinę to osiem razy więcej niż 0,01% na 8 godzin.
4. **Krok 4 – Policz koszt dla swojego planu.** Wielkość pozycji × stawka × liczba płatności w czasie, gdy trzymasz pozycję. Porównaj wynik ze swoim depozytem, a nie z pozycją.
5. **Krok 5 – Zajrzyj do historii.** Większość giełd pokazuje wykres historii fundingu. Jeśli funding skoczył daleko ponad normę, rynek jest zatłoczony po jednej stronie, a gwałtowne ruchy przeciwko tej stronie (i likwidacje) są bardziej prawdopodobne.

## Przykład z liczbami

Otwierasz **longa** na perpie BTC o wartości **10 000 USD** z depozytem **1000 USD** (10x). Okrągłe liczby dla łatwiejszych obliczeń.

| Funding rate (co 8 godzin) | Za płatność | Dziennie (3 płatności) | 30 dni | Część twojego depozytu 1000 USD |
|---|---|---|---|---|
| +0,01% (spokojny rynek) | 1 USD | 3 USD | 90 USD | **9%** |
| +0,05% (rozgrzany rynek) | 5 USD | 15 USD | 450 USD | **45%** |
| −0,01% (płacą shorty) | +1 USD dla ciebie | +3 USD | +90 USD | +9% |

Nawet na spokojnym rynku long z dźwignią 10x trzymany przez miesiąc kosztuje ok. 9% twojego depozytu tylko na fundingu — przed opłatami transakcyjnymi i zanim cena w ogóle się ruszy. W skali roku 0,01% co 8 godzin daje 10,95% całej pozycji.

Bitcoin teraz: {{price:btc}}. Co robią najwięksi traderzy na perpach? Pozycje long i short wielorybów na BTC na żywo: [tracker wielorybów Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Uwaga**
> - **Zapominanie o mnożniku.** 0,01% brzmi jak drobiazg, ale liczy się od całej pozycji. Przy dźwigni 10x to 0,1% twoich pieniędzy przy każdej płatności.
> - **Ślepe „farmienie” ujemnego fundingu.** Zbieranie fundingu na shorcie nic nie daje, jeśli cena skoczy o 10% przeciwko tobie. Ryzyko ceny jest dużo większe niż sama płatność.
> - **Traktowanie wysokiego fundingu jak sygnału.** Pokazuje tłok, a nie kierunek. Zatłoczony rynek może taki zostać dłużej, niż wytrzyma twój depozyt. Wielkość każdej transakcji dobieraj według [zasady 1%]({lang}/blog/position-size-and-the-1-percent-rule/) i ustawiaj [stop-loss]({lang}/blog/stop-loss-and-take-profit/).

Większość inwestorów detalicznych traci pieniądze na produktach z dźwignią — europejski regulator ESMA ustalił, że 74–89% detalicznych rachunków CFD traciło pieniądze, gdy w 2018 r. ograniczał te produkty. Funding to kolejny koszt ponad to.

## Co to oznacza, jeśli kupujesz regularnie

Jeśli co miesiąc kupujesz trochę kryptowaluty na rynku spot, nigdy nie płacisz fundingu: nie ma kontraktu, wygaśnięcia ani likwidacji. Funding jest kosztem tylko dla tych, którzy handlują perpami. Jeśli chcesz zrozumieć nastroje na rynku, warto jednak na niego zerknąć — po prostu jako informację.

Dalej na WhatIfStack: sprawdź, czy wieloryby są głównie na longach czy na shortach w [trackerze wielorybów Hyperliquid]({lang}/trading/hyperliquid/), przeczytaj [centrum Tradingu]({lang}/trading/), porównaj [giełdy]({lang}/exchanges/), zajrzyj na stronę [Bitcoina]({lang}/btc/) i znajdź wszystkie lekcje na [stronie Nauka]({lang}/learn/).

## Źródła

- [Binance: Introduction to Binance Futures funding rates](https://www.binance.com/en/support/faq/360033525031)
- [Dokumentacja Hyperliquid: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [CFTC: Crypto asset perpetual contracts — one-pager](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [ESMA: Product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*To nie jest porada inwestycyjna.*
