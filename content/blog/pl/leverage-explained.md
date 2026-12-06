---
title: "Dźwignia w tradingu: czym jest i dlaczego większość ludzi na niej traci"
description: Dźwignia to handel pożyczonymi pieniędzmi – przy 10x ruch o 5% to 50% twoich pieniędzy. Jak działa, przykład z liczbami, dane regulatorów i 3 błędy.
date: 2026-12-06T13:45:00Z
category: learn
track: trading
step: 10
assets: btc, eth, spy
stat: 74–89%
stat_label: rachunków CFD klientów detalicznych traciło pieniądze w danych, które ESMA przeanalizowała przed ograniczeniem dźwigni w 2018 r.
---
**Czym jest dźwignia?** Dźwignia (lewar) oznacza handel **pożyczonymi pieniędzmi** oprócz własnych. Przy dźwigni 10x twoje 100 USD kontroluje pozycję wartą 1000 USD. Każdy ruch ceny uderza wtedy w **twoje** pieniądze 10 razy mocniej – zarówno zyski, jak i straty. Jeśli strata zje twój depozyt, giełda automatycznie zamyka transakcję (to **likwidacja**) i pieniądze przepadają.

> **Najważniejsze**
> - Dźwignia mnoży wynik, a nie twoje umiejętności: przy 10x ruch o 5% przeciwko tobie kosztuje 50% twoich pieniędzy, a ruch o ok. 10% może je wyzerować.
> - Regulatorzy ustalili, że większość zwykłych traderów korzystających z produktów z dźwignią traci pieniądze; dlatego Europa ograniczyła dźwignię dla klientów detalicznych na CFD na kryptowaluty do 2:1.
> - Opłaty i funding nalicza się od **całej** pozycji, a nie od twoich pieniędzy – więc one też rosną razem z dźwignią.

## Idea w minutę

Twoje własne pieniądze w transakcji z dźwignią to **depozyt zabezpieczający**, czyli margin (zabezpieczenie pożyczki). Resztę pożycza giełda albo broker. „10x” lub „10:1” oznacza, że pozycja jest 10 razy większa od twojego depozytu.

- Pozycja **+10%** przy 10x → twój depozyt **+100%**.
- Pozycja **−10%** przy 10x → twój depozyt **−100%** – likwidacja, zwykle nawet trochę wcześniej, bo giełda trzyma mały bufor bezpieczeństwa.

Dźwignia występuje pod różnymi nazwami: **handel z depozytem** (pożyczka od brokera na zakup większej liczby akcji), **kontrakty terminowe i kontrakty wieczyste** (perpetual) na giełdach kryptowalut oraz **CFD** (kontrakty na różnicę kursową – zakłady na cenę sprzedawane przez brokerów). W USA broker może zwykle pożyczyć ci najwyżej 50% wartości zakupu akcji (czyli ok. 2x) i może sprzedać twoje akcje bez pytania, jeśli stan konta spadnie za nisko – według serwisu SEC dla inwestorów. Giełdy kryptowalut często oferują 50x, 100x i więcej.

W 2018 r. europejski regulator ESMA ograniczył dźwignię dla klientów detalicznych na CFD: **30:1** dla głównych par walutowych, **20:1** dla złota i głównych indeksów, **5:1** dla pojedynczych akcji i **2:1** dla kryptowalut, do tego automatyczne zamknięcie, gdy depozyt spadnie do połowy wymaganej kwoty, oraz ochronę przed stratą większą niż wpłacony depozyt.

## Krok po kroku: zanim w ogóle użyjesz dźwigni

1. **Krok 1 – Znajdź ustawienie dźwigni.** Na ekranie kontraktów to zwykle przycisk w rodzaju „10x” albo „Cross 20x” obok formularza zlecenia. Zanim zrobisz cokolwiek innego, obniż ją do **1x–2x**; wiele aplikacji ma domyślnie wysoką wartość.
2. **Krok 2 – Wybierz depozyt „izolowany” (isolated).** Izolowany oznacza, że stracić możesz tylko pieniądze z tej transakcji; „cross” może użyć całego salda konta, żeby utrzymać przegrywającą transakcję.
3. **Krok 3 – Odczytaj cenę likwidacji.** Formularz zlecenia pokazuje „Liq. price”, zanim potwierdzisz. Zapytaj siebie: jak daleko jest od dzisiejszej ceny? Jeśli zwykłe dzienne wahania mogą ją osiągnąć, transakcja jest za duża.
4. **Krok 4 – Dobieraj wielkość od stopa, a nie od dźwigni.** Zdecyduj, gdzie wychodzisz (zobacz [stop-loss i take-profit]({lang}/blog/stop-loss-and-take-profit/)), i pilnuj, żeby strata na tym stopie wynosiła ok. 1% konta ([zasada 1%]({lang}/blog/position-size-and-the-1-percent-rule/)).
5. **Krok 5 – Sprawdź koszty.** Spójrz na prowizję i stawkę finansowania (funding rate – regularną płatność między stronami długimi i krótkimi w kontraktach wieczystych). Nalicza się je od całej pozycji.

## Przykład z liczbami

Masz **1000 USD**, a bitcoin kosztuje 100 000 USD (okrągła liczba dla łatwych obliczeń).

| | Bez dźwigni | Dźwignia 10x |
|---|---|---|
| Wielkość pozycji | 1000 USD | 10 000 USD |
| Bitcoin **+5%** | +50 USD (+5%) | +500 USD (+50%) |
| Bitcoin **−5%** | −50 USD (−5%) | −500 USD (−50%) |
| Bitcoin **−10%** | −100 USD (−10%) | ok. −1000 USD – **likwidacja** |
| Prowizja 0,05% przy otwarciu + 0,05% przy zamknięciu | 1 USD | 10 USD |

Bez dźwigni spadek o 10% to zły dzień, a ty możesz poczekać. Przy 10x ten sam spadek kończy transakcję – nawet jeśli następnego ranka cena w pełni odbije.

Jak duże są prawdziwe ruchy? Bitcoin teraz: {{price:btc}}, {{fromath:btc}} od rekordu. Dzienne wahania o 5–10% zdarzały się w jego historii wiele razy.

Co z dźwignią robią teraz najwięksi traderzy? Długie i krótkie pozycje wielorybów na BTC, na żywo: [tracker wielorybów Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Uwaga**
> - **Reklamy „100x”.** Wysoka maksymalna dźwignia to liczba marketingowa. Przy 100x ruch o 1% przeciwko tobie może zlikwidować pozycję.
> - **Dopłacanie, żeby ratować przegrywającą transakcję.** Uzupełnianie depozytu, by uniknąć likwidacji, często tylko powiększa końcową stratę.
> - **Kopiowanie „sygnałów” i guru od dźwigni.** Zrzuty ekranu z transakcjami +500% ukrywają zlikwidowane konta. Nikt nie może obiecać ci zysku.

## Co to oznacza, jeśli kupujesz regularnie

Jeśli co miesiąc kupujesz trochę i trzymasz – np. [bitcoina]({lang}/btc/) albo [fundusz na S&P 500]({lang}/spy/) – dźwignia w ogóle nie jest ci potrzebna. Bez dźwigni nie można cię zlikwidować: krach boli, ale nadal masz to, co kupiłeś, i możesz poczekać. Dźwignia zamienia długoterminowy plan w wyścig z czasem. Jeśli chcesz nauczyć się tradingu, zacznij od małej, osobnej puli pieniędzy i dźwigni 1x.

Dalej na WhatIfStack: zobacz, jak duzi traderzy otwierają i zamykają pozycje z dźwignią, w [trackerze wielorybów Hyperliquid]({lang}/trading/hyperliquid/), przeczytaj [centrum Tradingu]({lang}/trading/), porównaj [giełdy]({lang}/exchanges/), śledź swoje pieniądze w [portfelu]({lang}/me/), a wszystkie lekcje znajdziesz na [stronie Nauka]({lang}/learn/).

## Źródła

- [ESMA: ESMA zgadza się zakazać opcji binarnych i ograniczyć CFD, by chronić inwestorów detalicznych (marzec 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [ESMA: ESMA przyjmuje ostateczne środki interwencji produktowej wobec CFD i opcji binarnych (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)
- [Investor.gov (SEC): biuletyn dla inwestorów – jak działają rachunki z depozytem (margin)](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-understanding-margin-accounts)
- [FINRA: rachunki z depozytem (margin) – najważniejsze zagadnienia](https://www.finra.org/rules-guidance/key-topics/margin-accounts)

*To nie jest porada inwestycyjna.*
