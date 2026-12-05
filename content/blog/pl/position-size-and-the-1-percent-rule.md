---
title: "Wielkość pozycji i zasada 1%: ile ryzykować w jednej transakcji"
description: Zasada 1%: jeśli transakcja się nie uda, tracisz najwyżej 1% konta. Jak policzyć wielkość pozycji w 5 krokach, przykład i 3 największe błędy.
date: 2026-12-05T03:50:00Z
category: learn
track: trading
step: 8
assets: btc, spy
stat: −9.6%
stat_label: konto po 10 stratnych transakcjach z rzędu przy ryzyku 1% w każdej – przy 10% na transakcję byłoby −65%
---
**Ile ryzykować w jednej transakcji?** Wiele poradników tradingu stosuje **zasadę 1%**: jeśli transakcja pójdzie źle i zadziała stop-loss, tracisz najwyżej 1% całego konta tradingowego. **Wielkość pozycji** (ile kupujesz) wylicza się z tego limitu – a nie z tego, jak bardzo jesteś pewny.

> **Najważniejsze**
> - **Ryzyko ≠ wielkość pozycji.** Ryzyko to tyle, ile stracisz, gdy zadziała stop-loss; sama pozycja może być dużo większa niż 1% konta.
> - **Wzór:** wielkość pozycji = (konto × 1%) ÷ (cena wejścia − cena stopu).
> - Małe ryzyko na transakcję pozwala przetrwać serię strat: 10 porażek z rzędu po 1% kosztuje ok. 9,6% konta; po 10% – ok. 65%.

Najpierw uczciwie: większość ludzi, którzy tradują, traci pieniądze. Europejski nadzorca ESMA ustalił, że 74–89% detalicznych rachunków CFD (CFD to zakłady na cenę z dźwignią) było na minusie. Zasada 1% nie sprawi, że zaczniesz zarabiać – chroni tylko przed tym, by jeden zły pomysł nie wyczyścił konta.

## Idea w minutę

**Stop-loss** (zlecenie, które automatycznie sprzedaje, gdy cena spadnie do wybranego przez ciebie poziomu) wyznacza miejsce, w którym przyznajesz się do błędu. **Odległość** między ceną zakupu a stopem pokazuje, ile tracisz na jednej monecie lub akcji. Podziel kwotę, którą jesteś gotów stracić, przez tę odległość – i wiesz, ile monet lub akcji kupić.

Szeroki stop → mniejsza pozycja. Wąski stop → większa pozycja. Kwota zagrożona zostaje ta sama.

## Krok po kroku: liczymy wielkość pozycji

1. **Krok 1 – Zapisz wielkość konta tradingowego.** Tylko pieniądze odłożone na trading, nie oszczędności. Przykład: **2000 USD**.
2. **Krok 2 – Wybierz ryzyko na transakcję.** 1% to częsty wybór; początkujący często biorą 0,5%. 1% z 2000 USD = **20 USD**. Tyle maksymalnie zgadzasz się stracić w tej transakcji.
3. **Krok 3 – Ustal stop-loss przed zakupem.** Tam, gdzie twój pomysł wyraźnie się nie sprawdził, np. tuż pod [wsparciem]({lang}/blog/support-and-resistance/) widocznym na wykresie – a nie na przypadkowej okrągłej liczbie.
4. **Krok 4 – Zmierz odległość** od ceny wejścia do stopu, na jedną monetę lub akcję.
5. **Krok 5 – Podziel:** kwota ryzyka ÷ odległość = ile jednostek kupić. Potem złóż zlecenie **i stop-loss jednocześnie**, a 1% przeliczaj, gdy konto rośnie lub maleje.

## Przykład z liczbami

Masz 2000 USD i chcesz kupić monetę po **50 USD**. Stop stawiasz na **46 USD**, pod poziomem, od którego cena dwa razy się odbiła.

| | Kwota |
|---|---|
| Ryzyko na transakcję (1% z 2000 USD) | 20 USD |
| Odległość do stopu (50 − 46 USD) | 4 USD na monetę |
| Wielkość pozycji (20 ÷ 4 USD) | **5 monet** |
| Zaangażowane pieniądze (5 × 50 USD) | 250 USD (12,5% konta) |

Jeśli cena spadnie do 46 USD, stracisz 5 × 4 = 20 USD – dokładnie 1% (plus niewielka prowizja). Ktoś, kto włożyłby **całe 2000 USD** w tę samą transakcję z tym samym stopem, straciłby 160 USD, czyli 8%, na jednym pomyśle.

Teraz seria strat. Nawet dobrym traderom zdarza się przegrać 10 razy z rzędu:

| Ryzyko na transakcję | Po 10 stratach z rzędu | Zysk potrzebny, by tylko wrócić |
|---|---|---|
| 1% | 0,99¹⁰ ≈ 90,4% zostaje (−9,6%) | ok. +10,6% |
| 10% | 0,9¹⁰ ≈ 34,9% zostaje (−65%) | ok. +187% |

O to właśnie chodzi w tej zasadzie: im głębsza strata, tym trudniej ją odrobić.

**Dźwignia** (handel pożyczonymi pieniędzmi) nie zmienia matematyki ryzyka: przy dźwigni 10× ta sama pozycja 5 monet wymaga tylko 25 USD własnych środków, ale gdy zadziała stop, nadal tracisz 20 USD. Niebezpieczeństwo polega na tym, że przy zbyt dużej dźwigni giełda może zamknąć (zlikwidować) pozycję **przed** twoim stopem – zobacz, jak to wygląda u prawdziwych traderów w [trackerze wielorybów Hyperliquid]({lang}/trading/hyperliquid/).

> **⚠️ Uwaga**
> - **Wielkość „na czuja”.** „Jestem bardzo pewny, wchodzę grubo” – tak jedna transakcja kasuje miesiące pracy. O wielkości decyduje odległość do stopu, nie twoja pewność siebie.
> - **Odsuwanie stopu,** gdy cena się do niego zbliża. Twój 1% po cichu zmienia się w 3% lub 5%. Ustal stop przed zakupem i go nie ruszaj.
> - **Wiara, że stop zawsze wykona się po twojej cenie.** Serwis dla inwestorów amerykańskiego regulatora ostrzega: zlecenie stop zamienia się w zlecenie rynkowe. Przy gwałtownym spadku lub luce cenowej sprzedaż może nastąpić wyraźnie poniżej stopu. Zostaw na to zapas.

## Co to oznacza, jeśli kupujesz regularnie

Jeśli po prostu co miesiąc kupujesz trochę i trzymasz – np. szeroki [fundusz na S&P 500]({lang}/spy/) albo [bitcoina]({lang}/btc/) – inwestujesz, a nie tradujesz: nie ma stop-lossa ani wzoru na wielkość pozycji, a twoją „kontrolą ryzyka” jest kupowanie tylko tego, czego możesz nie ruszać latami. Zasada 1% dotyczy osobnej puli na krótkoterminowe transakcje. Trzymaj te dwie kieszenie oddzielnie.

Dalej na WhatIfStack: jak duzy traderzy budują i tracą pozycje – w [trackerze wielorybów Hyperliquid]({lang}/trading/hyperliquid/), [dział Trading]({lang}/trading/), twoje pozycje w [portfelu]({lang}/me/), a wszystkie lekcje na [stronie Nauka]({lang}/learn/).

## Źródła

- [ESMA: środki interwencji produktowej dotyczące CFD i opcji binarnych (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Investor.gov (SEC): Investor bulletin — stop, stop-limit and trailing stop orders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [FINRA: Frequent intraday trading — understanding the basics](https://www.finra.org/investors/insights/frequent-intraday-trading)

*To nie jest porada inwestycyjna.*
