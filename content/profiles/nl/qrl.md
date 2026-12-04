---
title: Quantum Resistant Ledger (QRL) eenvoudig uitgelegd: hash-gebaseerde handtekeningen sinds 2018, maximaal 105 miljoen munten
description: QRL in gewone taal: hoe de quantumveilige handtekeningen werken, waar de munt voor dient, QRL 2.0 met proof of stake, het verhaal, rivalen en risico's.
date: 2026-12-04
kind: analysis
---
**Quantum Resistant Ledger (QRL)** is een blockchain die vanaf de eerste dag is gebouwd om aanvallen van toekomstige quantumcomputers te weerstaan. Het hoofdnetwerk ging in juni 2018 live, jaren voordat "post-quantum" een modewoord werd, en de totale marktwaarde van de munt is vandaag {{mcap:qrl}} ({{rank:qrl}} onder de cryptomunten). Mensen volgen QRL als een gok dat quantumcomputers ooit de cryptografie zullen kraken die bitcoin en de meeste andere munten beschermt.

> **Belangrijkste punten**
> - QRL ondertekent elke transactie met XMSS, een hash-gebaseerd schema dat door de IETF is gestandaardiseerd (RFC 8391), in plaats van de elliptische-curvehandtekeningen die bitcoin en Ethereum gebruiken.
> - Er komen nooit meer dan 105 miljoen QRL; nieuwe munten komen langzaam vrij, verspreid over zo'n twee eeuwen.
> - QRL 2.0 ("Project Zond") brengt het netwerk naar proof of stake met smart contracts; het tweede testnet ging begin 2026 live en het mainnet wacht op beveiligingsaudits.
> - De recordkoers is {{ath:qrl}} ({{athd:qrl}}); vandaag staat de koers {{fromath:qrl}} daarvan af — een kleine munt die heftig beweegt op quantumnieuws.

## Hoe het werkt

De meeste blockchains bewijzen dat je munten bezit met elliptische-curvehandtekeningen. Een voldoende grote quantumcomputer met het algoritme van Shor zou in theorie uit een publieke sleutel de privésleutel kunnen afleiden en de munten stelen. QRL omzeilt dat met XMSS, een handtekening die uitsluitend op hashfuncties is gebouwd, en van hashfuncties is niet bekend dat quantumcomputers ze kunnen kraken. De keerzijde: elk XMSS-adres kan maar een beperkt aantal transacties ondertekenen en de handtekeningen zijn veel groter. Het huidige QRL-netwerk (versie 1) wordt beveiligd met proof of work die met gewone computerprocessors te minen is. QRL 2.0 vervangt dat door proof of stake, ondertekent blokken met ML-DSA-87 (het door NIST gestandaardiseerde algoritme dat eerder Dilithium heette) en voegt een virtuele machine toe die is afgesplitst van die van Ethereum, zodat ontwikkelaars smart contracts kunnen draaien met vertrouwde tools.

## Waar de munt voor dient

Met QRL betaal je transactiekosten, het beloont de miners die het netwerk vandaag beveiligen en na QRL 2.0 wordt het door validators gestaket. De waarde rust op één idee: als de quantumdreiging echt wordt, kan een keten die al quantumveilig is geld en apps aantrekken die oudere ketens verlaten. Dat idee kreeg steun van buitenaf toen onderzoekers van Google QRL in maart 2026 in een paper noemden als een blockchain die al post-quantumveilig is.

## De cijfers nu

- Koers nu: {{price:qrl}}
- Recordkoers: {{ath:qrl}} ({{athd:qrl}}), {{fromath:qrl}} daarvan af
- Marktwaarde: {{mcap:qrl}} ({{rank:qrl}} onder de cryptomunten)
- Koersverandering over 12 maanden: {{chg1y:qrl}}
- $10 per dag gedurende 3 jaar: {{dca:qrl:3}} bij {{dcainv:3}} ingelegd ({{dcaroi:qrl:3}})

## Het verhaal tot nu toe

QRL werd opgericht door Peter Waterland en verkocht zijn eerste tokens in een crowdsale in 2017. Tijdens de cryptohype van januari 2018 bereikte de token bijna $4, nog voordat het eigen netwerk bestond; het mainnet ging in juni 2018 live. Daarna zakte de belangstelling weg en verloor de koers meer dan 95%, met een dieptepunt rond $0,04 in december 2023. Het werk aan QRL 2.0 ging door: een publiek devnet in 2022, een bètatestnet in 2024, Testnet V1 begin 2025 en Testnet V2 begin 2026, met audits door externe partijen die datzelfde jaar begonnen. Op 3 december 2026, nadat Amerikaanse overheidsinstanties hadden aangedrongen op een snellere overstap naar quantumbestendige versleuteling, steeg QRL op één dag bijna 40%.

## Alternatieven

Meerdere projecten strijden om hetzelfde "quantumveilige" verhaal. [Algorand]({lang}/algo/) gebruikt al post-quantum Falcon-handtekeningen voor zijn state proofs, en [Starknet]({lang}/strk/) kondigde in december 2026 een eigen quantumbestendige blockchain aan. De grootste ketens, [Bitcoin]({lang}/btc/) en [Ethereum]({lang}/eth/), onderzoeken hun eigen upgrades — als die slagen, telt de voorsprong van QRL minder zwaar.

## Belangrijkste risico's

- **Grote schommelingen:** door de kleine marktwaarde zijn bewegingen van 30–50% in een paar dagen normaal, vaak aangejaagd door nieuwskoppen.
- **Liquiditeit:** QRL wordt op weinig beurzen verhandeld, dus het kopen of verkopen van een groter bedrag kan de koers bewegen.
- **Uitvoering:** QRL 2.0 heeft nog geen datum voor het mainnet; vertragingen of bevindingen uit audits kunnen het vertrouwen schaden.
- **Concurrentie:** als bitcoin en Ethereum quantumveilige handtekeningen toevoegen, verzwakt de belangrijkste reden om QRL te bezitten.
- **Klein team en kleine community:** de ontwikkeling hangt af van een beperkte groep mensen en middelen.

## Wat het betekent als je regelmatig koopt

QRL is een smalle gok met hoog risico op één technologisch thema. Regelmatig een vast bedrag kopen spreidt je instapkoers over de tijd, maar beschermt je niet als het project mislukt of het thema uitdooft. Wie er toch in wil, houdt zulke munten vaak bij een heel klein deel van een cryptoportefeuille. Resultaten uit het verleden bieden geen garantie voor de toekomst.

*Geen beleggingsadvies.*

## Bronnen

- [The Quantum Resistant Ledger — officiële site en QRL 2.0 (theqrl.org)](https://www.theqrl.org/2/)
- [Celebrating 8 years of QRL — roadmap en status van de audits (theqrl.org, juni 2026)](https://www.theqrl.org/blog/celebrating-8-years/)
- [RFC 8391: XMSS — eXtended Merkle Signature Scheme (IETF)](https://www.rfc-editor.org/rfc/rfc8391)
- [Koers en geschiedenis van Quantum Resistant Ledger (CoinGecko)](https://www.coingecko.com/en/coins/quantum-resistant-ledger)
