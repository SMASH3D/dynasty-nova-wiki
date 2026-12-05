---
wiki_id: 54
locale: "fr"
path: "espionage/sensor-phalanx"
url: "https://wiki.dynastynova.com/fr/espionage/sensor-phalanx"
title: "Phalange de capteurs"
description: "Observer les flottes depuis une lune : portée, coût, ce qui est vu."
tags: ["espionage", "lune"]
published: true
created: "2026-10-02T13:09:29.181Z"
updated: "2026-12-05T17:08:38.595Z"
game_version: "Serveur 2.1.0 · Client 3.1.0"
---

# Phalange de capteurs

> **En bref** : la Phalange de capteurs se construit sur une lune. Elle balaie une planète de la même galaxie et montre toutes les flottes en route qui en partent ou s'y dirigent : composition, mission et horaires. Chaque balayage coûte 5 000 hydrogène, pris sur la lune.
{.is-info}

<img src="/images/illustrations/facilities/phalange-de-capteur.jpg" width="180" alt="Phalange de capteurs">

> **Paramètre d'univers** : le nombre de systèmes par galaxie peut être différent selon l'univers.
> Par défaut : **fixé à la création de l'univers** · Redline : **99 systèmes**
{.is-info}

## Règles

### Construire

1. La Phalange se construit **uniquement sur une lune**, après la **Base lunaire niveau 1**.
2. Le niveau N coûte 20 000 métal, 40 000 cristal et 20 000 hydrogène, multipliés par 2 à chaque niveau (× 2^(N − 1)). Elle n'a pas de niveau maximum : seules les cases de la lune la limitent.

### Balayer

3. La Phalange balaie une **planète** de la **même galaxie**, à portée. Elle ne peut **jamais viser une lune**.
4. **Portée** : un nombre de systèmes de part et d'autre de la lune, qui dépend du niveau **et de la taille de la galaxie** (formule ci-dessous). Plus la galaxie est petite, plus la portée est courte : à niveau égal, la part de la galaxie surveillée est à peu près la même, quelle que soit sa taille.
5. Sur une galaxie de 99 systèmes, comme sur Redline, chaque niveau ajoute au moins un système : portée 1 au niveau 1, 2 au niveau 2, 3 au niveau 3, 4 au niveau 4. Toute la galaxie est surveillée au niveau **16**.
6. La galaxie **boucle** sur ses systèmes : le dernier système est voisin du premier. Une lune proche d'un bord voit donc aussi les systèmes de l'autre bout.
7. La fiche de la Phalange affiche, niveau par niveau, sa portée, le nombre de systèmes surveillés et la part de la galaxie que cela représente.
8. Chaque balayage coûte **5 000 hydrogène**, pris sur la lune, même si aucune flotte n'est trouvée.
9. Un balayage refusé (hors de portée, autre galaxie, lune visée, hydrogène insuffisant) ne coûte rien.
10. Vous ne pouvez pas balayer si vous êtes en mode vacances.

### Ce que montre le balayage

11. Toutes les flottes **en route** qui ont la planète pour **départ ou destination**, à l'aller comme au retour, y compris les flottes ennemies : leurs **vaisseaux**, leur **mission**, leur départ et leur destination, et leurs **heures de départ et d'arrivée**. C'est le seul moyen de connaître l'heure de départ d'une flotte qui ne vous appartient pas : ailleurs, le jeu ne montre que son heure d'arrivée.
12. La **cargaison** reste invisible.
13. Les missions **Espionnage** et **Recyclage** n'apparaissent pas.
14. Les flottes qui partent de la **lune** de cette planète ou s'y rendent n'apparaissent pas non plus.
15. Le joueur balayé **n'est pas prévenu**.
16. Certains talents de dynastie modifient la Phalange (portée, coût, balayage prolongé, mémoire) ou la trompent : voir l'[Oracle](/fr/dynasty/classes/oracle) et l'[Ombre](/fr/dynasty/classes/shadow).

## Formule

$$ P = \max\left(1,\ \operatorname{arrondi}\left(\frac{(N^2 - 1) \times S}{499}\right),\ \min\left(N^2 - 1,\ \operatorname{arrondi}\left(\frac{N \times S}{99}\right)\right)\right) $$

- $P$ : portée, en systèmes de part et d'autre de la lune ;
- $N$ : niveau de la Phalange de capteurs ;
- $S$ : nombre de systèmes par galaxie dans l'univers (99 sur Redline) ;
- arrondi : à l'entier le plus proche, une demie vers le haut.

Systèmes surveillés = 2 × $P$ + 1 (le système de la lune compris), sans dépasser $S$.

## Exemple chiffré

Votre lune est en [3:50:8] avec une Phalange niveau 7, dans une galaxie de 99 systèmes.
- Portée : (7² − 1) × 99 / 499 = 9,52, arrondi à **10 systèmes** de part et d'autre (le second terme, 7 × 99 / 99 = 7, est plus petit). Soit les systèmes **40 à 60** de la galaxie 3 : 21 systèmes, 21 % de la galaxie.
- Vous pouvez balayer une planète en [3:58:5] pour 5 000 hydrogène.
- Une planète en [3:65:5] est hors de portée. Une planète en [4:50:5] est dans une autre galaxie : impossible.
- Près du bord, la portée continue de l'autre côté : depuis [3:5:8], la même Phalange couvre les systèmes **1 à 15** et **94 à 99**.

## Données détaillées

Portée sur une galaxie de 99 systèmes (Redline), jusqu'au niveau qui surveille toute la galaxie. La Phalange n'a pas de niveau maximum.

| Niveau | Portée (systèmes de chaque côté) | Systèmes surveillés | Part de la galaxie | Métal | Cristal | Hydrogène |
|---|---|---|---|---|---|---|
| 1 | 1 | 3 | 3 % | 20 000 | 40 000 | 20 000 |
| 2 | 2 | 5 | 5 % | 40 000 | 80 000 | 40 000 |
| 3 | 3 | 7 | 7 % | 80 000 | 160 000 | 80 000 |
| 4 | 4 | 9 | 9 % | 160 000 | 320 000 | 160 000 |
| 5 | 5 | 11 | 11 % | 320 000 | 640 000 | 320 000 |
| 6 | 7 | 15 | 15 % | 640 000 | 1 280 000 | 640 000 |
| 7 | 10 | 21 | 21 % | 1 280 000 | 2 560 000 | 1 280 000 |
| 8 | 12 | 25 | 25 % | 2 560 000 | 5 120 000 | 2 560 000 |
| 9 | 16 | 33 | 33 % | 5 120 000 | 10 240 000 | 5 120 000 |
| 10 | 20 | 41 | 41 % | 10 240 000 | 20 480 000 | 10 240 000 |
| 11 | 24 | 49 | 49 % | 20 480 000 | 40 960 000 | 20 480 000 |
| 12 | 28 | 57 | 58 % | 40 960 000 | 81 920 000 | 40 960 000 |
| 13 | 33 | 67 | 68 % | 81 920 000 | 163 840 000 | 81 920 000 |
| 14 | 39 | 79 | 80 % | 163 840 000 | 327 680 000 | 163 840 000 |
| 15 | 44 | 89 | 90 % | 327 680 000 | 655 360 000 | 327 680 000 |
| 16 | 51 | 99 | 100 % | 655 360 000 | 1 310 720 000 | 655 360 000 |

## Pièges fréquents

- **Une flotte stationnée sur une lune échappe à la Phalange** : une lune ne se balaie pas, et le trafic de la lune n'apparaît pas sur le balayage de sa planète.
- **Le balayage est payé même vide** : 5 000 hydrogène à chaque fois.
- **Prévoir l'hydrogène sur la lune** : le coût est prélevé sur la lune, qui ne produit rien. Apportez-y l'hydrogène par transport.
- **Pas de balayage d'une autre galaxie**, quel que soit le niveau.
- **La portée dépend de l'univers** : dans une galaxie plus petite que Redline, le même niveau voit moins de systèmes. Lisez la fiche du bâtiment dans votre univers.

## Pages liées

- [Les lunes](/fr/universe/moons)
- [Porte de saut](/fr/fleet/jump-gate)
- [Espionner](/fr/espionage/spying)
- [Coordonnées](/fr/universe/coordinates)
