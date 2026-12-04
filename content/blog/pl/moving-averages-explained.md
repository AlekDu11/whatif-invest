---
title: "Średnie kroczące (MA 50 i MA 200) bez żargonu"
description: Średnia krocząca to średnia cena z ostatnich N dni narysowana jako linia. Jak dodać MA 50/200 w 4 krokach, złoty i krzyż śmierci, prawdziwy przykład, 3 błędy.
date: 2026-12-04T03:50:00Z
category: learn
track: trading
step: 6
assets: btc, spy
stat: 14 kwietnia 2025
stat_label: „krzyż śmierci” na S&P 500 — pod koniec czerwca 2025 indeks znów był na rekordzie
---
**Czym jest średnia krocząca?** To średnia cena zamknięcia z ostatnich N dni (na przykład 50 albo 200), liczona od nowa każdego dnia i rysowana jako gładka linia na wykresie. Ukrywa codzienny szum, żebyś widział kierunek trendu — ale skoro powstaje z przeszłych cen, zawsze reaguje z opóźnieniem.

> **Najważniejsze**
> - **MA 50** = średnia z ostatnich 50 dziennych zamknięć (krótszy trend). **MA 200** = średnia z ostatnich 200 (długi trend).
> - Cena **nad** rosnącą MA 200 to zwykle trend wzrostowy; cena **pod** spadającą MA 200 — trend spadkowy.
> - **Złoty krzyż** (MA 50 przecina MA 200 od dołu) i **krzyż śmierci** (przecina od góry) to słynne sygnały — ale przychodzą późno i często zawodzą. To nie są polecenia kupna ani sprzedaży.

## Jak to działa, w minutę

Weź 5 ostatnich cen zamknięcia: 10, 11, 12, 11, 13. Dodaj je (57) i podziel przez 5: średnia z 5 dni to 11,4. Jutro usuwasz najstarszą cenę, dodajesz najnowszą i liczysz jeszcze raz — średnia „kroczy”. Jedna kropka dziennie i masz linię.

To jest **prosta średnia krocząca (SMA)**. Jest też **wykładnicza średnia krocząca (EMA)**, która daje większą wagę ostatnim dniom, więc skręca trochę szybciej. Fidelity opisuje obie i zauważa, że średnia 50-dniowa bliżej śledzi ostatnie ruchy, a 200-dniowa wygładza długoterminowy trend.

## Krok po kroku: dodaj MA 50 i MA 200 do wykresu

1. **Krok 1 — Otwórz wykres,** na przykład [Bitcoin]({lang}/btc/) albo fundusz na S&P 500 [SPY]({lang}/spy/), i wybierz interwał **dzienny** („1D”).
2. **Krok 2 — Kliknij „Wskaźniki”** u góry wykresu TradingView, wpisz „Moving Average” i wybierz „Moving Average” (prostą). Zrób to dwa razy.
3. **Krok 3 — Ustaw długość.** Kliknij zębatkę obok nazwy każdej linii: jedną ustaw na **50**, drugą na **200**. Nadaj im różne kolory.
4. **Krok 4 — Odczytaj trzy rzeczy:**
   - Czy cena jest **nad czy pod** MA 200?
   - Czy MA 200 **rośnie, idzie płasko czy spada**?
   - Jak linie leżą **względem siebie**? MA 50 nad MA 200 zwykle oznacza, że ostatni trend jest silniejszy niż długi.
5. **Krok 5 — Traktuj linie jak strefy, a nie mury.** Cena często zatrzymuje się w pobliżu ważnej średniej (może działać jak [wsparcie lub opór]({lang}/blog/support-and-resistance/)), ale równie często przebija ją bez zatrzymania.

## Prawdziwy przykład: S&P 500 w 2025 roku

Na początku kwietnia 2025 roku amerykańskie akcje mocno spadły po ogłoszeniu nowych ceł. **14 kwietnia 2025** średnia 50-dniowa S&P 500 przecięła od góry średnią 200-dniową — „krzyż śmierci”. Kto sprzedał na ten sygnał, sprzedał, gdy większość spadku już się wydarzyła: pod koniec czerwca 2025 indeks znów był na historycznym szczycie, a linia 50-dniowa właśnie miała wrócić nad 200-dniową.

Historia działa w obie strony. Krzyże śmierci pojawiały się też przed bessami z 2000 i 2007–2008 roku, a w marcu 2022 minęło około 11 miesięcy, zanim krzyż śmierci zamienił się z powrotem w złoty krzyż. Pojedyncze przecięcie mówi, co *się stało* z trendem, a nie co *się stanie*.

Cena Bitcoina teraz: {{price:btc}}. Dodaj obie linie do jego wykresu i zobacz, gdzie są dziś.

Co teraz robią najwięksi traderzy na BTC? Długie i krótkie pozycje wielorybów na żywo: [tracker wielorybów Hyperliquid]({lang}/trading/hyperliquid/).

{{whales:BTC}}

> **⚠️ Uwaga**
> - **Handlowanie na każdym przecięciu.** Na rynku bez trendu cena przecina średnie raz za razem, a za każdym razem to mała strata plus prowizje. Średnie kroczące działają najlepiej w wyraźnych trendach; na nerwowym rynku dają dużo fałszywych sygnałów.
> - **Zapominanie, że są opóźnione.** Linia 200-dniowa reaguje na to, co działo się miesiące temu. Zanim zawróci, spora część ruchu często jest już za nami.
> - **Dokładanie dźwigni, bo „trend jest wzrostowy”.** Pożyczone pieniądze zamieniają zwykły powrót ceny do średniej w likwidację. Europejski regulator ESMA ustalił, że 74–89% detalicznych rachunków CFD traciło pieniądze — w większości przy użyciu dźwigni.

## Co to oznacza, jeśli kupujesz regularnie

Jeśli co miesiąc inwestujesz stałą kwotę, przecięcia średnich w ogóle nie są ci potrzebne. MA 200 może jednak być spokojnym punktem odniesienia: cena daleko nad nią oznacza, że kupujesz po mocnym wzroście, cena pod nią — że kupujesz w słabszym okresie, co dla długoterminowego regularnego kupującego oznacza po prostu więcej jednostek za te same pieniądze. Trzymaj się planu.

Dalej na WhatIfStack: zajrzyj do [działu tradingu]({lang}/trading/), obserwuj pozycje na żywo w [trackerze wielorybów Hyperliquid]({lang}/trading/hyperliquid/), dodaj aktywa do swojej [listy obserwowanych]({lang}/me/) i znajdź wszystkie lekcje na [stronie Nauka]({lang}/learn/).

## Źródła

- [Fidelity: How to use moving averages](https://www.fidelity.com/viewpoints/active-investor/moving-averages)
- [Nasdaq / MarketBeat: S&P 500 and Nasdaq-100 flashed death crosses (April 2025)](https://www.nasdaq.com/articles/sp-500-and-nasdaq-100-flashed-death-crosses-should-you-worry)
- [ESMA: product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*To nie jest porada inwestycyjna.*
