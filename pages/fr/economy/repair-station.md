---
wiki_id: 25
locale: "fr"
path: "economy/repair-station"
url: "https://wiki.dynastynova.com/fr/economy/repair-station"
title: "Station de réparation"
description: "Récupérer une part des vaisseaux détruits en défense."
tags: ["economy"]
published: true
created: "2026-10-02T13:08:33.619Z"
updated: "2026-12-22T10:11:26.005Z"
game_version: "Serveur 2.1.0 · Client 3.1.0"
---

# Station de réparation

> **En bref** : après un combat où votre planète a perdu des vaisseaux en défense, la Station de réparation en récupère une partie et vous les rend réparés, au bout de 30 minutes à 12 heures. La part récupérée augmente avec son niveau. Elle n'occupe aucune case.
{.is-info}

> **Paramètre d'univers** : la part récupérée dépend du taux de débris de l'univers, et la durée de réparation de sa vitesse de chantier.
> Par défaut : débris **30 %**, chantier **×1** · Redline : débris **30 %**, chantier **×1**
{.is-info}

<img src="/images/illustrations/facilities/station-de-reparation.jpg" width="180" alt="Station de réparation">

## Règles

1. La Station intervient après **tout combat où votre planète défend et perd des vaisseaux**, que vous gagniez ou perdiez le combat.
2. Elle récupère une part des vaisseaux détruits : **part = coefficient du niveau × (1 − taux de débris)**. Le coefficient va de 45 % au niveau 1 à 57 % à partir du niveau 18 ; il ne monte plus au-delà du niveau 20. Certains talents l'augmentent.
3. La part s'applique **à chaque type de vaisseau séparément**, arrondie à l'inférieur : quelques pertes peuvent ne rien rapporter.
4. **Il n'y a pas de tirage** : la part est fixe.
5. **Durée** : la Station répare **10 points de structure par seconde et par niveau**, doublés à chaque niveau d'**Assembleur moléculaire** et multipliés par la vitesse de chantier de l'univers. La durée est comprise entre **30 minutes et 12 heures**. Certains talents accélèrent la réparation et abaissent la durée minimale. Tous les vaisseaux d'un même combat reviennent en même temps, d'un seul bloc.
6. Pendant la réparation, les vaisseaux sont **hors de la planète** : ils ne défendent pas, ne peuvent être ni détruits ni pillés et ne comptent pas dans vos flottes. Ils **restent comptés dans vos points**, puisque vous ne les avez jamais perdus. Ils reviennent intacts.
7. Une réparation **ne peut pas être annulée**. Vous pouvez en revanche **abandonner** tout ou partie des vaisseaux en réparation, depuis la page Flotte de la planète (« Réparations en cours ») : ils sont perdus définitivement, sans ressource rendue ni champ de débris, et vos points baissent d'autant.
8. Tant qu'une de vos Stations répare des vaisseaux, vous ne pouvez pas passer en [mode vacances](/fr/players/vacation-mode) : attendez la fin de la réparation ou abandonnez les vaisseaux.
9. Démolir la Station n'interrompt pas une réparation en cours.
10. Les vaisseaux récupérés apparaissent dans les **pertes** du rapport de combat, avec une mention.
11. La Station **n'occupe aucune case** et ne consomme pas d'énergie en fonctionnement ; l'énergie n'est qu'un seuil requis pour la construire.
12. Les **défenses** ne sont pas concernées : elles ont leur propre reconstruction (voir [Reconstruction des défenses](/fr/combat/defense-rebuild)).

### Ce que voient les autres joueurs

13. Les vaisseaux en réparation n'apparaissent pas dans la flotte d'un [rapport d'espionnage](/fr/espionage/spy-report), mais le rapport a une section **Station de réparation**, lue par paliers :
    - dès le palier **Flotte** (3) : la station est vide ou occupée ;
    - dès le palier **Bâtiments** (7) : l'heure de retour en service de chaque réparation ;
    - avec le talent **Lecture de combat** de l'[Ombre](/fr/dynasty/classes/shadow) : ces heures dès le palier Flotte, et les vaisseaux que ramène chaque réparation (arrondis si la cible a Flotte voilée).
14. Un **Mouchard** laissé en orbite envoie un rapport quand une réparation revient en service, comme pour un départ ou un retour de flotte.
15. Si le propriétaire quitte l'univers sans délai de grâce (exclusion par l'équipe, ou adversaire contrôlé par le jeu retiré), les vaisseaux encore en réparation sont détruits : leur coût part dans le champ de débris de la planète, au taux de débris de l'univers, avec les pertes de l'abandon.

## Exemple chiffré

Vous perdez **100 Intercepteurs** en défense, avec une Station de réparation niveau 4, sur Redline :
- Part récupérée : 50 % × (1 − 30 %) = **35 %**, soit **35 Intercepteurs**.
- Structure à réparer : 35 × 4 000 = 140 000. Vitesse : 10 × 4 = 40 par seconde, soit 3 500 secondes : environ **58 minutes**.
- Avec un Assembleur moléculaire niveau 1, la vitesse double (80 par seconde) : 1 750 secondes, relevées au minimum de **30 minutes** (1 800 secondes).
- Si vous n'aviez perdu que 2 Intercepteurs : 35 % de 2 = 0,7, arrondi à **0** : rien n'est récupéré.

## Données détaillées

| Niveau | Coefficient | Part récupérée (débris 30 %) |
|---|---|---|
| 1 | 45 % | 31,5 % |
| 2 | 48 % | 33,6 % |
| 3 | 49 % | 34,3 % |
| 4 | 50 % | 35 % |
| 5 | 51 % | 35,7 % |
| 6 | 52 % | 36,4 % |
| 7 | 53 % | 37,1 % |
| 8 | 53 % | 37,1 % |
| 9 | 54 % | 37,8 % |
| 10 | 54 % | 37,8 % |
| 11 | 55 % | 38,5 % |
| 12 | 55 % | 38,5 % |
| 13 | 55 % | 38,5 % |
| 14 | 56 % | 39,2 % |
| 15 | 56 % | 39,2 % |
| 16 | 56 % | 39,2 % |
| 17 | 56 % | 39,2 % |
| 18 | 57 % | 39,9 % |
| 19 | 57 % | 39,9 % |
| 20 | 57 % | 39,9 % |

Au-delà du niveau 20, le coefficient reste à 57 %. Prérequis : Dock orbital 2. Coût du niveau 1 : 200 métal, 50 hydrogène, 50 énergie requise ; le coût est multiplié par 5 à chaque niveau, l'énergie requise par 2,5. Pas de niveau maximal.

### Durée de réparation

$$
\text{durée} = \frac{S}{10 \times N \times 2^{A} \times v}
$$

- $S$ : points de structure de tous les vaisseaux récupérés lors du combat ;
- $N$ : niveau de la Station de réparation ;
- $A$ : niveau de l'Assembleur moléculaire ;
- $v$ : vitesse de chantier de l'univers.

La durée est arrondie à la seconde supérieure, puis raccourcie par les talents qui accélèrent la réparation, et enfin ramenée entre 30 minutes (moins avec certains talents) et 12 heures. La fiche de la Station dans le jeu donne sa cadence au niveau actuel et au niveau suivant.

| Niveau | Points de structure par seconde (Assembleur 0) | Durée pour 1 000 000 de points (Assembleur 0, chantier ×1) |
|---|---|---|
| 1 | 10 | 12 h 00 min (plafond) |
| 2 | 20 | 12 h 00 min (plafond) |
| 3 | 30 | 9 h 15 min |
| 4 | 40 | 6 h 56 min |
| 5 | 50 | 5 h 33 min |
| 6 | 60 | 4 h 37 min |
| 7 | 70 | 3 h 58 min |
| 8 | 80 | 3 h 28 min |
| 9 | 90 | 3 h 05 min |
| 10 | 100 | 2 h 46 min |
| 11 | 110 | 2 h 31 min |
| 12 | 120 | 2 h 18 min |
| 13 | 130 | 2 h 08 min |
| 14 | 140 | 1 h 59 min |
| 15 | 150 | 1 h 51 min |
| 16 | 160 | 1 h 44 min |
| 17 | 170 | 1 h 38 min |
| 18 | 180 | 1 h 32 min |
| 19 | 190 | 1 h 27 min |
| 20 | 200 | 1 h 23 min |

## Pièges fréquents

- **Les petites pertes ne rapportent rien** : l'arrondi se fait par type de vaisseau.
- **Les vaisseaux en réparation ne vous défendent pas** : une nouvelle attaque pendant ce temps trouve une orbite plus vide.
- **Le retour se lit** : un espion qui atteint le palier Bâtiments connaît l'heure exacte où vos vaisseaux reviennent ; une attaque peut être calée juste avant.
- **Une réparation bloque le mode vacances** : abandonner les vaisseaux est le seul moyen de partir avant la fin.
- **Le coût grimpe très vite** : ×5 par niveau, pour un coefficient qui ne gagne que quelques points.

## Pages liées

- [Liste des vaisseaux](/fr/fleet/ships)
- [Lire un rapport de combat](/fr/combat/battle-report)
- [Lire un rapport d'espionnage](/fr/espionage/spy-report)
- [Champs de ruines](/fr/combat/debris)
- [Reconstruction des défenses](/fr/combat/defense-rebuild)
- [Mode vacances](/fr/players/vacation-mode)
