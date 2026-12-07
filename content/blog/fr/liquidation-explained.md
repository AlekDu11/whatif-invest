---
title: "Liquidation : comment elle arrive et comment calculer votre prix de liquidation"
description: La liquidation, c'est quand la plateforme ferme votre trade à levier car votre marge est presque épuisée. Formule, exemple et 3 erreurs coûteuses.
date: 2026-12-07T14:20:00Z
category: learn
track: trading
step: 13
assets: btc, eth, hype
stat: 19 milliards $
stat_label: de positions crypto à effet de levier fermées de force les 10 et 11 octobre 2025, sur plus de 1,6 million de comptes — la plus grosse vague de liquidations jamais enregistrée (données CoinGlass via CoinGecko)
---
**Qu'est-ce qu'une liquidation ?** Quand vous tradez avec [effet de levier]({lang}/blog/leverage-explained/), la plateforme vous prête la plus grande partie de la position. Si le prix va contre vous et que votre propre argent (la **marge**) tombe à un petit minimum, la plateforme ferme votre position de force. Cette fermeture forcée, c'est une **liquidation** — et l'argent que vous aviez mis sur ce trade est en général perdu.

> **L'essentiel**
> - Votre prix de liquidation est fixé dès l'ouverture du trade — regardez-le avant d'appuyer sur « Acheter » ou « Vendre ».
> - Plus le levier est élevé, plus il est proche : à 10x, une baisse d'environ 9 % peut effacer un long.
> - Un [stop-loss]({lang}/blog/stop-loss-and-take-profit/) vous fait sortir plus tôt, à vos conditions ; la liquidation vous fait sortir au pire moment.

## Comment fonctionne la liquidation

Deux mots à connaître :

- **Marge initiale** — l'argent que vous mettez pour ouvrir le trade. À 10x, 1 000 $ ouvrent une position de 10 000 $.
- **Marge de maintien** — le petit minimum que la plateforme vous demande de garder tant que le trade est ouvert. Sur Hyperliquid, c'est la moitié de la marge initiale au levier maximum de la crypto : 1,25 % pour les cryptos à levier maximum de 40x. Sur Binance, c'est un taux qui augmente avec la taille de la position.

Quand les pertes font fondre votre marge jusqu'au niveau de maintien, la plateforme intervient. Elle utilise le **prix de marque** (un prix juste calculé à partir de plusieurs plateformes), pas le dernier échange, pour qu'un seul trade bizarre ne vous liquide pas. Binance prélève des frais de liquidation sur le montant liquidé ; Hyperliquid dit n'en prendre aucun.

## La formule (marge isolée)

Pour une position en marge **isolée** (seule la marge de ce trade est en jeu), le prix de liquidation est à peu près :

- **Long :** prix d'entrée × (1 − 1/levier) ÷ (1 − taux de marge de maintien)
- **Short :** prix d'entrée × (1 + 1/levier) ÷ (1 + taux de marge de maintien)

Les frais et les [paiements de funding]({lang}/blog/funding-rate-explained/) le rapprochent lentement du prix. En marge **croisée** (cross), la plateforme utilise tout le solde de votre compte comme réserve — le prix de liquidation est plus loin, mais vous pouvez perdre tout le compte, pas seulement la marge d'un trade.

## Étape par étape : trouver et protéger votre prix de liquidation

1. **Étape 1 — Choisissez la marge isolée** dans la fenêtre d'ordre (un bouton « Cross / Isolated » près du réglage du levier). En débutant, vous voulez limiter le risque de chaque trade.
2. **Étape 2 — Mettez un levier faible.** Commencez à 2–3x, pas au maximum que permet le curseur.
3. **Étape 3 — Lisez le « prix de liquidation estimé »** (« Est. liquidation price ») dans la fenêtre d'ordre avant de confirmer. Toutes les grandes plateformes l'affichent.
4. **Étape 4 — Comparez-le aux variations normales du prix.** Si la crypto bouge souvent de 5 % en une journée et que votre liquidation est à 4 %, le trade peut mourir un jour tout à fait ordinaire.
5. **Étape 5 — Placez un stop-loss bien avant.** Votre stop doit se déclencher longtemps avant la liquidation. Dimensionnez le trade avec [la règle du 1 %]({lang}/blog/position-size-and-the-1-percent-rule/).
6. **Étape 6 — Surveillez le ratio de marge** après l'ouverture. Binance conseille de le garder sous 80 % ; à 100 %, la liquidation commence. Ajouter de la marge éloigne le prix de liquidation ; renforcer un trade perdant le rapproche en général.

## Un exemple chiffré

Des chiffres ronds pour le calcul. Vous ouvrez un **long** sur le BTC à **100 000 $**, en marge isolée, marge de maintien **1,25 %** :

| Levier | Votre marge pour une position de 10 000 $ | Prix de liquidation | Baisse qui vous liquide |
|---|---|---|---|
| 2x | 5 000 $ | 50 633 $ | −49,4 % |
| 5x | 2 000 $ | 81 013 $ | −19,0 % |
| 10x | 1 000 $ | 91 139 $ | −8,9 % |
| 20x | 500 $ | 96 203 $ | −3,8 % |
| 40x | 250 $ | 98 734 $ | −1,3 % |

Maintenant, l'histoire réelle : le **10 octobre 2025**, le bitcoin est passé d'un plus haut de 122 574 $ à 104 782 $ le lendemain — environ 14,5 %. Sur ces deux jours, plus de **19 milliards de dollars** de positions à effet de levier ont été liquidés sur tout le marché, sur plus de 1,6 million de comptes (données CoinGlass rapportées par CoinGecko). Tous ceux qui étaient en long à 10x ou plus près du sommet ont été balayés, alors que le bitcoin restait au-dessus de 100 000 $.

Le bitcoin en ce moment : {{price:btc}}. Où sont les prix de liquidation des gros traders ? Les positions longues et courtes des baleines sur le BTC, en direct : [suivi des baleines Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Attention**
> - **Utiliser la marge croisée sans la comprendre.** Un seul mauvais trade peut vider tout le solde du compte, pas seulement la marge de ce trade.
> - **« Ajouter de la marge pour le sauver. »** Renflouer encore et encore un trade perdant transforme une petite perte en grosse perte. Décidez de votre sortie avant d'entrer.
> - **Un levier élevé dans un marché rapide.** Les cascades de liquidations (des ventes forcées qui déclenchent d'autres ventes forcées) font bouger le prix en quelques minutes — plus vite que vous ne pouvez réagir.

La plupart des particuliers perdent de l'argent avec les produits à effet de levier : quand le régulateur européen ESMA a restreint les CFD en 2018, il a constaté que 74 à 89 % des comptes CFD de particuliers perdaient de l'argent. Une grande partie de ces pertes passe par la liquidation.

## Ce que ça veut dire si vous achetez régulièrement

Si vous achetez des cryptos ou des ETF un peu à la fois, sans effet de levier, il n'y a **aucun prix de liquidation**. Une baisse de 30 % fait mal, mais personne ne peut vendre de force ce que vous possédez — vous pouvez attendre la reprise ou continuer à acheter. C'est la plus grande différence pratique entre investir et trader avec effet de levier.

La suite sur WhatIfStack : voyez quelles baleines sont proches de la liquidation sur le [suivi des baleines Hyperliquid]({lang}/trading/hyperliquid/), lisez le [hub Trading]({lang}/trading/), regardez le [Bitcoin]({lang}/btc/) et [Ethereum]({lang}/eth/), comparez les [plateformes d'échange]({lang}/exchanges/) et retrouvez toutes les leçons sur la [page Apprendre]({lang}/learn/).

## Sources

- [Documentation Hyperliquid : Liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- [Binance : protocoles de liquidation des Futures](https://www.binance.com/en-AE/support/faq/360033525271)
- [CoinGecko : le krach crypto du 10 octobre expliqué](https://www.coingecko.com/learn/october-10-crypto-crash-explained)
- [ESMA : mesures d'intervention sur les CFD et les options binaires (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)

*Ceci n'est pas un conseil en investissement.*
