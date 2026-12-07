---
title: "Likwidacja: jak do niej dochodzi i jak obliczyć cenę likwidacji"
description: Likwidacja to moment, gdy giełda zamyka twoją pozycję z dźwignią, bo depozyt prawie się skończył. Wzór, przykład z liczbami i 3 najdroższe błędy.
date: 2026-12-07T14:20:00Z
category: learn
track: trading
step: 13
assets: btc, eth, hype
stat: 19 mld USD
stat_label: tyle pozycji krypto z dźwignią zamknięto przymusowo 10–11 października 2025 na ponad 1,6 mln kont — największa fala likwidacji w historii (dane CoinGlass za CoinGecko)
---
**Czym jest likwidacja?** Gdy handlujesz z [dźwignią]({lang}/blog/leverage-explained/), giełda pożycza ci większość pozycji. Jeśli cena idzie przeciwko tobie, a twoje własne pieniądze (**depozyt**, ang. margin) spadną do małego minimum, giełda zamyka twoją pozycję przymusowo. To przymusowe zamknięcie to **likwidacja** — a pieniądze, które wpłaciłeś na tę transakcję, zwykle przepadają.

> **Najważniejsze**
> - Cena likwidacji jest ustalona w chwili otwarcia transakcji — sprawdź ją, zanim naciśniesz „Kup” albo „Sprzedaj”.
> - Im wyższa dźwignia, tym jest bliżej: przy 10x spadek o ok. 9% może wyzerować longa.
> - [Stop-loss]({lang}/blog/stop-loss-and-take-profit/) zamyka cię wcześniej i na twoich warunkach; likwidacja zamyka cię w najgorszym momencie.

## Jak działa likwidacja

Dwa pojęcia, które trzeba znać:

- **Depozyt początkowy** (initial margin) — pieniądze, które wpłacasz, by otworzyć transakcję. Przy 10x za 1000 USD otwierasz pozycję o wartości 10 000 USD.
- **Depozyt podtrzymujący** (maintenance margin) — małe minimum, które giełda każe ci utrzymywać, dopóki transakcja jest otwarta. Na Hyperliquid to połowa depozytu początkowego przy maksymalnej dźwigni danej monety: 1,25% dla monet z maksymalną dźwignią 40x. Na Binance to stawka, która rośnie wraz z wielkością pozycji.

Gdy straty zjedzą depozyt do poziomu podtrzymującego, wkracza giełda. Używa **ceny mark** (uczciwej ceny liczonej z kilku giełd), a nie ostatniej transakcji, więc jedna dziwna transakcja nie powinna cię zlikwidować. Binance pobiera opłatę likwidacyjną od zlikwidowanej kwoty; Hyperliquid podaje, że nie pobiera żadnej.

## Wzór (depozyt izolowany)

Dla pozycji z depozytem **izolowanym** (zagrożony jest tylko depozyt tej transakcji) cena likwidacji to w przybliżeniu:

- **Long:** cena wejścia × (1 − 1/dźwignia) ÷ (1 − stawka depozytu podtrzymującego)
- **Short:** cena wejścia × (1 + 1/dźwignia) ÷ (1 + stawka depozytu podtrzymującego)

Opłaty i [płatności fundingu]({lang}/blog/funding-rate-explained/) powoli przesuwają ją bliżej ceny. Przy depozycie **krzyżowym** (cross) giełda używa całego salda konta jako zabezpieczenia — cena likwidacji jest dalej, ale możesz stracić wszystko na koncie, a nie tylko depozyt jednej transakcji.

## Krok po kroku: znajdź i chroń swoją cenę likwidacji

1. **Krok 1 – Wybierz depozyt izolowany** w oknie zlecenia (przełącznik „Cross / Isolated” obok ustawienia dźwigni). Jako początkujący chcesz, żeby ryzyko każdej transakcji było ograniczone.
2. **Krok 2 – Ustaw niską dźwignię.** Zacznij od 2–3x, a nie od maksimum, na jakie pozwala suwak.
3. **Krok 3 – Odczytaj „szacowaną cenę likwidacji”** („Est. liquidation price”) w oknie zlecenia, zanim potwierdzisz. Pokazuje ją każda duża giełda.
4. **Krok 4 – Porównaj ją ze zwykłymi wahaniami ceny.** Jeśli moneta często rusza się o 5% dziennie, a twoja likwidacja jest 4% dalej, transakcja może zginąć w zupełnie zwyczajny dzień.
5. **Krok 5 – Ustaw stop-loss dużo wcześniej.** Twój stop musi zadziałać na długo przed likwidacją. Dobierz wielkość transakcji według [zasady 1%]({lang}/blog/position-size-and-the-1-percent-rule/).
6. **Krok 6 – Pilnuj wskaźnika depozytu** (margin ratio) po otwarciu. Binance radzi trzymać go poniżej 80%; przy 100% zaczyna się likwidacja. Dopłata depozytu odsuwa cenę likwidacji; dokładanie do stratnej transakcji zwykle ją przybliża.

## Przykład z liczbami

Okrągłe liczby do obliczeń. Otwierasz **longa** na BTC po **100 000 USD**, depozyt izolowany, depozyt podtrzymujący **1,25%**:

| Dźwignia | Twój depozyt na pozycję 10 000 USD | Cena likwidacji | Spadek, który cię likwiduje |
|---|---|---|---|
| 2x | 5000 USD | 50 633 USD | −49,4% |
| 5x | 2000 USD | 81 013 USD | −19,0% |
| 10x | 1000 USD | 91 139 USD | −8,9% |
| 20x | 500 USD | 96 203 USD | −3,8% |
| 40x | 250 USD | 98 734 USD | −1,3% |

A teraz prawdziwa historia: **10 października 2025** bitcoin spadł ze szczytu 122 574 USD do 104 782 USD następnego dnia — o około 14,5%. W ciągu tych dwóch dni na całym rynku zlikwidowano pozycje z dźwignią warte ponad **19 mld USD**, z ponad 1,6 mln kont (dane CoinGlass podane przez CoinGecko). Każdy, kto miał longa z dźwignią 10x lub wyższą blisko szczytu, został wyczyszczony, choć sam bitcoin wciąż był powyżej 100 000 USD.

Bitcoin teraz: {{price:btc}}. Gdzie są ceny likwidacji dużych traderów? Pozycje long i short wielorybów na BTC na żywo: [tracker wielorybów Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Uwaga**
> - **Depozyt krzyżowy bez zrozumienia, jak działa.** Jedna zła transakcja może opróżnić całe saldo konta, a nie tylko depozyt tej transakcji.
> - **„Dopłacę depozyt, żeby ją uratować”.** Dokładanie raz po raz do stratnej transakcji zamienia małą stratę w dużą. Zdecyduj o wyjściu, zanim wejdziesz.
> - **Wysoka dźwignia na szybkim rynku.** Kaskady likwidacji (przymusowa sprzedaż wywołująca kolejną przymusową sprzedaż) przesuwają cenę w kilka minut — szybciej, niż zdążysz zareagować.

Większość inwestorów indywidualnych traci pieniądze na produktach z dźwignią: gdy europejski regulator ESMA ograniczył CFD w 2018 roku, ustalił, że 74–89% detalicznych rachunków CFD traciło pieniądze. Wiele z tych strat to właśnie likwidacje.

## Co to oznacza, jeśli kupujesz regularnie

Jeśli kupujesz monety albo ETF po trochu i bez dźwigni, **nie ma żadnej ceny likwidacji**. Spadek o 30% boli, ale nikt nie może przymusowo sprzedać tego, co masz — możesz poczekać na odbicie albo dalej kupować. To największa praktyczna różnica między inwestowaniem a tradingiem z dźwignią.

Dalej na WhatIfStack: sprawdź, które wieloryby są blisko likwidacji, w [trackerze wielorybów Hyperliquid]({lang}/trading/hyperliquid/), przeczytaj [centrum Tradingu]({lang}/trading/), zajrzyj na strony [Bitcoina]({lang}/btc/) i [Ethereum]({lang}/eth/), porównaj [giełdy]({lang}/exchanges/) i znajdź wszystkie lekcje na [stronie Nauka]({lang}/learn/).

## Źródła

- [Dokumentacja Hyperliquid: Liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- [Binance: zasady likwidacji na Futures](https://www.binance.com/en-AE/support/faq/360033525271)
- [CoinGecko: krach krypto z 10 października wyjaśniony](https://www.coingecko.com/learn/october-10-crypto-crash-explained)
- [ESMA: środki interwencji produktowej dotyczące CFD i opcji binarnych (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*To nie jest porada inwestycyjna.*
