---
title: "Lire un graphique en chandeliers : une bougie, puis tout le graphique"
description: Une bougie montre 4 prix : ouverture, plus haut, plus bas, clôture. Comment lire le corps et les mèches, choisir l'unité de temps et éviter 3 erreurs de débutant.
date: 2026-12-03T15:25:00Z
category: learn
track: trading
step: 4
assets: btc, spy
stat: 4
stat_label: prix dans chaque bougie — ouverture, plus haut, plus bas et clôture
---
**Comment lire un graphique en chandeliers ?** Chaque « bougie » montre ce qu'a fait le prix sur une période — par exemple une journée : où il a commencé (ouverture), son point le plus haut et le plus bas (plus haut, plus bas) et où il a fini (clôture). Verte : clôture au-dessus de l'ouverture ; rouge : en dessous. Alignez beaucoup de bougies et vous voyez l'histoire du marché d'un coup d'œil.

> **À retenir**
> - Une bougie = 4 prix : ouverture, plus haut, plus bas, clôture. Le **corps** épais va de l'ouverture à la clôture, les **mèches** fines vont jusqu'au plus haut et au plus bas.
> - L'**unité de temps** décide de ce que vaut une bougie : en « 1D », c'est un jour ; en « 1h », une heure. Le même marché peut paraître calme sur l'un et fou sur l'autre.
> - Les bougies décrivent le passé, elles ne prédisent pas l'avenir. Les figures aux noms imagés ne garantissent rien — la plupart des particuliers qui tradent sur des graphiques courts perdent de l'argent.

## D'où viennent les chandeliers

Les graphiques en chandeliers sont nés dans le Japon du XVIIIe siècle : le marchand de riz Munehisa Homma y étudiait comment l'humeur des négociants faisait bouger le prix du riz. L'analyste américain Steve Nison a fait connaître la méthode en Occident avec son livre de 1991 *Japanese Candlestick Charting Techniques*. Aujourd'hui, presque toutes les plateformes, courtiers et sites de graphiques — dont les [graphiques TradingView de WhatIfStack]({lang}/btc/) — affichent des bougies par défaut.

## Une bougie, morceau par morceau

- **Corps (la partie épaisse) :** du prix d'ouverture au prix de clôture.
- **Corps vert (ou blanc/creux) :** la clôture est **au-dessus** de l'ouverture — le prix a monté sur la période.
- **Corps rouge (ou noir/plein) :** la clôture est **en dessous** de l'ouverture — le prix a baissé.
- **Mèche haute (ou ombre) :** la ligne fine jusqu'au prix **le plus haut**.
- **Mèche basse :** la ligne fine jusqu'au prix **le plus bas**.

Les couleurs sont un réglage, pas une loi. En Chine et en Corée du Sud, beaucoup d'applis montrent la hausse en rouge et la baisse en vert ou en bleu. Regardez toujours la légende.

## Un exemple (chiffres d'illustration)

Imaginez une bougie journalière du bitcoin :

- Ouverture : 90 000 $ — le prix en début de journée.
- Plus haut : 93 000 $ — le sommet de la mèche haute.
- Plus bas : 88 500 $ — le bas de la mèche basse.
- Clôture : 92 000 $ — le prix en fin de journée.

La clôture (92 000 $) est au-dessus de l'ouverture (90 000 $), la bougie est donc **verte**. Le corps mesure 2 000 $ (+2,2 %). Dans la journée, le prix est descendu 1 500 $ sous l'ouverture, puis a touché 93 000 $, sans tenir en haut : il a clôturé 1 000 $ plus bas. L'amplitude totale, du plus bas au plus haut, a été de 4 500 $, soit environ 5 % en un jour. Cette amplitude mesure vite à quel point le marché était agité (volatil).

Le vrai prix du bitcoin en ce moment : {{price:btc}}.

## Étape par étape : lire un vrai graphique en 2 minutes

1. **Étape 1 — Ouvrez la page d'un actif,** par exemple [Bitcoin]({lang}/btc/) ou le fonds S&P 500 [SPY]({lang}/spy/), et descendez jusqu'au graphique.
2. **Étape 2 — Passez en bougies** si vous voyez une ligne : dans le graphique TradingView, appuyez sur le bouton du type de graphique (la petite icône de bougie) et choisissez « Chandeliers ».
3. **Étape 3 — Choisissez l'unité de temps.** Commencez par « 1D » (une bougie = un jour). « 1W » (semaine) montre la vue d'ensemble ; « 1h » ou « 15m » montrent du bruit qui change chaque minute.
4. **Étape 4 — Survolez une bougie.** En haut s'affichent O, H, L, C (ouverture, plus haut, plus bas, clôture). Comparez avec la forme : corps = de O à C, mèches = H et L.
5. **Étape 5 — Lisez la série, pas une seule bougie.** Y a-t-il plus de vertes ou de rouges ces dernières semaines ? Les corps s'allongent-ils (mouvements forts) ou raccourcissent-ils (le marché se calme) ? De longues mèches signifient que le prix est allé loin puis est revenu — acheteurs ou vendeurs l'ont repoussé.
6. **Étape 6 — Regardez les barres de volume** sous le graphique : une grande bougie avec un gros volume veut dire que beaucoup de monde a échangé ; avec un volume minuscule, elle compte moins.

> **⚠️ Attention**
> - **Prendre les figures pour des signaux.** « Marteau », « doji » ou « avalement » décrivent une forme, pas une promesse. Une étude de 2006 publiée dans le *Journal of Banking & Finance* a testé les figures en chandeliers sur de grandes actions américaines (1992–2002) et n'y a trouvé aucune valeur ajoutée pour les investisseurs.
> - **Trader sur le graphique 1 minute.** Les unités courtes sont surtout du bruit, et chaque ordre coûte des frais et le spread (voir la leçon sur le [carnet d'ordres et le spread]({lang}/blog/order-book-and-spread/)). Le régulateur européen ESMA a constaté que 74 à 89 % des comptes de particuliers perdaient de l'argent sur les CFD.
> - **Oublier l'unité de temps.** Une « énorme bougie rouge » en 5 minutes peut n'être qu'un petit repli en journalier. Avant de réagir, vérifiez quelle unité de temps vous regardez.

## Ce que cela signifie si vous achetez régulièrement

Si vous achetez un peu chaque mois, pas besoin de lire chaque bougie. Un graphique hebdomadaire ou mensuel suffit pour voir où se situe le prix par rapport à l'année passée — et une bougie rouge veut seulement dire que votre prochain achat régulier obtiendra un peu plus pour le même montant. Les bougies sont une compétence de lecture, pas une raison de trader plus souvent.

À suivre sur WhatIfStack : ce que font les plus gros traders crypto dans l'[espace trading]({lang}/trading/) et sur le [suivi des baleines Hyperliquid]({lang}/trading/hyperliquid/) en direct, vos actifs dans votre [liste de suivi]({lang}/me/), et toutes les leçons dans [Apprendre]({lang}/learn/).

## Sources

- [CME Group Education : types de graphiques — chandeliers, ligne, barres](https://www.cmegroup.com/education/courses/technical-analysis/chart-types-candlestick-line-bar.html)
- [Britannica Money : graphiques et figures en chandeliers](https://britannica.com/money/candlestick-pattern-charts)
- [Marshall, Young & Rose (2006) : Candlestick technical trading strategies — can they create value for investors? Journal of Banking & Finance 30(8)](https://ideas.repec.org/a/eee/jbfina/v30y2006i8p2303-2323.html)
- [ESMA : mesures d'intervention sur les CFD et les options binaires (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Ceci n'est pas un conseil en investissement.*
