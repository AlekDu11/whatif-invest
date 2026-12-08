---
title: "Wie zijn cryptowalvissen en hoe volg je ze op Hyperliquid: stap voor stap"
description: Een walvis is een houder of handelaar die groot genoeg is om de koers te bewegen. Wie ze zijn, hun posities op Hyperliquid, 4 stappen en 3 valkuilen.
date: 2026-12-08T15:20:00Z
category: learn
track: trading
step: 15
assets: btc, eth, hype
stat: $4 mln
stat_label: wat Hyperliquids eigen HLP-kluis op 12 maart 2025 verloor toen die de ETH-long van ongeveer $300 miljoen van één walvis moest overnemen (The Block)
---
**Wie zijn de walvissen?** In crypto is een «walvis» een wallet of handelaar die zo groot is dat zijn aankopen of verkopen de koers kunnen bewegen. Op de meeste beurzen zie je hun posities niet, maar op Hyperliquid — een beurs die op een eigen openbare blockchain draait — is elke open positie zichtbaar, dus iedereen kan zien wat de grootste handelaren aanhouden. Dat is interessante context; het is geen signaal om te kopiëren, want walvissen verliezen ook, soms spectaculair.

> **Belangrijkste punten**
> - «Walvis» heeft geen officiële definitie: analisten zoals Glassnode noemen houders van ongeveer 1.000 BTC of meer walvissen; op een handelsscherm gaat het om handelaren met posities van vele miljoenen dollars.
> - Op Hyperliquid zie je van elke grote handelaar de munt, de richting (long of short), de omvang, de hefboom en de liquidatieprijs — gratis en bijna live.
> - Groot betekent niet gelijk hebben: in mei 2025 verloor een bekende Hyperliquid-walvis meer dan $100 miljoen op één Bitcoin-long met hefboom (The Block).

## Wie de walvissen zijn

Niet elke walvis is iemand die veel geluk had. De grote wallets zijn meestal van:

- **Vroege houders** — mensen die jaren geleden heel goedkoop bitcoin of andere munten kochten.
- **Bedrijven en fondsen** — Glassnode merkt op dat zijn «walvis»-groepen ook fondsen en bedrijven omvatten, zoals Strategy (voorheen MicroStrategy).
- **Beurzen en market makers** (bedrijven die betaald worden om altijd een koop- en verkoopprijs te bieden) — zij houden grote bedragen aan voor hun klanten en om te handelen.
- **Grote handelaren** — mensen of bedrijven die grote posities met hefboom innemen op futures; dat zijn degenen die je op Hyperliquid ziet.

Waarom ze ertoe doen: een grote verkooporder kan de koers voor iedereen omlaag drukken, en een grote hefboompositie die [geliquideerd]({lang}/blog/liquidation-explained/) wordt (gedwongen gesloten als de marge op is) kan een kettingreactie van gedwongen verkopen of aankopen veroorzaken.

## Zo volg je ze: 4 stappen

**Stap 1 — Open de tracker.** Ga naar onze [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/). Aanmelden is niet nodig: de data komen uit de gratis openbare API van Hyperliquid en worden om de paar minuten ververst.

**Stap 2 — Lees de long/short-verhouding.** Bovenaan zie je per munt welk deel van het geld van de gevolgde walvissen inzet op een stijging ([long]({lang}/blog/long-and-short-explained/)) en welk deel op een daling (short). Kijk altijd naar het aantal posities naast de dollars: «$400 miljoen long · 3» zijn drie handelaren, geen massa.

**Stap 3 — Lees één grote positie.** Kijk bij «Grootste open posities» naar vier kolommen: omvang (inclusief geleend geld), [hefboom]({lang}/blog/leverage-explained/), liquidatieprijs en «tot liquidatie» (hoe ver de koers tegen ze in moet bewegen voordat ze gedwongen worden gesloten). Een positie met 40x hefboom op 2% van liquidatie balanceert op het randje.

**Stap 4 — Lees «Walvisbewegingen» en stop dan.** Deze feed toont nieuwe grote posities, grote sluitingen en geschatte liquidaties. Noteer het en ga dan terug naar de koersgrafiek van de munt — bijvoorbeeld [Bitcoin]({lang}/btc/) — waar hetzelfde walvisblok naast de grafiek staat. Open geen positie alleen omdat een walvis dat deed.

Hier is het live blok voor Bitcoin:

{{whales:BTC}}

Wat doen de grootste handelaren? De long- en shortposities van walvissen op BTC, live: [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/). Voor uitleg van elke kolom lees je [de gids bij de walvistracker]({lang}/blog/hyperliquid-whale-tracker-explained/).

## Een rekenvoorbeeld: twee walvissen die verloren

**12 maart 2025.** Een handelaar stortte ongeveer $15 miljoen en bouwde een Ether-long op die groeide tot zo'n 160.000 ETH — ruwweg $307 miljoen. Toen de koers de verkeerde kant op ging, was de positie te groot voor de markt om op te vangen, dus nam de gemeenschapskluis van Hyperliquid (HLP) hem over en verloor ongeveer $4 miljoen, terwijl de handelaar ongeveer $1,8 miljoen winst opnam (The Block). Daarna verlaagde Hyperliquid de maximale hefboom naar 40x op BTC en 25x op ETH.

**30 mei 2025.** Handelaar James Wynn had een Bitcoin-long van ongeveer $1,25 miljard opgebouwd met 40x hefboom. Een koersdaling leidde tot gedeeltelijke liquidaties en hij eindigde meer dan $100 miljoen in de min (The Block).

De les voor een beginner: walvissen werken met geld, hefboom en risiconiveaus die je niet volledig ziet. Ze volgen betekent hun risico nemen zonder hun informatie of hun exitplan.

> **⚠️ Let op**
> - **Een walvis kopiëren.** Een short van een walvis op Hyperliquid kan een hedge (afdekking) zijn voor munten die hij ergens anders heeft. Je ziet maar één kant van zijn portefeuille, een paar minuten te laat.
> - **«Walvissignaal»-kanalen en -bots.** Betaalde groepen die beloven «het slimme geld te volgen» met gegarandeerde winst zijn een veelvoorkomende oplichtingstruc. Echte walvisdata zijn gratis en openbaar.
> - **Een hoge hefboom gebruiken omdat walvissen dat doen.** De meeste particuliere handelaren die met hefboom werken verliezen geld: in de data die ESMA in 2018 bekeek, verloor 74–89% van de particuliere CFD-rekeningen geld. Begin zonder hefboom, of begin er niet aan.

## Wat het betekent als je regelmatig koopt

Koop je elke maand een beetje, dan zijn walvissen iets om naar te kijken, niet om te volgen. Hun posities veranderen per uur; regelmatig kopen werkt juist omdat het dat uur negeert. Wie 5 jaar lang elke dag $10 in Bitcoin stak, legde {{dcainv:5}} in en heeft vandaag {{dca:btc:5}} ({{dcaroi:btc:5}}) — zonder enige hefboom, al is bitcoin al eens meer dan 70% van een top gedaald en kan dat opnieuw gebeuren.

Verder op WhatIfStack: open de [Trading-hub]({lang}/trading/) om walvissen, haaien en dolfijnen naast elkaar te zien, volg de [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/), bekijk [Ethereum]({lang}/eth/) en [HYPE]({lang}/hype/) en vind alle lessen op de [Leren-pagina]({lang}/learn/).

## Bronnen

- [Glassnode: de ultieme gids over Bitcoin-walvissen (september 2023)](https://research.glassnode.com/content/the-ultimate-guide-to-bitcoin-whales-2/)
- [The Block: HYPE daalt na verlies van $4 miljoen in HLP-kluis door liquidatie van walvis (12 maart 2025)](https://www.theblock.co/news/markets/2025-03-12-hype-drop-hlp-vault-loss-hyperliquid-whale-liquidation-345866)
- [The Block: James Wynn lijdt meer dan $100 miljoen verlies (30 mei 2025)](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [Hyperliquid-documentatie: info-endpoint (perpetuals)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals)
- [ESMA: ESMA besluit binaire opties te verbieden en cfd's te beperken om particuliere beleggers te beschermen (maart 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Geen beleggingsadvies.*
