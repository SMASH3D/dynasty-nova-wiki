---
wiki_id: 201
locale: "fr"
path: "fleet/orbit"
url: "https://wiki.dynastynova.com/fr/fleet/orbit"
title: "Mise en orbite"
description: "Mettre sa flotte et sa cargaison à l'abri en orbite de sa base : durées, coût en hydrogène, rappel et limites."
tags: ["fleet"]
published: true
updated: "2026-12-13T17:24:27.674Z"
created: "2026-12-13T17:24:26.308Z"
---

# Mise en orbite

> **En bref** : la Mise en orbite fait monter une flotte et sa cargaison en orbite de la base qu'elle quitte, hors de portée d'un raid, pour une durée choisie. La montée et la descente durent 5 minutes chacune. Seul le séjour coûte de l'hydrogène : la consommation de base de la flotte divisée par 50, par heure. C'est la façon de mettre sa flotte à l'abri quand on n'a pas d'autre base ou pas de lune.
{.is-info}

> **Paramètre d'univers** : la mission peut être ouverte ou fermée, et ses durées, son coût et ses délais peuvent être différents selon l'univers.
> Par défaut : **ouverte**, durées **1, 2, 4 et 8 h**, coût **consommation de base ÷ 50 par heure**, montée et descente **5 min**, refus sous attaque **30 min** avant l'impact · Redline : **identique**
{.is-info}

## Règles

1. La mission se lance depuis la page Flotte, tuile **Orbite**. La cible est la base de départ elle-même : il n'y a pas de destination à choisir. Une lune se met en orbite d'elle-même comme une planète.
2. Vous choisissez la **durée du séjour** parmi celles de l'univers : 1, 2, 4 ou 8 h par défaut.
3. La **montée** dure 5 minutes, quelle que soit la vitesse choisie ; la **descente** aussi. Aucun talent de vitesse ne les raccourcit.
4. **Hydrogène** : il n'y a pas d'hydrogène de vol. Seul le séjour est payé, au départ :

   $$H = \left\lceil \frac{h \times C}{50} \right\rceil$$

   - $H$ : hydrogène payé au départ ;
   - $h$ : durée du séjour, en heures ;
   - $C$ : somme des consommations de base des vaisseaux envoyés (consommation × nombre, voir [Liste des vaisseaux](/fr/fleet/ships)).

   Aucun talent d'économie de carburant ni bonus d'alliance ne baisse ce coût. Cet hydrogène occupe de la place dans les soutes, comme tout carburant : le talent *Soute à carburant* du [Navigateur](/fr/dynasty/classes/navigator) réduit cette place, jamais le montant.
5. **Cargaison** : la flotte emporte ce que ses soutes contiennent, en plus de l'hydrogène du séjour. Ce qui est en orbite ne peut pas être pillé.
6. En orbite, la flotte **ne combat pas** et ne pille rien. Elle ne défend pas sa base : une attaque qui arrive pendant le séjour trouve la base sans cette flotte.
7. **Refus sous attaque** : la montée est refusée si une attaque que vous voyez arriver frappe la base dans les **30 minutes**. Pour fuir une attaque déjà annoncée, il reste les autres missions et les talents du Navigateur et de l'Oracle.
8. **Rappel** : le bouton **Redescendre** ramène la flotte.
   - Pendant la montée, elle redescend en autant de temps qu'elle a déjà monté, et **tout** l'hydrogène du séjour vous est rendu.
   - En orbite, elle redescend en 5 minutes, et l'hydrogène des **heures entières** qu'elle ne passera pas vous est rendu. Une heure commencée est due.
9. À la fin du séjour, la flotte redescend seule en 5 minutes et décharge sa cargaison. Un rapport **Retour d'orbite** l'annonce.
10. La flotte occupe un **emplacement de flotte** jusqu'à son retour. Comme toute flotte, elle part d'une base dotée d'un Dock orbital et revient sur une base qui doit encore être à vous, avec un Dock orbital, sinon elle est perdue (voir [Déplacements](/fr/fleet/movement)).
11. La mission n'est **pas discrète** : une phalange de capteurs voit la montée, le séjour et la descente.

## Exemple chiffré

100 Cuirassés et 20 Cargos stellaires montent en orbite pour **4 heures**.
- Consommation de base : 100 × 500 + 20 × 50 = **51 000**.
- Hydrogène du séjour : 4 × 51 000 / 50 = **4 080**, payé au départ.
- Soutes (sans Technologie Hyperespace) : 100 × 1 500 + 20 × 25 000 = 650 000. Il reste 650 000 − 4 080 = **645 920** pour la cargaison.
- La flotte est absente 5 min + 4 h + 5 min, soit **4 h 10 min**.
- Rappelée alors qu'il lui reste 2 h 30 de séjour : 2 heures entières ne seront pas passées, et **2 040** hydrogène vous sont rendus (4 080 × 2 / 4). Elle est à quai 5 minutes plus tard.

Pour comparer : la même flotte en [expédition](/fr/fleet/expeditions) de 4 heures paierait 4 × 51 000 / 10 = 20 400 hydrogène de maintien, plus l'aller et le retour.

## Données détaillées

| | Mise en orbite |
|---|---|
| Cible | La base de départ (planète ou lune) |
| Durées | 1, 2, 4 ou 8 h (réglage d'univers) |
| Montée, descente | 5 min chacune, fixes |
| Hydrogène | Séjour seul : consommation de base × heures / 50, arrondi au supérieur |
| Combat, pillage | Aucun |
| Rappel | **Redescendre** : tout rendu pendant la montée, heures entières restantes rendues en orbite |
| Refusée | Si une attaque visible frappe la base dans les 30 min |
| Visible à la phalange | Oui |
| Rapport | Retour d'orbite |

## Pièges fréquents

- **Partez avant l'alerte** : la montée est refusée dans les 30 minutes qui précèdent une attaque annoncée. La mise en orbite se prépare avant de se déconnecter, pas au dernier moment.
- **Les défenses restent au sol** : seule la flotte monte. Une base vide de flotte reste attaquable, et ses ressources non chargées peuvent être pillées.
- **Chargez la cargaison** : ce qui reste au sol n'est pas protégé. Les soutes doivent contenir l'hydrogène du séjour en plus de la cargaison.
- **Une heure commencée est due** : rappelée après 10 minutes en orbite sur un séjour de 1 h, la flotte ne rend rien.
- **Choisissez la durée de votre absence** : une flotte redescendue avant votre retour est de nouveau à quai, donc exposée.

## Pages liées

- [Les missions](/fr/fleet/missions)
- [Déplacements](/fr/fleet/movement)
- [Expéditions](/fr/fleet/expeditions)
- [Liste des vaisseaux](/fr/fleet/ships)
- [Navigateur](/fr/dynasty/classes/navigator)
