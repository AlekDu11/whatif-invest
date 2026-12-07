---
title: "Taux de funding : pourquoi vous payez ou êtes payé pour garder un perpétuel"
description: Le taux de funding est un petit paiement entre longs et shorts toutes les quelques heures. Fonctionnement, où le voir, un exemple et 3 erreurs coûteuses.
date: 2026-12-07T02:25:00Z
category: learn
track: trading
step: 12
assets: btc, eth, hype
stat: 10,95 %
stat_label: par an — ce que représente le taux de funding par défaut de Binance, 0,01 % toutes les 8 heures, s'il est payé à chaque échéance pendant 365 jours (règles de funding de Binance)
---
**Qu'est-ce que le taux de funding ?** C'est un petit paiement que les traders d'un [contrat perpétuel]({lang}/blog/futures-and-perpetual-contracts/) se versent entre eux toutes les quelques heures. Quand il est **positif**, ceux qui parient sur la hausse (**longs**) paient ceux qui parient sur la baisse (**shorts**) ; quand il est **négatif**, les shorts paient les longs. La plateforme s'en sert pour garder le prix du perp proche du prix réel (spot).

> **L'essentiel**
> - Le funding est calculé sur **toute la position**, pas sur votre dépôt — avec l'[effet de levier]({lang}/blog/leverage-explained/), il peut vite manger votre marge.
> - Vous le payez ou le recevez seulement si vous détenez la position au moment exact du funding.
> - Un taux de funding très élevé veut dire qu'un camp est surchargé — un avertissement, pas un signal pour trader.

## Pourquoi le funding existe

Un contrat à terme classique a une date de fin, donc son prix doit rejoindre le prix réel ce jour-là. Un perpétuel ne finit jamais, il lui faut donc un autre « aimant ». Cet aimant, c'est le funding :

- Trop d'acheteurs → le perp cote **au-dessus** du spot → le funding devient positif → les longs paient les shorts → garder un long coûte plus cher, et le prix est ramené vers le bas.
- Trop de vendeurs → le perp cote **en dessous** du spot → le funding devient négatif → les shorts paient les longs.

## Comment fonctionnent les chiffres

Sur les contrats à terme de Binance, le funding est payé par défaut toutes les **8 heures** (00:00, 08:00 et 16:00 UTC). Le taux a deux parties : une **part d'intérêt** fixe de 0,03 % par jour (0,01 % par 8 heures) et une **prime** — l'écart entre le prix du perp et le prix de l'indice. Quand le marché est calme, le taux reste souvent pile à 0,01 %. Binance peut réduire l'intervalle à 1 heure quand le taux atteint son plafond. Sur Hyperliquid, le funding est payé **toutes les heures**.

La formule dont vous avez vraiment besoin est simple :

**Paiement de funding = taille de la position × taux de funding**

La plateforme ne prend aucun frais sur le funding — l'argent passe d'un groupe de traders à l'autre.

## Étape par étape : vérifier le funding avant d'ouvrir un trade

1. **Étape 1 — Trouvez la ligne du funding** sur l'écran du perp, près du prix : par exemple « Funding / Countdown 0.0100% 03:12:45 ». Le compte à rebours indique le temps avant le prochain paiement.
2. **Étape 2 — Lisez le signe.** Plus = les longs paient. Moins = les shorts paient. Si vous prévoyez un long et que le funding est +, c'est vous qui payez.
3. **Étape 3 — Vérifiez l'intervalle.** 8 heures, 4 heures ou 1 heure ? Beaucoup d'applis l'indiquent dans « Détails du contrat ». 0,01 % par heure, c'est huit fois plus que 0,01 % par 8 heures.
4. **Étape 4 — Faites le calcul pour votre plan.** Taille de la position × taux × nombre de paiements pendant que vous gardez la position. Comparez le résultat à votre marge, pas à la position.
5. **Étape 5 — Regardez l'historique.** La plupart des plateformes montrent un graphique de l'historique du funding. Si le funding a bondi bien au-dessus de la normale, le marché est surchargé d'un côté, et des mouvements brusques contre ce côté (et des liquidations) sont plus probables.

## Un exemple chiffré

Vous ouvrez un **long** sur le perp BTC d'une valeur de **10 000 $** avec **1 000 $** de marge (10x). Chiffres ronds pour le calcul.

| Taux de funding (toutes les 8 heures) | Par paiement | Par jour (3 paiements) | 30 jours | Part de votre marge de 1 000 $ |
|---|---|---|---|---|
| +0,01 % (marché calme) | 1 $ | 3 $ | 90 $ | **9 %** |
| +0,05 % (marché euphorique) | 5 $ | 15 $ | 450 $ | **45 %** |
| −0,01 % (les shorts paient) | +1 $ pour vous | +3 $ | +90 $ | +9 % |

Même dans un marché calme, un long à 10x gardé un mois coûte environ 9 % de votre dépôt rien qu'en funding — avant les frais de trading et avant que le prix ne bouge. Sur un an, 0,01 % toutes les 8 heures fait 10,95 % de toute la position.

Le bitcoin en ce moment : {{price:btc}}. Que font les plus gros traders sur les perps ? Les positions longues et courtes des baleines sur BTC, en direct : [suivi des baleines Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Attention**
> - **Oublier le multiplicateur.** 0,01 % semble minuscule, mais c'est calculé sur toute la position. Avec un levier de 10x, c'est 0,1 % de votre argent à chaque paiement.
> - **« Farmer » le funding négatif à l'aveugle.** Encaisser le funding en short ne sert à rien si le prix bondit de 10 % contre vous. Le risque de prix est bien plus grand que le paiement.
> - **Prendre un funding élevé pour un signal de trading.** Il montre l'encombrement, pas la direction. Un marché surchargé peut le rester plus longtemps que votre marge ne tient. Dimensionnez chaque trade avec [la règle du 1 %]({lang}/blog/position-size-and-the-1-percent-rule/) et placez un [stop-loss]({lang}/blog/stop-loss-and-take-profit/).

La plupart des traders particuliers perdent de l'argent avec les produits à effet de levier — le régulateur européen ESMA a constaté que 74 à 89 % des comptes CFD de particuliers perdaient de l'argent lorsqu'il a restreint ces produits en 2018. Le funding est un coût de plus par-dessus.

## Ce que ça veut dire si vous achetez régulièrement

Si vous achetez une crypto sur le marché spot un peu chaque mois, vous ne payez jamais de funding : pas de contrat, pas d'échéance, pas de liquidation. Le funding n'est un coût que pour ceux qui tradent des perpétuels. Si vous voulez comprendre l'humeur du marché, le funding reste utile à regarder — juste comme information.

La suite sur WhatIfStack : voyez si les baleines sont plutôt longues ou courtes sur le [suivi des baleines Hyperliquid]({lang}/trading/hyperliquid/), lisez le [hub Trading]({lang}/trading/), comparez les [plateformes d'échange]({lang}/exchanges/), regardez le [Bitcoin]({lang}/btc/) et retrouvez toutes les leçons sur la [page Apprendre]({lang}/learn/).

## Sources

- [Binance : Introduction to Binance Futures funding rates](https://www.binance.com/en/support/faq/360033525031)
- [Documentation Hyperliquid : Funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
- [CFTC : Crypto asset perpetual contracts — one-pager](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [ESMA : l'ESMA adopte les mesures définitives d'intervention sur les CFD et les options binaires (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Ceci n'est pas un conseil en investissement.*
