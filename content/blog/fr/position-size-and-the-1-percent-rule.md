---
title: "Taille de position et règle des 1 % : combien risquer par trade"
description: La règle des 1 % : si un trade tourne mal, vous perdez au plus 1 % de votre compte. Calculer la taille de position en 5 étapes, un exemple et 3 erreurs.
date: 2026-12-05T03:50:00Z
category: learn
track: trading
step: 8
assets: btc, spy
stat: −9.6%
stat_label: compte après 10 trades perdants d'affilée en risquant 1 % chacun — à 10 % par trade, ce serait −65 %
---
**Combien risquer par trade ?** Beaucoup de guides de trading appliquent la **règle des 1 %** : si le trade tourne mal et que votre stop-loss est touché, vous ne perdez pas plus de 1 % de tout votre compte de trading. La **taille de position** (combien vous achetez) se calcule à partir de cette limite — pas selon votre degré de certitude.

> **L'essentiel**
> - **Risque ≠ taille de position.** Le risque, c'est ce que vous perdez si le stop-loss est touché ; la position peut être bien plus grande que 1 % du compte.
> - **Formule :** taille de position = (compte × 1 %) ÷ (prix d'entrée − prix du stop).
> - Un petit risque par trade permet de survivre à une mauvaise série : 10 pertes d'affilée à 1 % coûtent environ 9,6 % du compte ; à 10 %, environ 65 %.

D'abord, soyons honnêtes : la plupart des gens qui font du trading perdent de l'argent. Le régulateur européen ESMA a constaté que 74 à 89 % des comptes CFD de particuliers (des paris à effet de levier sur les prix) perdaient de l'argent. La règle des 1 % ne vous rend pas rentable — elle empêche seulement une mauvaise idée de vider votre compte.

## L'idée en une minute

Un **stop-loss** (un ordre qui vend automatiquement si le prix tombe au niveau que vous avez choisi) fixe l'endroit où vous admettez vous être trompé. La **distance** entre votre prix d'achat et le stop indique combien vous perdez par jeton ou par action. Divisez la somme que vous acceptez de perdre par cette distance : vous obtenez le nombre de jetons ou d'actions à acheter.

Stop large → position plus petite. Stop serré → position plus grande. La somme en jeu reste la même.

## Étape par étape : calculer votre taille de position

1. **Étape 1 — Notez la taille de votre compte de trading.** Seulement l'argent réservé au trading, pas votre épargne. Exemple : **2 000 $**.
2. **Étape 2 — Choisissez votre risque par trade.** 1 % est courant ; les débutants prennent souvent 0,5 %. 1 % de 2 000 $ = **20 $**. C'est le maximum que vous acceptez de perdre sur ce trade.
3. **Étape 3 — Placez le stop-loss avant d'acheter.** Là où votre idée est clairement invalidée, par exemple juste sous un [support]({lang}/blog/support-and-resistance/) visible sur le graphique — pas sur un chiffre rond au hasard.
4. **Étape 4 — Mesurez la distance** entre le prix d'entrée et le stop, par jeton ou par action.
5. **Étape 5 — Divisez :** somme risquée ÷ distance = nombre d'unités. Passez ensuite l'ordre **et le stop-loss en même temps**, et recalculez le 1 % dès que votre compte monte ou baisse.

## Un exemple chiffré

Vous avez 2 000 $ et voulez acheter une crypto à **50 $**. Votre stop est à **46 $**, sous un niveau où le prix a rebondi deux fois.

| | Montant |
|---|---|
| Risque par trade (1 % de 2 000 $) | 20 $ |
| Distance au stop (50 $ − 46 $) | 4 $ par jeton |
| Taille de position (20 $ ÷ 4 $) | **5 jetons** |
| Argent engagé (5 × 50 $) | 250 $ (12,5 % du compte) |

Si le prix tombe à 46 $, vous perdez 5 × 4 $ = 20 $ — exactement 1 % (plus de petits frais). Quelqu'un qui mettrait **les 2 000 $** dans le même trade avec le même stop perdrait 160 $, soit 8 %, sur une seule idée.

Maintenant, la série de pertes. Même de bons traders peuvent perdre 10 fois de suite :

| Risque par trade | Après 10 pertes d'affilée | Gain nécessaire juste pour revenir |
|---|---|---|
| 1 % | 0,99¹⁰ ≈ 90,4 % restants (−9,6 %) | environ +10,6 % |
| 10 % | 0,9¹⁰ ≈ 34,9 % restants (−65 %) | environ +187 % |

Tout l'intérêt de la règle est là : plus la perte est profonde, plus elle est dure à rattraper.

L'**effet de levier** (trader avec de l'argent emprunté) ne change pas le calcul du risque : avec un levier de 10×, la même position de 5 jetons ne demande que 25 $ de votre argent, mais si le stop est touché vous perdez toujours 20 $. Le danger : avec trop de levier, la plateforme peut fermer (liquider) votre position **avant** votre stop. Voyez ce que cela donne chez de vrais traders sur le [traqueur de baleines Hyperliquid]({lang}/trading/hyperliquid/).

> **⚠️ Attention**
> - **Dimensionner au feeling.** « J'en suis sûr, j'y vais fort » : c'est ainsi qu'un seul trade efface des mois de travail. La distance du stop décide de la taille, pas votre confiance.
> - **Éloigner le stop** quand le prix s'en approche. Votre 1 % devient discrètement 3 % ou 5 %. Fixez le stop avant d'acheter et n'y touchez plus.
> - **Croire que le stop s'exécute toujours à votre prix.** Le site pour investisseurs du régulateur américain prévient qu'un ordre stop devient un ordre au marché : en cas de chute rapide ou d'écart d'ouverture, vous pouvez être vendu bien sous votre stop. Gardez une marge.

## Ce que ça veut dire si vous achetez régulièrement

Si vous achetez simplement un peu chaque mois et gardez, par exemple un large [fonds S&P 500]({lang}/spy/) ou du [bitcoin]({lang}/btc/), vous investissez, vous ne tradez pas : pas de stop-loss, pas de formule de taille, et votre « contrôle du risque » consiste à n'acheter que ce que vous pouvez laisser de côté pendant des années. La règle des 1 % concerne la cagnotte séparée réservée aux trades de court terme. Gardez les deux séparées.

La suite sur WhatIfStack : voyez comment les gros traders dimensionnent et perdent leurs positions sur le [traqueur de baleines Hyperliquid]({lang}/trading/hyperliquid/), lisez la [rubrique Trading]({lang}/trading/), suivez vos positions dans [votre portefeuille]({lang}/me/) et retrouvez toutes les leçons sur la [page Apprendre]({lang}/learn/).

## Sources

- [ESMA : mesures d'intervention sur les CFD et les options binaires (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Investor.gov (SEC) : Investor bulletin — stop, stop-limit and trailing stop orders](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [FINRA : Frequent intraday trading — understanding the basics](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Ceci n'est pas un conseil en investissement.*
