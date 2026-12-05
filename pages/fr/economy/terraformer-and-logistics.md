---
wiki_id: 26
locale: "fr"
path: "economy/terraformer-and-logistics"
url: "https://wiki.dynastynova.com/fr/economy/terraformer-and-logistics"
title: "Modulateur planétaire et Centre logistique"
description: "Agrandir sa planète et ses entrepôts."
tags: ["economy"]
published: true
created: "2026-10-02T13:08:35.486Z"
updated: "2026-10-15T18:54:20.883Z"
game_version: "Serveur 2.1.0 · Client 3.1.0"
---

# Modulateur planétaire et Centre logistique

> **En bref** : deux bâtiments pour aller plus loin sur une planète. Le **Modulateur planétaire** ajoute des cases quand la planète est pleine. Le **Centre logistique** agrandit toute la capacité de stockage de 10 % par niveau et ouvre des places de garnison à vos alliés. Aucun des deux n'a de niveau maximal.
{.is-info}

<img src="/images/illustrations/facilities/modulateur-planetaire.jpg" width="180" alt="Modulateur planétaire"> <img src="/images/illustrations/facilities/centre-logistique.jpg" width="180" alt="Centre logistique">

## Règles

### Modulateur planétaire
1. Prérequis : **Assembleur moléculaire 1** et **Science Énergétique 12**. Pas de niveau maximal. Planètes seulement.
2. Chaque niveau ajoute **5 cases**, plus **1 case aux niveaux pairs**. Le Modulateur occupe lui-même une case par niveau : le gain net est de 4 cases aux niveaux impairs et de 5 aux niveaux pairs. Certains talents ajoutent une case de plus par niveau.
3. Coût du niveau 1 : **50 000 cristal et 100 000 hydrogène**, sans métal. Le coût double à chaque niveau.
4. Il demande aussi une **énergie requise** : 1 000 au niveau 1, doublée à chaque niveau. Elle n'est pas consommée : la production d'énergie de la planète doit simplement atteindre ce seuil au lancement.
5. Une planète **pleine** accepte toujours une montée de niveau du Modulateur, puisque c'est le seul moyen de libérer de la place.

### Centre logistique
6. Prérequis : **Calcul Quantique 2**. Pas de niveau maximal. Planètes seulement.
7. Chaque niveau agrandit la capacité de stockage de la planète de **10 %**, Base planétaire comprise, sans plafond : +100 % au niveau 10, +150 % au niveau 15. Ce bonus s'additionne à ceux d'alliance et de talents (voir [Le stockage](/fr/economy/storage)).
8. Coût du niveau 1 : **20 000 métal et 40 000 cristal**. Le coût double à chaque niveau.
9. **Places de garnison** : une planète accueille la flotte d'**1 allié** sans Centre logistique, et d'un allié de plus tous les 2 niveaux (1 + partie entière(niveau / 2)). Le bâtiment seul atteint le plafond de **8 places** au niveau 14 ; au-delà, un niveau n'ajoute que du stockage. Le talent d'alliance Garnisons étendues ajoute des places, toujours dans la limite de 8. Un allié occupe une seule place, quel que soit le nombre de ses flottes. L'effet ne vaut que pour la planète où le Centre est construit.

> **Paramètre d'univers** : les garnisons (et les opérations groupées) s'ouvrent univers par univers ; fermées, les places de garnison ne servent pas.
> Par défaut : **fermées** · Redline : **ouvertes**
{.is-info}

## Exemple chiffré

**Modulateur planétaire niveau 4** sur une planète de 163 cases
- Cases ajoutées : 5 + 6 + 5 + 6 = **22**. Le Modulateur en occupe 4 : **18 cases** de plus pour vos autres bâtiments, soit 185 cases au total.
- Coût total des 4 niveaux : 750 000 cristal et 1 500 000 hydrogène. Énergie requise pour lancer le niveau 4 : 8 000.

**Centre logistique niveau 3** avec un Dépôt d'alliages niveau 2 (40 000) et la Base planétaire (10 000)
- Bonus : +30 % sur 50 000, soit **65 000 métal**.

## Données détaillées

### Modulateur planétaire

| Niveau | Cristal | Hydrogène | Énergie requise | Cases ajoutées | Gain net | Cases ajoutées au total |
|---|---|---|---|---|---|---|
| 1 | 50 000 | 100 000 | 1 000 | +5 | +4 | 5 |
| 2 | 100 000 | 200 000 | 2 000 | +6 | +5 | 11 |
| 3 | 200 000 | 400 000 | 4 000 | +5 | +4 | 16 |
| 4 | 400 000 | 800 000 | 8 000 | +6 | +5 | 22 |
| 5 | 800 000 | 1 600 000 | 16 000 | +5 | +4 | 27 |
| 6 | 1 600 000 | 3 200 000 | 32 000 | +6 | +5 | 33 |
| 7 | 3 200 000 | 6 400 000 | 64 000 | +5 | +4 | 38 |
| 8 | 6 400 000 | 12 800 000 | 128 000 | +6 | +5 | 44 |
| 9 | 12 800 000 | 25 600 000 | 256 000 | +5 | +4 | 49 |
| 10 | 25 600 000 | 51 200 000 | 512 000 | +6 | +5 | 55 |
| 11 | 51 200 000 | 102 400 000 | 1 024 000 | +5 | +4 | 60 |
| 12 | 102 400 000 | 204 800 000 | 2 048 000 | +6 | +5 | 66 |
| 13 | 204 800 000 | 409 600 000 | 4 096 000 | +5 | +4 | 71 |
| 14 | 409 600 000 | 819 200 000 | 8 192 000 | +6 | +5 | 77 |
| 15 | 819 200 000 | 1 638 400 000 | 16 384 000 | +5 | +4 | 82 |

### Centre logistique

| Niveau | Métal | Cristal | Bonus de stockage | Places de garnison |
|---|---|---|---|---|
| 1 | 20 000 | 40 000 | +10 % | 1 |
| 2 | 40 000 | 80 000 | +20 % | 2 |
| 3 | 80 000 | 160 000 | +30 % | 2 |
| 4 | 160 000 | 320 000 | +40 % | 3 |
| 5 | 320 000 | 640 000 | +50 % | 3 |
| 6 | 640 000 | 1 280 000 | +60 % | 4 |
| 7 | 1 280 000 | 2 560 000 | +70 % | 4 |
| 8 | 2 560 000 | 5 120 000 | +80 % | 5 |
| 9 | 5 120 000 | 10 240 000 | +90 % | 5 |
| 10 | 10 240 000 | 20 480 000 | +100 % | 6 |
| 11 | 20 480 000 | 40 960 000 | +110 % | 6 |
| 12 | 40 960 000 | 81 920 000 | +120 % | 7 |
| 13 | 81 920 000 | 163 840 000 | +130 % | 7 |
| 14 | 163 840 000 | 327 680 000 | +140 % | 8 |
| 15 | 327 680 000 | 655 360 000 | +150 % | 8 |
| 16 | 655 360 000 | 1 310 720 000 | +160 % | 8 |

## Pièges fréquents

- **Le Modulateur coûte surtout de l'hydrogène** : 100 000 dès le niveau 1, puis le double à chaque niveau. Une planète froide le finance plus facilement.
- **L'énergie requise grimpe vite** : 512 000 au niveau 10, plus de 16 millions au niveau 15. Prévoyez vos centrales.
- **Le Centre logistique ne s'arrête pas au niveau 10** : chaque niveau ajoute toujours 10 %, mais son coût double à chaque fois.
- **Le Modulateur prend aussi de la place** : comptez le gain net, pas les cases ajoutées.

## Pages liées

- [Planètes : taille, température, type](/fr/universe/planets)
- [Le stockage](/fr/economy/storage)
- [Liste des bâtiments](/fr/economy/buildings)
- [L'énergie](/fr/economy/energy)
