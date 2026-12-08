---
title: "Qui sont les baleines crypto et comment les suivre sur Hyperliquid : étape par étape"
description: Une baleine est un détenteur ou trader assez gros pour faire bouger un prix. Qui elles sont, leurs paris visibles sur Hyperliquid, 4 étapes et 3 pièges.
date: 2026-12-08T15:20:00Z
category: learn
track: trading
step: 15
assets: btc, eth, hype
stat: 4 M$
stat_label: la perte du coffre HLP de Hyperliquid le 12 mars 2025, quand il a dû reprendre le long ETH d'environ 300 millions de dollars d'une seule baleine (The Block)
---
**Qui sont les baleines ?** En crypto, une « baleine » est un portefeuille ou un trader si gros que ses achats ou ses ventes peuvent faire bouger le prix. Sur la plupart des plateformes, on ne voit pas leurs paris, mais sur Hyperliquid — une plateforme qui fonctionne sur sa propre blockchain publique — chaque position ouverte est visible : tout le monde peut donc voir ce que détiennent les plus gros traders. C'est un contexte intéressant ; ce n'est pas un signal à copier, car les baleines perdent aussi, parfois de façon spectaculaire.

> **L'essentiel**
> - « Baleine » n'a pas de définition officielle unique : des analystes comme Glassnode appellent baleines les détenteurs d'environ 1 000 BTC ou plus ; sur un écran de trading, ce sont les traders avec des positions de plusieurs millions de dollars.
> - Sur Hyperliquid, vous voyez pour chaque gros trader la crypto, le sens (long ou short), la taille, l'effet de levier et le prix de liquidation — gratuitement, presque en temps réel.
> - Gros ne veut pas dire juste : en mai 2025, une célèbre baleine de Hyperliquid a perdu plus de 100 millions de dollars sur un seul long Bitcoin avec effet de levier (The Block).

## Qui sont les baleines

Toutes les baleines ne sont pas des gens qui ont eu beaucoup de chance. Les gros portefeuilles appartiennent en général à :

- **Des premiers détenteurs** — des gens qui ont acheté du bitcoin ou d'autres cryptos il y a des années, très bon marché.
- **Des entreprises et des fonds** — Glassnode note que ses groupes de « baleines » comprennent aussi des fonds et des entreprises comme Strategy (anciennement MicroStrategy).
- **Des plateformes d'échange et des teneurs de marché** (des sociétés payées pour proposer en permanence un prix d'achat et de vente) — elles détiennent de gros montants pour leurs clients et pour le trading.
- **De gros traders** — des personnes ou des sociétés qui prennent de gros paris avec effet de levier sur les contrats à terme ; ce sont eux que vous voyez sur Hyperliquid.

Pourquoi elles comptent : un gros ordre de vente peut faire baisser le prix pour tout le monde, et une grosse position à effet de levier [liquidée]({lang}/blog/liquidation-explained/) (fermée de force quand la marge est épuisée) peut déclencher une chaîne de ventes ou d'achats forcés.

## Comment les suivre : 4 étapes

**Étape 1 — Ouvrez le tracker.** Allez sur notre [tracker des baleines Hyperliquid]({lang}/trading/hyperliquid/). Aucune inscription : les données viennent de l'API publique gratuite de Hyperliquid et se mettent à jour toutes les deux ou trois minutes.

**Étape 2 — Lisez l'équilibre long/short.** En haut, vous voyez pour chaque crypto quelle part de l'argent des baleines suivies parie sur une hausse ([long]({lang}/blog/long-and-short-explained/)) ou sur une baisse (short). Regardez toujours le nombre de positions à côté des dollars : « 400 millions $ en long · 3 », ce sont trois traders, pas une foule.

**Étape 3 — Lisez une grosse position.** Dans « Plus grosses positions ouvertes », regardez quatre colonnes : la taille (argent emprunté compris), l'[effet de levier]({lang}/blog/leverage-explained/), le prix de liquidation et « jusqu'à la liquidation » (de combien le prix doit bouger contre eux avant une fermeture forcée). Une position à 40x à 2 % de la liquidation vit sur le fil du rasoir.

**Étape 4 — Lisez « Mouvements des baleines », puis arrêtez-vous.** Ce flux montre les nouvelles grosses positions, les grosses clôtures et les liquidations estimées. Notez-les, puis revenez au graphique du prix de la crypto — par exemple [Bitcoin]({lang}/btc/) — où le même encadré des baleines se trouve à côté du graphique. N'ouvrez pas une position juste parce qu'une baleine l'a fait.

Voici l'encadré en direct pour Bitcoin :

{{whales:BTC}}

Que font les plus gros traders ? Les positions longues et courtes des baleines sur BTC, en direct : [tracker des baleines Hyperliquid]({lang}/trading/hyperliquid/). Pour chaque colonne expliquée en détail, lisez [le guide du tracker des baleines]({lang}/blog/hyperliquid-whale-tracker-explained/).

## Un exemple chiffré : deux baleines qui ont perdu

**12 mars 2025.** Un trader a déposé environ 15 millions de dollars et construit un long sur l'Ether qui a atteint environ 160 000 ETH — près de 307 millions de dollars. Quand le prix est parti dans l'autre sens, la position était trop grosse pour que le marché l'absorbe : le coffre communautaire de Hyperliquid (HLP) l'a reprise et a perdu environ 4 millions de dollars, tandis que le trader a retiré environ 1,8 million de dollars de gains (The Block). Ensuite, Hyperliquid a réduit l'effet de levier maximal à 40x sur BTC et 25x sur ETH.

**30 mai 2025.** Le trader James Wynn avait construit un long Bitcoin d'environ 1,25 milliard de dollars avec un levier de 40x. Une baisse du prix a déclenché des liquidations partielles, et il a fini avec plus de 100 millions de dollars de pertes (The Block).

La leçon pour un débutant : les baleines utilisent de l'argent, un effet de levier et des niveaux de risque que vous ne voyez pas en entier. Les suivre, c'est prendre leur risque sans leurs informations ni leur plan de sortie.

> **⚠️ Attention**
> - **Copier une baleine.** Un short de baleine sur Hyperliquid peut être une couverture (une protection) pour des cryptos qu'elle détient ailleurs. Vous voyez un seul côté de son jeu, avec quelques minutes de retard.
> - **Canaux et bots de « signaux baleines ».** Les groupes payants qui promettent de « suivre l'argent intelligent » avec des gains garantis sont une arnaque courante. Les vraies données sur les baleines sont gratuites et publiques.
> - **Utiliser un gros levier parce que les baleines le font.** La plupart des traders particuliers qui utilisent l'effet de levier perdent de l'argent : dans les données examinées par l'ESMA en 2018, 74 à 89 % des comptes CFD de particuliers perdaient de l'argent. Commencez sans effet de levier, ou ne vous lancez pas.

## Ce que ça veut dire si vous achetez régulièrement

Si vous achetez un peu chaque mois, les baleines sont à observer, pas à suivre. Leurs paris changent d'heure en heure ; l'achat régulier fonctionne justement parce qu'il ignore l'heure. Quelqu'un qui a mis 10 $ par jour dans le Bitcoin pendant 5 ans a investi {{dcainv:5}} et a aujourd'hui {{dca:btc:5}} ({{dcaroi:btc:5}}) — sans aucun effet de levier, même si le bitcoin a déjà chuté de plus de 70 % depuis un sommet et peut recommencer.

Ensuite sur WhatIfStack : ouvrez le [hub Trading]({lang}/trading/) pour voir baleines, requins et dauphins côte à côte, suivez le [tracker des baleines Hyperliquid]({lang}/trading/hyperliquid/), regardez [Ethereum]({lang}/eth/) et [HYPE]({lang}/hype/) et retrouvez toutes les leçons sur la [page Apprendre]({lang}/learn/).

## Sources

- [Glassnode : le guide ultime des baleines Bitcoin (septembre 2023)](https://research.glassnode.com/content/the-ultimate-guide-to-bitcoin-whales-2/)
- [The Block : HYPE chute après une perte de 4 millions de dollars du coffre HLP suite à la liquidation d'une baleine (12 mars 2025)](https://www.theblock.co/news/markets/2025-03-12-hype-drop-hlp-vault-loss-hyperliquid-whale-liquidation-345866)
- [The Block : James Wynn perd plus de 100 millions de dollars (30 mai 2025)](https://www.theblock.co/news/ecosystems/2025-05-30-hyperliquid-trader-james-wynn-hit-with-over-100-million-loss-as-leveraged-bitcoin-trade-unravels-356341)
- [Documentation Hyperliquid : endpoint info (contrats perpétuels)](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals)
- [ESMA : l'ESMA décide d'interdire les options binaires et de restreindre les CFD pour protéger les investisseurs particuliers (mars 2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)

*Ceci n'est pas un conseil en investissement.*
