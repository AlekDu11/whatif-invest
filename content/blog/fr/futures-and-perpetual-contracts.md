---
title: "Contrats à terme et contrats perpétuels expliqués simplement"
description: Un contrat à terme porte sur un prix, pas sur la crypto. Les perpétuels n'expirent jamais et ont un taux de funding. Fonctionnement, exemple et 3 erreurs.
date: 2026-12-06T13:55:00Z
category: learn
track: trading
step: 11
assets: btc, eth, hype
stat: 6 400 milliards $
stat_label: de volume mensuel des contrats perpétuels crypto en mai 2025, contre 35 milliards $ en janvier 2018 (CoinDesk Data via FIA)
---
**Que sont les contrats à terme et les perpétuels ?** Un **contrat à terme** (future) est un accord pour acheter ou vendre quelque chose à un prix fixé, à une date future fixée. Vous échangez le **contrat**, pas l'actif lui-même. Un **contrat perpétuel** (« perp ») est un contrat à terme à la mode crypto **sans date d'échéance** : vous pouvez le garder aussi longtemps que vous voulez, et un petit paiement régulier appelé **taux de funding** maintient son prix près du prix réel (spot).

> **L'essentiel**
> - Avec les contrats à terme et les perps, vous ne possédez jamais la crypto ni le baril de pétrole — vous gagnez ou perdez seulement de l'argent sur la variation du prix.
> - Les deux se tradent presque toujours avec un [effet de levier]({lang}/blog/leverage-explained/) : un petit mouvement peut effacer votre argent (liquidation).
> - Les perps font payer ou rapportent du funding toutes les quelques heures ; du côté le plus encombré, ce coût grimpe vite.

## Les contrats à terme en une minute

Les contrats à terme ont été inventés pour les agriculteurs et les usines. Au printemps, un agriculteur s'engage à vendre son blé en septembre au prix d'aujourd'hui ; une boulangerie s'engage à l'acheter. Les deux éliminent l'incertitude. Aujourd'hui, les traders utilisent aussi les contrats à terme pour parier sur le prix du pétrole, de l'or, des indices boursiers et du bitcoin.

- Un contrat à terme a une **date d'échéance** (par exemple la fin d'un mois ou d'un trimestre). Ce jour-là, le contrat est réglé, généralement en espèces.
- Pour garder une position après l'échéance, il faut la **« rouler »** : fermer l'ancien contrat et ouvrir le suivant — avec des frais à chaque fois.
- Vous ne déposez qu'une **marge** (un dépôt de garantie), pas la valeur totale. C'est de là que vient l'effet de levier.

## Les perpétuels en une minute

Les contrats perpétuels ont été lancés pour la première fois en 2016 par la plateforme crypto BitMEX. Le régulateur américain des produits dérivés, la CFTC, les décrit comme la forme dominante de trading de dérivés crypto dans le monde.

- **Pas d'échéance.** Vous gardez la position jusqu'à ce que vous la fermiez — ou jusqu'à ce que vous soyez liquidé.
- **Taux de funding.** Toutes les quelques heures, les traders d'un camp paient ceux de l'autre. Si le perp cote **au-dessus** du prix spot (trop d'acheteurs, les « longs »), les longs paient les shorts. S'il cote **en dessous**, les shorts paient les longs. Cela ramène le prix vers le spot.
- **À quelle fréquence.** Les plateformes offshore versent souvent le funding toutes les 8 heures ; Hyperliquid toutes les heures. Le funding est calculé sur **toute la position**, pas seulement sur votre marge.
- **24 h/24, 7 j/7.** Les perps se tradent en continu, y compris le week-end, quand la liquidité peut être faible.

## Étape par étape : lire un écran de perp avant d'appuyer sur quoi que ce soit

1. **Étape 1 — Trouvez le nom du contrat.** Quelque chose comme « BTC-USDT Perpetual » ou « BTC-PERP ». « Perpetual » signifie sans échéance ; une date (par ex. « BTC 0327 ») indique un contrat à terme daté.
2. **Étape 2 — Comparez deux prix.** Le « prix de marque » (mark price, utilisé pour les liquidations) et l'« indice » ou le « spot ». Un grand écart veut dire que le marché penche fortement d'un côté.
3. **Étape 3 — Lisez la ligne du funding.** Par exemple « Funding 0,01 % / 8h, prochain dans 02:14 ». Positif = les longs paient. Multipliez par la taille de la position pour voir votre coût.
4. **Étape 4 — Réglez le levier et le mode de marge.** Baissez le levier à 1x–2x et choisissez « isolée », pour que seul l'argent de ce trade soit en jeu.
5. **Étape 5 — Vérifiez le prix de liquidation** affiché dans le formulaire d'ordre et votre sortie (voir [stop-loss et take-profit]({lang}/blog/stop-loss-and-take-profit/)). Dimensionnez le trade avec [la règle du 1 %]({lang}/blog/position-size-and-the-1-percent-rule/).

## Un exemple chiffré

Vous ouvrez un **long** sur le perpétuel BTC d'une valeur de **5 000 $** avec **1 000 $** de marge (5x). Le funding est de **+0,01 % toutes les 8 heures** (chiffres ronds pour le calcul).

| | Montant |
|---|---|
| Funding par paiement : 5 000 $ × 0,01 % | 0,50 $ |
| Par jour (3 paiements) | 1,50 $ |
| Sur 30 jours | environ 45 $ = **4,5 % de votre marge de 1 000 $** |
| Frais de trading, 0,05 % à l'ouverture + 0,05 % à la clôture | 5 $ |
| Bitcoin −10 % | −500 $ = **−50 % de votre marge** |
| Bitcoin environ −20 % | marge perdue — **liquidé** |

Remarquez : même si le prix ne bouge pas pendant un mois, vous perdez environ 5 % rien qu'en funding et en frais. Quand le marché s'emballe, le funding peut être plusieurs fois plus élevé.

Le bitcoin en ce moment : {{price:btc}}, {{fromath:btc}} par rapport à son record. Que font les plus gros traders sur les perps ? Les positions longues et courtes des baleines sur BTC, en direct : [suivi des baleines Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Attention**
> - **Oublier le funding.** Garder un perp pendant des semaines peut coûter plus cher que les frais de trading. C'est un loyer que vous payez toutes les quelques heures.
> - **Un levier élevé par défaut.** Beaucoup d'applis ouvrent l'écran des contrats à terme à 10x–20x. Baissez-le avant le premier ordre.
> - **« Un perp, c'est comme acheter la crypto ».** Non : vous ne possédez rien, vous pouvez être liquidé sur un pic de quelques minutes et vous ne pouvez pas retirer la crypto vers [votre propre wallet]({lang}/blog/how-to-withdraw-crypto-to-your-own-wallet/).

## Ce que ça veut dire si vous achetez régulièrement

Si vous achetez un peu chaque mois et gardez — par exemple du [bitcoin]({lang}/btc/) sur le marché spot — vous n'avez besoin ni de contrats à terme ni de perps. L'achat au comptant n'a ni funding, ni échéance, ni liquidation. Les régulateurs répètent que la plupart des traders particuliers qui utilisent des produits à effet de levier perdent de l'argent ; si vous voulez apprendre, utilisez une petite enveloppe à part et un levier de 1x.

La suite sur WhatIfStack : voyez comment les gros traders ouvrent et ferment leurs positions sur perps sur le [suivi des baleines Hyperliquid]({lang}/trading/hyperliquid/), lisez le [hub Trading]({lang}/trading/), comparez les [plateformes d'échange]({lang}/exchanges/), suivez votre argent dans [votre portefeuille]({lang}/me/) et retrouvez toutes les leçons sur la [page Apprendre]({lang}/learn/).

## Sources

- [CFTC : Crypto asset perpetual contracts — one-pager (Office of Customer Education and Outreach)](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [FIA MarketVoice : Explainer — perpetual futures contracts (24 septembre 2025)](https://www.fia.org/marketvoice/articles/explainer-perpetual-futures-contracts)
- [Documentation Hyperliquid : Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [ESMA : l'ESMA adopte les mesures définitives d'intervention sur les CFD et les options binaires (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Ceci n'est pas un conseil en investissement.*
