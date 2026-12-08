---
title: "Long i short: jak działa zakład na spadek i jakie ma dodatkowe ryzyka"
description: Pozycja long zarabia, gdy cena rośnie; short — gdy spada, ale strata nie ma sufitu. Jak działa krótka sprzedaż, przykład z liczbami i 3 pułapki.
date: 2026-12-08T14:20:00Z
category: learn
track: trading
step: 14
assets: btc, eth, gme
stat: 53%
stat_label: tyle stracił fundusz hedgingowy Melvin Capital w styczniu 2021 r. przez zakład na spadek GameStop podczas short squeeze wywołanego przez drobnych inwestorów (Bloomberg)
---
**Co znaczy „long” i „short”?** **Long** to zwykły sposób: kupujesz i zarabiasz, gdy cena rośnie. **Short** (krótka sprzedaż) to odwrotność: najpierw pożyczasz i sprzedajesz, licząc, że odkupisz taniej — zarabiasz, gdy cena spada. Wygląda symetrycznie, ale takie nie jest: na pozycji long stracisz najwyżej to, co włożyłeś, a na shorcie możesz stracić więcej, bo cena może rosnąć bez końca.

> **Najważniejsze**
> - Long = zysk, gdy cena rośnie, maksymalna strata = twoje pieniądze. Short = zysk, gdy cena spada, strata nie ma górnej granicy.
> - Short kosztuje dodatkowo każdego dnia: odsetki lub opłata za pożyczenie akcji, [funding]({lang}/blog/funding-rate-explained/) przy kontraktach perpetual na krypto.
> - „Short squeeze” — kupujący rzucają się na walor, a shortujący są zmuszeni odkupywać — potrafi bardzo szybko wywindować cenę, co pokazał GameStop w styczniu 2021 r.

## Jak działa short, krok po kroku

**Na akcjach** (przez rachunek z depozytem zabezpieczającym u brokera):

1. **Krok 1 — Pożyczasz.** Broker pożycza ci akcje, które ma, albo pożycza je od innych klientów.
2. **Krok 2 — Sprzedajesz.** Sprzedajesz pożyczone akcje po dzisiejszej cenie. Gotówka zostaje na koncie jako zabezpieczenie.
3. **Krok 3 — Czekasz i płacisz.** Dopóki short jest otwarty, płacisz odsetki od pożyczki, a jeśli spółka wypłaci dywidendę, musisz ją oddać pożyczającemu (SEC).
4. **Krok 4 — Odkupujesz.** Później kupujesz tyle samo akcji i je oddajesz. Cena niższa niż przy sprzedaży → zysk. Wyższa → strata.

**Na krypto** zwykle niczego nie pożyczasz sam. Otwierasz short na [kontrakcie perpetual]({lang}/blog/futures-and-perpetual-contracts/): na ekranie handlu wybierz kontrakt (np. BTC-USDT perpetual), ustaw [dźwignię]({lang}/blog/leverage-explained/), wpisz wielkość i naciśnij **Sell / Short** zamiast **Buy / Long**. Przed zatwierdzeniem sprawdź dwie rzeczy: **cenę likwidacji** w oknie zlecenia (zob. [likwidacja]({lang}/blog/liquidation-explained/)) i aktualny funding.

## Przykład z liczbami

Okrągłe liczby, tylko do rachunków.

**Short na akcjach.** Shortujesz 10 akcji po **60 $** (600 $).
- Cena spada do 40 $ → odkupujesz za 400 $ → zysk **200 $** (przed odsetkami i opłatami). To przykład samej SEC.
- Cena rośnie do 120 $ → odkupujesz za 1200 $ → strata **600 $** — tyle, ile cała pozycja. Przy 180 $ strata to 1200 $, dwa razy więcej, niż sprzedałeś. Sufitu nie ma.

**Short na krypto z dźwignią 5x.** Wkładasz 1000 $ depozytu w short na BTC o wartości 5000 $.
- BTC spada o 10% → około **+500 $** (+50% depozytu).
- BTC rośnie o 10% → około **−500 $** (−50%).
- BTC rośnie o mniej więcej 18–20% → depozyt prawie znika i giełda **likwiduje** shorta. Takie skoki w ciągu dnia na krypto się zdarzają.

Dla porównania: zwykły zakup bez dźwigni za 1000 $ może stracić najwyżej 1000 $, i to tylko wtedy, gdy cena spadnie do zera.

## Short squeeze: gdy shortów jest dużo

Gdy wielu traderów gra na spadek, każdy wzrost zmusza część z nich do odkupienia, żeby zatrzymać straty. Ich zakupy pchają cenę wyżej, co zmusza kolejnych do odkupu — powstaje pętla. W styczniu 2021 r. akcje GameStop, mocno shortowane przez fundusze hedgingowe, wzrosły z poniżej 20 $ na początku miesiąca do około 483 $ w szczycie sesji 28 stycznia, gdy rzucili się na nie drobni inwestorzy. Melvin Capital, jeden z najbardziej znanych graczy na spadki, stracił w tym miesiącu około 53%.

Na krypto jest tak samo: gdy większość traderów z dźwignią jest na shorcie, szybki wzrost może wywołać falę likwidacji shortów. Zobacz, czy najwięksi gracze są teraz bardziej na longu czy na shorcie:

{{whales:BTC}}

Co robią najwięksi traderzy? Pozycje long i short wielorybów na BTC na żywo: [tracker wielorybów Hyperliquid]({lang}/trading/hyperliquid/).

> **⚠️ Uwaga**
> - **Shortowanie czegoś „za drogiego”.** Cena, która wygląda szalenie, może stać się jeszcze bardziej szalona. Racja przyjęta za wcześnie i tak kończy się likwidacją.
> - **Zapominanie o koszcie utrzymania.** Odsetki, opłaty za pożyczkę lub funding płaci się codziennie; short, który miesiącami stoi w miejscu, powoli traci pieniądze.
> - **Brak stop-lossa na shorcie.** Skoro strata nie ma sufitu, short bez [stop-lossa]({lang}/blog/stop-loss-and-take-profit/) to najszybsza droga do wyczyszczenia konta. Większość drobnych traderów używających dźwigni traci: w danych, które ESMA przeanalizowała w 2018 r., od 74% do 89% rachunków CFD klientów detalicznych było na minusie.

## Co to oznacza, jeśli kupujesz regularnie

Jeśli co miesiąc kupujesz trochę i trzymasz, jesteś po prostu na longu — bez pożyczek, bez fundingu i bez ceny likwidacji. Short to narzędzie tradera, a nie krok, którego potrzebuje początkujący. Gdy ceny spadają, regularnie kupujący dostaje po prostu więcej jednostek za te same pieniądze. Aktualna cena: Bitcoin {{price:btc}}.

Dalej na WhatIfStack: obserwuj pozycje long i short największych graczy w [trackerze wielorybów Hyperliquid]({lang}/trading/hyperliquid/), przeczytaj [centrum Trading]({lang}/trading/), sprawdź [Bitcoin]({lang}/btc/) i [Ethereum]({lang}/eth/) i znajdź wszystkie lekcje na [stronie Nauka]({lang}/learn/).

## Źródła

- [SEC / Investor.gov: Investor Bulletin — An Introduction to Short Sales](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-introduction-short-sales)
- [Investor.gov glossary: Short squeeze](https://www.investor.gov/introduction-investing/investing-basics/glossary/short-squeeze)
- [Bloomberg: Melvin lost 53% in January, hurt by GameStop, other bets (31 January 2021)](https://www.bloomberg.com/news/articles/2021-01-31/melvin-lost-53-in-january-hurt-by-gamestop-other-bets-dj)
- [Wikipedia: GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*To nie jest porada inwestycyjna.*
