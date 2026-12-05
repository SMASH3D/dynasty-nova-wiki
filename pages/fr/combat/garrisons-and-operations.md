---
wiki_id: 192
locale: "fr"
path: "combat/garrisons-and-operations"
url: "https://wiki.dynastynova.com/fr/combat/garrisons-and-operations"
title: "Garnisons et opérations groupées"
description: "Défendre un allié avec une garnison, attaquer à plusieurs avec une opération groupée."
tags: ["combat"]
published: false
updated: "2026-12-05T17:10:30.115Z"
created: "2026-12-05T17:10:28.616Z"
---

# Garnisons et opérations groupées

> **En bref** : une **garnison** est une flotte que vous envoyez monter la garde chez un membre de votre alliance : elle combat à ses côtés si sa planète ou sa lune est attaquée. Une **opération groupée** réunit plusieurs joueurs de l'alliance en une seule attaque, qui frappe en une fois. Dans les deux cas, il n'y a qu'un combat, et chacun y combat avec ses propres recherches et talents.
{.is-info}

> **Paramètre d'univers** : les garnisons, les appels à l'aide et les opérations groupées s'ouvrent univers par univers, ensemble. Tous les univers existants au 9 novembre 2026 les ont ouverts ; un univers créé ensuite naît fermé.
> Par défaut : **fermés** · Redline : **ouverts**
{.is-info}

## Règles

### Qui peut le faire
1. Il faut être membre d'une alliance, après sa période d'intégration, et l'hôte aussi. Les membres d'une alliance liée par un **pacte d'alliance** en vigueur depuis **24 h** peuvent aussi venir en garnison et rejoindre une opération.
2. La **station d'alliance** ouvre l'accès : palier 1 pour les garnisons et les appels à l'aide, palier 2 pour les opérations groupées. C'est la station de l'hôte qui compte pour une garnison, celle du chef d'opération pour une opération : un allié la rejoint même si sa propre station n'est pas au palier 2.
3. On ne peut pas monter la garde chez un joueur sous protection des nouveaux arrivants, sauf si l'on en bénéficie soi-même.

### La garnison (mission Garnison)
4. La garnison part vers une planète ou une lune de l'hôte pour une **durée de garde** choisie au départ : **1, 2, 4, 8, 12 ou 24 h**. À l'échéance, elle rentre seule ; son propriétaire peut la rappeler à tout moment, et l'hôte peut la renvoyer.
5. **Hydrogène de garde**, payé au départ avec l'aller et le retour :
$$H = \left\lceil \frac{h \times C}{10} \right\rceil$$
   - $h$ : durée de garde en heures ; $C$ : consommation totale des vaisseaux de la flotte (voir [Liste des vaisseaux](/fr/fleet/ships)).
   - Le talent d'alliance Garde économe retire 25 % par niveau. Rappelée ou renvoyée, la garnison récupère la part des heures non tenues.
6. **Places** : une planète ou une lune accueille $1 + \lfloor L / 2 \rfloor$ garnisons, plus celles du talent d'alliance Garnisons étendues, **8 au plus**. Une place correspond à un joueur : ses flottes chez le même hôte comptent une fois.
   - $L$ : niveau du Centre logistique de la planète ou de la lune qui accueille.
7. L'hôte choisit, corps par corps, qui il accueille : **Ouverte** (son alliance et ses alliés, par défaut), **Alliance seule**, **Sur appel** (seulement pendant un appel à l'aide) ou **Fermée**.
8. Une garnison rentre aussitôt si l'un des deux quitte l'alliance, si l'alliance est dissoute, si le pacte prend fin, si l'hôte abandonne la planète ou passe en mode vacances.

### Au combat
9. À chaque attaque sur le corps gardé, l'hôte, ses défenses et toutes les garnisons en garde au moment de l'impact combattent ensemble, en **un seul combat** (voir [Déroulement d'un combat](/fr/combat/how-combat-works), règles 20 à 22). Les flottes en formation sur la planète de ralliement d'une opération la défendent de la même façon. Une destruction de lune les affronte aussi.
10. Chaque garnison combat avec les recherches, Doctrines et talents **de son propriétaire**.
11. Les vaisseaux détruits d'une garnison laissent des débris dans le champ de l'hôte. La [Station de réparation](/fr/economy/repair-station) **de l'hôte** en récupère la même part que pour les siens, et les rend aussitôt à la garnison. Le talent d'alliance **Rempart commun** de l'hôte ajoute **10 points** à cette part pour la garnison d'un allié.
12. Le pillage ne touche que le stock de la planète attaquée : la garnison ne perd que ses vaisseaux détruits.
13. Chaque propriétaire de garnison reçoit le [rapport de combat](/fr/combat/battle-report) du côté du défenseur.

### L'appel à l'aide
14. Face à une flotte hostile en approche, le joueur peut **appeler à l'aide** : l'appel apparaît dans le canal de l'alliance et dans la cloche de chaque membre. Il montre l'attaquant, jamais le nombre de vaisseaux. Sans attaque en cours, **Demander une garde** ouvre un appel de **2 heures**.
15. Un seul appel ouvert par planète ou lune, et **3 appels au plus par membre sur 24 h glissantes**. Un appel retiré reste compté.

### L'opération groupée
16. N'importe quel membre peut ouvrir une opération et en devenir le **chef d'opération**, avec ses vaisseaux à quai : il fixe la cible (planète ou lune), le point de ralliement (une de ses planètes), l'heure de départ et qui peut la rejoindre.
17. **Rassemblement** : les participants envoient leur flotte au ralliement (mission Opération groupée), entre **30 minutes et 12 heures** avant le départ. Une garnison ou des vaisseaux déjà sur place se mettent en formation sans voler. L'hydrogène de l'assaut et du retour est réservé à l'avance, compté à pleine vitesse ; le surplus est rendu au départ.
18. **Départ** : il faut au moins **2 participants** en formation. Avant le départ, un participant peut se retirer, le chef peut le renvoyer ou tout annuler ; après, seul le chef peut rappeler l'opération. Si le chef quitte l'alliance, l'opération est annulée. La protection des nouveaux arrivants est vérifiée pour chaque participant, à l'ouverture, en rejoignant et au départ.
19. Toute la formation vole **en un seul vol**, de la durée du trajet le plus long de la formation, et frappe en une fois. Chaque flotte garde les bonus de vitesse de son propriétaire, plus le Commandement interstellaire de l'alliance du chef.
20. Mode **Rendez-vous sur la cible** : chacun part de chez lui, en **2 vagues au plus**, et tout le groupe frappe à la même seconde. La première vague doit partir dans le délai fixé ; une vague plus rapide est ralentie ; une vague plus lente peut repousser l'impact d'au plus **30 %** du vol restant. Le chef rappelle tout le groupe.
21. **Places** : **3 joueurs** chef compris, puis 4, 6, 8 ou 10 avec le talent d'alliance Coordination offensive.
22. Chaque participant combat avec ses propres recherches et talents. Le [butin](/fr/combat/plunder), pris seulement en cas de victoire, se partage selon la valeur des vaisseaux engagés (règles 11 à 14 du pillage), puis chacun rentre directement chez lui.
23. **Limite d'attaques** : contre un joueur, une opération compte pour **2 attaques** sur un budget propre à chaque alliance engagée, égal à la [limite d'attaques](/fr/players/attack-limit) de l'univers (doublé quand les deux alliances sont en guerre). Ce budget ne touche pas les attaques solo des membres. Une alliance lance au plus **2 opérations par 24 h** contre une même cible ; contre l'IA, seule cette limite s'applique.

### Talents d'alliance de la doctrine
24. Ceux de l'**hôte** : Garnisons étendues, **+1 place** par niveau (2 niveaux) ; Rempart commun, **+10 points** de récupération pour les garnisons.
25. Ceux du **propriétaire de la garnison** : Garde économe, **25 %** d'hydrogène de garde en moins par niveau (2 niveaux) ; Réseau d'alerte, **+10 %** de vitesse par niveau pour une flotte qui répond à un appel à l'aide (2 niveaux).
26. Ceux de l'**opération** : Coordination offensive, 4, 6, 8 puis 10 participants (4 niveaux) ; Mobilisation rapide, rassemblement minimum réduit de **10 minutes** par niveau (2 niveaux) ; Commandement interstellaire, **+10 %** de vitesse sur le vol d'assaut.

## Exemple chiffré

**Places de garnison**
- Planète sans Centre logistique : 1 + 0 = **1** place.
- Centre logistique niveau 4 : 1 + 2 = **3** places ; avec Garnisons étendues niveau 2 : **5**.
- Centre logistique niveau 10 : **6** places. Dès le niveau 14, le bâtiment seul atteint le plafond de **8**.

**Hydrogène de garde** : 20 Cuirassés (consommation 500 chacun, soit 10 000) pour 8 h.
- 8 × 10 000 / 10 = **8 000** hydrogène, en plus du vol.
- Avec Garde économe niveau 2 (−50 %) : **4 000**.
- Sans talent, rappelée après 3 h de garde : 5 h sur 8 non tenues, **5 000** rendus.

**Limite d'attaques** (univers par défaut, 6 attaques par 24 h)
- Une opération en consomme 2 sur le budget de l'alliance : il en resterait 4, mais l'alliance ne peut lancer qu'**une seconde opération** contre ce joueur dans les 24 h.
- En guerre, le budget passe à 12 ; le plafond de 2 opérations par 24 h ne change pas.

## Pièges fréquents

- **Une garnison n'empêche pas le pillage de l'hôte** : si le camp défenseur perd, le stock de l'hôte est pillé comme d'habitude.
- **Arriver après l'impact ne sert à rien** : seules les garnisons déjà en garde au moment de l'attaque combattent, et une garde qui s'achève avant l'impact ne compte pas.
- **Un appel retiré compte quand même** dans les 3 appels par 24 h.
- **Seul, on ne part pas** : une opération sans 2 participants en formation ne décolle pas.

## Pages liées

- [Déroulement d'un combat](/fr/combat/how-combat-works)
- [Lire un rapport de combat](/fr/combat/battle-report)
- [Pillage](/fr/combat/plunder)
- [Limite d'attaques](/fr/players/attack-limit)
- [Station de réparation](/fr/economy/repair-station)
