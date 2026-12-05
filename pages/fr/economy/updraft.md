---
wiki_id: 193
locale: "fr"
path: "economy/updraft"
url: "https://wiki.dynastynova.com/fr/economy/updraft"
title: "Courant porteur"
description: "Le bonus de rattrapage des joueurs arrivés tard : production, construction et recherche plus rapides jusqu'à la médiane de l'univers."
tags: ["economy"]
published: false
updated: "2026-12-05T17:10:32.576Z"
created: "2026-12-05T17:10:31.181Z"
---

# Courant porteur

> **En bref** : le Courant porteur aide les joueurs en retard à rejoindre le peloton. Tant que vos points d'économie et de recherche sont sous la médiane des joueurs installés, vos mines produisent davantage et vos bâtiments et recherches avancent plus vite. Plus vous êtes loin, plus le bonus est fort ; il disparaît quand vous atteignez la médiane.
{.is-info}

> **Paramètre d'univers** : le Courant porteur est coupé par défaut et s'active univers par univers, avec son bonus maximal.
> Par défaut : **coupé** (bonus maximal **100 %** une fois activé) · Redline : **non relevé**
{.is-info}

## Règles

1. **Référence** : la médiane des points d'économie et de recherche des **joueurs installés** de l'univers, c'est-à-dire actifs dans les 7 derniers jours et arrivés depuis plus de 14 jours. Les points militaires ne comptent pas.
2. **Votre bonus** = bonus maximal × (1 − vos points / référence), arrondi au pourcent. Sans aucun point, vous avez le bonus maximal ; à la référence ou au-dessus, plus rien.
3. Vos points comptés sont, eux aussi, vos seuls points d'économie et de recherche : perdre une flotte ne fait pas monter le bonus.
4. Le taux est **fixé pour la journée** et recalculé chaque nuit. L'écran du Courant porteur annonce le taux du lendemain à vos points actuels.
5. Le bonus s'applique à trois choses, en plus de tous vos autres bonus :
   - la **production de vos mines** (ligne « Courant porteur » du détail de production) ;
   - la **vitesse de construction** de vos bâtiments ;
   - la **vitesse de vos recherches**.
6. Il ne touche ni le revenu de la Base planétaire, ni la durée des vaisseaux et des défenses, ni les démolitions.
7. Il ne compte pas dans les plafonds des talents : il s'ajoute après eux, et ne leur prend jamais de place.
8. Il s'arrête à la référence, et la référence monte avec l'univers : il sert à rejoindre les autres, pas à les dépasser.

## Exemple chiffré

Univers avec un bonus maximal de 100 %, référence de **200 000 points**. Vous en avez **50 000** :
- Bonus : 100 % × (1 − 50 000 / 200 000) = **+75 %**.
- Un Excavateur minéral 13, qui produit 1 346 métal par heure, en produit 1 009 de plus, sans autre bonus.
- Un bâtiment qui durerait 4 204 secondes dure 4 204 / 1,75 = **2 403 secondes**.
- À 150 000 points, le bonus tombe à **+25 %** ; à 200 000, il s'arrête.

## Pièges fréquents

- **Le bonus baisse à mesure que vous progressez** : c'est voulu, il mesure l'écart qui reste.
- **Une journée de retard** : le taux du jour est celui calculé la nuit, vos gains de la journée ne comptent que le lendemain.
- **Coupé par défaut** : s'il n'apparaît pas dans votre détail de production, l'univers ne l'a pas activé.

## Pages liées

- [Les ressources](/fr/economy/resources)
- [Formules de l'économie](/fr/economy/formulas)
- [Files de construction](/fr/economy/build-queue)
