---
title: Quantum Resistant Ledger (QRL) expliqué simplement : des signatures à base de hachage depuis 2018, 105 millions de jetons au maximum
description: Le QRL en clair : ses signatures résistantes au quantique, à quoi sert la monnaie, le passage à la preuve d'enjeu avec QRL 2.0, son histoire, rivaux et risques.
date: 2026-12-04
kind: analysis
---
Le **Quantum Resistant Ledger (QRL)** est une blockchain conçue dès le premier jour pour résister aux attaques des futurs ordinateurs quantiques. Son réseau principal a été lancé en juin 2018, des années avant que le « post-quantique » ne devienne à la mode, et la valeur de marché totale de sa monnaie atteint {{mcap:qrl}} aujourd'hui ({{rank:qrl}} parmi les cryptomonnaies). On le suit comme un pari sur le fait que les ordinateurs quantiques finiront par casser la cryptographie qui protège le bitcoin et la plupart des autres cryptomonnaies.

> **À retenir**
> - Le QRL signe chaque transaction avec XMSS, un schéma fondé sur des fonctions de hachage et normalisé par l'IETF (RFC 8391), au lieu des signatures sur courbes elliptiques qu'utilisent Bitcoin et Ethereum.
> - Il n'y aura jamais plus de 105 millions de QRL ; les nouveaux jetons sont émis lentement sur environ deux siècles.
> - QRL 2.0 (« Project Zond ») fait passer le réseau à la preuve d'enjeu avec des contrats intelligents ; son deuxième testnet a été lancé début 2026, et le réseau principal attend les audits de sécurité.
> - Son record est de {{ath:qrl}} ({{athd:qrl}}) ; aujourd'hui, le cours est à {{fromath:qrl}} de ce niveau — une petite cryptomonnaie qui réagit violemment aux nouvelles sur le quantique.

## Comment il fonctionne

La plupart des blockchains prouvent que vous possédez vos jetons grâce à des signatures sur courbes elliptiques. Un ordinateur quantique suffisamment puissant exécutant l'algorithme de Shor pourrait, en théorie, retrouver une clé privée à partir d'une clé publique et voler les fonds. Le QRL l'évite grâce à XMSS, une signature construite uniquement à partir de fonctions de hachage, que les ordinateurs quantiques ne savent pas casser à ce jour. La contrepartie : chaque adresse XMSS ne peut signer qu'un nombre limité de transactions, et les signatures sont beaucoup plus volumineuses. Le réseau QRL actuel (version 1) est sécurisé par une preuve de travail que l'on peut miner avec des processeurs d'ordinateur ordinaires. QRL 2.0 la remplace par la preuve d'enjeu, signe les blocs avec ML-DSA-87 (l'algorithme normalisé par le NIST, autrefois appelé Dilithium) et ajoute une machine virtuelle dérivée de celle d'Ethereum, pour que les développeurs puissent déployer des contrats intelligents avec des outils familiers.

## À quoi sert la monnaie

Le QRL sert à payer les frais de transaction, rémunère les mineurs qui sécurisent aujourd'hui le réseau et, après QRL 2.0, sera mis en staking par les validateurs. Sa valeur repose sur une idée : si la menace quantique devient réelle, une chaîne déjà protégée contre elle pourrait attirer l'argent et les applications qui quitteraient les chaînes plus anciennes. Cette idée a reçu un soutien extérieur lorsque des chercheurs de Google ont cité le QRL, dans un article de mars 2026, comme une blockchain déjà sécurisée face au post-quantique.

## Les chiffres actuels

- Cours actuel : {{price:qrl}}
- Record : {{ath:qrl}} ({{athd:qrl}}), {{fromath:qrl}} depuis
- Valeur de marché : {{mcap:qrl}} ({{rank:qrl}} parmi les cryptomonnaies)
- Variation du cours sur 12 mois: {{chg1y:qrl}}
- 10 $ par jour pendant 3 ans : {{dca:qrl:3}} pour {{dcainv:3}} investis ({{dcaroi:qrl:3}})

## Son histoire

Le QRL a été fondé par Peter Waterland et a vendu ses premiers jetons lors d'une vente participative (crowdsale) en 2017. Pendant l'euphorie crypto de janvier 2018, le jeton a atteint près de 4 $, avant même que son propre réseau n'existe ; le réseau principal a été lancé en juin 2018. L'intérêt est ensuite retombé et le cours a perdu plus de 95 %, touchant environ 0,04 $ en décembre 2023. Le travail sur QRL 2.0 s'est poursuivi : un devnet public en 2022, un testnet bêta en 2024, Testnet V1 début 2025 et Testnet V2 début 2026, avec des audits externes lancés la même année. Le 3 décembre 2026, après que des agences américaines ont appelé à accélérer le passage à un chiffrement résistant au quantique, le QRL a bondi de près de 40 % en une journée.

## Alternatives

Plusieurs projets se disputent le même récit « à l'épreuve du quantique ». [Algorand]({lang}/algo/) utilise déjà des signatures post-quantiques Falcon pour ses state proofs, et [Starknet]({lang}/strk/) a annoncé sa propre blockchain résistante au quantique en décembre 2026. Les plus grandes chaînes, [Bitcoin]({lang}/btc/) et [Ethereum]({lang}/eth/), étudient leurs propres mises à niveau : si elles aboutissent, l'avance du QRL comptera moins.

## Principaux risques

- **Fortes variations :** avec une petite valeur de marché, des mouvements de 30 à 50 % en quelques jours sont courants, souvent déclenchés par l'actualité.
- **Liquidité :** le QRL ne s'échange que sur peu de plateformes, donc acheter ou vendre un montant important peut faire bouger le cours.
- **Exécution :** QRL 2.0 n'a pas encore de date de lancement pour son réseau principal ; des retards ou des failles relevées par les audits pourraient entamer la confiance.
- **Concurrence :** si Bitcoin et Ethereum adoptent des signatures résistantes au quantique, la principale raison de détenir du QRL s'affaiblit.
- **Petite équipe et petite communauté :** le développement dépend d'un groupe restreint de personnes et de moyens limités.

## Ce que cela signifie si vous achetez régulièrement

Le QRL est un pari étroit et très risqué sur un seul thème technologique. Investir un montant fixe régulièrement lisse votre prix d'entrée dans le temps, mais ne vous protège pas si le projet échoue ou si le thème s'essouffle. Ceux qui veulent s'y exposer limitent souvent ce type de cryptomonnaie à une toute petite part de leur portefeuille crypto. Les performances passées ne garantissent pas les rendements futurs.

*Ceci n'est pas un conseil en investissement.*

## Sources

- [The Quantum Resistant Ledger — site officiel et QRL 2.0 (theqrl.org)](https://www.theqrl.org/2/)
- [Celebrating 8 years of QRL — feuille de route et état des audits (theqrl.org, juin 2026)](https://www.theqrl.org/blog/celebrating-8-years/)
- [RFC 8391: XMSS — eXtended Merkle Signature Scheme (IETF)](https://www.rfc-editor.org/rfc/rfc8391)
- [Cours et historique du Quantum Resistant Ledger (CoinGecko)](https://www.coingecko.com/en/coins/quantum-resistant-ledger)
