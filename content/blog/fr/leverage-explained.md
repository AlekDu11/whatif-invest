---
title: "L'effet de levier en trading : ce que c'est et pourquoi la plupart perdent avec"
description: Le levier, c'est trader avec de l'argent emprunté — à 10x, un mouvement de 5 % pèse 50 % de votre mise. Fonctionnement, exemple, chiffres officiels, 3 erreurs.
date: 2026-12-06T13:45:00Z
category: learn
track: trading
step: 10
assets: btc, eth, spy
stat: 74–89%
stat_label: des comptes CFD de particuliers ont perdu de l'argent dans les données examinées par l'ESMA avant qu'elle limite le levier en 2018
---
**Qu'est-ce que l'effet de levier ?** Le levier, c'est trader avec de l'**argent emprunté** en plus du vôtre. Avec un levier de 10x, 100 $ de votre argent contrôlent une position de 1 000 $. Chaque mouvement de prix frappe alors **votre** argent 10 fois plus fort — dans les gains comme dans les pertes. Si la perte avale votre dépôt, la plateforme ferme automatiquement le trade (une **liquidation**) et l'argent est perdu.

> **L'essentiel**
> - Le levier multiplie le résultat, pas votre talent : à 10x, un mouvement de 5 % contre vous coûte 50 % de votre argent, et un mouvement d'environ 10 % peut tout effacer.
> - Les régulateurs ont constaté que la plupart des traders particuliers qui utilisent des produits à effet de levier perdent de l'argent ; c'est pour cela que l'Europe a plafonné le levier des particuliers à 2:1 sur les CFD crypto.
> - Les frais et le funding sont calculés sur **toute** la position, pas sur votre propre argent — ils augmentent donc eux aussi avec le levier.

## L'idée en une minute

Votre propre argent dans un trade à levier s'appelle la **marge** (un dépôt qui garantit le prêt). La plateforme ou le courtier prête le reste. « 10x » ou « 10:1 » signifie que la position vaut 10 fois votre marge.

- Position **+10 %** à 10x → votre marge **+100 %**.
- Position **−10 %** à 10x → votre marge **−100 %** — liquidation, en général même un peu avant, car la plateforme garde une petite marge de sécurité.

Le levier existe sous plusieurs noms : le **trading sur marge** (emprunter à un courtier pour acheter plus d'actions), les **contrats à terme et contrats perpétuels** sur les plateformes crypto, et les **CFD** (contrats sur la différence — des paris sur un prix, vendus par des courtiers). Aux États-Unis, un courtier peut en général vous prêter au maximum 50 % d'un achat d'actions (donc environ 2x), et il peut vendre vos actions sans vous demander si votre compte descend trop bas, selon le site de la SEC pour les investisseurs. Les plateformes crypto proposent souvent 50x, 100x ou plus.

En 2018, le régulateur européen ESMA a limité le levier des clients particuliers sur les CFD : **30:1** pour les grandes paires de devises, **20:1** pour l'or et les grands indices, **5:1** pour les actions individuelles et **2:1** pour les cryptomonnaies, avec en plus une clôture automatique quand votre marge tombe à la moitié du montant requis et une protection contre une perte supérieure à votre dépôt.

## Étape par étape : avant d'utiliser le moindre levier

1. **Étape 1 — Trouvez le réglage du levier.** Sur un écran de contrats à terme, c'est en général un bouton comme « 10x » ou « Cross 20x » à côté du formulaire d'ordre. Baissez-le à **1x–2x** avant tout le reste ; beaucoup d'applis démarrent avec un réglage élevé par défaut.
2. **Étape 2 — Choisissez la marge « isolée ».** Isolée signifie que seul l'argent de ce trade peut être perdu ; « cross » peut utiliser tout le solde de votre compte pour maintenir ouvert un trade perdant.
3. **Étape 3 — Lisez le prix de liquidation.** Le formulaire d'ordre affiche « Liq. price » avant que vous confirmiez. Demandez-vous : à quelle distance est-il du prix actuel ? Si les variations quotidiennes normales peuvent l'atteindre, le trade est trop gros.
4. **Étape 4 — Dimensionnez à partir du stop, pas du levier.** Décidez où vous sortez (voir [stop-loss et take-profit]({lang}/blog/stop-loss-and-take-profit/)) et limitez la perte à ce stop à environ 1 % de votre compte ([la règle du 1 %]({lang}/blog/position-size-and-the-1-percent-rule/)).
5. **Étape 5 — Vérifiez les coûts.** Regardez les frais de trading et le taux de financement (funding rate : un paiement régulier entre traders acheteurs et vendeurs sur les contrats perpétuels). Ils sont prélevés sur la position entière.

## Un exemple chiffré

Vous avez **1 000 $** et le bitcoin cote 100 000 $ (chiffre rond pour le calcul).

| | Sans levier | Levier 10x |
|---|---|---|
| Taille de la position | 1 000 $ | 10 000 $ |
| Bitcoin **+5 %** | +50 $ (+5 %) | +500 $ (+50 %) |
| Bitcoin **−5 %** | −50 $ (−5 %) | −500 $ (−50 %) |
| Bitcoin **−10 %** | −100 $ (−10 %) | environ −1 000 $ — **liquidé** |
| Frais de 0,05 % à l'ouverture + 0,05 % à la clôture | 1 $ | 10 $ |

Sans levier, une baisse de 10 % est une mauvaise journée et vous pouvez attendre. À 10x, la même baisse met fin au trade — même si le prix remonte complètement le lendemain matin.

Quelle est la taille des vrais mouvements ? Le bitcoin en ce moment : {{price:btc}}, {{fromath:btc}} par rapport à son record. Des variations quotidiennes de 5–10 % se sont produites de nombreuses fois dans son histoire.

Que font les plus gros traders avec le levier en ce moment ? Positions acheteuses et vendeuses des baleines sur le BTC, en direct : [suivi des baleines Hyperliquid]({lang}/trading/hyperliquid/)

{{whales:BTC}}

> **⚠️ Attention**
> - **La pub « 100x ».** Un levier maximal élevé est un chiffre marketing. À 100x, un mouvement de 1 % contre vous peut liquider la position.
> - **Remettre de l'argent pour sauver un trade perdant.** Recharger la marge pour éviter la liquidation ne fait souvent qu'agrandir la perte finale.
> - **Copier les « signaux » et les gourous du levier.** Les captures d'écran de trades à +500 % cachent les comptes liquidés. Personne ne peut vous promettre un gain.

## Ce que ça veut dire si vous achetez régulièrement

Si vous achetez un peu chaque mois et gardez — par exemple du [bitcoin]({lang}/btc/) ou un [fonds S&P 500]({lang}/spy/) — vous n'avez pas du tout besoin de levier. Sans levier, vous ne pouvez pas être liquidé : un krach fait mal, mais vous possédez toujours ce que vous avez acheté et pouvez attendre. Le levier transforme un plan de long terme en course contre la montre. Si vous voulez apprendre le trading, commencez avec une petite enveloppe à part et un levier de 1x.

La suite sur WhatIfStack : voyez comment les positions à levier des gros traders s'ouvrent et se ferment sur le [suivi des baleines Hyperliquid]({lang}/trading/hyperliquid/), lisez le [hub Trading]({lang}/trading/), comparez les [plateformes d'échange]({lang}/exchanges/), suivez votre argent dans [votre portefeuille]({lang}/me/) et retrouvez toutes les leçons sur la [page Apprendre]({lang}/learn/).

## Sources

- [ESMA : l'ESMA décide d'interdire les options binaires et de restreindre les CFD pour protéger les investisseurs particuliers (mars 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [ESMA : l'ESMA adopte les mesures définitives d'intervention sur les CFD et les options binaires (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options)
- [Investor.gov (SEC) : bulletin pour investisseurs — comprendre les comptes sur marge](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-understanding-margin-accounts)
- [FINRA : comptes sur marge — points clés](https://www.finra.org/rules-guidance/key-topics/margin-accounts)

*Ceci n'est pas un conseil en investissement.*
