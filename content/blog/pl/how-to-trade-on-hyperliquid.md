---
title: "Jak handlować na Hyperliquid krok po kroku: 7 kroków i prowizja 0,045%"
description: "Jak handlować na Hyperliquid: kto może z niego korzystać, portfel, wpłata USDC, pierwsza transakcja z niską dźwignią, likwidacja, opłaty i wypłata."
date: 2026-12-04 11:00
category: guides
tags: hyperliquid, trading
assets: hype, btc
stat: 0,045%
stat_label: prowizja taker Hyperliquid na kontraktach perpetual, poziom podstawowy (sprawdzono 2.12.2026)
---
Aby handlować na Hyperliquid, podłączasz portfel kryptowalutowy (albo logujesz się e-mailem), wpłacasz co najmniej 5 USDC i otwierasz pozycję długą lub krótką na bezterminowym kontrakcie futures — bez formularza i bez weryfikacji tożsamości. Jest szybko i tanio, ale głównym produktem jest handel z dźwignią, więc pierwsza uczciwa lekcja brzmi: jak nie dać się zlikwidować.

> **Key takeaways**
> - Podstawowa prowizja Hyperliquid na kontraktach perpetual wynosiła 0,045% dla zleceń rynkowych i 0,015% dla zleceń z limitem czekających w arkuszu (strona opłat, sprawdzono 2 grudnia 2026).
> - Minimalna wpłata to 5 USDC; przy logowaniu portfelem mniejsza wpłata przepada na zawsze — tak podaje oficjalna dokumentacja.
> - Regulamin Hyperliquid wyklucza użytkowników ze Stanów Zjednoczonych, Ontario (Kanada) i regionów objętych sankcjami.

## Czym jest Hyperliquid

Hyperliquid to zdecentralizowana giełda (DEX) działająca na własnym blockchainie. Jej najbardziej znany produkt to **kontrakty perpetual** („perpy”): kontrakty, które śledzą cenę BTC, ETH, HYPE i wielu innych kryptowalut i nie mają daty wygaśnięcia. Możesz grać na wzrost (long) lub na spadek (short) i używać dźwigni — pożyczonej ekspozycji, która mnoży zarówno zyski, jak i straty. Jest też rynek spot, na którym po prostu kupujesz tokeny i je trzymasz.

Ponieważ to DEX, nikt nie prowadzi za ciebie konta. Twój portfel jest twoim loginem, a każda transakcja zapisuje się w blockchainie. Dlatego pozycje wielorybów są publiczne — możesz je obserwować na żywo w naszym [trackerze wielorybów Hyperliquid]({lang}/trading/hyperliquid/).

{{whales:BTC}}

## Kto może z niego korzystać

Regulamin Hyperliquid (wersja z 15 czerwca 2026) uznaje za „osoby objęte ograniczeniami” mieszkańców **Stanów Zjednoczonych**, kanadyjskiej prowincji **Ontario** oraz terytoriów objętych sankcjami lub kontrolą eksportu (na przykład Kuby, Iranu, Korei Północnej, Syrii i okupowanych regionów Krymu, Doniecka i Ługańska). Jeśli tam mieszkasz, aplikacja nie jest dla ciebie — i nie podpowiemy, jak to obejść. W innych krajach nadal obowiązuje lokalne prawo dotyczące krypto-derywatów. W Polsce wciąż nie ma krajowej ustawy o kryptoaktywach (kolejne wersje zostały zawetowane), a KNF ostrzega przed ryzykiem produktów lewarowanych — sprawdź jej komunikaty i listę ostrzeżeń publicznych.

## Krok po kroku: twoja pierwsza transakcja

1. **Wybierz sposób logowania.** Portfel EVM (dokumentacja poleca Rabby; działają też MetaMask, Coinbase Wallet i WalletConnect) albo adres e-mail. Przy portfelu zapisz frazę odzyskiwania na papierze i nigdy jej nikomu nie podawaj: kto ją ma, ten ma twoje pieniądze.
2. **Zdobądź USDC.** Kup USDC na giełdzie, z której już korzystasz. Przy logowaniu portfelem potrzebujesz USDC w sieci **Arbitrum** i trochę ETH na Arbitrum na opłaty za gaz. Konta e-mailowe mogą też wpłacać USDC z Ethereum, Base lub Polygon.
3. **Otwórz [Hyperliquid](/go/hyperliquid?from=guide-hl&l=pl) i kliknij Connect.** Przy e-mailu wpisz otrzymany 6-cyfrowy kod. Przy portfelu potwierdź połączenie, kliknij **Enable Trading** i podpisz — ten podpis nie kosztuje gazu.
4. **Wpłać.** Wpisz kwotę i potwierdź w portfelu. Według dokumentacji wpłata dociera w mniej niż minutę. Wyślij co najmniej 5 USDC i tylko USDC w obsługiwanej sieci — inaczej środki mogą nigdy nie dotrzeć.
5. **Najpierw ustaw dźwignię i tryb depozytu.** Przed zleceniem kliknij przycisk dźwigni i wybierz **1x–3x**. Wybierz depozyt **Isolated** (izolowany): wtedy stratna transakcja może stracić tylko przypisany do niej depozyt, a nie resztę konta (domyślny jest depozyt krzyżowy, „cross”).
6. **Złóż małe zlecenie.** Wybierz kryptowalutę, Long lub Short, i wpisz wielkość. Potrzebny depozyt to wielkość pozycji podzielona przez dźwignię: pozycja za 300 $ przy 3x blokuje 100 $. Zlecenie z limitem (twoja cena, czeka w arkuszu) jest tańsze niż zlecenie rynkowe.
7. **Dodaj stop-loss i wiedz, jak wyjść.** Od razu ustaw stop-loss i sprawdź cenę likwidacji, którą aplikacja pokazuje przy pozycji. Aby wypłacić, zamknij pozycję i użyj **Withdraw**; według dokumentacji USDC trafia na twój portfel w sieci Arbitrum w około 3–4 minuty, a aplikacja przed potwierdzeniem pokazuje ewentualną niewielką opłatę.

## Jak działa likwidacja

Każda pozycja ma cenę likwidacji. Gdy twój kapitał spadnie poniżej depozytu podtrzymującego — połowy depozytu początkowego przy maksymalnej dźwigni danej kryptowaluty — Hyperliquid zaczyna zamykać pozycję po cenie rynkowej. Jeśli to nie wystarczy, likwidacja awaryjna („backstop”) przekazuje pozycję do skarbca likwidacyjnego protokołu, a dokumentacja podaje, że pozostały depozyt nie jest zwracany. Likwidacja opiera się na **cenie mark**, która łączy ceny z dużych giełd z arkuszem zleceń Hyperliquid — może więc nastąpić, nawet jeśli ostatnia cena na ekranie wygląda spokojnie.

W prostych liczbach: przy dźwigni 10x ruch o około 10% przeciwko tobie zeruje depozyt; przy 2x potrzeba ruchu o około 50%. Niska dźwignia daje ci miejsce na pomyłkę.

## Ile to kosztuje

| Opłata (poziom podstawowy, sprawdzono 2 grudnia 2026) | Perpetual | Spot |
|---|---|---|
| Taker (zlecenie rynkowe) | 0,045% | 0,070% |
| Maker (zlecenie z limitem w arkuszu) | 0,015% | 0,040% |

Przy pozycji za 1000 $ otwartej i zamkniętej zleceniami rynkowymi to około 0,90 $ prowizji. Do tego dochodzą **opłaty funding** między longami a shortami, dopóki pozycja jest otwarta — mogą cię kosztować albo przynieść ci pieniądze, zależnie od rynku. Staking HYPE daje zniżkę na prowizje od 5% (powyżej 10 HYPE) do 40%, a strona opłat podaje, że zniżki z poleceń dotyczą pierwszych 25 mln dolarów wolumenu użytkownika. Token Hyperliquid kosztuje teraz {{price:hype}}.

## Na co uważać

- **Większość traderów z dźwignią traci.** Gdy w 2018 roku europejski nadzór (ESMA) ograniczył podobne produkty lewarowane dla klientów detalicznych, dane krajowych nadzorców pokazywały, że 74–89% rachunków detalicznych traciło pieniądze. Z tego powodu ograniczono też dźwignię na CFD na kryptowaluty do 2x.
- **Brak gwarancji depozytów i brak infolinii, która cofnie błąd.** Zła sieć albo strona phishingowa mogą oznaczać utratę środków. Wpisuj adres samodzielnie lub korzystaj z zapisanej zakładki.
- **Fałszywe strony „airdrop Hyperliquid” i „claim”** są częste. Prawdziwa aplikacja nigdy nie prosi o frazę odzyskiwania.
- **Kopiowanie wielorybów to nie strategia.** Mogą mieć inne pozycje gdzie indziej, a ich likwidacja nie jest czymś, co ty przetrwasz.

## Co to oznacza, jeśli kupujesz regularnie

Dźwignia i regularne kupowanie ciągną w przeciwne strony. Kupowanie stałej kwoty co miesiąc działa, bo niczego nie trzeba trafiać w czasie; transakcja z dźwignią upada, jeśli mylisz się przez kilka godzin. Dla porównania: ktoś, kto przez 5 lat wkładał w Bitcoina 10 $ dziennie, zainwestował {{dcainv:5}} i ma dziś {{dca:btc:5}} ({{dcaroi:btc:5}}), bez żadnej ceny likwidacji — choć w przeszłości Bitcoin spadał o ponad 70% od szczytu. Jeśli spróbujesz Hyperliquid, przeznacz na to tylko małą część, którą możesz w całości stracić, i sprawdź swój plan w [kalkulatorze Bitcoina]({lang}/btc/#calc). Inne platformy i ich oferty powitalne znajdziesz na naszej [stronie bonusów]({lang}/bonuses/).

## Najczęstsze pytania

**Czy do handlu na Hyperliquid potrzebny jest dowód tożsamości (KYC)?** Nie. Podłączasz portfel lub logujesz się e-mailem; nie ma weryfikacji tożsamości. To też znaczy, że nikt nie odzyska za ciebie utraconego portfela.

**Jaka jest minimalna wpłata?** 5 USDC. Przy portfelu mniejsze wpłaty przepadają; na kontach e-mailowych wpłaty od 1 do 5 USDC są zwracane.

**Jakiej dźwigni powinien używać początkujący?** Hyperliquid pozwala wybrać dowolną liczbę całkowitą do maksimum danej kryptowaluty. Zacznij od 1x–3x i depozytu izolowanego; 1x na kontrakcie perpetual to prawie jak trzymanie kryptowaluty, minus funding.

**Czy Hyperliquid działa w Polsce?** Regulamin wyklucza USA, Ontario i regiony objęte sankcjami; Polski nie ma na tej liście. Sprawdź jednak polskie przepisy i komunikaty KNF dotyczące krypto-derywatów.

## Źródła

- [Hyperliquid Docs: jak zacząć handlować](https://hyperliquid.gitbook.io/hyperliquid-docs/onboarding/how-to-start-trading) (sprawdzono 2.12.2026)
- [Hyperliquid Docs: opłaty](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees) (sprawdzono 2.12.2026)
- [Hyperliquid Docs: likwidacje](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations) i [depozyt](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/margining)
- [Datawallet: kraje obsługiwane i wykluczone przez Hyperliquid](https://www.datawallet.com/crypto/hyperliquid-supported-and-restricted-countries) (streszczenie regulaminu z 15 czerwca 2026)
- [ESMA: ograniczenia CFD dla klientów detalicznych, 27 marca 2018](https://www.esma.europa.eu/node/84933)

Dodaj WhatIfStack do zakładek, aby obserwować wieloryby na żywo, i dołącz do [naszego kanału na Telegramie](https://t.me/WhatIfStack).

*To nie jest porada inwestycyjna. Handel z dźwignią może szybko pochłonąć cały depozyt; wyniki z przeszłości nie gwarantują przyszłych. Link do Hyperliquid jest linkiem partnerskim i nie zmienia twoich opłat.*
