---
title: "Stop-loss i take-profit: jak je ustawić krok po kroku"
description: Stop-loss sprzedaje automatycznie, żeby ograniczyć stratę, take-profit – żeby zamknąć zysk. Jak ustawić oba w 5 krokach, przykład i 3 największe błędy.
date: 2026-12-05T13:45:00Z
category: learn
track: trading
step: 9
assets: btc, spy
stat: "1 : 2"
stat_label: przykładowy stosunek ryzyka do zysku – ryzykujesz 20 USD, celujesz w 40 USD; wtedy możesz się mylić w 2 transakcjach na 3 i wyjść na zero (przed opłatami)
---
**Czym są stop-loss i take-profit?** **Stop-loss** to zlecenie, które automatycznie sprzedaje, gdy cena spadnie do wybranego przez ciebie poziomu – nieudana transakcja kosztuje tylko tyle, ile zaplanowałeś. **Take-profit** to zlecenie, które automatycznie sprzedaje, gdy cena wzrośnie do twojego celu – zysk jest zamknięty, nawet gdy nie patrzysz na ekran. Ustaw oba **w chwili otwarcia transakcji**, nie później.

> **Najważniejsze**
> - Stawiaj stop tam, gdzie twój pomysł jest wyraźnie błędny (np. tuż pod wsparciem), a nie na przypadkowej okrągłej liczbie czy kwocie, która „zaboli”.
> - Stop-loss gwarantuje **sprzedaż**, a nie **cenę**: przy luce cenowej albo krachu może się wykonać sporo poniżej twojego poziomu.
> - Porównaj odległość do take-profitu z odległością do stopu. Przy 1 : 2 ryzykujesz 1 USD, żeby celować w 2 USD.

Najpierw uczciwie: większość osób, które tradują, traci pieniądze. Europejski nadzorca ESMA ustalił, że 74–89% rachunków detalicznych handlujących CFD (zakładami na ceny z dźwignią) traciło pieniądze. Stopy i cele nie zrobią z ciebie zarabiającego tradera – pilnują, żeby straty były małe, a decyzje zaplanowane.

## Idea w minutę

Gdy kupujesz, liczą się trzy ceny:

- **Wejście** – gdzie kupujesz.
- **Stop-loss** – poniżej wejścia. „Jeśli cena tu dojdzie, mój pomysł był zły; sprzedaję”.
- **Take-profit** – powyżej wejścia. „Jeśli cena tu dojdzie, jestem zadowolony; sprzedaję”.

Serwis dla inwestorów amerykańskiego nadzorcy wyjaśnia, że zlecenie stop po osiągnięciu ceny aktywacji staje się **zleceniem rynkowym** – sprzedaje po najbliższej dostępnej cenie. Zlecenie **stop-limit** staje się natomiast zleceniem z limitem: nigdy nie sprzeda poniżej twojego limitu, ale przy szybkim spadku może nie sprzedać wcale. **Trailing stop** (stop kroczący) przesuwa się w górę razem z ceną (np. zawsze 10% pod najwyższą ceną) i nigdy nie schodzi w dół.

**Stosunek ryzyka do zysku** porównuje obie odległości. Stop 2 USD dalej, cel 4 USD dalej = 1 : 2.

## Krok po kroku: ustawiamy stop-loss i take-profit

1. **Krok 1 – Zdecyduj przed zakupem.** Zapisz wejście, stop i cel. Jeśli nie umiesz powiedzieć, gdzie się mylisz, nie otwieraj transakcji.
2. **Krok 2 – Postaw stop na logicznym poziomie:** trochę poniżej niedawnego dołka albo [wsparcia]({lang}/blog/support-and-resistance/), od którego cena już się odbijała. Zostaw mały zapas, żeby zwykłe wahania go nie trafiły.
3. **Krok 3 – Policz wielkość pozycji od stopu.** Użyj [zasady 1%]({lang}/blog/position-size-and-the-1-percent-rule/): kwota, którą jesteś gotów stracić ÷ odległość do stopu = ile kupić.
4. **Krok 4 – Ustal cel.** Wybierz poziom co najmniej dwa razy dalej niż stop (1 : 2), najlepiej przy oporze, gdzie wcześniej pojawiali się sprzedający. Jeśli najbliższy opór jest bliżej, transakcja może po prostu nie być warta zachodu.
5. **Krok 5 – Wpisz oba zlecenia w aplikacji.** Na większości giełd i u większości brokerów otwórz formularz zlecenia i szukaj „TP/SL”, „Stop-loss / Take-profit” albo „zlecenie bracket”; wpisz ceny aktywacji, a potem sprawdź na liście otwartych zleceń, że oba naprawdę tam są. Na Hyperliquid na przykład TP/SL uruchamia się według **mark price** (uczciwej ceny referencyjnej), a rynkowe zlecenia TP/SL dopuszczają do 10% poślizgu – według jego dokumentacji.

## Przykład z liczbami

Masz konto tradingowe 2000 USD i ryzykujesz 1% = **20 USD** na transakcję. Moneta kosztuje **50 USD**; dwa razy odbiła się w okolicy 47 USD.

| | Cena | Odległość | Wynik dla 5 monet |
|---|---|---|---|
| Wejście | 50 USD | – | 250 USD zaangażowane |
| Stop-loss | 46 USD | 4 USD niżej | **−20 USD** (1% konta) |
| Take-profit | 58 USD | 8 USD wyżej | **+40 USD** (2% konta) |

Ryzyko 4 USD, zysk 8 USD → **1 : 2**. A teraz rachunek, który czyni to użytecznym: przy 1 : 2 tracisz 20 USD, gdy się mylisz, i zarabiasz 40 USD, gdy masz rację. Na 3 transakcje 2 straty (−40 USD) i 1 zysk (+40 USD) = wychodzisz na zero przed opłatami. Nie musisz mieć racji przez większość czasu – ale opłaty i poślizg (gorsza cena niż planowana) przesuwają próg rentowności wyżej.

I ostrzeżenie w liczbach: jeśli w nocy przyjdzie zła wiadomość, a moneta otworzy się po **42 USD**, zwykły stop na 46 USD sprzeda w okolicy 42 USD. Strata wynosi wtedy 5 × 8 USD = 40 USD, dwa razy więcej niż w planie. Dlatego w czasie nauki trzymaj małe pozycje i unikaj dźwigni.

Dla porównania bitcoin teraz: {{price:btc}}, {{fromath:btc}} od rekordu – ruchy tej skali to właśnie powód, by stop ustawić przed, a nie po.

> **⚠️ Uwaga**
> - **Przesuwanie stopu niżej**, gdy cena się zbliża („odbije”). Tak planowana strata 1% zmienia się w 5% albo więcej. Stop wolno przesuwać tylko **w górę** (w stronę zysku), nigdy w dół.
> - **Za ciasne stopy.** Stop 0,5% od ceny na monecie, która waha się o 5% dziennie, trafi zwykły szum. Zanim wybierzesz, sprawdź, o ile cena zwykle się rusza.
> - **Brak stopu przy dźwigni.** Przy pożyczonych pieniądzach giełda może zamknąć (zlikwidować) twoją pozycję, zanim zareagujesz. Zobacz, jak to się dzieje prawdziwym traderom, w [trackerze wielorybów Hyperliquid]({lang}/trading/hyperliquid/).

## Co to oznacza, jeśli kupujesz regularnie

Jeśli co miesiąc kupujesz trochę i trzymasz latami – szeroki [fundusz na S&P 500]({lang}/spy/) albo [bitcoina]({lang}/btc/) – zwykle **nie** potrzebujesz stop-lossów: stop wyrzucałby cię z długoterminowego planu przy każdym zwykłym spadku. Stopy i cele to narzędzia dla osobnej, małej puli pieniędzy na krótkoterminowe transakcje. Trzymaj te dwie pule osobno.

Dalej na WhatIfStack: zobacz, jak zamykane są pozycje dużych traderów, w [trackerze wielorybów Hyperliquid]({lang}/trading/hyperliquid/), przeczytaj [centrum Tradingu]({lang}/trading/), śledź swoje pozycje w [portfelu]({lang}/me/), a wszystkie lekcje znajdziesz na [stronie Nauka]({lang}/learn/).

## Źródła

- [Investor.gov (SEC): biuletyn dla inwestorów – zlecenia stop, stop-limit i trailing stop](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [ESMA: środki interwencji produktowej wobec CFD i opcji binarnych (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Dokumentacja Hyperliquid: zlecenia take profit i stop loss (TP/SL)](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/take-profit-and-stop-loss-orders-tp-sl)
- [FINRA: częsty handel śróddzienny – podstawy](https://www.finra.org/investors/insights/frequent-intraday-trading)

*To nie jest porada inwestycyjna.*
