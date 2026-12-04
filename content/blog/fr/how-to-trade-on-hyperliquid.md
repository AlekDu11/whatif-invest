---
title: "Comment trader sur Hyperliquid étape par étape : 7 étapes et 0,045 % de frais"
description: "Comment trader sur Hyperliquid : qui peut l'utiliser, wallet, dépôt d'USDC, premier trade à faible levier, liquidation, frais et retrait."
date: 2026-12-04 11:00
category: guides
tags: hyperliquid, trading
assets: hype, btc
stat: 0,045 %
stat_label: frais taker d'Hyperliquid sur les contrats perpétuels, palier de base (vérifié le 2.12.2026)
---
Pour trader sur Hyperliquid, vous connectez un wallet crypto (ou vous vous connectez par e-mail), vous déposez au moins 5 USDC et vous ouvrez une position longue ou courte sur un contrat à terme perpétuel — sans formulaire d'inscription ni vérification d'identité. C'est rapide et peu coûteux, mais le produit principal est le trading à effet de levier : la première leçon honnête, c'est donc d'apprendre à ne pas se faire liquider.

> **Key takeaways**
> - Les frais de base d'Hyperliquid sur les contrats perpétuels étaient de 0,045 % pour les ordres au marché et de 0,015 % pour les ordres limites qui attendent dans le carnet (page des frais, vérifiée le 2 décembre 2026).
> - Le dépôt minimum est de 5 USDC ; avec un wallet, un dépôt inférieur est perdu définitivement, selon la documentation officielle.
> - Les conditions d'utilisation d'Hyperliquid excluent les résidents des États-Unis, de l'Ontario (Canada) et des régions sous sanctions.

## Qu'est-ce qu'Hyperliquid

Hyperliquid est une plateforme d'échange décentralisée (DEX) qui fonctionne sur sa propre blockchain. Son produit phare, ce sont les **contrats perpétuels** (« perps ») : des contrats qui suivent le prix du BTC, de l'ETH, du HYPE et de nombreuses autres cryptos, sans date d'échéance. Vous pouvez parier sur une hausse (long) ou une baisse (short) et utiliser l'effet de levier — une exposition empruntée qui multiplie les gains comme les pertes. Il existe aussi un marché spot où l'on achète simplement des tokens pour les garder.

Comme c'est un DEX, personne ne gère votre compte à votre place. Votre wallet sert d'identifiant et chaque trade est enregistré on-chain. C'est pour cela que les positions des baleines sont publiques — vous pouvez les suivre en direct sur notre [tracker des baleines Hyperliquid]({lang}/trading/hyperliquid/).

{{whales:BTC}}

## Qui peut l'utiliser

Les conditions d'utilisation d'Hyperliquid (version du 15 juin 2026) classent comme « personnes restreintes » les résidents des **États-Unis**, de la province canadienne de l'**Ontario** et des territoires soumis à des sanctions ou à des contrôles à l'exportation (par exemple Cuba, l'Iran, la Corée du Nord, la Syrie et les régions occupées de Crimée, Donetsk et Louhansk). Si vous y vivez, l'application n'est pas pour vous — et nous n'expliquerons pas comment contourner cette règle. Ailleurs, le droit local sur les dérivés crypto s'applique toujours. En France, l'AMF et l'ACPR publient régulièrement des mises en garde contre des entités qui proposent sans autorisation des produits dérivés sur crypto-actifs. En octobre 2026, le Trésor, l'AMF, la Banque de France et l'ACPR ont proposé, dans le cadre de la révision de MiCA, que les perps on-chain relèvent de MiFID : c'est une proposition, pas une règle en vigueur.

## Étape par étape : votre premier trade

1. **Choisissez votre mode de connexion.** Soit un wallet EVM (la documentation suggère Rabby ; MetaMask, Coinbase Wallet et WalletConnect fonctionnent aussi), soit votre adresse e-mail. Avec un wallet, notez la phrase de récupération sur papier et ne la partagez jamais : celui qui la détient détient votre argent.
2. **Procurez-vous des USDC.** Achetez des USDC sur une plateforme que vous utilisez déjà. Pour une connexion par wallet, il vous faut des USDC sur le réseau **Arbitrum** et un peu d'ETH sur Arbitrum pour le gas. Les comptes e-mail peuvent aussi déposer des USDC depuis Ethereum, Base ou Polygon.
3. **Ouvrez [Hyperliquid](/go/hyperliquid?from=guide-hl&l=fr) et cliquez sur Connect.** Avec l'e-mail, saisissez le code à 6 chiffres reçu. Avec un wallet, confirmez la connexion, puis cliquez sur **Enable Trading** et signez — cette signature ne coûte pas de gas.
4. **Déposez.** Saisissez le montant et confirmez dans votre wallet. Selon la documentation, le dépôt arrive en moins d'une minute. Envoyez au moins 5 USDC, et uniquement des USDC sur un réseau pris en charge — sinon, ils risquent de ne jamais arriver.
5. **Réglez d'abord le levier et le mode de marge.** Avant l'ordre, cliquez sur le bouton de levier et choisissez **1x–3x**. Choisissez la marge **Isolated** (isolée) : un trade perdant ne peut alors perdre que la marge qui lui est allouée, pas le reste du compte (la marge croisée, « cross », est l'option par défaut).
6. **Passez un petit ordre.** Choisissez une crypto, Long ou Short, et saisissez la taille. La marge nécessaire est la taille de la position divisée par le levier : une position de 300 $ à 3x bloque 100 $. Un ordre limite (votre prix, il attend dans le carnet) coûte moins cher qu'un ordre au marché.
7. **Ajoutez un stop-loss et sachez comment sortir.** Placez tout de suite un stop-loss et regardez le prix de liquidation affiché à côté de votre position. Pour encaisser, clôturez la position puis utilisez **Withdraw** ; selon la documentation, les USDC arrivent sur votre wallet Arbitrum en 3 à 4 minutes environ, et l'application affiche les éventuels petits frais avant confirmation.

## Comment fonctionne la liquidation

Chaque position a un prix de liquidation. Quand vos fonds propres passent sous la marge de maintenance — la moitié de la marge initiale au levier maximal de la crypto — Hyperliquid commence à clôturer votre position au marché. Si cela ne suffit pas, une liquidation de secours (« backstop ») transfère la position au vault de liquidation du protocole, et la documentation précise que la marge restante n'est pas rendue. La liquidation utilise le **prix de marque** (mark price), qui combine les prix des grandes plateformes et le carnet d'ordres d'Hyperliquid : elle peut donc se déclencher même si le dernier prix affiché semble rassurant.

En chiffres simples : avec un levier de 10x, un mouvement d'environ 10 % contre vous efface la marge ; à 2x, il faut un mouvement d'environ 50 %. Un levier faible vous laisse le droit de vous tromper.

## Combien ça coûte

| Frais (palier de base, vérifié le 2 décembre 2026) | Perpétuels | Spot |
|---|---|---|
| Taker (ordre au marché) | 0,045 % | 0,070 % |
| Maker (ordre limite dans le carnet) | 0,015 % | 0,040 % |

Sur une position de 1 000 $ ouverte et fermée par des ordres au marché, cela fait environ 0,90 $ de frais de trading. S'y ajoutent les **paiements de financement** (funding) entre longs et shorts tant qu'une position est ouverte, qui peuvent vous coûter ou vous rapporter selon le marché. Le staking de HYPE donne une remise sur les frais de 5 % (au-delà de 10 HYPE) jusqu'à 40 %, et la page des frais indique que les remises de parrainage s'appliquent aux 25 premiers millions de dollars de volume d'un utilisateur. Le token d'Hyperliquid vaut {{price:hype}} en ce moment.

## Attention

- **La plupart des traders à effet de levier perdent.** Quand les régulateurs européens (ESMA) ont restreint en 2018 des produits à effet de levier similaires pour les particuliers, les données des superviseurs nationaux montraient que 74 à 89 % des comptes de particuliers perdaient de l'argent. Pour cette raison, ils ont aussi plafonné le levier des CFD sur crypto à 2x.
- **Pas de garantie des dépôts, pas de service client pour annuler une erreur.** Un mauvais réseau ou un site de phishing peut faire perdre les fonds. Tapez l'adresse vous-même ou utilisez un favori enregistré.
- **Les faux sites d'« airdrop Hyperliquid » ou de « claim »** sont fréquents. La vraie application ne demande jamais votre phrase de récupération.
- **Copier les baleines n'est pas une stratégie.** Elles peuvent avoir d'autres positions ailleurs, et vous n'êtes pas armé pour survivre à leur liquidation.

## Ce que cela signifie si vous achetez régulièrement

L'effet de levier et l'achat régulier tirent dans des directions opposées. Investir une somme fixe chaque mois fonctionne parce qu'il n'y a rien à anticiper ; un trade à levier échoue si vous vous trompez pendant quelques heures. À titre de comparaison : quelqu'un qui a mis 10 $ par jour dans le Bitcoin pendant 5 ans a investi {{dcainv:5}} et possède {{dca:btc:5}} aujourd'hui ({{dcaroi:btc:5}}), sans aucun prix de liquidation — même si le Bitcoin a déjà chuté de plus de 70 % depuis un sommet par le passé. Si vous essayez Hyperliquid, n'y mettez qu'une petite part que vous pouvez perdre entièrement, et testez votre plan dans le [calculateur Bitcoin]({lang}/btc/#calc). Les autres plateformes et leurs offres de bienvenue sont sur notre [page des bonus]({lang}/bonuses/).

## FAQ

**Faut-il une pièce d'identité (KYC) pour trader sur Hyperliquid ?** Non. Vous connectez un wallet ou vous vous connectez par e-mail ; il n'y a pas de vérification d'identité. Cela signifie aussi que personne ne pourra récupérer un wallet perdu pour vous.

**Quel est le dépôt minimum ?** 5 USDC. Avec un wallet, les dépôts plus petits sont perdus ; pour les comptes e-mail, les dépôts entre 1 et 5 USDC sont restitués.

**Quel levier pour un débutant ?** Hyperliquid permet de choisir n'importe quel nombre entier jusqu'au maximum de chaque crypto. Commencez par 1x–3x et la marge isolée ; 1x sur un perpétuel revient presque à détenir la crypto, moins le funding.

**Hyperliquid est-il disponible en France ?** Ses conditions excluent les États-Unis, l'Ontario et les régions sous sanctions ; la France n'en fait pas partie. Vérifiez tout de même les règles françaises sur les dérivés crypto et les mises en garde de l'AMF.

## Sources

- [Hyperliquid Docs : comment commencer à trader](https://hyperliquid.gitbook.io/hyperliquid-docs/onboarding/how-to-start-trading) (vérifié le 2.12.2026)
- [Hyperliquid Docs : frais](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees) (vérifié le 2.12.2026)
- [Hyperliquid Docs : liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations) et [marge](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/margining)
- [AMF et ACPR : mises en garde contre des entités non autorisées (Forex, dérivés crypto)](https://www.amf-france.org/en/news-publications/news-releases/amf-news-releases/amf-and-acpr-warn-public-against-activities-several-entities-offering-france-investments-unregulated)
- [Cryptoast : perps on-chain, la France veut les ranger sous MiFID (21.10.2026)](https://cryptoast.fr/perps-on-chain-france-mifid-hyperliquid-mica/)
- [Datawallet : pays pris en charge et restreints par Hyperliquid](https://www.datawallet.com/crypto/hyperliquid-supported-and-restricted-countries) (résumé des conditions du 15 juin 2026)
- [ESMA : restrictions sur les CFD pour les particuliers, 27 mars 2018](https://www.esma.europa.eu/node/84933)

Ajoutez WhatIfStack à vos favoris pour suivre les baleines en direct, et rejoignez [notre chaîne Telegram](https://t.me/WhatIfStack).

*Ceci n'est pas un conseil en investissement. Le trading à effet de levier peut faire perdre rapidement la totalité du dépôt ; les performances passées ne préjugent pas des performances futures. Le lien Hyperliquid est un lien partenaire et ne modifie pas vos frais.*
