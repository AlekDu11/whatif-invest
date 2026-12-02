---
title: "Le carnet d'ordres et le spread : comment les lire, étape par étape"
description: Ce que signifient les listes vertes et rouges d'un écran de trading, comment le spread et un carnet peu fourni vous coûtent de l'argent, avec un exemple.
date: 2026-12-02T15:25:00Z
category: learn
track: trading
step: 3
assets: btc, aapl
stat: 5%
stat_label: perdus d'un coup sur un aller-retour de 100 $ quand le spread d'une petite crypto est de 0,095 / 0,100
---
**Qu'est-ce qu'un carnet d'ordres ?** C'est la liste en direct de tous ceux qui attendent pour acheter (les offres d'achat, ou bids, en vert en général) et de tous ceux qui attendent pour vendre (les offres de vente, ou asks, en rouge) à chaque prix. Le **spread** est l'écart entre la meilleure offre d'achat et la meilleure offre de vente — un coût caché que vous payez à chaque achat ou vente au prix du marché.

> **Key takeaways**
> - Le meilleur ask est le prix le plus bas auquel vous pouvez acheter tout de suite ; le meilleur bid est le prix le plus haut auquel vous pouvez vendre tout de suite.
> - Le spread est un coût : minuscule sur une grande crypto ou une grande action, il peut atteindre 5 % ou plus sur une petite crypto.
> - Un gros ordre au marché « mange » plusieurs niveaux de prix du carnet, donc le prix moyen est moins bon que celui affiché (c'est le slippage, ou glissement).

## L'écran, simplement

Ouvrez n'importe quel écran de trading d'une plateforme ou d'un courtier, vous verrez deux colonnes de chiffres :

- **Asks (rouge, en haut) :** les prix et quantités des vendeurs. Le plus bas est le **meilleur ask**.
- **Bids (vert, en bas) :** les prix et quantités des acheteurs. Le plus haut est le **meilleur bid**.
- **La ligne du milieu :** le prix de la dernière transaction, que la plupart des applis présentent comme « le prix ».
- **La profondeur** (combien attend à chaque niveau) : des barres longues = beaucoup d'ordres, des barres courtes = peu. Beaucoup d'applis affichent aussi un **graphique de profondeur** — deux « collines » séparées par un creux : le spread.

Chaque **ordre à cours limité** (voir la leçon précédente sur les types d'ordres) attend dans ce carnet jusqu'à ce que quelqu'un l'accepte. Un **ordre au marché** prend les meilleurs ordres déjà en attente.

## Un exemple chiffré (chiffres d'illustration)

Imaginons que le carnet d'une crypto ressemble à ceci :

| Côté | Prix | Quantité |
|---|---|---|
| Ask | 100 050 $ | 0,5 |
| Ask | 100 010 $ | 0,2 |
| Ask (meilleur) | 100 000 $ | 0,1 |
| Bid (meilleur) | 99 990 $ | 0,3 |
| Bid | 99 950 $ | 0,6 |

- **Spread :** 100 000 $ − 99 990 $ = **10 $**, environ 0,01 %. C'est un marché profond et liquide.
- **Vous appuyez sur Achat au marché 0,5.** L'ordre prend 0,1 à 100 000 $ (10 000 $), 0,2 à 100 010 $ (20 002 $) et les 0,2 restants à 100 050 $ (20 010 $). Total **50 012 $**, prix moyen **100 024 $** — 24 $ de plus que le « prix » affiché, avant frais. C'est le **slippage**.
- **Avec une petite crypto :** meilleur bid 0,095 $, meilleur ask 0,100 $. Vous achetez pour 100 $ → 1 000 jetons. Vous les revendez aussitôt → 95 $. Vous avez perdu **5 %** rien qu'avec le spread, sans même que le prix bouge.

Pour de vrais actifs, regardez toujours le carnet en direct : le Bitcoin s'échange à {{price:btc}} en ce moment, et sur une grande plateforme son spread est en général une infime fraction de pourcent ; une grande action comme [Apple]({lang}/aapl/) pendant les heures de cotation normales, c'est pareil. Les petites cryptos et les petites sociétés peuvent être très différentes.

## Étape par étape : lire le carnet avant de trader

1. **Étape 1 — Ouvrez l'écran de trading** et trouvez l'onglet « Carnet d'ordres » (sur téléphone, il est souvent caché derrière une petite icône « Book » ou une liste).
2. **Étape 2 — Repérez le meilleur bid et le meilleur ask** — les deux nombres les plus proches de la ligne du milieu.
3. **Étape 3 — Calculez le spread en % :** (ask − bid) ÷ ask × 100. Moins de 0,1 %, c'est correct pour un débutant ; plus de 1 %, c'est cher ; plus de 3 % — réfléchissez à deux fois.
4. **Étape 4 — Vérifiez la profondeur** du côté que vous allez toucher : si vous achetez, additionnez les quantités côté ask jusqu'à couvrir votre ordre. Si votre ordre traverse beaucoup de niveaux, le prix moyen se dégrade.
5. **Étape 5 — Utilisez un ordre à cours limité** dans un carnet peu fourni : placez votre prix au meilleur ask ou juste au-dessus, pour ne jamais payer plus que prévu.
6. **Étape 6 — Regardez de nouveau aux heures actives.** Les spreads s'élargissent la nuit, le week-end sur certains marchés, en dehors des heures de Bourse et lors des grosses nouvelles.

> **⚠️ Attention**
> - **Les ordres au marché sur les petites cryptos.** Un carnet maigre et un spread large peuvent vous coûter 5 à 20 % en un clic. Utilisez des ordres à cours limité.
> - **Croire à un « mur ».** Un énorme ordre dans le carnet peut être annulé en une seconde (certains traders posent de faux murs, c'est le spoofing, interdit sur les marchés réglementés). Le carnet montre des intentions, pas des promesses.
> - **Oublier le spread dans vos calculs.** Frais + spread + slippage se paient à chaque achat et à chaque vente. Trader souvent les multiplie — l'une des raisons pour lesquelles des régulateurs comme l'ESMA ont constaté que la plupart des comptes particuliers qui tradent des CFD à effet de levier perdent de l'argent.

## Ce que cela signifie si vous achetez régulièrement

Si vous achetez un peu chaque mois et gardez, le spread sur les gros actifs est un coût minuscule et ponctuel — bien plus faible que pour quelqu'un qui entre et sort chaque jour. Restez sur des actifs liquides, évitez les ordres au marché dans les marchés peu fournis, et le spread compte à peine. Par exemple, 10 $ par jour investis dans le Bitcoin pendant 3 ans vaudraient aujourd'hui {{dca:btc:3}} pour {{dcainv:3}} investis — résultats passés, pas une prévision.

Sur WhatIfStack : regardez comment se positionnent les plus gros traders sur le [suivi des baleines Hyperliquid]({lang}/trading/hyperliquid/), parcourez l'[espace trading]({lang}/trading/), comparez les [plateformes]({lang}/exchanges/) par frais et volume et retrouvez toutes les leçons sur la [page Apprendre]({lang}/learn/).

## Sources

- [Investor.gov (SEC) : écart acheteur-vendeur (bid-ask spread)](https://www.investor.gov/introduction-investing/investing-basics/glossary/bid-ask-spread)
- [Binance Support : comprendre le carnet d'ordres et la profondeur de marché](https://www.binance.com/en/support/faq/detail/da311403b10347f09ff783a2525c8aa6)
- [Coinbase Learn : qu'est-ce qu'un carnet d'ordres ?](https://www.coinbase.com/learn/advanced-trading/what-is-an-order-book)
- [ESMA : interdiction des options binaires et restriction des CFD (2018)](https://www.esma.europa.eu/node/84933)

*Ceci n'est pas un conseil en investissement.*
