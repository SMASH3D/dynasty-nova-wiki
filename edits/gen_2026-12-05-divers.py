"""Écrit edits/2026-12-05-divers.json : audit du 5 décembre 2026, rubrique Divers (second lot).

Backend origin/main b7bdc0cd7, front origin/main ac2b4b08e. Sources dans DONNEES.md (fin du fichier).
Usage : python3 edits/gen_2026-12-05-divers.py && python3 tools/apply_edits.py edits/2026-12-05-divers.json
"""
import json
from pathlib import Path

E = {}

# ---------------------------------------------------------------- Premium
E['fr/misc/premium'] = [
    ["""Ce que l'on achète sert à l'apparence (avatars, cadres, couleurs de pseudo, emblèmes, skins de planète), au renommage des planètes et au Premium, qui apporte du confort de jeu.""",
     """Ce que l'on achète sert à l'apparence (avatars, cadres, couleurs de pseudo, emblèmes, bannières, bulles de chat, skins de planète et de lune, thèmes, titres), au renommage des planètes et au Premium, qui apporte du confort de jeu."""],
    ["""2. Prix : **4,99 € par mois**, **13,99 € pour 3 mois**, **25,99 € pour 6 mois**.""",
     """2. Prix : **4,99 € par mois**, **13,99 € pour 3 mois**, **25,99 € pour 6 mois**. Le Premium est attaché au compte : il vaut dans tous vos univers. La page Premium du jeu détaille la liste complète de ce qu'il contient."""],
    ["""4. Si un paiement échoue, le Premium reste actif jusqu'à la fin de la période payée.""",
     """4. Si un paiement échoue, le Premium reste actif jusqu'à la fin de la période payée. À la fin du Premium, les lots et les Points stellaires reçus restent à vous."""],
    ["""5. Ils s'**achètent** : 25 pour 0,49 €, 200 pour 3,99 €, 500 pour 9,99 €.
6. Ils se **gagnent** : par le [parrainage](/fr/misc/referral) et par les missions d'alliance.
7. Ils servent à acheter des **cosmétiques** (avatar, cadre de profil, couleur de pseudo, emblème, skin de planète), à **renommer une planète** (le premier renommage est gratuit, les suivants coûtent 20 Points stellaires) et à obtenir le **Premium**.""",
     """5. Ils s'**achètent** en packs : **100 pour 1,99 €** (Pack Découverte), **275 pour 4,99 €** (Pack Expansion), **600 pour 9,99 €** (Pack Conquête).
6. Ils se **gagnent** :
   - le **point du jour**, à récupérer en boutique : 1 point par jour, **5 le 7e jour d'affilée**, puis le cycle recommence ; un jour manqué ramène au jour 1. Il change à minuit, heure de Paris. Il vaut pour le compte, pas pour un univers, et demande d'avoir une planète dans au moins un univers ;
   - les **codes cadeaux** publiés sur les réseaux du jeu (bouton « J'ai un code » de la boutique), valables quelques jours, une fois par compte ;
   - le [parrainage](/fr/misc/referral), les missions d'alliance et le lot mensuel du Premium.
7. Ils servent à acheter des **cosmétiques**, à **renommer une planète** (le premier renommage de chaque planète est gratuit, les suivants coûtent 20 Points stellaires, une fois par jour au plus) et à obtenir le **Premium**."""],
    ["""- Quatre raretés : **Commun** (50 Points stellaires), **Rare** (75), **Épique** (100) et **Légendaire** (125).""",
     """- Quatre raretés : **Commun**, **Rare**, **Épique** et **Légendaire**. Le prix dépend de la rareté et s'affiche sur la fiche de l'objet.
- Les **skins de lune** fonctionnent de la même façon, mais ne s'appliquent qu'à une lune."""],
    ["""9. La boutique des cosmétiques s'ouvre sur des **vitrines** : la **boutique du jour** (avatars et skins, renouvelée chaque jour à minuit, heure de Paris) et **À la une** (un avatar et un skin, renouvelés chaque lundi).""",
     """9. La boutique des cosmétiques s'ouvre sur des **vitrines** : la **boutique du jour** (renouvelée chaque jour à minuit, heure de Paris) et **À la une** (les grandes tuiles du haut, renouvelées chaque lundi à minuit)."""],
    ["""Un mois de Premium en Points stellaires : 350 points. En achetant les points, il faut le pack de 200 (3,99 €) et celui de 500 ou plusieurs de 25 : un mois payé directement en euros (4,99 €) revient moins cher que 350 points achetés.""",
     """Un mois de Premium en Points stellaires : 350 points. En achetant les points, le moins cher est un pack de 275 et un pack de 100 : 4,99 + 1,99 = **6,98 €** pour 375 points. Un mois payé directement en euros (4,99 €) revient donc moins cher. Sans rien acheter, 350 points demandent par exemple 32 semaines de point du jour sans manquer un jour (32 × 11 = 352)."""],
    ["""| 25 Points stellaires | 0,49 € |
| 200 Points stellaires | 3,99 € |
| 500 Points stellaires | 9,99 € |
| Skin de planète Commun, Rare, Épique, Légendaire | 50, 75, 100, 125 Points stellaires |""",
     """| 100 Points stellaires | 1,99 € |
| 275 Points stellaires | 4,99 € |
| 600 Points stellaires | 9,99 € |
| Point du jour | 1 par jour, 5 le 7e jour (11 par semaine complète) |
| Renommer une planète | 1re fois gratuite, puis 20 Points stellaires |"""],
    ["""- **Le premier renommage est gratuit** : choisissez bien le nom suivant, il coûtera 20 Points stellaires.""",
     """- **Le premier renommage est gratuit** : choisissez bien le nom suivant, il coûtera 20 Points stellaires.
- **Un jour manqué casse la série du point du jour** : vous repartez au jour 1, et le bonus de 5 points attend 7 jours de plus.
- **Code cadeau ou code promo ?** Un code cadeau se saisit avec « J'ai un code » et donne des Points stellaires. Un code promo se saisit au moment de payer en euros et réduit le prix."""],
]
E['en/misc/premium'] = [
    ["""What you buy is for looks (avatars, frames, username colours, emblems, planet skins), planet renaming and Premium, which adds comfort.""",
     """What you buy is for looks (avatars, frames, username colours, emblems, banners, chat bubbles, planet and moon skins, themes, titles), planet renaming and Premium, which adds comfort."""],
    ["""2. Price: **€4.99 per month**, **€13.99 for 3 months**, **€25.99 for 6 months**.""",
     """2. Price: **€4.99 per month**, **€13.99 for 3 months**, **€25.99 for 6 months**. Premium belongs to the account: it applies in all your universes. The game's Premium page lists everything it includes."""],
    ["""4. If a payment fails, Premium stays active until the end of the paid period.""",
     """4. If a payment fails, Premium stays active until the end of the paid period. When Premium ends, the sets and Stellar Points you received stay yours."""],
    ["""5. You can **buy** them: 25 for €0.49, 200 for €3.99, 500 for €9.99.
6. You can **earn** them: through [referral](/en/misc/referral) and alliance missions.
7. They buy **cosmetics** (avatar, profile frame, username colour, emblem, planet skin), **planet renaming** (the first rename is free, later ones cost 20 Stellar Points) and **Premium**.""",
     """5. You can **buy** them in packs: **100 for €1.99** (Discovery Pack), **275 for €4.99** (Expansion Pack), **600 for €9.99** (Conquest Pack).
6. You can **earn** them:
   - the **daily point**, collected in the shop: 1 point a day, **5 on the 7th day in a row**, then the cycle starts again; a missed day sends you back to day 1. It turns over at midnight, Paris time. It belongs to the account, not to a universe, and requires a planet in at least one universe;
   - the **gift codes** posted on the game's social networks (the shop's "I have a code" button), valid for a few days, once per account;
   - [referral](/en/misc/referral), alliance missions and the Premium monthly set.
7. They buy **cosmetics**, **planet renaming** (the first rename of each planet is free, later ones cost 20 Stellar Points, at most once a day) and **Premium**."""],
    ["""- Four rarities: **Common** (50 Stellar Points), **Rare** (75), **Epic** (100) and **Legendary** (125).""",
     """- Four rarities: **Common**, **Rare**, **Epic** and **Legendary**. The price depends on the rarity and is shown on the item's sheet.
- **Moon skins** work the same way, but only apply to a moon."""],
    ["""9. The cosmetics shop opens on **showcases**: the **daily shop** (avatars and skins, renewed every day at midnight, Paris time) and **Featured** (one avatar and one skin, renewed every Monday).""",
     """9. The cosmetics shop opens on **showcases**: the **daily shop** (renewed every day at midnight, Paris time) and **Featured** (the large tiles at the top, renewed every Monday at midnight)."""],
    ["""One month of Premium in Stellar Points: 350 points. Buying those points takes the 200 pack (€3.99) plus the 500 pack or several 25 packs: a month paid directly in euros (€4.99) costs less than 350 bought points.""",
     """One month of Premium in Stellar Points: 350 points. When buying the points, the cheapest way is one 275 pack and one 100 pack: €4.99 + €1.99 = **€6.98** for 375 points. A month paid directly in euros (€4.99) therefore costs less. Without buying anything, 350 points take for example 32 weeks of daily points without missing a day (32 × 11 = 352)."""],
    ["""| 25 Stellar Points | €0.49 |
| 200 Stellar Points | €3.99 |
| 500 Stellar Points | €9.99 |
| Planet skin Common, Rare, Epic, Legendary | 50, 75, 100, 125 Stellar Points |""",
     """| 100 Stellar Points | €1.99 |
| 275 Stellar Points | €4.99 |
| 600 Stellar Points | €9.99 |
| Daily point | 1 a day, 5 on the 7th day (11 per full week) |
| Planet rename | 1st time free, then 20 Stellar Points |"""],
    ["""- **The first rename is free**: pick the next name carefully, it will cost 20 Stellar Points.""",
     """- **The first rename is free**: pick the next name carefully, it will cost 20 Stellar Points.
- **A missed day breaks the daily point streak**: you go back to day 1, and the 5-point bonus waits 7 more days.
- **Gift code or promo code?** A gift code is entered with "I have a code" and gives Stellar Points. A promo code is entered when paying in euros and lowers the price."""],
]

# ---------------------------------------------------------------- Univers privés
E['fr/misc/private-universes'] = [
    ["""Elles s'appellent **Escouade** (25), **Flotte** (75) et **Armada** (200), et se paient à la semaine, au mois ou pour une durée fixe, **à partir de 4,99 € la semaine**.""",
     """Elles s'appellent **Escouade** (25), **Flotte** (75) et **Armada** (200), et se paient à la semaine, au mois ou pour une durée fixe (prix dans les Données détaillées)."""],
    ["""2. Vous réglez la taille de la carte, les cinq vitesses""",
     """2. Vous réglez la taille de la carte (de 4 à 10 positions par joueur de la formule, au moins 100 positions), les cinq vitesses"""],
    ["""9. L'abonnement se résilie à tout moment.""",
     """9. Un **code promo** peut s'appliquer à l'achat d'un univers ; sur un abonnement, la remise porte sur le premier paiement.
10. L'abonnement se résilie à tout moment."""],
    ["""10. Un univers peut aussi être payé pour une durée fixe. À sa date de fin, il reste consultable avec un classement final figé, et peut être prolongé en payant les jours ajoutés.""",
     """11. Un univers peut aussi être payé pour une **durée fixe**, de **7 jours au moins**. Chaque jour commencé compte et coûte le prix du mois divisé par 30, avec **10 % de remise dès 90 jours**. À sa date de fin, l'univers reste consultable avec un classement final figé, et peut être prolongé en payant les jours ajoutés. Un univers terminé est lui aussi **supprimé 90 jours plus tard**."""],
    ["""## Pièges fréquents

- **Les règles ne changent pas tout de suite**""",
     """Une formule Flotte payée pour une durée fixe de 90 jours : 19,99 € × 90 / 30 = 59,97 €, moins 10 % = **53,97 €**.

## Données détaillées

| Formule | Joueurs | Vitesse maximale | Carte (positions) | Semaine | Mois |
|---|---|---|---|---|---|
| Escouade | 25 | ×5 | 100 à 250 | 4,99 € | 9,99 € |
| Flotte | 75 | ×10 | 300 à 750 | 6,99 € | 19,99 € |
| Armada | 200 | ×20 | 800 à 2 000 | 12,99 € | 39,99 € |

## Pièges fréquents

- **Les règles ne changent pas tout de suite**"""],
]
E['en/misc/private-universes'] = [
    ["""They are called **Squad** (25), **Fleet** (75) and **Armada** (200), and are paid weekly, monthly or for a fixed term, **from €4.99 a week**.""",
     """They are called **Squad** (25), **Fleet** (75) and **Armada** (200), and are paid weekly, monthly or for a fixed term (prices in Detailed data)."""],
    ["""2. You set the map size, the five speeds""",
     """2. You set the map size (4 to 10 positions per player of the plan, 100 positions at least), the five speeds"""],
    ["""9. The subscription can be cancelled at any time.""",
     """9. A **promo code** can apply to the purchase of a universe; on a subscription, the discount covers the first payment.
10. The subscription can be cancelled at any time."""],
    ["""10. A universe can also be paid for a fixed term. On its end date it stays viewable with a frozen final ranking, and can be extended by paying for the added days.""",
     """11. A universe can also be paid for a **fixed term** of **at least 7 days**. Each started day counts and costs the monthly price divided by 30, with a **10% discount from 90 days**. On its end date the universe stays viewable with a frozen final ranking, and can be extended by paying for the added days. A finished universe is also **deleted 90 days later**."""],
    ["""## Common pitfalls

- **Rules do not change right away**""",
     """A Fleet plan paid for a fixed term of 90 days: €19.99 × 90 / 30 = €59.97, minus 10% = **€53.97**.

## Detailed data

| Plan | Players | Max speed | Map (positions) | Week | Month |
|---|---|---|---|---|---|
| Squad | 25 | ×5 | 100 to 250 | €4.99 | €9.99 |
| Fleet | 75 | ×10 | 300 to 750 | €6.99 | €19.99 |
| Armada | 200 | ×20 | 800 to 2,000 | €12.99 | €39.99 |

## Common pitfalls

- **Rules do not change right away**"""],
]

# ---------------------------------------------------------------- Parrainage
E['fr/misc/referral'] = [
    ["""> **En bref** : invitez des joueurs avec votre lien de parrainage.""", """> **En bref** : invitez des joueurs avec votre lien ou votre code de parrainage."""],
    ["""1. Chaque joueur dispose d'un **lien de parrainage** sur la page Parrainage.
2. Quand un filleul atteint **100 points** dans un univers, vous recevez **30 Points stellaires**.
3. Le **multi-compte est interdit**""",
     """1. Chaque joueur dispose d'un **lien** et d'un **code de parrainage** sur la page Parrainage. Votre ami crée son compte avec l'un ou l'autre.
2. Quand un filleul atteint **100 points** dans un univers, vous recevez **30 Points stellaires**, une seule fois par filleul.
3. **Aucune limite** : chaque filleul qualifié rapporte sa récompense. Le filleul, lui, ne reçoit rien.
4. La page Parrainage suit la progression de chaque filleul vers les 100 points.
5. Le **multi-compte est interdit**"""],
]
E['en/misc/referral'] = [
    ["""> **In short**: invite players with your referral link.""", """> **In short**: invite players with your referral link or code."""],
    ["""1. Every player has a **referral link** on the Referral page.
2. When a referee reaches **100 points** in a universe, you receive **30 Stellar Points**.
3. **Multi-accounting is forbidden**""",
     """1. Every player has a **referral link** and a **referral code** on the Referral page. Your friend creates their account with either.
2. When a referee reaches **100 points** in a universe, you receive **30 Stellar Points**, once per referee.
3. **No cap**: each qualified referee earns you their reward. The referee gets nothing.
4. The Referral page tracks each referee's progress towards 100 points.
5. **Multi-accounting is forbidden**"""],
]

# ---------------------------------------------------------------- Vue Empire et favoris
E['fr/misc/empire-and-bookmarks'] = [
    ["""2. La page **Favoris** (dans le menu, à côté des Rapports) affiche l'occupant actuel de chaque favori, la note modifiable, et des raccourcis vers la galaxie, l'envoi de flotte et l'espionnage rapide.""",
     """2. La page **Favoris** (dans le menu, à côté des Rapports) affiche l'occupant actuel de chaque favori, la note modifiable, et des raccourcis vers la galaxie, l'envoi de flotte et l'espionnage rapide. Un groupe de flotte enregistré peut aussi être lancé depuis un favori."""],
    ["""6. La vue Empire regroupe, pour **toutes vos planètes**, les stocks, les chantiers en cours, les flottes et ce qui demande votre attention.
7. Elle est réservée au **Premium**.""",
     """6. La vue Empire regroupe, pour **toutes vos planètes** de l'univers, sur une seule page :
   - les **ressources** : production par heure, remplissage des entrepôts et temps avant qu'ils soient pleins, énergie ;
   - les **bâtiments** de chaque base, avec le niveau atteint une fois la file terminée et ce qui peut être lancé tout de suite ;
   - les **chantiers** : les quatre files de chaque base, celles à l'arrêt signalées ;
   - les **mouvements de flotte** et les **forces militaires** (vaisseaux, défenses, missiles, y compris ceux en vol) ;
   - l'onglet **Technologies** : chaque recherche avec son effet actuel, le coût du niveau suivant, la base qui la finirait le plus tôt, les études en cours et la file commune.
7. Elle est réservée au **Premium**. Sans Premium, chaque base se consulte une à une.

### Ordre des planètes
8. Le bouton **Ordre des planètes** range vos planètes de trois façons : **Arrivée** (la planète mère, puis les autres dans l'ordre où elles ont rejoint votre dynastie ; une planète reprise compte à partir du jour de sa reprise), **Galaxie** (par position) ou **Personnalisé** (à faire glisser).
9. Chaque lune reste juste après sa planète."""],
]
E['en/misc/empire-and-bookmarks'] = [
    ["""2. The **Bookmarks** page (in the menu, next to Reports) shows each bookmark's current occupant, the editable note, and shortcuts to the galaxy, fleet dispatch and quick spy.""",
     """2. The **Bookmarks** page (in the menu, next to Reports) shows each bookmark's current occupant, the editable note, and shortcuts to the galaxy, fleet dispatch and quick spy. A saved fleet group can also be launched from a bookmark."""],
    ["""6. The Empire view gathers, for **all your planets**, stocks, running constructions, fleets and what needs your attention.
7. It is a **Premium** feature.""",
     """6. The Empire view gathers, for **all your planets** in the universe, on a single page:
   - **resources**: output per hour, storage fill and time until full, energy;
   - each base's **buildings**, with the level reached once the queue is done and what can be started right away;
   - **queues**: each base's four queues, idle ones flagged;
   - **fleet movements** and **military forces** (ships, defenses, missiles, including those in flight);
   - the **Technologies** tab: each research with its current effect, the next level's cost, the base that would finish it soonest, running studies and the shared queue.
7. It is a **Premium** feature. Without Premium, each base is viewed one at a time.

### Planet order
8. The **Planet order** button sorts your planets three ways: **Arrival** (the mother planet, then the others in the order they joined your dynasty; a retaken planet counts from the day it was retaken), **Galaxy** (by position) or **Custom** (drag and drop).
9. Each moon stays right after its planet."""],
]

# ---------------------------------------------------------------- Maintenance
E['fr/misc/maintenance'] = [
    ["""2. Pendant la fenêtre de maintenance, **l'espionnage, les attaques et les frappes de missiles sont suspendus** pour tout le monde, sur tous les univers.""",
     """2. Pendant la fenêtre de maintenance, **l'espionnage, les attaques et les frappes de missiles sont suspendus** pour tout le monde, sur tous les univers. C'est aussi le cas des départs en destruction de lune, des lancements d'opération groupée et de l'ouverture d'un vote de déclaration de guerre."""],
    ["""3. **Le reste du jeu continue** : production, constructions, recherches, transports.""",
     """3. **Le reste du jeu continue** : production, constructions, recherches, transports, stationnements, recyclages et colonisations."""],
]
E['en/misc/maintenance'] = [
    ["""2. During the maintenance window, **espionage, attacks and missile strikes are suspended** for everyone, on every universe.""",
     """2. During the maintenance window, **espionage, attacks and missile strikes are suspended** for everyone, on every universe. So are moon destruction departures, grouped operation launches and opening a war declaration vote."""],
    ["""3. **The rest of the game carries on**: production, constructions, research, transports.""",
     """3. **The rest of the game carries on**: production, constructions, research, transports, stationing, recycling and colonization."""],
]

Path(__file__).with_name('2026-12-05-divers.json').write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding='utf-8')
print('ok', sum(len(v) for v in E.values()), 'remplacements')
