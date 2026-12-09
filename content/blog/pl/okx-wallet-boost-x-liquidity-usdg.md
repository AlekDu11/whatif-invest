---
title: OKX Wallet dzieli 200 000 USDG między dostawców płynności do 4 stycznia
description: Boost X Liquidity w OKX Wallet dzieli 200 000 USDG między dodających płynność w X Layer od 1 grudnia 2026 do 4 stycznia 2027 r. Jak to działa i ryzyka.
date: 2026-12-02
category: activities
risk: high
status: live
cost: opłaty sieciowe w X Layer + twój kapitał w puli
time: 20 minut na start, sprawdzanie zakresu co kilka dni
go: okx-wallet
go_label: Otwórz OKX Wallet
assets: okb, btc, qqq
stat: 200K
stat_label: USDG za płynność w X Layer do 4 stycznia
---
OKX Wallet dzieli **200 000 USDG** (stablecoin powiązany z dolarem) między osoby, które dodają płynność do wybranych pul w swojej sieci X Layer. Kampania trwa **od 1 grudnia 2026 r., 07:00 UTC, do 4 stycznia 2027 r., 07:00 UTC**. Twój udział zależy od tego, ile opłat transakcyjnych zarobiła twoja pozycja w porównaniu z pozycjami wszystkich innych. Nagroda jest prawdziwa, ale to zapłata za ryzyko dostawcy płynności: gdy ceny się ruszą, możesz skończyć z mniejszą kwotą, niż włożyłeś.

> **Najważniejsze**
> - Pula to 200 000 USDG na pięć tygodni; nagroda jest dzielona według twojego udziału w opłatach zarobionych przez wszystkie kwalifikujące się pozycje i aktualizowana co godzinę.
> - Liczy się tylko płynność dodana przez stronę Boost w OKX Wallet, a każdy zakres cenowy musi mieć co najmniej 8% szerokości (pula USDT-USDG nie ma tego wymogu).
> - Pozycja, z której zakresu wyszła cena, nie zarabia opłat, a więc i nagrody, a ruch ceny może zostawić cię z większą ilością słabszego aktywa.

{{card:okb}}

## To premia od opłat, a nie stałe oprocentowanie

Boost X Liquidity to powracająca kampania OKX Wallet, która ma przyciągnąć pieniądze do X Layer, własnego blockchaina OKX. Zasady są takie jak w poprzednich rundach: wkładasz dwa tokeny do puli, traderzy płacą opłaty, gdy wymieniają przez nią tokeny, a ponad te opłaty OKX dzieli stały budżet premii proporcjonalnie do opłat wygenerowanych przez każdą pozycję. Na stronie kampanii OKX pokazuje „maksymalny APY”, ale zaznacza, że to szacunek zmieniający się na bieżąco. Im więcej pieniędzy dołącza, tym mniejszy kawałek dla każdego.

Kampania przychodzi falami. Faza 2 trwała od 7 do 24 września 2026 r. z pulą 240 000 USDT. Osobna runda stakingu (depozyt USDT0, USDC, OKB, xBTC, xETH lub xSOL w Aave na X Layer) dzieliła 50 000 USDT od 25 listopada do 2 grudnia. Oficjalna strona obecnej rundy ma w tytule „Phase 7”, a w treści nazywa ją Phase 6 — daty i pula 200 000 USDG są w obu przypadkach te same.

## Wśród pul są tokenizowane akcje i złoto

Według exchange.news kwalifikujące się pule obejmują pary Uniswap V3 z tokenizowanymi akcjami i złotem, np. QQQx-USDC, SPYx-USDG, NVDAx-USDG i PAXGy-USDG, a także pary dużych kryptowalut i stablecoinów. Samo ogłoszenie OKX wymienia tylko pulę USDT-USDG; pełna lista jest na stronie kampanii w portfelu. Tokenizowane akcje (xStocks) to tokeny śledzące cenę akcji — nie dają praw akcjonariusza i nie są oferowane w niektórych krajach, w tym w USA.

## Jak ludzie biorą udział

1. **Zainstaluj OKX Wallet z okx.com lub z oficjalnego sklepu z aplikacjami** i zaktualizuj do wersji 6.189.0 lub nowszej — OKX ostrzega, że starsze wersje nie odbiorą nagrody. Zapisz frazę seed na papierze; nikt z OKX nigdy o nią nie poprosi.
2. **Przenieś aktywa do X Layer.** Potrzebujesz obu tokenów wybranej puli i trochę OKB na opłaty sieciowe.
3. **Otwórz baner na ekranie głównym portfela → Boost → X Liquidity → Liquidity Pools**, wybierz kwalifikującą się pulę i dodaj płynność właśnie tam. Pozycje utworzone bezpośrednio w Uniswap lub na innych stronach się nie liczą.
4. **Ustaw zakres o szerokości co najmniej 8%.** Wzór OKX: (górna granica − dolna granica) ÷ cena rynkowa. Przy cenie 100 $ to zakres co najmniej 8 $. Para stablecoinów, taka jak USDT-USDG, nie ma minimum.
5. **Nie ruszaj pozycji w ciągu dnia.** Nagrody są aktualizowane co godzinę na podstawie losowych migawek; jeśli akurat edytujesz pozycję, możesz stracić tę godzinę.
6. **Odbierz nagrodę po kampanii** w sekcji DeFi na ekranie głównym portfela. Ogłoszenie nie podaje terminu; exchange.news pisze o miesiącu na odbiór, więc lepiej zrobić to wkrótce po 4 stycznia.

Fałszywe strony „OKX Boost”, które proszą o podłączenie portfela albo wpisanie frazy seed, to klasyczna pułapka drainerów. Zaczynaj wyłącznie z poziomu aplikacji i przeczytaj nasze [9 zasad bezpieczeństwa przy airdropach]({lang}/blog/airdrop-safety-rules/).

## Ryzyko jest większe, niż sugeruje premia

**Zakresy cenowe.** Skoncentrowana pozycja zarabia opłaty tylko wtedy, gdy cena jest w twoim zakresie. Przy zakresie 8% wokół 100 $ (96–104 $) wzrost do 110 $ całkowicie zamienia pozycję w stablecoin i przestaje ona zarabiać. **Nietrwała strata (impermanent loss).** Gdy jeden token drożeje, pula po drodze sprzedaje go za drugi, więc zostaje ci mniej zwycięzcy, niż gdybyś go po prostu trzymał. **Smart kontrakty i mosty.** Pieniądze leżą w kontraktach Uniswap V3 w młodszej sieci, a wpłaty i wypłaty mogą wymagać mostu. **Aktywa tokenizowane.** xStock czy PAXGy zależą od emitenta i od płynności, która poza godzinami sesji w USA bywa niska. **Region.** OKX pisze, że nie wszystkie produkty są dostępne we wszystkich regionach; jeśli twój kraj jest wykluczony, odpuść — żadnego VPN, to łamie regulamin.

## Co to oznacza, jeśli kupujesz regularnie

Dla kogoś, kto co tydzień kupuje za stałą kwotę, to zajęcie poboczne, a nie zamiennik. Oszczędności zamknięte w dwustronnej puli zmieniają skład wraz z ruchem cen, a regularne zakupy pozostają proste. Dla porównania: 10 $ dziennie w Bitcoin przez ostatni rok zamieniło {{dcainv:1}} w {{dca:btc:1}} ({{dcaroi:btc:1}}), a to samo w funduszu Nasdaq-100 QQQ dało {{dca:qqq:1}} ({{dcaroi:qqq:1}}). Jeśli próbujesz kampanii, para stablecoinów to wariant z najmniejszym ryzykiem cenowym. Porównaj aktywa w naszym [kalkulatorze]({lang}/compare/).

## Źródła

- [OKX Wallet: Boost X Liquidity, 200 000 USDG, 1 grudnia 2026 – 4 stycznia 2027](https://web3.okx.com/help/okx-wallet-announcement-boost-x-liquidity-phase-7-liquidity-rewards)
- [OKX Wallet: Boost X Liquidity, faza 2, 240 000 USDT, wrzesień 2026](https://web3.okx.com/help/okx-wallet-announcement-boost-x-liquidity-phase-2-liquidity-rewards)
- [OKX Wallet: Boost X Liquidity, faza 4, staking, 50 000 USDT](https://web3.okx.com/help/okx-wallet-announcement-boost-x-liquidity-phase-4-staking-rewards)
- [exchange.news: OKX Wallet puts 200K USDG behind liquidity on X Layer until January 4](https://exchange.news/news/okx-wallet-x-layer-liquidity-200k-usdg-incentives-until-january-4/)

*To nie jest porada inwestycyjna. Nagrody zależą od udziału wszystkich i od cen; możesz stracić część tego, co włożysz do puli.*
