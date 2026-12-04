---
title: "Moyennes mobiles (MM 50 et MM 200) expliquées sans jargon"
description: La moyenne mobile, c’est le prix moyen des N derniers jours en ligne. Ajouter les MM 50/200 en 4 étapes, golden et death cross, exemple réel, 3 erreurs.
date: 2026-12-04T03:50:00Z
category: learn
track: trading
step: 6
assets: btc, spy
stat: 14 avril 2025
stat_label: « death cross » du S&P 500 — fin juin 2025, l'indice était déjà revenu à un record
---
**Qu'est-ce qu'une moyenne mobile ?** C'est le prix de clôture moyen des N derniers jours (par exemple 50 ou 200), recalculé chaque jour et tracé comme une ligne lisse sur le graphique. Elle gomme le bruit quotidien pour montrer la direction de la tendance — mais comme elle est construite à partir des prix passés, elle réagit toujours en retard.

> **À retenir**
> - **MM 50** = moyenne des 50 dernières clôtures journalières (la tendance courte). **MM 200** = moyenne des 200 dernières (la tendance longue).
> - Un prix **au-dessus** d'une MM 200 qui monte, on parle en général de tendance haussière ; un prix **en dessous** d'une MM 200 qui baisse, de tendance baissière.
> - Le **golden cross** (la MM 50 passe au-dessus de la MM 200) et le **death cross** (elle passe en dessous) sont des signaux célèbres — mais ils arrivent tard et échouent souvent. Ce ne sont pas des ordres d'achat ou de vente.

## Comment ça marche, en une minute

Prenez les 5 derniers cours de clôture : 10, 11, 12, 11, 13. Additionnez-les (57) et divisez par 5 : la moyenne sur 5 jours est de 11,4. Demain, vous retirez le prix le plus ancien, ajoutez le plus récent et recalculez — la moyenne « se déplace ». Un point par jour, et vous obtenez une ligne.

C'est une **moyenne mobile simple (MMS, ou SMA)**. Il existe aussi la **moyenne mobile exponentielle (MME, ou EMA)**, qui donne plus de poids aux derniers jours et tourne donc un peu plus vite. Fidelity décrit les deux et note que la 50 jours suit de plus près les mouvements récents, tandis que la 200 jours lisse la tendance de long terme.

## Étape par étape : ajouter les MM 50 et MM 200 à un graphique

1. **Étape 1 — Ouvrez un graphique,** par exemple [Bitcoin]({lang}/btc/) ou le fonds S&P 500 [SPY]({lang}/spy/), et choisissez l'unité de temps **journalière** (« 1D »).
2. **Étape 2 — Cliquez sur « Indicateurs »** en haut du graphique TradingView, tapez « Moving Average » et choisissez « Moving Average » (simple). Faites-le deux fois.
3. **Étape 3 — Réglez la longueur.** Cliquez sur la roue dentée à côté du nom de chaque ligne : mettez l'une à **50** et l'autre à **200**. Donnez-leur des couleurs différentes.
4. **Étape 4 — Lisez trois choses :**
   - Le prix est-il **au-dessus ou en dessous** de la MM 200 ?
   - La MM 200 **monte-t-elle, est-elle plate ou descend-elle** ?
   - Où sont les lignes **l'une par rapport à l'autre** ? Une MM 50 au-dessus de la MM 200 signifie en général que la tendance récente est plus forte que la tendance longue.
5. **Étape 5 — Voyez les lignes comme des zones, pas des murs.** Le prix marque souvent une pause près d'une grande moyenne mobile (elle peut jouer le rôle de [support ou de résistance]({lang}/blog/support-and-resistance/)), mais il la traverse aussi parfois sans s'arrêter.

## Un exemple réel : le S&P 500 en 2025

Début avril 2025, les actions américaines ont fortement chuté après l'annonce de nouveaux droits de douane. Le **14 avril 2025**, la moyenne 50 jours du S&P 500 est passée sous sa moyenne 200 jours — un « death cross ». Ceux qui ont vendu sur ce signal ont vendu après l'essentiel de la baisse : fin juin 2025, l'indice était revenu à un plus haut historique, et la ligne 50 jours s'apprêtait à repasser au-dessus de la 200 jours.

L'histoire joue dans les deux sens. Des death cross sont aussi apparus avant les marchés baissiers de 2000 et de 2007–2008, et en mars 2022 il a fallu environ 11 mois pour qu'un death cross redevienne un golden cross. Un croisement isolé dit ce qui *est arrivé* à la tendance, pas ce qui *va arriver*.

Le prix du Bitcoin maintenant : {{price:btc}}. Ajoutez les deux lignes à son graphique et regardez où elles se trouvent aujourd'hui.

Que font les plus gros traders sur le BTC en ce moment ? Positions longues et courtes des baleines, en direct : [suivi des baleines Hyperliquid]({lang}/trading/hyperliquid/).

{{whales:BTC}}

> **⚠️ Attention**
> - **Trader chaque croisement.** Dans un marché sans tendance, le prix croise les moyennes encore et encore, et chaque fois c'est une petite perte plus les frais. Les moyennes mobiles marchent le mieux dans les tendances nettes ; dans un marché agité, elles donnent beaucoup de faux signaux.
> - **Oublier qu'elles sont en retard.** Une ligne 200 jours réagit à des choses survenues il y a des mois. Quand elle se retourne, une grande partie du mouvement est souvent déjà faite.
> - **Ajouter de l'effet de levier parce que « la tendance monte ».** L'argent emprunté transforme un retour normal vers la moyenne en liquidation. Le régulateur européen ESMA a constaté que 74 à 89 % des comptes CFD de particuliers perdaient de l'argent — la plupart avec effet de levier.

## Ce que cela signifie si vous achetez régulièrement

Si vous investissez une somme fixe chaque mois, vous n'avez aucun besoin des croisements. La MM 200 peut quand même servir de repère calme : un prix très au-dessus signifie que vous achetez après une forte hausse, un prix en dessous que vous achetez dans une période faible — ce qui, pour un acheteur régulier de long terme, veut simplement dire plus d'unités pour le même argent. Tenez votre plan.

Ensuite sur WhatIfStack : explorez l'[espace trading]({lang}/trading/), suivez les positions en direct sur le [suivi des baleines Hyperliquid]({lang}/trading/hyperliquid/), ajoutez des actifs à votre [liste de suivi]({lang}/me/) et retrouvez toutes les leçons sur la [page Apprendre]({lang}/learn/).

## Sources

- [Fidelity: How to use moving averages](https://www.fidelity.com/viewpoints/active-investor/moving-averages)
- [Nasdaq / MarketBeat: S&P 500 and Nasdaq-100 flashed death crosses (April 2025)](https://www.nasdaq.com/articles/sp-500-and-nasdaq-100-flashed-death-crosses-should-you-worry)
- [ESMA: product intervention measures on CFDs and binary options (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Ceci n'est pas un conseil en investissement.*
