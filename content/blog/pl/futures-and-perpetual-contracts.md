---
title: "Kontrakty futures i perpetual – prosto wyjaśnione"
description: Kontrakt futures to umowa na cenę, a nie sama moneta. Kontrakty perpetual nie wygasają i mają funding. Jak działają, przykład z liczbami i 3 duże błędy.
date: 2026-12-06T13:55:00Z
category: learn
track: trading
step: 11
assets: btc, eth, hype
stat: 6,4 bln USD
stat_label: miesięczny wolumen kryptowalutowych kontraktów perpetual w maju 2025 r., wobec 35 mld USD w styczniu 2018 r. (CoinDesk Data via FIA)
---
**Czym są kontrakty futures i perpetual?** **Kontrakt futures** (terminowy) to umowa kupna lub sprzedaży czegoś po ustalonej cenie w ustalonym dniu w przyszłości. Handlujesz **kontraktem**, a nie samym aktywem. **Kontrakt perpetual** („perp”, wieczysty) to kryptowalutowa odmiana futures **bez daty wygaśnięcia**: możesz go trzymać, jak długo chcesz, a niewielka regularna płatność, tzw. **funding rate** (stawka finansowania), utrzymuje jego cenę blisko prawdziwej ceny (spot).

> **Najważniejsze**
> - Przy futures i perpach nigdy nie posiadasz monety ani baryłki ropy – zarabiasz albo tracisz tylko na zmianie ceny.
> - Prawie zawsze handluje się nimi z [dźwignią]({lang}/blog/leverage-explained/), więc mały ruch może zabrać twoje pieniądze (likwidacja).
> - Perpy co kilka godzin pobierają albo wypłacają funding; gdy wszyscy stoją po jednej stronie, ten koszt szybko rośnie.

## Futures w minutę

Kontrakty futures wymyślono dla rolników i fabryk. Rolnik umawia się wiosną, że sprzeda pszenicę we wrześniu po dzisiejszej cenie, a piekarnia – że ją kupi. Obie strony pozbywają się niepewności. Dziś traderzy używają futures także do zakładów na ceny ropy, złota, indeksów giełdowych i bitcoina.

- Kontrakt futures ma **datę wygaśnięcia** (np. koniec miesiąca albo kwartału). Tego dnia kontrakt jest rozliczany, zwykle w gotówce.
- Żeby utrzymać pozycję po wygaśnięciu, trzeba ją **„przerolować”**: zamknąć stary kontrakt i otworzyć następny – za każdym razem z opłatami.
- Wpłacasz tylko **depozyt zabezpieczający** (margin), a nie całą wartość. Stąd bierze się dźwignia.

## Perpetual w minutę

Kontrakty perpetual jako pierwsza uruchomiła w 2016 r. giełda kryptowalut BitMEX. Amerykański regulator rynku instrumentów pochodnych, CFTC, nazywa je dominującą formą handlu kryptowalutowymi instrumentami pochodnymi na świecie.

- **Bez wygaśnięcia.** Trzymasz pozycję, dopóki jej nie zamkniesz – albo dopóki nie zostaniesz zlikwidowany.
- **Funding rate.** Co kilka godzin traderzy z jednej strony płacą traderom z drugiej. Jeśli perp jest notowany **powyżej** ceny spot (za dużo kupujących, „longów”), longi płacą shortom. Jeśli **poniżej** – shorty płacą longom. To ściąga cenę z powrotem do spot.
- **Jak często.** Giełdy offshore często rozliczają funding co 8 godzin; Hyperliquid co godzinę. Funding liczy się od **całej pozycji**, a nie tylko od twojego depozytu.
- **24/7.** Perpami handluje się całą dobę, także w weekendy, kiedy płynność bywa niska.

## Krok po kroku: jak przeczytać ekran perpa, zanim cokolwiek klikniesz

1. **Krok 1 – Znajdź nazwę kontraktu.** Coś w rodzaju „BTC-USDT Perpetual” albo „BTC-PERP”. „Perpetual” oznacza brak wygaśnięcia; data (np. „BTC 0327”) oznacza kontrakt terminowy z datą.
2. **Krok 2 – Porównaj dwie ceny.** „Mark price” (według niej liczy się likwidacje) i „Index” albo „Spot”. Duża różnica oznacza, że rynek jest jednostronny.
3. **Krok 3 – Przeczytaj linijkę z fundingiem.** Na przykład „Funding 0.01% / 8h, next in 02:14”. Dodatni = płacą longi. Pomnóż przez wielkość pozycji, żeby zobaczyć swój koszt.
4. **Krok 4 – Ustaw dźwignię i tryb depozytu.** Obniż dźwignię do 1x–2x i wybierz „isolated” (izolowany), żeby ryzykować tylko pieniędzmi z tej transakcji.
5. **Krok 5 – Sprawdź cenę likwidacji** w formularzu zlecenia i swoje wyjście (zob. [stop-loss i take-profit]({lang}/blog/stop-loss-and-take-profit/)). Wielkość transakcji dobierz według [zasady 1%]({lang}/blog/position-size-and-the-1-percent-rule/).

## Przykład z liczbami

Otwierasz **longa** na perpie BTC o wartości **5000 USD** z depozytem **1000 USD** (5x). Funding wynosi **+0,01% co 8 godzin** (okrągłe liczby dla łatwiejszych obliczeń).

| | Kwota |
|---|---|
| Funding za jedną płatność: 5000 USD × 0,01% | 0,50 USD |
| Dziennie (3 płatności) | 1,50 USD |
| Przez 30 dni | ok. 45 USD = **4,5% twojego depozytu 1000 USD** |
| Opłaty transakcyjne: 0,05% przy otwarciu + 0,05% przy zamknięciu | 5 USD |
| Bitcoin −10% | −500 USD = **−50% twojego depozytu** |
| Bitcoin ok. −20% | depozyt przepada – **likwidacja** |

Zauważ: nawet jeśli cena przez miesiąc stoi w miejscu, tracisz ok. 5% tylko na fundingu i opłatach. Gdy rynek jest bardzo rozgrzany, funding może być kilka razy wyższy.

Bitcoin teraz: {{price:btc}}, {{fromath:btc}} od rekordu. Co robią najwięksi traderzy na perpach? Pozycje long i short wielorybów na BTC na żywo: [tracker wielorybów Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Uwaga**
> - **Zapominanie o fundingu.** Trzymanie perpa przez tygodnie może kosztować więcej niż opłaty transakcyjne. To czynsz, który płacisz co kilka godzin.
> - **Wysoka domyślna dźwignia.** Wiele aplikacji otwiera ekran kontraktów z dźwignią 10x–20x. Obniż ją przed pierwszym zleceniem.
> - **„Perp to to samo, co kupno monety”.** Nie: niczego nie posiadasz, krótki skok ceny może cię zlikwidować i nie wypłacisz monety do [własnego portfela]({lang}/blog/how-to-withdraw-crypto-to-your-own-wallet/).

## Co to oznacza, jeśli kupujesz regularnie

Jeśli co miesiąc kupujesz trochę i trzymasz – na przykład [bitcoina]({lang}/btc/) na rynku spot – nie potrzebujesz futures ani perpów. Zakup spot nie ma fundingu, wygaśnięcia ani likwidacji. Regulatorzy wielokrotnie ostrzegają, że większość traderów detalicznych korzystających z produktów z dźwignią traci pieniądze; jeśli chcesz się nauczyć, użyj malutkiej, osobnej kwoty i dźwigni 1x.

Dalej na WhatIfStack: zobacz, jak duzi traderzy otwierają i zamykają pozycje na perpach, w [trackerze wielorybów Hyperliquid]({lang}/trading/hyperliquid/), przeczytaj [centrum Tradingu]({lang}/trading/), porównaj [giełdy]({lang}/exchanges/), śledź swoje pieniądze w [portfelu]({lang}/me/), a wszystkie lekcje znajdziesz na [stronie Nauka]({lang}/learn/).

## Źródła

- [CFTC: Crypto asset perpetual contracts — one-pager (Office of Customer Education and Outreach)](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [FIA MarketVoice: Explainer — perpetual futures contracts (24 września 2025)](https://www.fia.org/marketvoice/articles/explainer-perpetual-futures-contracts)
- [Hyperliquid docs: Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [ESMA: Product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*To nie jest porada inwestycyjna.*
