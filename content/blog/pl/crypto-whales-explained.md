---
title: "Kim są wieloryby krypto i jak je obserwować na Hyperliquid: krok po kroku"
description: Wieloryb to posiadacz lub trader tak duży, że rusza ceną. Kim są, dlaczego ich zakłady widać na Hyperliquid, jak je czytać w 4 krokach i 3 pułapki.
date: 2026-12-08T15:20:00Z
category: learn
track: trading
step: 15
assets: btc, eth, hype
stat: 4 mln $
stat_label: tyle stracił własny skarbiec HLP giełdy Hyperliquid 12 marca 2025 r., gdy musiał przejąć long na ETH jednego wieloryba wart około 300 mln dolarów (The Block)
---
**Kim są wieloryby?** W krypto „wieloryb” to portfel albo trader tak duży, że jego kupno lub sprzedaż potrafi poruszyć ceną. Na większości giełd ich zakładów nie widać, ale na Hyperliquid — giełdzie działającej na własnym publicznym blockchainie — każda otwarta pozycja jest jawna, więc każdy może zobaczyć, co trzymają najwięksi traderzy. To ciekawy kontekst, a nie sygnał do kopiowania, bo wieloryby też tracą, czasem spektakularnie.

> **Najważniejsze**
> - „Wieloryb” nie ma jednej oficjalnej definicji: analitycy, np. z Glassnode, nazywają tak posiadaczy około 1000 BTC lub więcej; na ekranie tradingowym to traderzy z pozycjami wartymi wiele milionów dolarów.
> - Na Hyperliquid widzisz u każdego dużego tradera monetę, kierunek (long lub short), wielkość, dźwignię i cenę likwidacji — za darmo, prawie na żywo.
> - Duży nie znaczy, że ma rację: w maju 2025 r. słynny wieloryb z Hyperliquid stracił ponad 100 mln dolarów na jednym lewarowanym longu na Bitcoinie (The Block).

## Kim są wieloryby

Nie każdy wieloryb to ktoś, kto miał dużo szczęścia. Duże portfele zwykle należą do:

- **Wczesnych posiadaczy** — ludzi, którzy lata temu kupili bitcoina albo inne monety bardzo tanio.
- **Firm i funduszy** — Glassnode zauważa, że jego grupy „wielorybów” obejmują też fundusze i firmy, takie jak Strategy (dawniej MicroStrategy).
- **Giełd i animatorów rynku** (firm, którym płaci się za to, by zawsze wystawiały cenę kupna i sprzedaży) — trzymają duże kwoty dla klientów i do handlu.
- **Dużych traderów** — osób lub firm, które zawierają duże lewarowane zakłady na kontraktach terminowych; to właśnie ich widzisz na Hyperliquid.

Dlaczego to ważne: duże zlecenie sprzedaży może zbić cenę wszystkim, a duża lewarowana pozycja, która zostanie [zlikwidowana]({lang}/blog/liquidation-explained/) (zamknięta przymusowo, gdy skończy się depozyt), może wywołać lawinę wymuszonych sprzedaży lub zakupów.

## Jak je obserwować: 4 kroki

**Krok 1 — Otwórz tracker.** Wejdź na nasz [tracker wielorybów Hyperliquid]({lang}/trading/hyperliquid/). Rejestracja nie jest potrzebna: dane pochodzą z darmowego publicznego API Hyperliquid i odświeżają się co kilka minut.

**Krok 2 — Przeczytaj bilans long/short.** Na górze widzisz dla każdej monety, jaka część pieniędzy śledzonych wielorybów stawia na wzrost ([long]({lang}/blog/long-and-short-explained/)), a jaka na spadek (short). Zawsze patrz na liczbę pozycji obok dolarów: „400 mln $ long · 3” to trzech traderów, a nie tłum.

**Krok 3 — Przeczytaj jedną dużą pozycję.** W „Największych otwartych pozycjach” spójrz na cztery kolumny: wielkość (razem z pożyczonymi pieniędzmi), [dźwignię]({lang}/blog/leverage-explained/), cenę likwidacji i „do likwidacji” (o ile cena musi pójść przeciwko nim, zanim zostaną przymusowo zamknięci). Pozycja z dźwignią 40x, 2% od likwidacji, balansuje na krawędzi.

**Krok 4 — Przeczytaj „Ruchy wielorybów” i na tym poprzestań.** Ten kanał pokazuje nowe duże pozycje, duże zamknięcia i szacowane likwidacje. Zanotuj to, potem wróć do wykresu ceny monety — na przykład [Bitcoina]({lang}/btc/) — gdzie ta sama ramka wielorybów jest obok wykresu. Nie otwieraj transakcji tylko dlatego, że zrobił to wieloryb.

Oto ramka na żywo dla Bitcoina:

{{whales:BTC}}

Co robią najwięksi traderzy? Pozycje long i short wielorybów na BTC na żywo: [tracker wielorybów Hyperliquid]({lang}/trading/hyperliquid/). Każdą kolumnę szczegółowo objaśnia [przewodnik po trackerze wielorybów]({lang}/blog/hyperliquid-whale-tracker-explained/).

## Przykład z liczbami: dwa wieloryby, które straciły

**12 marca 2025 r.** Trader wpłacił około 15 mln dolarów i zbudował long na Etherze, który urósł do około 160 000 ETH — mniej więcej 307 mln dolarów. Gdy cena poszła przeciwko niemu, pozycja była zbyt duża, by rynek ją wchłonął, więc wspólnotowy skarbiec Hyperliquid (HLP) ją przejął i stracił około 4 mln dolarów, a trader wypłacił około 1,8 mln dolarów zysku (The Block). Potem Hyperliquid obniżył maksymalną dźwignię do 40x na BTC i 25x na ETH.

**30 maja 2025 r.** Trader James Wynn zbudował long na Bitcoinie wart około 1,25 mld dolarów z dźwignią 40x. Spadek ceny uruchomił częściowe likwidacje i ostatecznie był ponad 100 mln dolarów na minusie (The Block).

Lekcja dla początkującego: wieloryby używają pieniędzy, dźwigni i poziomów ryzyka, których nie widzisz w całości. Podążanie za nimi to branie ich ryzyka bez ich informacji i planu wyjścia.

> **⚠️ Uwaga**
> - **Kopiowanie wieloryba.** Short wieloryba na Hyperliquid może być zabezpieczeniem (hedgem) monet, które trzyma gdzie indziej. Widzisz tylko jedną stronę jego portfela i to z kilkuminutowym opóźnieniem.
> - **Kanały i boty z „sygnałami wielorybów”.** Płatne grupy obiecujące „podążanie za smart money” z gwarantowanym zyskiem to częste oszustwo. Prawdziwe dane o wielorybach są darmowe i publiczne.
> - **Duża dźwignia, bo wieloryby jej używają.** Większość traderów detalicznych korzystających z dźwigni traci pieniądze: w danych, które ESMA przeanalizowała w 2018 r., 74–89% detalicznych rachunków CFD było na stracie. Zacznij bez dźwigni albo wcale.

## Co to oznacza, jeśli kupujesz regularnie

Jeśli co miesiąc kupujesz po trochu, wieloryby są do obserwowania, a nie do naśladowania. Ich zakłady zmieniają się z godziny na godzinę; regularne kupowanie działa właśnie dlatego, że ignoruje godzinę. Ktoś, kto przez 5 lat wkładał 10 $ dziennie w Bitcoina, zainwestował {{dcainv:5}} i ma dziś {{dca:btc:5}} ({{dcaroi:btc:5}}) — bez żadnej dźwigni, choć bitcoin już kiedyś spadł o ponad 70% od szczytu i może to zrobić znowu.

Dalej na WhatIfStack: otwórz [centrum Trading]({lang}/trading/), żeby zobaczyć wieloryby, rekiny i delfiny obok siebie, obserwuj [tracker wielorybów Hyperliquid]({lang}/trading/hyperliquid/), sprawdź [Ethereum]({lang}/eth/) i [HYPE]({lang}/hype/) i znajdź wszystkie lekcje na [stronie Nauka]({lang}/learn/).

## Źródła

- [Glassnode: kompletny przewodnik po wielorybach Bitcoina (wrzesień 2023)](https://research.glassnode.com/content/the-ultimate-guide-to-bitcoin-whales-2/)
- [The Block: HYPE spada po stracie 4 mln dolarów skarbca HLP po likwidacji wieloryba (12 marca 2025)](https://www.theblock.co/news/markets/2025-03-12-hype-drop-hlp-vault-loss-hyperliquid-whale-liquidation-345866)
- [The Block: James Wynn traci ponad 100 mln dolarów (30 maja 2025)](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [Dokumentacja Hyperliquid: endpoint info (kontrakty wieczyste)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals)
- [ESMA: ESMA zakazuje opcji binarnych i ogranicza CFD, by chronić inwestorów detalicznych (marzec 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*To nie jest porada inwestycyjna.*
