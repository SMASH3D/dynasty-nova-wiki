---
locale: "fr"
path: "players/grouped-operations"
url: "https://wiki.dynastynova.com/fr/players/grouped-operations"
title: "Garnisons et opérations groupées"
description: "Monter la garde chez un allié, appeler à l'aide, mener une attaque à plusieurs."
tags: ["players"]
published: false
---

# Garnisons et opérations groupées

> **En bref** : une alliance se défend et attaque à plusieurs. Une **garnison** est une flotte qui monte la garde chez un membre ou un allié et combat à ses côtés. Un **appel à l'aide** prévient toute l'alliance qu'une planète est menacée. Une **opération groupée** réunit les flottes de plusieurs joueurs contre une même cible, qui frappent à la même seconde. Les garnisons s'ouvrent au palier 1 de la station d'alliance, les opérations au palier 2.
{.is-info}

> **Paramètre d'univers** : garnisons, appels à l'aide et opérations groupées s'ouvrent ensemble, univers par univers. Fermés, rien de nouveau ne part ; ce qui garde ou vole déjà va au bout.
> Par défaut : **fermés** · Redline : **ouverts**
{.is-info}

## Règles

### Qui peut y prendre part
1. Il faut être membre d'une alliance et avoir passé ses **24 premières heures** dans l'alliance.
2. Les membres d'une alliance liée à la vôtre par un **pacte d'alliance** (jamais un pacte de non-agression) y prennent part aussi, si ce pacte est en vigueur depuis au moins **24 heures**. Quand le pacte prend fin, leurs garnisons rentrent aussitôt.
3. La station de l'alliance ouvre l'accès : **palier 1** pour accueillir des garnisons et appeler à l'aide (c'est la station de l'alliance de l'hôte qui compte), **palier 2** pour ouvrir une opération (celle du capitaine). Un allié rejoint une opération même si sa propre station n'est pas au palier 2.

### Garnison
4. La mission **Garnison** (bouton « Garder ») envoie une flotte monter la garde sur une planète ou une lune d'un autre membre ou d'un allié. Vous choisissez la durée de la garde : **1, 2, 4, 8, 12 ou 24 heures**. À l'échéance, la flotte rentre seule ; vous pouvez la rappeler à tout moment.
5. **Hydrogène** : l'aller, le retour et la garde sont payés au départ. La garde coûte $\lceil h \times C / 10 \rceil$, où $h$ est le nombre d'heures et $C$ la somme des consommations de base des vaisseaux envoyés, moins le talent Garde économe de votre alliance. Les heures non montées sont remboursées au prorata si vous rappelez la flotte ou si l'hôte la renvoie.
6. **Places** : une planète ou une lune accueille **1 garnison + 1 par tranche de 2 niveaux de Centre logistique**, plus le talent Garnisons étendues de l'alliance de l'hôte, **8 au plus**. Une place = un joueur : vous n'avez qu'une garnison à la fois chez un même hôte.
7. **Réglage d'accueil**, planète par planète : **Ouverte** (membres et alliés, par défaut), **Alliance seule** (pas les alliés), **Sur appel** (seulement pendant un appel à l'aide sur ce corps) ou **Fermée**. Fermer ne chasse pas les garnisons déjà en poste ; l'hôte peut renvoyer une garnison à tout moment.
8. Une garnison **combat à chaque attaque** contre l'hôte, avec lui et ses défenses : il n'y a qu'une seule bataille. Chaque propriétaire tire avec ses propres recherches et bonus. Pour compter, la garnison doit être en poste à l'heure de l'impact.
9. Une garnison ne peut ni attaquer, ni transporter, ni servir à l'hôte. Elle n'est jamais pillée. Elle occupe un emplacement de flotte de son propriétaire. Un rapport d'espionnage qui montre la flotte de l'hôte montre aussi les garnisons, avec le nom de leur propriétaire.
10. La **Station de réparation** de l'hôte récupère sur les vaisseaux de garnison détruits la même part que sur les siens (plus 10 points avec le talent Rempart commun de son alliance). Les vaisseaux récupérés restent dans la garnison.
11. La garnison **rentre aussitôt** si l'un des deux quitte l'alliance, si le pacte d'alliance prend fin, si l'hôte passe en mode vacances ou abandonne la planète.
12. Vous ne pouvez pas monter la garde chez un joueur sous protection de nouvel arrivant, sauf si vous en bénéficiez vous-même.

### Appel à l'aide
13. Sur une planète ou une lune qu'une flotte hostile annoncée vise, **« Appeler à l'aide »** prévient l'alliance jusqu'à l'impact. Sans attaque, **« Demander une garde »** ouvre un appel de **2 heures**.
14. L'appel arrive dans le canal d'alliance et dans la cloche de chaque membre ; les alliés le voient dans la cloche et dans l'onglet Opérations. Il ne dit que ce que vous voyez : la planète, l'heure de l'impact, l'attaquant (pseudo et alliance) quand l'alerte montre d'où vient la flotte, et les places libres. Jamais le nombre de vaisseaux.
15. Un seul appel à la fois par planète, et **3 appels par membre sur 24 heures glissantes**. Personne n'est obligé de répondre.
16. Chacun voit, pour ses mondes, s'il arriverait à temps, et un bouton « Envoyer des renforts » prépare la garnison. Le talent Réseau d'alerte de son alliance accélère une garnison qui répond à un appel ouvert.
17. Vous pouvez **retirer** votre appel : il se ferme pour tous, mais **reste compté** dans vos trois appels du jour, et les renforts déjà partis continuent.

### Opération groupée
18. **N'importe quel membre**, quel que soit son rang, peut ouvrir une opération depuis la galaxie, sur le monde à frapper (planète ou lune d'un autre joueur, hors de son alliance et de ses alliés). Il en devient le **capitaine**. Un capitaine n'a qu'une opération en rassemblement à la fois ; une alliance peut en mener plusieurs.
19. Le capitaine choisit le **mode**, les **places** (capitaine compris : **3** sans talent, puis 4, 6, 8 ou 10 avec Coordination offensive), la **vitesse** de l'assaut et l'**accès** : **Alliance et alliés**, **Alliance seule** ou **Sur invitation**.
20. Un joueur peut être dans plusieurs opérations à la fois, une flotte par opération : ses emplacements de flotte font la limite.
21. La protection des débutants est vérifiée pour **chaque participant**, à l'ouverture, en rejoignant et au départ de l'assaut : celui qui ne peut pas attaquer la cible est renvoyé chez lui et remboursé.

#### Mode « On y va ensemble »
22. Le capitaine choisit un **point de ralliement** parmi ses planètes et lunes (le jeu propose la plus proche de la cible) et une **durée de rassemblement** de **30 minutes à 12 heures** (20 puis 10 minutes au plus court avec Mobilisation rapide). Il ouvre l'opération avec ses propres vaisseaux à quai sur ce monde.
23. Les autres envoient une flotte au ralliement (mission **Opération groupée**). Elle est refusée si elle arriverait après la fin du rassemblement. Une garnison déjà en poste chez le capitaine, ou des vaisseaux à quai sur le monde de ralliement, se mettent en formation tout de suite, sans vol.
24. **Hydrogène pour rejoindre** : le trajet jusqu'au ralliement (dépensé) et une **réserve** pour l'assaut et le retour chez soi, comptée à pleine vitesse ; ce que l'assaut ne brûle pas de la réserve revient au départ de l'assaut. L'écran compare ce coût à celui d'une attaque seule.
25. Au ralliement, la flotte est **en formation** : elle défend le monde du capitaine sans prendre de place de garnison. Le rassemblement reste invisible pour la cible.
26. Avant le départ : un participant peut **se retirer**, le capitaine peut en **renvoyer** un ou **annuler** l'opération ; chacun rentre avec sa réserve. Si le capitaine quitte l'alliance, l'opération est annulée.
27. **Départ** : le capitaine lance l'assaut dès que **2 participants** sont en formation ; sinon il part seul à la fin du rassemblement (annulé s'il n'y a pas 2 participants). Les flottes encore en route rentrent chez elles.
28. Toute la formation part du ralliement et arrive **à la même seconde**, au rythme de la flotte la plus lente, chaque flotte volant avec les bonus de son propriétaire, plus le Commandement interstellaire de l'alliance du capitaine. Après le départ, seul le capitaine peut **rappeler** l'opération entière.

#### Mode « Rendez-vous sur la cible »
29. Pas de ralliement : chacun envoie jusqu'à **2 vagues** droit sur la cible depuis ses propres mondes, et tout le groupe frappe **à la même seconde**. La première vague doit partir dans le délai choisi par le capitaine, sinon l'opération est annulée ; elle fixe l'heure de l'impact.
30. Une vague plus rapide est ralentie pour arriver avec le groupe. Une vague plus lente repousse l'impact, de **30 % du vol restant** au plus ; au-delà, elle est refusée.
31. Chaque vague est vue par la cible comme une attaque dès son départ. Une vague ne peut porter ni seconde vague ni mouchard. Chacun peut rappeler ses vagues ; le capitaine peut rappeler tout le groupe.

#### Combat, butin et retour
32. La cible, ses défenses et ses garnisons livrent **une seule bataille** contre tous les participants, chacun avec ses recherches et ses bonus. Un seul champ de débris, une seule chance de lune.
33. **Butin** (seulement en cas de victoire) : il se partage selon la **valeur des vaisseaux engagés** par chacun, dans la limite de sa soute survivante. Ce qu'une soute ne peut pas prendre va aux autres, au prorata de leur place libre ; le reste reste sur la planète.
34. Chacun rentre **directement chez lui**, sur le monde d'où il est parti, à son propre rythme.

### Limite d'attaques d'une alliance
35. Une opération compte pour **2 attaques** sur le budget de l'alliance contre ce joueur : **6 attaques sur 24 heures glissantes**, **12** si vos deux alliances sont en guerre. Si plusieurs alliances y prennent part, elle compte sur le budget de chacune.
36. Une alliance lance au plus **2 opérations sur 24 heures** contre un même joueur.
37. Ce budget ne compte que les opérations : les attaques de chaque membre restent sur sa propre limite (voir [Limite d'attaques](/fr/players/attack-limit)). Contre un bot, seule la limite de 2 opérations par 24 heures s'applique.

> **Paramètre d'univers** : le nombre d'attaques et la durée de la tranche sont ceux de la limite d'attaques de l'univers.
> Par défaut : **6 attaques par 24 h** · Redline : **6 attaques par 24 h**
{.is-info}

## Exemple chiffré

**Une garnison de 20 Cuirassés** (consommation de base 500 chacun, soit $C$ = 10 000) pour 8 heures :
- Garde : $\lceil 8 \times 10\,000 / 10 \rceil$ = **8 000** hydrogène, plus l'aller et le retour.
- Avec Garde économe niveau 2 (−50 %) : **4 000**.
- Rappelée après 3 heures (sans le talent) : il restait 5 heures sur 8, **5 000** hydrogène reviennent.

**Places de garnison** :
- Centre logistique niveau 6 : 1 + 3 = **4** places ; avec Garnisons étendues niveau 2 : **6**.
- Centre logistique niveau 14 : 1 + 7 = **8**, le maximum.

**Budget d'une alliance contre un joueur** (hors guerre) : une première opération prend 2 attaques sur 6, une deuxième 2 de plus ; une troisième dans les 24 heures est refusée par la limite de 2 opérations.

**Rendez-vous** : le groupe doit frapper dans 60 minutes. Une nouvelle vague peut repousser l'impact de 60 × 30 % = **18 minutes** au plus.

**Butin** : trois flottes engagées valent 600 000, 300 000 et 100 000 ; le butin est de 200 000.
- Parts : **120 000**, **60 000** et **20 000**.
- Si la première ne peut charger que 100 000, les 20 000 restants vont aux deux autres selon leur place libre : avec 40 000 et 10 000 de libre, **16 000** et **4 000**.

## Données détaillées

| Élément | Valeur |
|---|---|
| Station : garnisons et appels | palier 1 |
| Station : opérations | palier 2 |
| Ancienneté dans l'alliance | 24 h |
| Pacte d'alliance en vigueur depuis | 24 h |
| Durées de garde | 1, 2, 4, 8, 12 ou 24 h |
| Places de garnison | 1 + ⌊Centre logistique / 2⌋ + Garnisons étendues, 8 au plus |
| Appel « Demander une garde » | 2 h |
| Appels par membre | 3 sur 24 h glissantes |
| Places d'une opération | 3, puis 4, 6, 8, 10 avec Coordination offensive |
| Rassemblement | 30 min à 12 h (20 ou 10 min au plus court avec Mobilisation rapide) |
| Participants en formation pour lancer | 2 |
| Vagues par joueur (rendez-vous) | 2 |
| Retard maximal d'une vague | 30 % du vol restant |
| Poids d'une opération | 2 attaques |
| Opérations contre un même joueur | 2 sur 24 h |

Talents de doctrine concernés : Garnisons étendues, Garde économe, Réseau d'alerte, Rempart commun (branche Défense) ; Coordination offensive, Mobilisation rapide, Commandement interstellaire (branche Logistique). Voir [Missions et station d'alliance](/fr/players/alliance-missions).

## Pièges fréquents

- **Une garnison en retard ne combat pas** : elle doit être en poste à l'heure de l'impact. Regardez l'écart affiché dans l'appel à l'aide.
- **Un appel retiré compte quand même** dans vos trois appels du jour.
- **Rejoindre coûte plus qu'une attaque seule** à cause du détour par le ralliement ; la réserve de l'assaut revient en partie au départ.
- **Le mode rendez-vous se voit** : chaque vague est une attaque visible dès son départ, alors que le rassemblement chez le capitaine reste caché.
- **Deux opérations par jour au plus** sur un même joueur, pour toute l'alliance.

## Pages liées

- [Alliances](/fr/players/alliances)
- [Missions et station d'alliance](/fr/players/alliance-missions)
- [Pactes, fair-play et guerres](/fr/players/pacts-and-wars)
- [Limite d'attaques](/fr/players/attack-limit)
- [Station de réparation](/fr/economy/repair-station)
