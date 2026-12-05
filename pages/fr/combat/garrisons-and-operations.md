---
locale: "fr"
path: "combat/garrisons-and-operations"
url: "https://wiki.dynastynova.com/fr/combat/garrisons-and-operations"
title: "Garnisons et opérations groupées"
description: "Défendre un allié avec une garnison, attaquer à plusieurs avec une opération groupée."
tags: ["combat"]
published: false
---

# Garnisons et opérations groupées

> **En bref** : une **garnison** est une flotte que vous envoyez monter la garde chez un membre de votre alliance : elle combat à ses côtés si sa planète ou sa lune est attaquée. Une **opération groupée** réunit plusieurs joueurs de l'alliance en une seule flotte d'attaque, qui frappe en une fois. Dans les deux cas, il n'y a qu'un combat, et chacun y combat avec ses propres recherches et talents.
{.is-info}

> **Paramètre d'univers** : les garnisons, les appels à l'aide et les opérations groupées s'ouvrent univers par univers, ensemble.
> Par défaut : **fermés** · Redline : **à confirmer**
{.is-info}

## Règles

### Qui peut le faire
1. Il faut être membre d'une alliance, après sa période d'intégration, et l'hôte aussi. Les membres d'une alliance liée par un **pacte d'alliance** peuvent aussi venir en garnison et rejoindre une opération.
2. La **station d'alliance** ouvre l'accès : palier 1 pour les garnisons et les appels à l'aide, palier 2 pour les opérations groupées.

### La garnison (mission Garnison)
3. La garnison part vers une planète ou une lune de l'hôte pour une **durée de garde** choisie au départ : **1, 2, 4, 8, 12 ou 24 h**. À l'échéance, elle rentre seule ; son propriétaire peut la rappeler à tout moment, et l'hôte peut la renvoyer.
4. La garde consomme de l'hydrogène, payé au départ avec le vol. Les heures non tenues (rappel ou renvoi) sont remboursées.
5. **Places** : une planète ou une lune accueille $1 + \lfloor L / 2 \rfloor$ garnisons, plus celles du talent d'alliance Garnisons étendues, **8 au plus**. Une place correspond à un joueur : ses flottes chez le même hôte comptent une fois.
   - $L$ : niveau du Centre logistique de la planète ou de la lune qui accueille.
6. L'hôte choisit, corps par corps, qui il accueille : **Ouverte** (son alliance et ses alliés, par défaut), **Alliance seule**, **Sur appel** (seulement pendant un appel à l'aide) ou **Fermée**.
7. Une garnison ne peut ni attaquer, ni transporter, et l'hôte ne peut pas s'en servir. Elle n'est jamais pillée.

### Au combat
8. À chaque attaque sur le corps gardé, l'hôte, ses défenses et toutes les garnisons présentes combattent ensemble, en **un seul combat** (voir [Déroulement d'un combat](/fr/combat/how-combat-works), règles 20 à 22). Une destruction de lune les affronte aussi.
9. Chaque garnison combat avec les recherches, Doctrines et talents **de son propriétaire**.
10. Les vaisseaux détruits d'une garnison laissent des débris dans le champ de l'hôte. La [Station de réparation](/fr/economy/repair-station) **de l'hôte** en récupère la même part que pour les siens, et les rend aussitôt à la garnison. Le talent d'alliance **Rempart commun** ajoute **10 points** à cette part pour la garnison d'un allié.
11. Chaque propriétaire de garnison reçoit le [rapport de combat](/fr/combat/battle-report) du côté du défenseur.

### L'appel à l'aide
12. Face à une flotte hostile en approche, le joueur peut **appeler à l'aide** : l'appel apparaît dans le canal de l'alliance et dans la cloche de chaque membre. Sans attaque en cours, **Demander une garde** ouvre un appel de **2 heures**.

### L'opération groupée
13. N'importe quel membre peut ouvrir une opération et en devenir le **chef d'opération** : il fixe la cible (planète ou lune), l'heure de départ et qui peut la rejoindre.
14. **Rassemblement** : les participants envoient leur flotte sur une planète du chef (mission Opération groupée), entre **30 minutes et 12 heures** avant le départ. En formation, ces flottes défendent cette planète comme une garnison.
15. Au départ, toute la formation vole **en une seule flotte**, à la vitesse du vaisseau le plus lent, et frappe en une fois.
16. Mode **Rendez-vous sur la cible** : chacun part de chez lui, en **2 vagues au plus**, et tout le groupe frappe à la même seconde. Une vague plus lente peut repousser l'impact d'au plus **30 %** du vol restant.
17. **Places** : **3 joueurs** chef compris, puis 4, 6, 8 ou 10 avec le talent d'alliance Coordination offensive.
18. Chaque participant combat avec ses propres recherches et talents. Le [butin](/fr/combat/plunder) se partage au prorata des points militaires engagés (règles 11 à 14 du pillage), puis chacun rentre directement chez lui.
19. **Limite d'attaques** : une opération compte pour **2 attaques** sur un budget propre à l'alliance contre ce joueur, égal à la [limite d'attaques](/fr/players/attack-limit) de l'univers (doublé quand les deux alliances sont en guerre). Une alliance lance au plus **2 opérations par 24 h** contre un même joueur. Ce budget ne touche pas les attaques solo de ses membres.

### Talents d'alliance de la doctrine
20. Garnisons étendues : **+1 place** par niveau (2 niveaux). Garde économe : **25 %** d'hydrogène de garde en moins par niveau (2 niveaux). Réseau d'alerte : **+10 %** de vitesse par niveau pour une flotte qui répond à un appel à l'aide (2 niveaux). Rempart commun : **+10 points** de récupération pour les garnisons.
21. Coordination offensive : 4, 6, 8 puis 10 participants (4 niveaux). Mobilisation rapide : rassemblement minimum réduit de **10 minutes** par niveau (2 niveaux). Commandement interstellaire : **+10 %** de vitesse sur le vol d'assaut.

## Exemple chiffré

**Places de garnison**
- Planète sans Centre logistique : 1 + 0 = **1** place.
- Centre logistique niveau 4 : 1 + 2 = **3** places ; avec Garnisons étendues niveau 2 : **5**.
- Centre logistique niveau 10 : **6** places. Dès le niveau 14, le bâtiment seul atteint le plafond de **8**.

**Limite d'attaques** (univers par défaut, 6 attaques par 24 h)
- Une opération en consomme 2 sur le budget de l'alliance : il en resterait 4, mais l'alliance ne peut lancer qu'**une seconde opération** contre ce joueur dans les 24 h.
- En guerre, le budget passe à 12 ; le plafond de 2 opérations par 24 h ne change pas.

## Pièges fréquents

- **Une garnison n'empêche pas le pillage de l'hôte** : si le camp défenseur perd, le stock de l'hôte est pillé comme d'habitude.
- **Arriver après l'impact ne sert à rien** : seules les garnisons déjà en garde au moment de l'attaque combattent.
- **Une garnison prend un emplacement de flotte** à son propriétaire pendant toute la garde.

## Pages liées

- [Déroulement d'un combat](/fr/combat/how-combat-works)
- [Lire un rapport de combat](/fr/combat/battle-report)
- [Pillage](/fr/combat/plunder)
- [Limite d'attaques](/fr/players/attack-limit)
- [Station de réparation](/fr/economy/repair-station)
