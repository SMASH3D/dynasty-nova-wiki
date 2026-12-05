---
wiki_id: 23
locale: "fr"
path: "economy/build-queue"
url: "https://wiki.dynastynova.com/fr/economy/build-queue"
title: "Files de construction"
description: "Ordres en file, paiement et annulation."
tags: ["economy"]
published: true
created: "2026-10-02T13:08:29.825Z"
updated: "2026-12-05T17:08:14.026Z"
---

# Files de construction

> **En bref** : chaque planète a trois files, bâtiments, vaisseaux et défenses, et la recherche a une seule file pour toute votre dynastie dans l'univers. Chaque file accepte 2 ordres (5 en Premium), celui en cours compris. Un bâtiment ou une recherche n'est payé qu'au moment où il démarre ; un vaisseau ou une défense, au moment où chaque unité entre en production. Ce qui ne peut pas être payé à son tour est abandonné sans frais.
{.is-info}

> **Paramètre d'univers** : la taille des files peut être différente selon l'univers.
> Par défaut : **2 ordres**, **5 en Premium** · Redline : **2 ordres**, **5 en Premium**
{.is-info}

## Règles

1. Trois files par planète : **bâtiments**, **vaisseaux**, **défenses**. Chacune accepte **2 ordres**, celui en cours compris, ou **5 en Premium**.
2. **Recherche** : **une seule file pour toutes vos planètes** de l'univers, de la même taille (2 ordres, 5 en Premium), celui en cours compris, quelle que soit la planète d'où chaque étude a été lancée. Les études passent **une à la fois**, dans l'ordre où vous les avez placées. Le talent [Second centre d'innovation](/fr/dynasty/common-tree) permet d'en mener deux ; l'étude qui tourne dans ce second centre ne prend pas de place dans la file.
3. Un **bâtiment** ou une **recherche** est **payé au lancement**, pas à la mise en file. Si, au moment de démarrer, la planète n'a pas les ressources, l'ordre est **abandonné sans frais**. Les prérequis, eux, sont vérifiés dès la mise en file, aux niveaux qu'auront vos bâtiments et recherches une fois les ordres précédents terminés.
4. Une commande de **vaisseaux** ou de **défenses** n'a pas besoin d'être couverte par votre stock. Si le Dock orbital est libre, seule la **première unité** doit pouvoir être payée tout de suite ; si la commande attend derrière une autre, rien n'est vérifié avant son tour, pour laisser le temps à vos mines ou à un transport d'apporter les ressources. Les unités sont payées **une par une**, au moment où chacune entre en production ; si la planète ne peut pas payer l'unité suivante, la commande s'arrête là et les unités déjà construites sont gardées.
5. Commander le même vaisseau ou la même défense que la dernière commande en attente l'ajoute à cette commande, sans prendre de place dans la file.
6. Les ordres en attente affichent une **durée estimée**, recalculée au lancement.
7. Une amélioration ne peut pas attendre derrière une démolition du même bâtiment, ni une démolition derrière son amélioration.
8. Pendant que le **Dock orbital** produit des unités, il ne peut être ni amélioré ni démoli ; pendant qu'il est en travaux, aucun vaisseau ni aucune défense ne peut y être commandé. Pendant que le **Centre d'innovation** d'une planète est en travaux, aucune recherche ne peut être lancée ni ajoutée depuis cette planète ; et tant qu'une recherche lancée depuis une planète est en cours, son Centre d'innovation ne peut pas être amélioré.

### Annulation
9. Annuler un ordre **encore en attente** ne coûte rien et ne rend rien : il n'a pas été payé.
10. Annuler un **bâtiment ou une recherche en cours** rend **80 % du coût × (temps restant / durée totale)**, arrondi à l'inférieur pour chaque ressource. Le trait de dynastie [Rien ne se perd](/fr/dynasty/dynasties) porte ce taux à 85 %.
11. Annuler une commande de **vaisseaux ou de défenses** rend 80 % de l'unité payée mais pas encore livrée, sans prorata de temps. Les unités déjà livrées sont conservées.
12. Annuler une **démolition** ne rend rien : elle n'a rien coûté.
13. L'**énergie requise** n'est jamais remboursée : elle n'est pas dépensée.

## Exemple chiffré

Vous annulez un bâtiment qui coûtait 20 000 métal et 10 000 cristal, alors que 25 % de son temps est écoulé.
- Temps restant : 75 %.
- Remboursement : 80 % × 75 % = **60 %**, soit **12 000 métal et 6 000 cristal**.
- Vous perdez 8 000 métal et 4 000 cristal : annuler tôt coûte déjà 20 %.

## Pièges fréquents

- **Une annulation n'est jamais gratuite** : même juste après le lancement, vous perdez au moins 20 %.
- **Gardez les ressources pour l'ordre suivant** : un bâtiment ou une recherche qui ne peut pas être payé à son tour est abandonné, une commande d'unités s'arrête.
- **Une seule file de recherche pour toutes vos planètes** : deux études placées depuis deux planètes différentes occupent les 2 places d'un compte gratuit.
- **Une commande d'unités peut s'arrêter en route** : elle est acceptée sans le stock, mais chaque unité doit être payée à son tour.
- **Le Premium allonge les quatre files** : bâtiments, recherche, vaisseaux et défenses passent tous à 5 ordres.

## Pages liées

- [Liste des bâtiments](/fr/economy/buildings)
- [Démolir un bâtiment](/fr/economy/demolition)
- [Formules de l'économie](/fr/economy/formulas)
- [Premium, boutique et Points stellaires](/fr/misc/premium)
