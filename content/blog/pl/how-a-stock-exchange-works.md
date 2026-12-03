---
title: "Jak działa giełda: NYSE, Nasdaq, godziny handlu i tickery"
description: Giełda łączy kupujących i sprzedających. Jak działają NYSE i Nasdaq, godziny handlu w USA (9:30–16:00 czasu Nowego Jorku), tickery i rozliczenie T+1.
date: 2026-12-03T16:10:00Z
category: learn
track: stocks
step: 6
assets: spy, aapl, nvda, msft, toyota
stat: 9:30–16:00
stat_label: podstawowe godziny handlu na NYSE i Nasdaq, czas nowojorski
---
**Jak działa giełda?** To rynek, na którym spotykają się kupujący i sprzedający akcje. Nie handlujesz na nim bezpośrednio: naciskasz „Kup” w aplikacji brokera, broker wysyła zlecenie na giełdę, a komputer łączy je z kimś, kto chce sprzedać po tej cenie. Zwykle w ułamku sekundy.

> **Najważniejsze**
> - Dwie największe giełdy świata są w Nowym Jorku: **NYSE** (Nowojorska Giełda Papierów Wartościowych, założona w 1792 roku) i **Nasdaq** (pierwszy elektroniczny rynek akcji, 1971). Prawie każdy kraj ma też własną giełdę.
> - Podstawowa sesja w USA trwa **od 9:30 do 16:00 czasu nowojorskiego**, od poniedziałku do piątku, poza świętami. Poza tymi godzinami cena może skoczyć przy następnym otwarciu.
> - Każda spółka ma krótki kod — **ticker** (Apple = AAPL). Przed zakupem sprawdź ticker *i* giełdę, bo podobne nazwy łatwo pomylić.

## Co właściwie robi giełda

Giełda nie sprzedaje ci akcji sama. To **miejsce spotkań** z surowymi zasadami:

- **Dopuszcza spółki do obrotu** (notowanie): spółka, która chce, by handlowano jej akcjami, musi spełnić zasady giełdy i publikować raporty.
- **Łączy zlecenia**: zlecenia kupna i sprzedaży czekają w arkuszu zleceń (liście wszystkich cen, po których ludzie chcą kupić i sprzedać — zobacz lekcję [Arkusz zleceń i spread]({lang}/blog/order-book-and-spread/)). Gdy cena kupującego spotyka się z ceną sprzedającego, dochodzi do transakcji.
- **Publikuje ceny**: każda transakcja staje się nową „ostatnią ceną”, którą widzisz na wykresach i na naszych stronach.

Twój **broker** (aplikacja lub bank, w którym masz rachunek) jest pośrednikiem: przechowuje twoje pieniądze i akcje oraz wysyła twoje zlecenia na giełdę.

## Duże giełdy prostymi słowami

- **NYSE** — zaczęła się 17 maja 1792 roku, gdy 24 brokerów podpisało „Porozumienie Buttonwood” pod drzewem na Wall Street. Notowanych jest tu wielu starych gigantów.
- **Nasdaq** — rozpoczął handel 8 lutego 1971 roku jako pierwszy na świecie elektroniczny rynek akcji, bez parkietu. Notowanych jest tu wiele spółek technologicznych, np. [Apple]({lang}/aapl/), [Nvidia]({lang}/nvda/) i [Microsoft]({lang}/msft/).
- **Twoja lokalna giełda** — Tokio, Londyn, Frankfurt, Szanghaj, Mumbaj, São Paulo, Warszawa i wiele innych. Każda ma własną walutę, godziny i święta. Przykład: [Toyota]({lang}/toyota/) jest notowana w Tokio w jenach.

Dla zwykłego inwestora różnica między NYSE a Nasdaq jest prawie żadna: ta sama aplikacja brokera kupuje akcje na obu, a cena jest taka sama.

## Godziny handlu

Na NYSE i Nasdaq podstawowa sesja („core hours”) trwa **od 9:30 do 16:00 czasu nowojorskiego** (ET), od poniedziałku do piątku. Wielu brokerów oferuje też handel **przed sesją** (pre-market, nawet od 4:00) i **po sesji** (after-hours, do 20:00). W tych dodatkowych godzinach handluje mniej osób, więc różnica między cenami kupna i sprzedaży jest większa, a ceny łatwiej skaczą.

Giełdy są zamknięte w święta państwowe (np. w Boże Narodzenie i Święto Dziękczynienia w USA). Z kryptowalutami jest inaczej: handluje się nimi całą dobę, 7 dni w tygodniu.

Wskazówka: przelicz godziny na swoją strefę czasową. Na przykład 9:30 w Nowym Jorku to przez większą część roku 15:30 w Warszawie i Berlinie, a w Tokio 23:30 zimą (22:30 w amerykańskie lato, bo Japonia nie zmienia czasu). Wiosną i jesienią różnica względem Europy na kilka tygodni się przesuwa, bo zegarki zmienia się w różnych terminach.

## Tickery: krótkie nazwy

**Ticker** to krótki kod jednej akcji na jednej giełdzie: AAPL to Apple, NVDA to Nvidia, SPY to najstarszy fundusz na S&P 500. W innych krajach tickery mogą być liczbami (Toyota w Tokio to 7203) albo mieć końcówkę giełdy (na niektórych stronach „SAP.DE” oznacza SAP w Niemczech). Ta sama spółka może być notowana na kilku giełdach w różnych walutach, więc zawsze sprawdzaj jedno i drugie.

## Krok po kroku: droga jednej akcji z telefonu na giełdę

1. **Krok 1 — Znajdź spółkę** na WhatIfStack, np. [Apple]({lang}/aapl/). Na górze widzisz ticker, giełdę i walutę. Cena teraz: {{price:aapl}}.
2. **Krok 2 — Sprawdź, czy rynek jest otwarty.** Jeśli w Nowym Jorku jest 22:00, widzisz cenę ostatniej transakcji albo cenę po sesji, a nie bieżącą cenę z sesji podstawowej.
3. **Krok 3 — W aplikacji brokera wpisz ticker** i sprawdź, czy nazwa spółki i giełda się zgadzają.
4. **Krok 4 — Wybierz typ zlecenia.** Zlecenie z limitem (kupno tylko po twojej cenie lub taniej) chroni cię, gdy rynek jest zamknięty albo nerwowy. Zobacz [Typy zleceń: rynkowe, z limitem, stop]({lang}/blog/order-types-market-limit-stop/).
5. **Krok 5 — Naciśnij „Kup”.** Broker wysyła zlecenie, giełda je łączy i transakcja jest zawarta.
6. **Krok 6 — Poczekaj na rozliczenie.** W USA od 28 maja 2024 roku transakcja „rozlicza się” (akcje i pieniądze oficjalnie zmieniają właściciela) **jeden dzień roboczy później — T+1**. Kupujesz w poniedziałek, rozliczenie we wtorek. Wcześniej trwało to dwa dni.

## Przykład

Mieszkasz w Polsce i chcesz kupić jedną akcję Apple. Otwierasz aplikację brokera o 10:00 czasu warszawskiego: rynek w USA jest zamknięty (przez większą część roku otwiera się o 15:30 czasu warszawskiego). Jeśli teraz złożysz zlecenie rynkowe, zostanie zrealizowane po cenie, jaką przyniesie otwarcie — może wyższej niż wczorajsze zamknięcie. Lepiej: złóż zlecenie z limitem po cenie, którą chcesz zapłacić, albo poczekaj do 15:30 i zobacz bieżącą cenę. A jeśli chcesz mieć od razu kawałek wszystkich dużych spółek z USA, spójrz na ETF, np. [SPY]({lang}/spy/) — wyjaśniamy to w lekcji [Czym jest S&P 500]({lang}/blog/what-is-the-sp-500/).

> **⚠️ Uwaga**
> - **Zły ticker.** Istnieją podobne nazwy i tickery (a także fałszywe spółki-„sobowtóry” w oszukańczych reklamach). Zanim naciśniesz „Kup”, sprawdź nazwę, giełdę i walutę na ekranie zlecenia.
> - **Zlecenia rynkowe, gdy rynek jest zamknięty albo dopiero się otwiera.** Pierwsze minuty oraz handel przed i po sesji bywają nerwowe. Zlecenie z limitem ustala maksimum, jakie zapłacisz.
> - **Zapominanie o walucie i opłatach.** Kupno amerykańskiej akcji z Europy czy Azji często oznacza opłatę za przewalutowanie oprócz prowizji brokera. Sprawdź obie w tabeli opłat brokera.

## Co to oznacza, jeśli kupujesz regularnie

Jeśli kupujesz po trochu co miesiąc, godziny giełdy prawie nie mają znaczenia: wybierz dzień, złóż zlecenie z limitem albo ustaw regularny zakup w aplikacji brokera i niech działa. Przydatny nawyk to po prostu wiedzieć, kiedy otwiera się twój rynek, żeby nocny skok ceny cię nie zaskoczył.

Dalej na WhatIfStack: największe spółki każdej giełdy zobaczysz na stronie [największych spółek]({lang}/largest-companies/), wszystkie [akcje]({lang}/stocks/) — w jednym miejscu, kto publikuje wyniki w tym tygodniu — w [kalendarzu wyników]({lang}/earnings-calendar/), a wszystkie lekcje — w dziale [Nauka]({lang}/learn/).

## Źródła

- [NYSE: informacje o handlu i godzinach](https://www.nyse.com/trade/trading-information)
- [NYSE: święta i godziny handlu](https://www.nyse.com/trade/hours-calendars)
- [NYSE: historia NYSE (Porozumienie Buttonwood, 1792)](https://www.nyse.com/history-of-nyse)
- [Nasdaq: 50 lat innowacji rynkowych (pierwsze transakcje 8 lutego 1971 roku)](https://www.nasdaq.com/articles/nasdaq%3A-50-years-of-market-innovation-2021-02-11)
- [SEC / Investor.gov: nowy cykl rozliczeń T+1 — co powinni wiedzieć inwestorzy (maj 2024)](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/new-t1-settlement-cycle-what-investors-need-know-investor-bulletin)

*To nie jest porada inwestycyjna.*
