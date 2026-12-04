---
title: "Handelen op Hyperliquid stap voor stap: 7 stappen en 0,045% kosten"
description: "Hoe handel je op Hyperliquid: wie het mag gebruiken, wallet, USDC storten, een eerste trade met lage hefboom, liquidatie, kosten en opnemen."
date: 2026-12-04 11:00
category: guides
tags: hyperliquid, trading
assets: hype, btc
stat: 0,045%
stat_label: takerfee van Hyperliquid op perpetuals, basisniveau (gecontroleerd 2-12-2026)
---
Om op Hyperliquid te handelen koppel je een cryptowallet (of log je in met e-mail), stort je minstens 5 USDC en open je een long- of shortpositie op een perpetual future — zonder aanmeldformulier en zonder identiteitscontrole. Het is snel en goedkoop, maar het hoofdproduct is handelen met hefboom. De eerste eerlijke les is dus: hoe voorkom je dat je geliquideerd wordt.

> **Key takeaways**
> - De basisfee van Hyperliquid op perpetual futures was 0,045% voor marktorders en 0,015% voor limietorders die in het orderboek wachten (feepagina, gecontroleerd op 2 december 2026).
> - De minimale storting is 5 USDC; met een wallet ben je een kleinere storting definitief kwijt, volgens de officiële documentatie.
> - De voorwaarden van Hyperliquid sluiten gebruikers uit de Verenigde Staten, Ontario (Canada) en gebieden onder sancties uit.

## Wat Hyperliquid is

Hyperliquid is een gedecentraliseerde exchange (DEX) die op een eigen blockchain draait. Het bekendste product zijn **perpetual futures** („perps”): contracten die de koers van BTC, ETH, HYPE en veel andere munten volgen, zonder einddatum. Je kunt inzetten op een stijging (long) of een daling (short) en een hefboom gebruiken — geleende blootstelling die winst én verlies vergroot. Er is ook een spotmarkt waar je gewoon tokens koopt en vasthoudt.

Omdat het een DEX is, beheert niemand je account voor je. Je wallet is je login en elke trade wordt on-chain vastgelegd. Daarom zijn de posities van walvissen openbaar — je kunt ze live volgen in onze [Hyperliquid-walvistracker]({lang}/trading/hyperliquid/).

{{whales:BTC}}

## Wie het mag gebruiken

De gebruiksvoorwaarden van Hyperliquid (versie van 15 juni 2026) noemen inwoners van de **Verenigde Staten**, de Canadese provincie **Ontario** en gebieden onder sancties of exportcontroles (bijvoorbeeld Cuba, Iran, Noord-Korea, Syrië en de bezette regio's Krim, Donetsk en Loehansk) „beperkte personen”. Woon je daar, dan is de app niet voor jou — en we leggen niet uit hoe je dat omzeilt. Elders blijft de lokale wetgeving over cryptoderivaten met hefboom gelden. In Nederland houdt de AFM toezicht op de financiële markten en publiceert zij waarschuwingen over partijen zonder vergunning; controleer de regels en waarschuwingen van de AFM voordat je met derivaten handelt.

## Stap voor stap: je eerste trade

1. **Kies hoe je inlogt.** Met een EVM-wallet (de documentatie raadt Rabby aan; MetaMask, Coinbase Wallet en WalletConnect werken ook) of met je e-mailadres. Met een wallet schrijf je de herstelzin op papier en deel je die nooit: wie hem heeft, heeft je geld.
2. **Zorg voor USDC.** Koop USDC op een exchange die je al gebruikt. Voor inloggen met een wallet heb je USDC op het **Arbitrum**-netwerk nodig plus wat ETH op Arbitrum voor gas. E-mailaccounts kunnen ook USDC storten vanaf Ethereum, Base of Polygon.
3. **Open [Hyperliquid](/go/hyperliquid?from=guide-hl&l=nl) en klik op Connect.** Met e-mail typ je de 6-cijferige code die je ontvangt. Met een wallet bevestig je de verbinding, klik je op **Enable Trading** en onderteken je — die handtekening kost geen gas.
4. **Stort.** Vul het bedrag in en bevestig in je wallet. Volgens de documentatie komt een storting binnen een minuut binnen. Stuur minstens 5 USDC en alleen USDC op een ondersteund netwerk — anders komt het misschien nooit aan.
5. **Stel eerst hefboom en margemodus in.** Klik vóór de order op de hefboomknop en kies **1x–3x**. Kies **Isolated** (geïsoleerde marge): dan kan een verliezende trade alleen de marge kwijtraken die je erin stopt, niet de rest van je account (cross-marge is de standaard).
6. **Plaats een kleine order.** Kies een munt, Long of Short, en vul de grootte in. De benodigde marge is de positiegrootte gedeeld door de hefboom: een positie van $300 met 3x zet $100 vast. Een limietorder (jouw prijs, wacht in het orderboek) is goedkoper dan een marktorder.
7. **Zet een stop-loss en weet hoe je eruit komt.** Stel meteen een stop-loss in en bekijk de liquidatieprijs die de app naast je positie toont. Om uit te betalen sluit je de positie en gebruik je **Withdraw**; volgens de documentatie staat de USDC binnen ongeveer 3–4 minuten in je Arbitrum-wallet, en de app toont een eventuele kleine fee voordat je bevestigt.

## Zo werkt liquidatie

Elke positie heeft een liquidatieprijs. Als je eigen vermogen onder de onderhoudsmarge zakt — de helft van de initiële marge bij de maximale hefboom van die munt — begint Hyperliquid je positie tegen marktprijs te sluiten. Is dat niet genoeg, dan gaat de positie via een backstop-liquidatie naar de liquidatievault van het protocol, en volgens de documentatie krijg je de resterende marge dan niet terug. Liquidatie gebruikt de **mark price**, die koersen van grote exchanges combineert met het eigen orderboek van Hyperliquid. Ze kan dus ook gebeuren als de laatste koers op je scherm er rustig uitziet.

In gewone getallen: bij 10x hefboom veegt een beweging van ongeveer 10% tegen je in de marge weg; bij 2x is daar een beweging van ongeveer 50% voor nodig. Een lage hefboom geeft je ruimte om ongelijk te hebben.

## Wat het kost

| Fee (basisniveau, gecontroleerd 2 december 2026) | Perpetuals | Spot |
|---|---|---|
| Taker (marktorder) | 0,045% | 0,070% |
| Maker (limietorder in het boek) | 0,015% | 0,040% |

Op een positie van $1.000 die je met marktorders opent en sluit, is dat ongeveer $0,90 aan tradingkosten. Daarbovenop komen **fundingbetalingen** tussen longs en shorts zolang een positie openstaat; die kunnen je geld kosten of opleveren, afhankelijk van de markt. Wie HYPE staket, krijgt een korting op de fees van 5% (vanaf 10 HYPE) tot 40%, en volgens de feepagina gelden referralkortingen voor de eerste $25 miljoen handelsvolume van een gebruiker. De eigen token van Hyperliquid staat nu op {{price:hype}}.

## Let op

- **De meeste traders met hefboom verliezen.** Toen Europese toezichthouders (ESMA) in 2018 vergelijkbare hefboomproducten voor particulieren beperkten, lieten cijfers van nationale toezichthouders zien dat 74–89% van de particuliere rekeningen geld verloor. Daarom werd de hefboom op crypto-CFD's ook beperkt tot 2x.
- **Geen depositogarantie en geen helpdesk die fouten terugdraait.** Een verkeerd netwerk of een phishingsite kan betekenen dat je geld weg is. Typ het adres zelf of gebruik een opgeslagen bladwijzer.
- **Nep-sites voor een „Hyperliquid-airdrop” of „claim”** komen veel voor. De echte app vraagt nooit om je herstelzin.
- **Walvissen kopiëren is geen strategie.** Ze kunnen elders andere posities hebben, en hun liquidatie is niet iets wat jij overleeft.

## Wat dit betekent als je regelmatig koopt

Hefboom en periodiek kopen trekken in tegengestelde richtingen. Elke maand een vast bedrag kopen werkt omdat je niets hoeft te timen; een trade met hefboom mislukt als je een paar uur ongelijk hebt. Ter vergelijking: wie 5 jaar lang $10 per dag in Bitcoin stak, legde {{dcainv:5}} in en heeft vandaag {{dca:btc:5}} ({{dcaroi:btc:5}}), zonder enige liquidatieprijs — al is Bitcoin in het verleden meer dan 70% gedaald vanaf een top. Probeer je Hyperliquid, houd het dan bij een klein deel dat je volledig kunt missen, en test je plan in de [Bitcoin-calculator]({lang}/btc/#calc). Andere platforms en hun welkomstaanbiedingen staan op onze [bonuspagina]({lang}/bonuses/).

## Veelgestelde vragen

**Heb ik een ID (KYC) nodig om op Hyperliquid te handelen?** Nee. Je koppelt een wallet of logt in met e-mail; er is geen identiteitscontrole. Dat betekent ook dat niemand een verloren wallet voor je kan herstellen.

**Wat is de minimale storting?** 5 USDC. Met een wallet ben je kleinere stortingen kwijt; bij e-mailaccounts worden stortingen tussen 1 en 5 USDC teruggestort.

**Welke hefboom moet een beginner gebruiken?** Hyperliquid laat je elk heel getal kiezen tot het maximum van elke munt. Begin met 1x–3x en geïsoleerde marge; 1x op een perpetual is bijna hetzelfde als de munt aanhouden, min funding.

**Is Hyperliquid beschikbaar in Nederland?** De voorwaarden sluiten de VS, Ontario en gebieden onder sancties uit; Nederland staat niet op die lijst. Controleer wel de Nederlandse regels voor cryptoderivaten en de waarschuwingen van de AFM.

## Bronnen

- [Hyperliquid Docs: zo begin je met handelen](https://hyperliquid.gitbook.io/hyperliquid-docs/onboarding/how-to-start-trading) (gecontroleerd 2-12-2026)
- [Hyperliquid Docs: fees](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees) (gecontroleerd 2-12-2026)
- [Hyperliquid Docs: liquidaties](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations) en [marge](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/margining)
- [Datawallet: landen die Hyperliquid ondersteunt en uitsluit](https://www.datawallet.com/crypto/hyperliquid-supported-and-restricted-countries) (samenvatting van de voorwaarden van 15 juni 2026)
- [ESMA: beperkingen op CFD's voor particulieren, 27 maart 2018](https://www.esma.europa.eu/node/84933)

Zet WhatIfStack in je bladwijzers om de walvissen live te volgen, en word lid van [ons Telegram-kanaal](https://t.me/WhatIfStack).

*Geen beleggingsadvies. Handelen met hefboom kan je volledige inleg snel kosten; in het verleden behaalde resultaten bieden geen garantie voor de toekomst. De link naar Hyperliquid is een partnerlink en verandert je kosten niet.*
