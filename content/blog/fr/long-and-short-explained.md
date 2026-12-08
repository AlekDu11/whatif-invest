---
title: "Long et short : comment parier sur une baisse et ses risques en plus"
description: Être long, c'est gagner si le prix monte ; être short, gagner s'il baisse — mais la perte n'a pas de plafond. Fonctionnement, un exemple et 3 pièges.
date: 2026-12-08T14:20:00Z
category: learn
track: trading
step: 14
assets: btc, eth, gme
stat: 53%
stat_label: ce qu'a perdu le hedge fund Melvin Capital en janvier 2021, touché par son pari à la baisse sur GameStop pendant le short squeeze des particuliers (Bloomberg)
---
**Que veulent dire « long » et « short » ?** Être **long**, c'est la façon normale : vous achetez et vous gagnez si le prix monte. Être **short** (vendre à découvert), c'est l'inverse : vous empruntez et vendez d'abord, en espérant racheter moins cher plus tard — vous gagnez si le prix baisse. Cela semble symétrique, mais ça ne l'est pas : une position longue peut perdre au maximum ce que vous avez mis, alors qu'une position short peut perdre plus, car un prix peut continuer à monter.

> **L'essentiel**
> - Long = gain si le prix monte, perte maximale = votre mise. Short = gain si le prix baisse, la perte n'a pas de limite haute.
> - Le short coûte en plus chaque jour : intérêts ou frais d'emprunt pour les actions, [funding]({lang}/blog/funding-rate-explained/) pour les contrats perpétuels crypto.
> - Un « short squeeze » — des acheteurs qui affluent pendant que les vendeurs à découvert sont forcés de racheter — peut faire grimper un prix très vite, comme GameStop l'a montré en janvier 2021.

## Comment fonctionne un short, étape par étape

**Sur les actions** (via un compte sur marge chez un courtier) :

1. **Étape 1 — Emprunter.** Votre courtier vous prête des actions qu'il détient ou qu'il emprunte à d'autres clients.
2. **Étape 2 — Vendre.** Vous vendez ces actions empruntées au prix du jour. L'argent reste sur votre compte en garantie.
3. **Étape 3 — Attendre et payer.** Tant que le short est ouvert, vous payez des intérêts sur l'emprunt, et si l'entreprise verse un dividende, vous devez le reverser au prêteur (SEC).
4. **Étape 4 — Racheter.** Plus tard, vous rachetez le même nombre d'actions et les rendez. Prix plus bas qu'à la vente → gain. Plus haut → perte.

**En crypto**, en général vous n'empruntez rien vous-même. Vous ouvrez un short sur un [contrat perpétuel]({lang}/blog/futures-and-perpetual-contracts/) : sur l'écran de trading, choisissez le contrat (par exemple BTC-USDT perpétuel), réglez l'[effet de levier]({lang}/blog/leverage-explained/), tapez la taille et appuyez sur **Sell / Short** au lieu de **Buy / Long**. Avant de valider, vérifiez deux choses : le **prix de liquidation** affiché dans la fenêtre d'ordre (voir la [liquidation]({lang}/blog/liquidation-explained/)) et le funding du moment.

## Un exemple chiffré

Des chiffres ronds, juste pour le calcul.

**Short sur une action.** Vous shortez 10 actions à **60 $** (600 $).
- Le prix tombe à 40 $ → vous rachetez pour 400 $ → gain de **200 $** (avant intérêts et frais). C'est l'exemple de la SEC elle-même.
- Le prix monte à 120 $ → vous rachetez pour 1 200 $ → perte de **600 $** — autant que toute la position. À 180 $, la perte est de 1 200 $, le double de ce que vous avez vendu. Il n'y a pas de plafond.

**Short crypto avec un levier de 5x.** Vous mettez 1 000 $ de marge dans un short BTC de 5 000 $.
- Le BTC baisse de 10 % → environ **+500 $** (+50 % sur votre marge).
- Le BTC monte de 10 % → environ **−500 $** (−50 %).
- Le BTC monte d'environ 18–20 % → votre marge a presque disparu et la plateforme **liquide** le short. De fortes hausses en une journée arrivent en crypto.

À comparer : un achat simple sans levier de 1 000 $ peut perdre 1 000 $ au maximum, et seulement si le prix tombe à zéro.

## Le short squeeze : quand les shorts s'accumulent

Quand beaucoup de traders sont short, la moindre hausse force certains à racheter pour limiter leurs pertes. Leurs achats poussent le prix plus haut, ce qui force d'autres shorts à racheter — une boucle. En janvier 2021, l'action GameStop, très shortée par des hedge funds, est passée de moins de 20 $ en début de mois à un plus haut en séance d'environ 483 $ le 28 janvier, portée par l'afflux d'acheteurs particuliers. Melvin Capital, l'un des vendeurs à découvert les plus connus, a perdu environ 53 % ce mois-là.

La crypto connaît le même schéma : quand la plupart des traders à levier sont short, une hausse rapide peut déclencher une vague de liquidations de shorts. Vous pouvez voir si les plus gros traders penchent long ou short en ce moment :

{{whales:BTC}}

Que font les plus gros traders ? Les positions longues et courtes des baleines sur le BTC, en direct : [tracker des baleines Hyperliquid]({lang}/trading/hyperliquid/).

> **⚠️ Attention**
> - **Shorter quelque chose de « trop cher ».** Un prix qui paraît fou peut le devenir encore plus. Avoir raison trop tôt, c'est quand même la liquidation.
> - **Oublier le coût de détention.** Intérêts, frais d'emprunt ou funding se paient chaque jour ; un short qui stagne pendant des mois perd lentement de l'argent.
> - **Pas de stop-loss sur un short.** Comme la perte n'a pas de plafond, un short sans [stop-loss]({lang}/blog/stop-loss-and-take-profit/) est le moyen le plus rapide de vider un compte. La plupart des particuliers qui utilisent un levier perdent de l'argent : dans les données examinées par l'ESMA en 2018, 74 à 89 % des comptes CFD de particuliers étaient perdants.

## Ce que ça veut dire si vous achetez régulièrement

Si vous achetez un peu chaque mois et conservez, vous êtes simplement long — sans emprunt, sans funding et sans prix de liquidation. Le short est un outil de trader, pas une étape dont un débutant a besoin. Si les prix baissent, un acheteur régulier obtient simplement plus d'unités pour la même somme. Prix actuel : Bitcoin {{price:btc}}.

Ensuite sur WhatIfStack : suivez les positions longues et courtes des plus gros traders sur le [tracker des baleines Hyperliquid]({lang}/trading/hyperliquid/), lisez le [hub Trading]({lang}/trading/), regardez [Bitcoin]({lang}/btc/) et [Ethereum]({lang}/eth/) et retrouvez toutes les leçons sur la [page Apprendre]({lang}/learn/).

## Sources

- [SEC / Investor.gov: Investor Bulletin — An Introduction to Short Sales](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-introduction-short-sales)
- [Investor.gov glossary: Short squeeze](https://www.investor.gov/introduction-investing/investing-basics/glossary/short-squeeze)
- [Bloomberg: Melvin lost 53% in January, hurt by GameStop, other bets (31 January 2021)](https://www.bloomberg.com/news/articles/2021-01-31/melvin-lost-53-in-january-hurt-by-gamestop-other-bets-dj)
- [Wikipedia: GameStop short squeeze](https://en.wikipedia.org/wiki/GameStop_short_squeeze)
- [ESMA: ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors (March 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Ceci n'est pas un conseil en investissement.*
