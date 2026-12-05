---
title: "Stop-loss et take-profit : comment les placer, étape par étape"
description: Un stop-loss vend automatiquement pour limiter la perte, un take-profit vend pour sécuriser le gain. Les placer en 5 étapes, un exemple et 3 grosses erreurs.
date: 2026-12-05T13:45:00Z
category: learn
track: trading
step: 9
assets: btc, spy
stat: "1 : 2"
stat_label: exemple de ratio risque/gain — risquer 20 $ pour viser 40 $ ; vous pouvez alors vous tromper 2 trades sur 3 et rester à l'équilibre (hors frais)
---
**Que sont le stop-loss et le take-profit ?** Un **stop-loss** est un ordre qui vend automatiquement si le prix tombe au niveau que vous avez choisi : un mauvais trade ne vous coûte que ce que vous aviez prévu. Un **take-profit** est un ordre qui vend automatiquement quand le prix monte jusqu'à votre objectif : le gain est sécurisé sans que vous surveilliez l'écran. Placez les deux **au moment où vous ouvrez le trade**, pas plus tard.

> **L'essentiel**
> - Placez le stop là où votre idée est clairement fausse (par exemple juste sous un support), pas sur un chiffre rond au hasard ni sur un montant « qui fait mal ».
> - Un stop-loss garantit une **vente**, pas un **prix** : en cas de trou de cotation ou de krach, il peut être exécuté bien en dessous de votre niveau.
> - Comparez la distance jusqu'au take-profit avec la distance jusqu'au stop. À 1 : 2, vous risquez 1 $ pour viser 2 $.

D'abord, la partie honnête : la plupart des gens qui font du trading perdent de l'argent. Le régulateur européen ESMA a constaté que 74 à 89 % des comptes de particuliers qui tradent des CFD (des paris à effet de levier sur les prix) perdaient de l'argent. Les stops et les objectifs ne vous rendent pas rentable — ils gardent les pertes petites et les décisions planifiées.

## L'idée en une minute

Quand vous achetez, trois prix comptent :

- **Entrée** — là où vous achetez.
- **Stop-loss** — sous l'entrée. « Si le prix arrive ici, mon idée était fausse ; je vends. »
- **Take-profit** — au-dessus de l'entrée. « Si le prix arrive ici, je suis content ; je vends. »

Le site pour investisseurs du régulateur américain explique qu'un ordre stop devient un **ordre au marché** dès que le prix de déclenchement est atteint — il vend au prochain prix disponible. Un ordre **stop-limite**, lui, devient un ordre à cours limité : il ne vend jamais sous votre limite, mais lors d'une chute rapide, il peut ne pas vendre du tout. Un **stop suiveur** (trailing stop) monte avec le prix (par exemple toujours 10 % sous le plus haut atteint) et ne descend jamais.

Le **ratio risque/gain** compare les deux distances. Stop à 2 $ et objectif à 4 $ = 1 : 2.

## Étape par étape : placer un stop-loss et un take-profit

1. **Étape 1 — Décidez avant d'acheter.** Notez l'entrée, le stop et l'objectif. Si vous ne savez pas dire où vous auriez tort, n'ouvrez pas le trade.
2. **Étape 2 — Placez le stop à un niveau logique :** un peu sous un plus bas récent ou sous un [support]({lang}/blog/support-and-resistance/) où le prix a déjà rebondi. Laissez une petite marge pour que les oscillations normales ne le touchent pas.
3. **Étape 3 — Calculez la taille de position à partir du stop.** Utilisez la [règle des 1 %]({lang}/blog/position-size-and-the-1-percent-rule/) : somme que vous acceptez de perdre ÷ distance au stop = combien acheter.
4. **Étape 4 — Fixez l'objectif.** Choisissez un niveau au moins deux fois plus loin que le stop (1 : 2), idéalement près d'une résistance où des vendeurs sont déjà apparus. Si la résistance la plus proche est plus près que ça, le trade n'en vaut peut-être tout simplement pas la peine.
5. **Étape 5 — Saisissez les deux ordres dans l'appli.** Sur la plupart des plateformes et chez la plupart des courtiers, ouvrez le formulaire d'ordre et cherchez « TP/SL », « Stop-loss / Take-profit » ou « ordre bracket » ; indiquez les prix de déclenchement, puis vérifiez dans la liste des ordres ouverts que les deux sont bien là. Sur Hyperliquid, par exemple, le TP/SL se déclenche sur le **mark price** (un prix de référence équitable), et les ordres TP/SL au marché acceptent jusqu'à 10 % de slippage, selon sa documentation.

## Un exemple chiffré

Vous avez un compte de trading de 2 000 $ et vous risquez 1 % = **20 $** par trade. Un jeton cote **50 $** ; il a rebondi deux fois vers 47 $.

| | Prix | Distance | Résultat pour 5 jetons |
|---|---|---|---|
| Entrée | 50 $ | — | 250 $ engagés |
| Stop-loss | 46 $ | 4 $ en dessous | **−20 $** (1 % du compte) |
| Take-profit | 58 $ | 8 $ au-dessus | **+40 $** (2 % du compte) |

Risque 4 $, gain 8 $ → **1 : 2**. Voici le calcul qui rend cela utile : à 1 : 2, vous perdez 20 $ quand vous avez tort et gagnez 40 $ quand vous avez raison. Sur 3 trades, 2 pertes (−40 $) et 1 gain (+40 $) = équilibre avant frais. Pas besoin d'avoir raison la plupart du temps — mais les frais et le slippage (obtenir un prix moins bon que prévu) repoussent le point d'équilibre plus haut.

Et l'avertissement en chiffres : si une mauvaise nouvelle tombe pendant la nuit et que le jeton ouvre à **42 $**, un simple stop à 46 $ vend vers 42 $. Votre perte est alors de 5 × 8 $ = 40 $, le double du plan. C'est pour ça qu'on garde une petite taille de position et qu'on évite l'effet de levier tant qu'on apprend.

Pour comparer, le bitcoin en ce moment : {{price:btc}}, {{fromath:btc}} par rapport à son record — des mouvements de cette ampleur sont exactement la raison pour laquelle le stop doit être placé avant, pas après.

> **⚠️ Attention**
> - **Descendre le stop** quand le prix s'en approche (« ça va rebondir »). Une perte prévue de 1 % devient alors 5 % ou plus. On n'a le droit de déplacer un stop que **vers le haut** (vers le gain), jamais vers le bas.
> - **Des stops trop serrés.** Un stop à 0,5 % sur un jeton qui varie de 5 % par jour sera touché par le bruit normal. Regardez de combien le prix bouge d'habitude avant de choisir.
> - **Pas de stop avec effet de levier.** Avec de l'argent emprunté, la plateforme peut fermer (liquider) votre position avant que vous ne réagissiez. Voyez comment cela arrive à de vrais traders sur le [suivi des baleines Hyperliquid]({lang}/trading/hyperliquid/).

## Ce que ça veut dire si vous achetez régulièrement

Si vous achetez un peu chaque mois et gardez pendant des années — un [fonds S&P 500]({lang}/spy/) large ou du [bitcoin]({lang}/btc/) — vous n'avez en général **pas** besoin de stop-loss : un stop vous ferait sortir d'un plan de long terme à chaque baisse normale. Stops et objectifs sont des outils pour la petite somme à part que vous utilisez pour le trading de court terme. Gardez les deux enveloppes séparées.

La suite sur WhatIfStack : voyez comment les positions des gros traders sont fermées sur le [suivi des baleines Hyperliquid]({lang}/trading/hyperliquid/), lisez le [hub Trading]({lang}/trading/), suivez vos positions dans [votre portefeuille]({lang}/me/) et retrouvez toutes les leçons sur la [page Apprendre]({lang}/learn/).

## Sources

- [Investor.gov (SEC) : bulletin pour investisseurs — ordres stop, stop-limite et stop suiveur](https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-stop-stop-limit-trailing-stop)
- [ESMA : mesures d'intervention sur les CFD et les options binaires (2018)](https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors)
- [Documentation Hyperliquid : ordres take-profit et stop-loss (TP/SL)](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/take-profit-and-stop-loss-orders-tp-sl)
- [FINRA : le trading intrajournalier fréquent, les bases](https://www.finra.org/investors/insights/frequent-intraday-trading)

*Ceci n'est pas un conseil en investissement.*
