---
wiki_id: 37
locale: "fr"
path: "fleet/expeditions"
url: "https://wiki.dynastynova.com/fr/fleet/expeditions"
title: "Expéditions"
description: "Explorer l'espace lointain : conditions, résultats et taille des trouvailles."
tags: ["fleet"]
published: true
created: "2026-10-02T13:08:56.440Z"
updated: "2026-11-05T12:59:32.191Z"
game_version: "Serveur 2.1.0 · Client 3.1.0"
---

# Expéditions

> **En bref** : au-delà de la dernière position de chaque système s'étend l'espace lointain. Une flotte qui y tient sa position revient parfois chargée de ressources ou de vaisseaux abandonnés, parfois retardée, ou tombe sur des pirates, des inconnus, voire un trou noir. Il faut la Cosmologie Appliquée pour partir.
{.is-info}

> **Paramètre d'univers** : les expéditions peuvent être ouvertes ou fermées selon l'univers.
> Par défaut : **ouvertes** · Redline : **ouvertes**
{.is-info}

<img src="/images/illustrations/research/cosmologie-appliquee.jpg" width="180" alt="Cosmologie Appliquée">

## Règles

### Partir
1. Il faut **Cosmologie Appliquée niveau 1** au minimum.
2. La cible est l'**espace lointain** du système : la position qui suit la dernière (16 sur Redline). Seuls l'Expédition et le Recyclage peuvent y aller.
3. La flotte ne peut pas être composée **uniquement d'Éclaireurs** ; un Éclaireur peut accompagner n'importe quelle autre coque. Le Collecteur solaire ne vole jamais.
4. Vous choisissez la **durée de maintien**, par heure entière : de 1 h jusqu'à autant d'heures que votre niveau de Cosmologie Appliquée.
5. **Expéditions simultanées** = partie entière de la racine carrée du niveau de Cosmologie Appliquée. Elles comptent toutes vos expéditions de l'univers, à l'aller, sur place ou au retour. Chacune occupe **aussi** un emplacement de flotte.
6. **Hydrogène** : l'aller, le retour et le maintien sont payés au départ. Le maintien coûte $\lceil h \times C / 10 \rceil$, où $h$ est le nombre d'heures et $C$ la somme des consommations de base des vaisseaux envoyés (consommation × nombre). Aucun talent d'économie de carburant ne s'applique au maintien. Tout l'hydrogène du voyage doit tenir dans les soutes avec la cargaison.

### Sur place
7. **Chaque heure de maintien au-delà de la première ajoute 15 %** à la trouvaille. Les heures s'additionnent : +15 % pour 2 h, +30 % pour 3 h, +45 % pour 4 h. Le bonus s'applique **après le plafond** des points d'expédition (règle 16). La durée ne change **pas les chances** de chaque résultat. En contrepartie, la flotte reste absente plus longtemps, brûle plus d'hydrogène sur place (règle 6), et un éventuel retard s'allonge d'autant (règle 13).
8. **Rappel** : une flotte rappelée pendant son maintien refait tout le trajet de l'aller pour rentrer et ne rapporte **rien**, ni résultat ni rapport.
9. Une zone trop visitée **s'use**. On compte les expéditions résolues sur l'espace lointain d'un même système dans les 24 heures, tous joueurs confondus :
   - moins de 20 : zone **Intacte** ;
   - de 20 à 39 : zone **Exploitée**, chaque résultat autre que « Rien » garde **75 %** de sa chance ;
   - 40 ou plus : zone **Épuisée**, chaque résultat autre que « Rien » garde **50 %** de sa chance.

   Ce qui est retiré passe à « Rien » (table plus bas). Si la flotte emporte au moins un **Éclaireur**, le rapport indique l'état de la zone.

### Résultats
Avant le départ, l'écran *Préparer la flotte* affiche les **chances de chaque issue** pour la zone visée, telle qu'elle est usée à ce moment, et le **gain moyen** estimé par expédition pour la flotte choisie.

10. **Ressources** : un seul type de ressource par trouvaille : métal (50 %), cristal (33 %) ou hydrogène (17 %). Le montant, en équivalent métal, vaut **facteur × points d'expédition** (règle 16), augmenté du bonus de maintien (règle 7). Il est divisé par 2 pour le cristal et par 3 pour l'hydrogène. La trouvaille est limitée par la **soute libre** : le surplus est perdu, et le rapport le signale.
11. **Facteur** : chaque rencontre a une **ampleur**. Normale 89 % du temps (facteur de 10 à 50), grande 10 % (50 à 100), énorme 1 % (100 à 200). Le facteur est un nombre pair tiré au hasard dans sa plage. En moyenne, il vaut 35,7.
12. **Vaisseaux** : des vaisseaux abandonnés rejoignent votre flotte, pour une valeur égale à la moitié d'une trouvaille de ressources. Ils ne prennent pas de place dans la soute. Vous pouvez trouver jusqu'au rang qui suit celui de votre meilleur vaisseau à bord (table plus bas). Jamais de Colossus stellaire, de Pionnier spatial, de Récupérateur ni de Collecteur solaire, qui ne comptent pas non plus pour le rang. Les vaisseaux trouvés rapportent leurs points militaires.
13. **Retard** : le retour est allongé de 2, 3 ou 5 fois la durée de maintien choisie, selon l'ampleur (normale, grande, énorme). Ce retard s'écoule **d'abord** : la flotte reste où elle est, puis vole vers sa base. Les talents qui changent la vitesse en vol n'y touchent pas. **Retour anticipé** : la durée du retour est divisée par 2, 3 ou 5, selon l'ampleur.
14. **Pirates** et **Inconnus** (les aliens) : un vrai combat contre une flotte calquée sur la vôtre. Pour chaque type de vaisseau, elle en aligne une part de votre nombre, tirée une fois pour toute la flotte (table plus bas), plus une escorte fixe. Les pirates arrondissent à l'inférieur, les Inconnus au supérieur. Les pirates combattent avec vos recherches de combat moins 3 niveaux, les Inconnus avec 3 niveaux de plus. Vous recevez un rapport de combat ; les survivants gardent leur cargaison, sans pillage. Les débris (10 % des vaisseaux détruits, des deux camps) restent sur l'espace lointain.
15. **Trou noir** : la flotte entière et sa cargaison sont perdues. **Rien** : la flotte rentre comme elle est partie.

### Taille des trouvailles
16. **Points d'expédition** = coût en métal + cristal des coques envoyées, divisé par 200 (arrondi à l'inférieur, **200 au minimum**), plafonné selon les points du **meilleur joueur humain** de l'univers (table plus bas). Le jeu affiche le plafond en vigueur, par exemple « jusqu'à 2,5k points dans cet univers ». Plus la flotte est grande, plus elle rapporte, jusqu'au plafond ; la durée de maintien ajoute ensuite son bonus (règle 7).

## Exemple chiffré

50 Cargos stellaires et 1 Éclaireur partent de [2:40:8] vers l'espace lointain [2:40:16], avec Propulseur Chimique 6, à 100 %, pour 3 heures de maintien. Le meilleur joueur de l'univers a 500 000 points.
- Distance : 1 000 + 5 × 8 = **1 040**. Vitesse de la flotte : celle du Cargo, 7 500 × 1,6 = 12 000. Trajet : **3 268 s** (54 min 28 s) à l'aller comme au retour.
- Hydrogène : 297 par trajet, soit 594 pour l'aller-retour, plus le maintien $\lceil 3 \times 2\,501 / 10 \rceil$ = 751 : **1 345** payés au départ. Ils voyagent dans les 1 250 005 de soute.
- Coût des coques : 50 × (6 000 + 6 000) + 1 000 = 601 000 en métal et cristal. Points d'expédition : 601 000 / 200 = **3 005**, sous le plafond de **6 000** (meilleur joueur sous 1 000 000 de points).
- Maintien de 3 heures : +30 %. Une trouvaille de ressources d'ampleur normale vaut de 10 × 3 005 × 1,3 = **39 065** à 50 × 3 005 × 1,3 = **195 325** en équivalent métal, et jusqu'à **781 300** pour une rencontre énorme. En cristal, la plus petite donne 19 532.
- Trouvaille moyenne : 35,7 × 3 005 × 1,3 ≈ **139 462**. Dans une zone intacte, le gain moyen par expédition vaut 40 % de cette trouvaille plus 17 % de sa moitié (les vaisseaux) : environ **67 639** en équivalent métal, pertes non comptées.
- Avec Cosmologie Appliquée 5 : jusqu'à 5 heures de maintien et **2** expéditions simultanées.

## Données détaillées

### Maintien et expéditions simultanées

| Cosmologie Appliquée | Maintien maximal | Expéditions simultanées |
|---|---|---|
| 1 | 1 h | 1 |
| 2 | 2 h | 1 |
| 3 | 3 h | 1 |
| 4 | 4 h | 2 |
| 6 | 6 h | 2 |
| 9 | 9 h | 3 |
| 12 | 12 h | 3 |
| 16 | 16 h | 4 |

### Bonus de maintien

| Maintien | Bonus de trouvaille |
|---|---|
| 1 h | +0 % |
| 2 h | +15 % |
| 3 h | +30 % |
| 4 h | +45 % |
| 6 h | +75 % |
| 9 h | +120 % |

### Chances de chaque résultat, selon l'état de la zone

| Résultat | Intacte | Exploitée | Épuisée |
|---|---|---|---|
| Ressources | 40 % | 30 % | 20 % |
| Rien | 26 % | 44,5 % | 63 % |
| Vaisseaux | 17 % | 12,75 % | 8,5 % |
| Retard | 7 % | 5,25 % | 3,5 % |
| Pirates | 5,5 % | 4,125 % | 2,75 % |
| Inconnus | 2,3 % | 1,725 % | 1,15 % |
| Retour anticipé | 2 % | 1,5 % | 1 % |
| Trou noir | 0,2 % | 0,15 % | 0,1 % |

La colonne « Intacte » est celle que le jeu affiche avant le départ sur une zone peu visitée. Certains talents font passer une part de « Rien » à « Ressources » (voir [L'arbre commun](/fr/dynasty/common-tree)).

### Ampleur des rencontres

| Ampleur | Chance | Facteur (nombre pair) | Retard | Retour anticipé |
|---|---|---|---|---|
| Normale | 89 % | 10 à 50 | + 2 × maintien | ÷ 2 |
| Grande | 10 % | 50 à 100 | + 3 × maintien | ÷ 3 |
| Énorme | 1 % | 100 à 200 | + 5 × maintien | ÷ 5 |

L'ampleur fixe le facteur d'une trouvaille de ressources ou de vaisseaux, l'allongement d'un retard, le raccourcissement d'un retour anticipé et la taille de la flotte ennemie.

### Ressource trouvée

| Ressource | Chance | Montant |
|---|---|---|
| Métal | 50 % | équivalent métal |
| Cristal | 33 % | équivalent métal ÷ 2 |
| Hydrogène | 17 % | équivalent métal ÷ 3 |

### Pirates et Inconnus

| Rencontre | Ampleur | Part typique | Part tirée | Escorte |
|---|---|---|---|---|
| Pirates | Normale | 30 % | 27 à 33 % | 5 Intercepteurs |
| Pirates | Grande | 50 % | 45 à 55 % | 3 Corvettes |
| Pirates | Énorme | 80 % | 72 à 88 % | 2 Cuirassés |
| Inconnus | Normale | 40 % | 36 à 44 % | 5 Assaillants |
| Inconnus | Grande | 60 % | 54 à 66 % | 3 Prédateurs |
| Inconnus | Énorme | 90 % | 81 à 99 % | 2 Annihilateurs |

Exemple : 100 Cuirassés rencontrent des pirates d'ampleur normale. La part tirée est entre 27 et 33 % ; à 30 %, la flotte pirate compte 30 Cuirassés et 5 Intercepteurs d'escorte.

### Plafond des points d'expédition

| Points du meilleur joueur | Plafond |
|---|---|
| moins de 10 000 | 200 |
| moins de 100 000 | 2 500 |
| moins de 1 000 000 | 6 000 |
| moins de 5 000 000 | 9 000 |
| moins de 25 000 000 | 12 000 |
| moins de 50 000 000 | 15 000 |
| moins de 75 000 000 | 18 000 |
| moins de 100 000 000 | 21 000 |
| 100 000 000 ou plus | 25 000 |

### Rang des vaisseaux trouvés

| Rang | Vaisseau |
|---|---|
| 1 | Éclaireur |
| 2 | Navette de fret |
| 3 | Intercepteur |
| 4 | Cargo stellaire |
| 5 | Assaillant |
| 6 | Corvette |
| 7 | Cuirassé |
| 8 | Prédateur |
| 9 | Frappe-orbital |
| 10 | Annihilateur |

Exemple : une flotte dont le meilleur vaisseau est un Cuirassé (rang 7) peut trouver jusqu'au Prédateur (rang 8). Une flotte sans vaisseau de cette table compte comme rang 1.

## Pièges fréquents

- **Rester plus longtemps rapporte, mais se paie** : +15 % de trouvaille par heure au-delà de la première, contre une flotte immobilisée plus longtemps, plus d'hydrogène sur place et un retard éventuel plus long. Les chances, elles, ne bougent pas.
- **Une expédition sur quatre ne rapporte rien** : « Rien » sort dans 26 % des cas dans une zone intacte, et 8 % des départs finissent en combat ou dans un trou noir.
- **Prévoyez de la soute** : une trouvaille de ressources qui ne rentre pas est perdue, et l'hydrogène du voyage occupe déjà une partie des soutes.
- **Changez de système** : l'espace lointain très fréquenté s'use dès 20 expéditions en 24 heures, quel que soit le joueur qui l'a visité. Dans une zone épuisée, « Rien » sort près de deux fois sur trois.
- **Un rappel annule tout** : la flotte rentre bredouille, après un retour aussi long que l'aller.
- **Le trou noir existe** : n'envoyez pas votre flotte principale.

## Pages liées

- [Les missions](/fr/fleet/missions)
- [Déplacements](/fr/fleet/movement)
- [Liste des vaisseaux](/fr/fleet/ships)
- [Liste des technologies](/fr/research/technologies)
- [Coordonnées](/fr/universe/coordinates)
- [Champs de ruines](/fr/combat/debris)
