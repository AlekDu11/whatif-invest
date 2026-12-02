---
title: "Arkusz zleceń i spread: jak je czytać, krok po kroku"
description: Co oznaczają zielone i czerwone listy na ekranie handlu, jak spread i płytki arkusz zleceń zabierają ci pieniądze — z przykładem i 3 błędami.
date: 2026-12-02T15:25:00Z
category: learn
track: trading
step: 3
assets: btc, aapl
stat: 5%
stat_label: tracisz od razu przy kupnie i sprzedaży za 100 $, gdy spread małej kryptowaluty wynosi 0,095 / 0,100
---
**Czym jest arkusz zleceń?** To bieżąca lista wszystkich, którzy czekają, żeby kupić (oferty kupna, bid, zwykle na zielono), i wszystkich, którzy czekają, żeby sprzedać (oferty sprzedaży, ask, zwykle na czerwono) — przy każdej cenie. **Spread** to różnica między najlepszą ofertą kupna a najlepszą ofertą sprzedaży — ukryty koszt, który płacisz przy każdym kupnie i sprzedaży po cenie rynkowej.

> **Key takeaways**
> - Najlepszy ask to najniższa cena, po której możesz kupić od razu; najlepszy bid to najwyższa cena, po której możesz od razu sprzedać.
> - Spread to koszt: na dużej kryptowalucie czy dużej spółce jest malutki, na małej kryptowalucie może sięgać 5% i więcej.
> - Duże zlecenie po cenie rynkowej „zjada” kilka poziomów cen w arkuszu, więc średnia cena wychodzi gorsza niż ta na ekranie (poślizg, ang. slippage).

## Ekran po ludzku

Otwórz ekran handlu na dowolnej giełdzie lub u brokera, a zobaczysz dwie kolumny liczb:

- **Ask (czerwone, u góry):** ceny i ilości sprzedających. Najniższa to **najlepszy ask**.
- **Bid (zielone, na dole):** ceny i ilości kupujących. Najwyższa to **najlepszy bid**.
- **Linia pośrodku:** cena ostatniej transakcji — to ją większość aplikacji nazywa „ceną”.
- **Głębokość** (ile czeka na każdym poziomie): długie paski = dużo zleceń, krótkie = mało. Wiele aplikacji rysuje też **wykres głębokości** — dwie „górki”, a przerwa między nimi to spread.

Każde **zlecenie z limitem ceny** (zobacz poprzednią lekcję o typach zleceń) czeka w arkuszu, aż ktoś je przyjmie. **Zlecenie po cenie rynkowej** bierze najlepsze zlecenia, które już czekają.

## Przykład z liczbami (liczby przykładowe)

Wyobraź sobie, że arkusz zleceń pewnej kryptowaluty wygląda tak:

| Strona | Cena | Ilość |
|---|---|---|
| Ask | 100 050 $ | 0,5 |
| Ask | 100 010 $ | 0,2 |
| Ask (najlepszy) | 100 000 $ | 0,1 |
| Bid (najlepszy) | 99 990 $ | 0,3 |
| Bid | 99 950 $ | 0,6 |

- **Spread:** 100 000 $ − 99 990 $ = **10 $**, ok. 0,01%. To głęboki, płynny rynek.
- **Klikasz Kup po cenie rynkowej 0,5.** Zlecenie bierze 0,1 po 100 000 $ (10 000 $), 0,2 po 100 010 $ (20 002 $) i pozostałe 0,2 po 100 050 $ (20 010 $). Razem **50 012 $**, średnio **100 024 $** — o 24 $ więcej niż „cena”, którą widziałeś, i to przed prowizją. To jest **poślizg**.
- **Mała kryptowaluta:** najlepszy bid 0,095 $, najlepszy ask 0,100 $. Kupujesz za 100 $ → 1000 tokenów. Od razu je sprzedajesz → 95 $. Straciłeś **5%** na samym spreadzie, choć cena nawet nie drgnęła.

Przy prawdziwych aktywach zawsze patrz na bieżący arkusz: Bitcoin kosztuje teraz {{price:btc}}, a na dużej giełdzie jego spread to zwykle drobny ułamek procenta; podobnie duża spółka, np. [Apple]({lang}/aapl/), w normalnych godzinach sesji. Małe kryptowaluty i małe spółki mogą wyglądać zupełnie inaczej.

## Krok po kroku: przeczytaj arkusz, zanim zagrasz

1. **Krok 1 — Otwórz ekran handlu** i znajdź zakładkę „Arkusz zleceń” / „Order book” (na telefonie często schowana pod małą ikoną „Book” lub listy).
2. **Krok 2 — Znajdź najlepszy bid i najlepszy ask** — dwie liczby najbliżej środkowej linii.
3. **Krok 3 — Policz spread w %:** (ask − bid) ÷ ask × 100. Poniżej 0,1% — w porządku dla początkującego; powyżej 1% — drogo; powyżej 3% — zastanów się dwa razy.
4. **Krok 4 — Sprawdź głębokość** po stronie, którą „uderzysz”: jeśli kupujesz, sumuj ilości po stronie ask, aż pokryją twoje zlecenie. Jeśli zlecenie przechodzi przez wiele poziomów, średnia cena się pogarsza.
5. **Krok 5 — Używaj zlecenia z limitem** w płytkim arkuszu: ustaw cenę na najlepszym asku lub tuż nad nim, żeby nigdy nie zapłacić więcej, niż planujesz.
6. **Krok 6 — Sprawdź ponownie w godzinach ruchu.** Spready rosną w nocy, w weekendy na niektórych rynkach, poza godzinami sesji giełdowej i przy dużych newsach.

> **⚠️ Uwaga**
> - **Zlecenia rynkowe na małych kryptowalutach.** Płytki arkusz i szeroki spread mogą kosztować 5–20% jednym kliknięciem. Używaj zleceń z limitem.
> - **Wiara w „ścianę”.** Ogromne zlecenie w arkuszu może zniknąć w sekundę (niektórzy traderzy wystawiają fałszywe ściany — to spoofing, zakazany na rynkach regulowanych). Arkusz pokazuje zamiary, nie obietnice.
> - **Pomijanie spreadu w obliczeniach.** Prowizja + spread + poślizg są płacone przy każdym kupnie i każdej sprzedaży. Częsty handel je mnoży — to jeden z powodów, dla których regulatorzy, np. ESMA, stwierdzili, że większość rachunków detalicznych handlujących CFD z dźwignią traci pieniądze.

## Co to oznacza, jeśli kupujesz regularnie

Jeśli co miesiąc kupujesz po trochu i trzymasz, spread na dużych aktywach to drobny, jednorazowy koszt — dużo mniejszy niż u kogoś, kto codziennie wchodzi i wychodzi z rynku. Trzymaj się płynnych aktywów, unikaj zleceń rynkowych na płytkich rynkach, a spread prawie nie ma znaczenia. Na przykład 10 $ dziennie w Bitcoina przez 3 lata byłoby dziś warte {{dca:btc:3}} przy wpłaconych {{dcainv:3}} — wyniki z przeszłości, nie prognoza.

Na WhatIfStack: zobacz, jak ustawiają się najwięksi traderzy w [trackerze wielorybów Hyperliquid]({lang}/trading/hyperliquid/), zajrzyj do [działu trading]({lang}/trading/), porównaj [giełdy]({lang}/exchanges/) pod kątem prowizji i wolumenu i znajdź wszystkie lekcje na stronie [Nauka]({lang}/learn/).

## Źródła

- [Investor.gov (SEC): spread bid-ask](https://www.investor.gov/introduction-investing/investing-basics/glossary/bid-ask-spread)
- [Binance Support: arkusz zleceń i głębokość rynku](https://www.binance.com/en/support/faq/detail/da311403b10347f09ff783a2525c8aa6)
- [Coinbase Learn: czym jest arkusz zleceń?](https://www.coinbase.com/learn/advanced-trading/what-is-an-order-book)
- [ESMA: zakaz opcji binarnych i ograniczenia CFD (2018)](https://www.esma.europa.eu/node/84933)

*To nie jest porada inwestycyjna.*
