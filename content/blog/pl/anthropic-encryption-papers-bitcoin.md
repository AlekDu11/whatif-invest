---
title: "Bitcoin spadł do 57 873 $ przez plotkę o złamaniu szyfrowania: 4 prace Anthropic"
description: Czy AI złamała szyfrowanie? 4 prace Anthropic o kratach nie dotknęły żadnego realnego systemu, a mimo to bitcoin spadł do 57 873 $, a Cloudflare wzrósł o 11,8%.
date: 2026-12-02
category: ai
tags: ai, anthropic, encryption, quantum, bitcoin, cybersecurity, lattice cryptography
assets: anthropic, btc, eth, panw, net-etf, crwd, zec, qrl
stat: $57,873
stat_label: Dołek bitcoina po strachu przed złamaniem szyfrowania przez AI, 30 listopada
---
Nie, sztuczna inteligencja nie złamała szyfrowania, które chroni Twój bank ani Twojego bitcoina. 30 listopada Anthropic opublikował cztery prace teoretyczne z wynikami znalezionymi przez niewydane jeszcze modele Claude: opisują one szybszy kwantowy atak na kryptografię kratową, czyli matematykę, na której opierają się nowe amerykańskie standardy postkwantowe. Atak wymaga komputera kwantowego, który nie istnieje, i działa tylko przy rozmiarach kluczy znacznie większych niż te, których ktokolwiek używa. Mimo to weekend pełen plotek zepchnął bitcoina do 57 873 $ na Binance, a akcje spółek z branży cyberbezpieczeństwa i samego Anthropic mocno poszły w górę.

> **Najważniejsze**
> - Cztery prace Anthropic dotyczą kryptografii kratowej (ML-KEM i ML-DSA), a nie RSA ani podpisów na krzywych eliptycznych, których używają Bitcoin i Ethereum; według Anthropic nie mają dziś żadnych praktycznych konsekwencji.
> - 30 listopada bitcoin zszedł do dołka 57 873 $ po tym, jak Elon Musk powtórzył plotkę, że jedno z laboratoriów AI złamało RSA-2048, a 1 grudnia wrócił powyżej 60 000 $.
> - Tego samego dnia Cloudflare wzrósł o 11,8%, Palo Alto Networks o 10,1%, a Anthropic o 15,86%, do 106,45 $, najwyższego zamknięcia od debiutu giełdowego 19 listopada.

## Co naprawdę znalazł Anthropic

Prace dotyczą „strukturalnych krat”, czyli matematyki stojącej za ML-KEM i ML-DSA, dwoma standardami szyfrowania i podpisu cyfrowego, które USA zatwierdziły w 2024 roku, aby chronić dane przed przyszłymi komputerami kwantowymi. Jedna z prac opisuje algorytm kwantowy, który atakuje te problemy szybciej niż znane wcześniej metody, ale tylko przy rozmiarach kluczy daleko wykraczających poza te stosowane w praktyce. Przy rozmiarach używanych dziś jest wolniejszy od istniejących ataków.

Anthropic stwierdził, że wyniki nie wpływają na dzisiejsze systemy bezpieczeństwa i nie da się ich przekuć w praktyczne zagrożenie dla szeroko wdrożonych schematów. Dodał jednak, że ta praca obniża jego długoterminowe zaufanie do strukturalnych krat. Zewnętrzny zespół kryptografów, Cryptography Incident Review Group, który znał wyniki od 16 listopada, nazwał moc obliczeniową potrzebną do ataku „galaktyczną”, ale spodziewa się, że metoda będzie ulepszana.

Informatyk Scott Aaronson nazwał to ważnym wydarzeniem w kryptoanalizie (dziedzinie łamania szyfrów), ale nie bezpośrednim zagrożeniem dla obecnego szyfrowania.

## Jak plotka zamieniła się w wyprzedaż

Strach narastał przez tydzień. 25 listopada Aaronson napisał, że laboratoria AI podobno siedzą na kryptograficznych „bombach”. 26 listopada Bank Anglii ostrzegł, że najnowocześniejsza AI może zostać użyta do wykorzystania słabości szyfrowania. W niedzielę, 29–30 listopada, Elon Musk odpowiedział „Słyszałem to od kilku osób” na wpis twierdzący, że jedno z laboratoriów złamało 2048-bitowy RSA, szyfrowanie, na którym opiera się duża część bankowości internetowej.

Bitcoin, przeżywający i tak najgorszy miesiąc od czerwca 2022 roku, spadł późnym wieczorem 30 listopada do 57 873 $ na Binance. Gdy prace zostały opublikowane i okazało się, że nie ma w nich nic praktycznego, odbił: 1 grudnia kosztował około 61 000 $, mniej więcej 4% powyżej dołka. Zcash, moneta nastawiona na prywatność, zyskał tego dnia około 10%.

Dziś bitcoin kosztuje **{{price:btc}}**, a Ethereum **{{price:eth}}**.

{{whales:BTC}}

Co robią najwięksi traderzy? Długie i krótkie pozycje wielorybów na BTC na żywo: [tracker wielorybów Hyperliquid]({lang}/trading/hyperliquid/).

## Dlaczego Bitcoin i Ethereum są bezpieczne

Bitcoin i Ethereum podpisują transakcje za pomocą kryptografii krzywych eliptycznych (ECDSA, a w Bitcoinie także Schnorr), a nie krat. Rob Hamilton, kontrybutor Bitcoin Core, powiedział, że prace mają „zerowy wpływ” na Bitcoina. Kryptograf Dev Ojha zwrócił uwagę na niewygodną drugą stronę medalu: wystarczająco mocny komputer kwantowy złamałby krzywe eliptyczne wcześniej niż kraty. To jest prawdziwe ryzyko długoterminowe i nie ma ono nic wspólnego z tymi pracami.

Deweloperzy Bitcoina już nad tym pracują. BIP-361, propozycja zgłoszona w kwietniu 2026 roku, zakłada stopniowe wycofanie dzisiejszych podpisów na rzecz postkwantowych. Badanie z czerwca 2026 roku szacuje, że około 6 mln BTC, czyli mniej więcej 30% podaży, leży na adresach narażonych na atak kwantowy. Vitalik Buterin przekonywał, że branża potrzebuje zapasowej kryptografii. Żadna maszyna nie zbliżyła się nawet do złamania klucza Bitcoina; mowa o horyzoncie lat.

## Kto zareagował na wiadomość

Rynek potraktował ten strach jako dobrą wiadomość dla firm sprzedających bezpieczeństwo. 30 listopada Cloudflare skoczył o 11,8%, a Palo Alto Networks o 10,1%; CrowdStrike poinformował też, że roczne przychody powtarzalne jego działu bezpieczeństwa chmury przekroczyły 1 mld $. Anthropic zamknął sesję wzrostem o 15,86% na poziomie 106,45 $, czemu sprzyjało także jego wejście do indeksów MSCI 1 grudnia. 1 grudnia Anthropic najpierw spadł o ponad 4%, a potem wyszedł na plus 1,3%. Dziś kosztuje **{{price:anthropic}}** ([strona Anthropic]({lang}/anthropic/)).

{{table:panw,net-etf,crwd,zs,ftnt:1}}

## Dwie strony sporu

**„To realne ostrzeżenie”.** Modele AI znalazły nową matematykę, którą przeoczyli ludzcy kryptografowie. Standardy, które rządy kazały wszystkim wdrażać, wyglądają teraz w długim terminie na mniej bezpieczne, a jeśli kraty zawiodą, nie ma oczywistego zamiennika. Ostrzeżenie Banku Anglii pokazuje, że regulatorzy traktują łamanie szyfrów przez AI poważnie.

**„To straszak”.** Nic, co dziś działa, nie zostało złamane; atak jest teoretyczny i wymaga sprzętu, którego nikt nie ma. Niektórzy krytycy uważają, że prawdziwym problemem był tydzień milczenia przed publikacją, przez który ceny poruszały plotki takie jak wpis Muska. Eksperci radzą nie panikować i nie odkładać aktualizacji.

## Co to oznacza, jeśli kupujesz regularnie

DCA (uśrednianie kosztu zakupu) to kupowanie stałej kwoty według harmonogramu, więc spadek wywołany plotką staje się po prostu jednym z wielu dni zakupu, a nie decyzją podejmowaną w stresie. Przez pięć lat 10 dolarów dziennie urosłoby do {{dca:btc:5}} w bitcoinie ({{dcaroi:btc:5}}), {{dca:panw:5}} w Palo Alto Networks ({{dcaroi:panw:5}}) i {{dca:spy:5}} w funduszu na S&P 500 ({{dcaroi:spy:5}}) przy wpłaconych {{dcainv:5}}. Kwestia kwantowa to realne długoterminowe ryzyko dla każdej inwestycji w kryptowaluty, a takie historie będą wracać; szeroki koszyk aktywów rozkłada to ryzyko. Wyniki z przeszłości nie są prognozą.

Monety reklamowane jako „odporne na komputery kwantowe” również reagują na takie nagłówki, choć nie ma dowodu, że będą potrzebne; w ciągu 12 miesięcy Quantum Resistant Ledger ma wynik {{chg1y:qrl}}, a Zcash {{chg1y:zec}}.

{{table:btc,eth,zec,qrl,tao:1}}

Wszystkie spółki i tokeny AI znajdziesz na naszej [stronie AI]({lang}/ai/), to, jak daleko każde aktywo jest od szczytu, na stronie [historycznych maksimów]({lang}/ath/), a własny plan sprawdzisz w [Porównaniu]({lang}/compare/).

## FAQ

**Czy AI złamała RSA albo szyfrowanie bankowe?** Nie. Prace Anthropic nie dotyczą RSA; chodzi w nich o kryptografię kratową, a według Anthropic nie mają praktycznego wpływu na systemy używane dziś.

**Czy mój bitcoin jest bezpieczny?** Te prace nie dotykają podpisów Bitcoina opartych na krzywych eliptycznych. Ryzykiem długoterminowym jest duży komputer kwantowy, który jeszcze nie istnieje; deweloperzy dyskutują o przejściu na podpisy postkwantowe (BIP-361).

**Czym jest kryptografia postkwantowa?** To szyfrowanie zaprojektowane tak, by opierało się przyszłym komputerom kwantowym. Amerykańskie standardy ML-KEM i ML-DSA wykorzystują kraty; eksperci radzą teraz stosować najwyższe poziomy bezpieczeństwa i łączyć schematy oparte na różnej matematyce.

## Źródła

- [Fortune, 1 grudnia 2026: po plotce Muska o RSA Anthropic mówi, że niewydany Claude znalazł teoretyczny atak postkwantowy](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/)
- [CoinDesk, 30 listopada 2026: przełom Claude w kryptografii, badacze mówią, że Bitcoin i Ethereum są bezpieczne](https://www.coindesk.com/tech/2026/11/30/anthropic-s-claude-discovers-major-cryptography-breakthrough-but-researchers-say-bitcoin-and-ethereum-are-safe)
- [Bitcoin.com News: bitcoin spadł poniżej 58 000 $ przez pracę o AI i szyfrowaniu, która „niczego” nie złamała](https://news.bitcoin.com/market-updates/anthropic-claude-lattice-papers-bitcoin-58k/)
- [Startup Fortune: bitcoin wraca powyżej 60 000 $, gdy strach wokół szyfrowania Anthropic mija](https://startupfortune.com/bitcoin-climbs-back-above-60000-after-anthropics-encryption-scare-fades/)
- [AP przez Pittsburgh Post-Gazette, 1 grudnia 2026: Nvidia i inne spółki AI rosną](https://www.post-gazette.com/business/personal-finance/stock-market-today-december-1-2026-7BCEJEUDVZ6AYBVV6B77RFU2SE/)
- Ceny, zmiany za 12 miesięcy i wyniki „10 dolarów dziennie”: dane WhatIfStack, aktualizacja {{date}}.

*To nie jest porada inwestycyjna. Wyniki z przeszłości nie gwarantują przyszłych.*
