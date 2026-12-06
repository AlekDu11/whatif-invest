---
title: Ethereum est-il sûr ? La Fondation juge BN254 non sûr, alerte sur Tornado Cash
description: Ethereum est-il sûr ? Le 6 décembre, l'Ethereum Foundation a jugé la courbe BN254 non sûre et appelé les utilisateurs de Tornado Cash à retirer leurs fonds.
date: 2026-12-06 18:30
tags: ethereum, hacks, defi
assets: eth, torn
---
Ethereum lui-même est sûr, affirme l'Ethereum Foundation — mais une brique de cryptographie utilisée par de nombreuses applications bâties dessus ne l'est plus. Dimanche 6 décembre, les chercheurs de la Fondation Justin Drake et Antonio Sanso ont déclaré que la courbe elliptique BN254 « doit désormais être considérée comme non sûre », même face à des ordinateurs ordinaires, et ont demandé aux utilisateurs de Tornado Cash de retirer calmement leurs dépôts dans les semaines qui viennent.

## Ce qui s'est passé

- **14h12 UTC.** La Fondation a publié une alerte de sécurité : BN254 (aussi appelée alt_bn128), qui sert à vérifier les preuves à divulgation nulle de connaissance, n'est plus fiable. Aucune attaque ni aucun vol de fonds n'a été signalé.
- **Qui est concerné.** Tornado Cash, dont les contrats ne peuvent pas être modifiés, ainsi que les applications de confidentialité RAILGUN (environ 100 millions de dollars) et Privacy Pools. Les rollups et les bridges qui utilisent des preuves BN254 doivent revérifier leurs garde-fous ; selon Drake, aucun de ceux qu'il a examinés ne reposait uniquement sur BN254.
- **Qui ne l'est pas.** La chaîne principale d'Ethereum, l'ETH et les tokens dans des portefeuilles ordinaires, ainsi que la plupart des applications — aucune action nécessaire.
- **Les fonds bougent.** Les quatre pools ETH de Tornado Cash détenaient environ 306 500 ETH (près de 444 millions de dollars) vers 17h00 UTC ; environ 5 150 ETH ont quitté les deux plus gros pools au cours des trois premières heures, selon The Block.

## Mon ETH est-il en sécurité — et pourquoi maintenant ?

Si vous détenez de l'ETH sur une plateforme d'échange ou dans un portefeuille classique, rien ne change pour vous, selon la Fondation. Le risque se situe dans les applications où une seule preuve falsifiée pourrait permettre à un attaquant de retirer de l'argent qui ne lui appartient pas. L'alerte est tombée un jour après que OpenAI et Anthropic ont indiqué que des modèles d'IA non publiés avaient trouvé des faiblesses anciennes dans certains chiffrements ; on ne sait pas qui a découvert la faille de BN254, mais Drake s'attend à ce que des modèles d'IA publics arrivent aux mêmes résultats d'ici quelques mois. Attendez-vous à de faux sites « Tornado Cash » et à de faux « services de récupération » — ne partagez jamais votre note de dépôt.

L'ether a rebondi dimanche avec le reste du marché : environ 1 450 dollars à 17h00 UTC, soit près de 10 % de plus que la veille. Il s'échange actuellement à {{price:eth}} ({{chg1y:eth}} sur 12 mois), très loin de son record de {{ath:eth}} ({{athd:eth}}) — voyez la [page « distance à l'ATH »]({lang}/ath/). Contexte : [pourquoi le bitcoin s'effondre]({lang}/news/why-is-bitcoin-crashing-today-quantum-december-2026/).

{{whales:ETH}}

Que font les plus gros traders ? Positions longues et courtes des baleines sur l'ETH, en direct : [tracker de baleines Hyperliquid]({lang}/trading/hyperliquid/).

## Ce que cela signifie si vous achetez régulièrement

10 $ par jour en ether sur les 5 dernières années — {{dcainv:5}} au total — valent aujourd'hui {{dca:eth:5}} ({{dcaroi:eth:5}}) ; le même plan en bitcoin : {{dca:btc:5}} ({{dcaroi:btc:5}}). C'est du passé, pas une prévision : comparez dans le [calculateur DCA]({lang}/compare/).

## Sources

- [Ethereum Foundation Blog — A security warning about the BN254 curve](https://blog.ethereum.org/2026/12/06/bn254-security-warning)
- [The Block — Ethereum Foundation says widely used cryptography is weak, urges Tornado Cash users to withdraw funds](https://www.theblock.co/news/ecosystems/2026-12-06-ethereum-foundation-says-widely-used-cryptography-is-weak-urges-tornado-cash-users-to-withdraw-funds-450811)
- [crypto.news — Ethereum Foundation declares BN254 insecure](https://crypto.news/ethereum-foundation-bn254-security-warning-tornado/)

*Ceci n'est pas un conseil en investissement.*
