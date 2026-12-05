"""Écrit edits/2026-12-05-bases-divers.json : audit du 5 décembre 2026, rubriques Bien démarrer et Divers.

Backend origin/main b7bdc0cd7, front origin/main ac2b4b08e. Sources dans DONNEES.md (fin du fichier).
Usage : python3 edits/gen_2026-12-05-bases-divers.py && python3 tools/apply_edits.py edits/2026-12-05-bases-divers.json
"""
import json
from pathlib import Path

E = {}

# ---------------------------------------------------------------- Premiers pas
E['fr/getting-started/first-steps'] = [
    ["""> **Paramètre d'univers** : les ressources de départ et la durée de la protection des nouveaux arrivants peuvent être différentes selon l'univers.
> Redline : **500 métal et 500 cristal** au départ, **7 jours** de protection
{.is-info}""",
     """> **Paramètre d'univers** : les ressources de départ peuvent être différentes selon l'univers.
> Par défaut : fixées à la création de l'univers · Redline : **500 métal et 500 cristal**
{.is-info}"""],
    ["""1. À votre arrivée dans un univers, vous recevez une **planète mère** de **163 cases**, placée de préférence au centre de son système, avec une **Base planétaire** déjà construite.
2. Vous êtes **protégé des attaques pendant 7 jours** (protection de nouveau joueur). Le temps restant s'affiche en haut de l'écran. Lancer une attaque ou une salve de missiles y met fin définitivement.""",
     """1. À votre arrivée dans un univers, vous recevez une **planète mère** de **163 cases**, placée de préférence au centre de son système, avec une **Base planétaire** déjà construite.
2. Vous choisissez votre **dynastie**, puis votre **classe**. Ce choix ne vaut que pour cet univers. La dynastie ne pourra jamais être changée (voir [Dynastie et talents](/fr/dynasty)).
3. Vous êtes **protégé des attaques pendant 7 jours** (protection de nouveau joueur), dans tous les univers. Le temps restant s'affiche en haut de l'écran. Lancer une attaque, même au sein d'une opération groupée, ou une salve de missiles y met fin définitivement."""],
    ["""3. S'y ajoute la **protection des débutants**""", """4. S'y ajoute la **protection des débutants**"""],
    ["""4. Les ressources (métal, cristal, hydrogène) sont produites""", """5. Les ressources (métal, cristal, hydrogène) sont produites"""],
    ["""5. Les **quêtes** donnent l'ordre de construction conseillé""", """6. Les **quêtes** donnent l'ordre de construction conseillé"""],
    ["""- [Mode vacances](/fr/players/vacation-mode)
- Discord""", """- [Mode vacances](/fr/players/vacation-mode)
- [Dynastie et talents](/fr/dynasty)
- Discord"""],
]
E['en/getting-started/first-steps'] = [
    ["""> **Universe setting**: starting resources and the length of new player protection may differ from one universe to another.
> Redline: **500 metal and 500 crystal** to start, **7 days** of protection
{.is-info}""",
     """> **Universe setting**: starting resources may differ from one universe to another.
> Default: set when the universe is created · Redline: **500 metal and 500 crystal**
{.is-info}"""],
    ["""1. When you join a universe, you get a **mother planet** with **163 fields**, placed preferably in the middle of its system, with a **Planetary Base** already built.
2. You are **protected from attacks for 7 days** (new player protection). The remaining time shows at the top of the screen. Launching an attack or a missile salvo ends it for good.""",
     """1. When you join a universe, you get a **mother planet** with **163 fields**, placed preferably in the middle of its system, with a **Planetary Base** already built.
2. You choose your **dynasty**, then your **class**. The choice only applies to this universe. The dynasty can never be changed (see [Dynasty and talents](/en/dynasty)).
3. You are **protected from attacks for 7 days** (new player protection), in every universe. The remaining time shows at the top of the screen. Launching an attack, even within a grouped operation, or a missile salvo ends it for good."""],
    ["""3. On top of that, **beginner protection**""", """4. On top of that, **beginner protection**"""],
    ["""4. Resources (metal, crystal, hydrogen) are produced""", """5. Resources (metal, crystal, hydrogen) are produced"""],
    ["""5. **Quests** give the recommended build order""", """6. **Quests** give the recommended build order"""],
    ["""- [Vacation mode](/en/players/vacation-mode)
- Community""", """- [Vacation mode](/en/players/vacation-mode)
- [Dynasty and talents](/en/dynasty)
- Community"""],
]

# ---------------------------------------------------------------- Didacticiel
E['fr/getting-started/tutorial-quests'] = [
    ["Elle compte **102 quêtes réparties en 7 grades**.", "Elle compte **90 quêtes réparties en 7 grades**."],
    ["""4. **Récompenses** : un pack de ressources, rangé dans votre inventaire, que vous utilisez quand vous voulez et sur la planète de votre choix. Plus de l'expérience.""",
     """4. **Récompenses** : un pack de ressources, rangé dans votre inventaire, que vous utilisez quand vous voulez et sur la planète de votre choix. Plus de l'expérience. Le bouton « Ouvrir les packs » de l'inventaire ouvre tous les packs listés d'un coup, sur une seule planète."""],
    ["""### Les 7 grades

| Grade | Quêtes | Bonus d'expérience du grade | Objectifs |
|---|---|---|---|
| 1 | 9 | 29 | Excavateur minéral 1 et 3, Extracteur cristallin 1 et 2, Capteurs photovoltaïques 1 et 3, Dépôt d'alliages 1, Centre d'innovation 1, Condensateur d'hydrogène 1 |
| 2 | 12 | 60 | Excavateur 5, Extracteur 4, Capteurs 5, Condensateur 3, Science Énergétique 1, Calcul Quantique 1, Fabrique d'automates 2, Dock orbital 1 et 2, Propulseur Chimique 2, 1 Navette de fret, 1 Projecteur balistique |
| 3 | 14 | 121 | Excavateur 8, Extracteur 7, Capteurs 8, Condensateur 8, Chambre cristalline 1, Dock orbital 3, Propulseur Chimique 3, Centre d'innovation 3, Renseignement Tactique 2, 1 Éclaireur, Science Énergétique 2, Systèmes Photoniques 3, 1 Canon photonique, 1 Intercepteur |
| 4 | 16 | 240 | Excavateur 11, Extracteur 10, Capteurs 11, Condensateur 11, Citerne d'hydrogène 1, Dock orbital 4, Propulseur Chimique 5 et 6, 1 Cargo stellaire, Métallurgie Avancée 2, 1 Assaillant, Centre d'innovation 4, Science Énergétique 4, Systèmes Photoniques 5, Manipulation Ionique 4, 1 Batterie ionique |
| 5 | 15 | 479 | Excavateur 14, Extracteur 12, Condensateur 12 et 13, Réacteur thermonucléaire 1, Dépôt d'alliages 4, Moteur Magnétique 2 et 3, 1 Pionnier spatial, coloniser une planète, Renseignement Tactique 4, Cosmologie Appliquée 1, Centre d'innovation 6, Champs de Protection 2, 1 Barrière défensive |
| 6 | 16 | 960 | Excavateur 15 et 16, Extracteur 13 et 14, Condensateur 14 et 15, Réacteur thermonucléaire 3, Chambre cristalline 4, 1 Récupérateur, 1 recyclage, Systèmes Photoniques 6, 1 Émetteur à haute énergie, Dock orbital 5, Moteur Magnétique 4, 1 Corvette, Station de réparation 1 |
| 7 | 20 | 1 922 | Excavateur 17 et 18, Extracteur 15 et 16, Condensateur 16 et 17, Réacteur thermonucléaire 5, Citerne d'hydrogène 4, Dock orbital 6, Systèmes Offensifs 3, Science Énergétique 5 et 6, 1 Accélérateur magnétique, Champs de Protection 5 et 6, 1 Dôme protecteur, Arsenal balistique 1, Calcul Quantique 2, Centre logistique 1, 5 recyclages |""",
     """### Les 7 grades

Les objectifs sont donnés dans l'ordre où le jeu les affiche.

| Grade | Quêtes | Objectifs |
|---|---|---|
| 1 | 9 | Excavateur minéral 1, Extracteur cristallin 1, Capteurs photovoltaïques 1, Excavateur minéral 3, Extracteur cristallin 2, Capteurs photovoltaïques 3, Dépôt d'alliages 1, Centre d'innovation 1, Condensateur d'hydrogène 1 |
| 2 | 11 | Excavateur 5, Extracteur 4, Capteurs 5, Condensateur 3, Science Énergétique 1, Calcul Quantique 1, Fabrique d'automates 2, Dock orbital 2, Propulseur Chimique 2, 1 Navette de fret, 1 Projecteur balistique |
| 3 | 14 | Excavateur 8, Extracteur 7, Capteurs 8, Condensateur 8, Chambre cristalline 1, Dock orbital 3, Propulseur Chimique 3, Centre d'innovation 3, Renseignement Tactique 2, 1 Éclaireur, Science Énergétique 2, Systèmes Photoniques 3, 1 Canon photonique, 1 Intercepteur |
| 4 | 15 | Excavateur 11, Extracteur 10, Capteurs 11, Condensateur 11, Citerne d'hydrogène 1, Dock orbital 4, Propulseur Chimique 6, 1 Cargo stellaire, Métallurgie Avancée 2, 1 Assaillant, Centre d'innovation 4, Science Énergétique 4, Systèmes Photoniques 5, Manipulation Ionique 4, 1 Batterie ionique |
| 5 | 13 | Excavateur 14, Extracteur 12, Condensateur 13, Réacteur thermonucléaire 1, Dépôt d'alliages 4, Moteur Magnétique 3, Renseignement Tactique 4, Cosmologie Appliquée 1, 1 Pionnier spatial, coloniser une planète, Centre d'innovation 6, Champs de Protection 2, 1 Barrière défensive |
| 6 | 13 | Excavateur 16, Extracteur 14, Condensateur 15, Réacteur thermonucléaire 3, Chambre cristalline 4, 1 Récupérateur, 1 recyclage, Systèmes Photoniques 6, 1 Émetteur à haute énergie, Dock orbital 5, Moteur Magnétique 4, 1 Corvette, Station de réparation 1 |
| 7 | 15 | Excavateur 18, Extracteur 16, Condensateur 17, Réacteur thermonucléaire 5, Citerne d'hydrogène 4, Dock orbital 6, Systèmes Offensifs 3, Science Énergétique 6, 1 Accélérateur magnétique, Champs de Protection 6, 1 Dôme protecteur, Arsenal balistique 1, Calcul Quantique 2, Centre logistique 1, 5 recyclages |

### Récompenses de chaque grade

Total des quêtes du grade, bonus de grade compris pour l'expérience.

| Grade | Métal | Cristal | Hydrogène | Expérience des quêtes | Bonus du grade | Expérience totale |
|---|---|---|---|---|---|---|
| 1 | 2 634 | 859 | 200 | 71 | 29 | 100 |
| 2 | 10 401 | 4 851 | 3 330 | 140 | 60 | 200 |
| 3 | 26 833 | 14 840 | 4 320 | 279 | 121 | 400 |
| 4 | 92 970 | 42 394 | 29 610 | 560 | 240 | 800 |
| 5 | 93 234 | 88 089 | 24 228 | 1 121 | 479 | 1 600 |
| 6 | 151 911 | 69 344 | 6 679 | 2 240 | 960 | 3 200 |
| 7 | 290 657 | 185 274 | 12 375 | 4 478 | 1 922 | 6 400 |
| **Campagne** | **668 640** | **405 651** | **80 742** | **8 889** | **3 811** | **12 700** |"""],
    ["""- **Les packs attendent dans l'inventaire** : utilisez-les sur la planète qui en a le plus besoin, de préférence avant que vos entrepôts soient pleins.""",
     """- **Les packs attendent dans l'inventaire** : utilisez-les sur la planète qui en a le plus besoin, de préférence avant que vos entrepôts soient pleins.
- **Tout ouvrir d'un coup** : tout arrive sur la planète choisie, au-delà de ses entrepôts, et y reste pillable tant que vous ne l'avez pas dépensé ou mis à l'abri."""],
    ["""- **Le grade 5 demande une colonisation** : prévoyez une place de colonie (Cosmologie Appliquée 1) et un Pionnier spatial.""",
     """- **Le grade 5 demande une colonisation** : prévoyez une place de colonie (Cosmologie Appliquée 1, demandée juste avant dans le même grade) et un Pionnier spatial."""],
]
E['en/getting-started/tutorial-quests'] = [
    ["It has **102 quests spread over 7 grades**.", "It has **90 quests spread over 7 grades**."],
    ["""> Ship names are provisional English translations: the game still shows French names (see the [glossary](/en/getting-started/glossary)).
{.is-warning}

""", ""],
    ["""4. **Rewards**: a resource pack, stored in your inventory, that you use whenever you want on the planet of your choice. Plus experience.""",
     """4. **Rewards**: a resource pack, stored in your inventory, that you use whenever you want on the planet of your choice. Plus experience. The inventory's "Open the packs" button opens every listed pack at once, on a single planet."""],
    ["""### The 7 grades

| Grade | Quests | Grade XP bonus | Goals |
|---|---|---|---|
| 1 | 9 | 29 | Mineral Excavator 1 and 3, Crystal Extractor 1 and 2, Photovoltaic Sensors 1 and 3, Alloy Depot 1, Innovation Center 1, Hydrogen Condenser 1 |
| 2 | 12 | 60 | Excavator 5, Extractor 4, Sensors 5, Condenser 3, Energy Science 1, Quantum Computing 1, Automaton Factory 2, Orbital Dock 1 and 2, Combustion Drive 2, 1 Cargo Shuttle, 1 Ballistic Projector |
| 3 | 14 | 121 | Excavator 8, Extractor 7, Sensors 8, Condenser 8, Crystal Chamber 1, Orbital Dock 3, Combustion Drive 3, Innovation Center 3, Espionage Technology 2, 1 Scout, Energy Science 2, Laser Technology 3, 1 Photonic Cannon, 1 Interceptor |
| 4 | 16 | 240 | Excavator 11, Extractor 10, Sensors 11, Condenser 11, Hydrogen Tank 1, Orbital Dock 4, Combustion Drive 5 and 6, 1 Stellar Freighter, Armor Technology 2, 1 Assailant, Innovation Center 4, Energy Science 4, Laser Technology 5, Ion Technology 4, 1 Ion Battery |
| 5 | 15 | 479 | Excavator 14, Extractor 12, Condenser 12 and 13, Thermonuclear Reactor 1, Alloy Depot 4, Impulse Drive 2 and 3, 1 Space Pioneer, colonize a planet, Espionage Technology 4, Astrophysics 1, Innovation Center 6, Shielding Technology 2, 1 Defensive Barrier |
| 6 | 16 | 960 | Excavator 15 and 16, Extractor 13 and 14, Condenser 14 and 15, Thermonuclear Reactor 3, Crystal Chamber 4, 1 Salvager, 1 recycling run, Laser Technology 6, 1 High-Energy Emitter, Orbital Dock 5, Impulse Drive 4, 1 Corvette, Repair Station 1 |
| 7 | 20 | 1,922 | Excavator 17 and 18, Extractor 15 and 16, Condenser 16 and 17, Thermonuclear Reactor 5, Hydrogen Tank 4, Orbital Dock 6, Weapon Systems 3, Energy Science 5 and 6, 1 Magnetic Accelerator, Shielding Technology 5 and 6, 1 Protective Dome, Ballistic Arsenal 1, Quantum Computing 2, Logistics Center 1, 5 recycling runs |""",
     """### The 7 grades

Goals are listed in the order the game shows them.

| Grade | Quests | Goals |
|---|---|---|
| 1 | 9 | Mineral Excavator 1, Crystal Extractor 1, Photovoltaic Sensors 1, Mineral Excavator 3, Crystal Extractor 2, Photovoltaic Sensors 3, Alloy Depot 1, Innovation Center 1, Hydrogen Condenser 1 |
| 2 | 11 | Excavator 5, Extractor 4, Sensors 5, Condenser 3, Energy Science 1, Quantum Computing 1, Automaton Factory 2, Orbital Dock 2, Combustion Drive 2, 1 Cargo Shuttle, 1 Ballistic Projector |
| 3 | 14 | Excavator 8, Extractor 7, Sensors 8, Condenser 8, Crystal Chamber 1, Orbital Dock 3, Combustion Drive 3, Innovation Center 3, Espionage Technology 2, 1 Scout, Energy Science 2, Laser Technology 3, 1 Photonic Cannon, 1 Interceptor |
| 4 | 15 | Excavator 11, Extractor 10, Sensors 11, Condenser 11, Hydrogen Tank 1, Orbital Dock 4, Combustion Drive 6, 1 Stellar Freighter, Armor Technology 2, 1 Assailant, Innovation Center 4, Energy Science 4, Laser Technology 5, Ion Technology 4, 1 Ion Battery |
| 5 | 13 | Excavator 14, Extractor 12, Condenser 13, Thermonuclear Reactor 1, Alloy Depot 4, Impulse Drive 3, Espionage Technology 4, Astrophysics 1, 1 Space Pioneer, colonize a planet, Innovation Center 6, Shielding Technology 2, 1 Defensive Barrier |
| 6 | 13 | Excavator 16, Extractor 14, Condenser 15, Thermonuclear Reactor 3, Crystal Chamber 4, 1 Salvager, 1 recycling run, Laser Technology 6, 1 High-Energy Emitter, Orbital Dock 5, Impulse Drive 4, 1 Corvette, Repair Station 1 |
| 7 | 15 | Excavator 18, Extractor 16, Condenser 17, Thermonuclear Reactor 5, Hydrogen Tank 4, Orbital Dock 6, Weapon Systems 3, Energy Science 6, 1 Magnetic Accelerator, Shielding Technology 6, 1 Protective Dome, Ballistic Arsenal 1, Quantum Computing 2, Logistics Center 1, 5 recycling runs |

### Rewards of each grade

Total of the grade's quests, grade bonus included for experience.

| Grade | Metal | Crystal | Hydrogen | Quest XP | Grade bonus | Total XP |
|---|---|---|---|---|---|---|
| 1 | 2,634 | 859 | 200 | 71 | 29 | 100 |
| 2 | 10,401 | 4,851 | 3,330 | 140 | 60 | 200 |
| 3 | 26,833 | 14,840 | 4,320 | 279 | 121 | 400 |
| 4 | 92,970 | 42,394 | 29,610 | 560 | 240 | 800 |
| 5 | 93,234 | 88,089 | 24,228 | 1,121 | 479 | 1,600 |
| 6 | 151,911 | 69,344 | 6,679 | 2,240 | 960 | 3,200 |
| 7 | 290,657 | 185,274 | 12,375 | 4,478 | 1,922 | 6,400 |
| **Campaign** | **668,640** | **405,651** | **80,742** | **8,889** | **3,811** | **12,700** |"""],
    ["""- **Packs wait in the inventory**: use them on the planet that needs them most, ideally before your storage is full.""",
     """- **Packs wait in the inventory**: use them on the planet that needs them most, ideally before your storage is full.
- **Opening everything at once**: it all lands on the chosen planet, beyond its storage, and stays there to be plundered until you spend it or move it to safety."""],
    ["""- **Grade 5 asks for a colonization**: plan a colony slot (Astrophysics 1) and a Space Pioneer.""",
     """- **Grade 5 asks for a colonization**: plan a colony slot (Astrophysics 1, asked just before in the same grade) and a Space Pioneer."""],
]

# ---------------------------------------------------------------- FAQ
E['fr/getting-started/faq'] = [
    ["""**Puis-je faire une attaque groupée ou défendre un allié ?**
Non : ces missions n'existent pas. Voir [Les missions](/fr/fleet/missions).""",
     """**Puis-je faire une attaque groupée ou défendre un allié ?**
Oui, dans les univers qui ouvrent les garnisons et les opérations groupées (fermées par défaut). Vous pouvez monter la garde chez un membre de votre alliance, ou d'une alliance liée par un pacte d'alliance (mission **Garnison**), lancer un **appel à l'aide**, ou mener une **opération groupée** avec d'autres joueurs. Voir [Les missions](/fr/fleet/missions)."""],
    ["""**Les Points stellaires donnent-ils un avantage ?**
Dans les univers PvP, la boutique ne vend que des cosmétiques ; les Points stellaires servent aussi au renommage des planètes et au Premium. Voir [Premium, boutique et Points stellaires](/fr/misc/premium).""",
     """**Les Points stellaires donnent-ils un avantage ?**
Dans les univers PvP, la boutique ne vend que des cosmétiques ; les Points stellaires servent aussi au renommage des planètes et au Premium. Voir [Premium, boutique et Points stellaires](/fr/misc/premium).

**Comment gagner des Points stellaires sans payer ?**
Le **point du jour** de la boutique (1 par jour, 5 le 7e jour d'affilée), le parrainage, les missions d'alliance et les codes cadeaux publiés sur les réseaux du jeu. Voir [Premium, boutique et Points stellaires](/fr/misc/premium#points-stellaires)."""],
]
E['en/getting-started/faq'] = [
    ["""**Can I make a grouped attack or defend an ally?**
No: these missions do not exist. See [Missions](/en/fleet/missions).""",
     """**Can I make a grouped attack or defend an ally?**
Yes, in universes that open garrisons and grouped operations (closed by default). You can stand guard over a member of your alliance, or of an alliance bound to yours by an alliance pact (**Garrison** mission), raise a **call for help**, or lead a **grouped operation** with other players. See [Missions](/en/fleet/missions)."""],
    ["""**Do Stellar Points give an advantage?**
In PvP universes, the shop only sells cosmetics; Stellar Points also pay for planet renaming and Premium. See [Premium, shop and Stellar Points](/en/misc/premium).""",
     """**Do Stellar Points give an advantage?**
In PvP universes, the shop only sells cosmetics; Stellar Points also pay for planet renaming and Premium. See [Premium, shop and Stellar Points](/en/misc/premium).

**How do I earn Stellar Points without paying?**
The shop's **daily point** (1 a day, 5 on the 7th day in a row), referral, alliance missions and the gift codes posted on the game's social networks. See [Premium, shop and Stellar Points](/en/misc/premium#stellar-points)."""],
]

# ---------------------------------------------------------------- Glossaire
E['fr/getting-started/glossary'] = [
    ["""1. Les noms ci-dessous sont **ceux qu'affiche le jeu**, relevés le 2 octobre 2026.""",
     """1. Les noms ci-dessous sont **ceux qu'affiche le jeu**, relevés le 2 octobre 2026 et revus le 5 décembre 2026."""],
    ["""3. **Les vaisseaux ne sont pas encore traduits** : le jeu affiche leur nom français dans toutes les langues. Le wiki anglais utilise en attendant une traduction provisoire, indiquée en italique.""",
     """3. **Les vaisseaux sont traduits** depuis le 24 octobre 2026 : le jeu affiche leur nom dans chaque langue. Les noms anglais sont ceux que le wiki utilisait déjà à titre provisoire."""],
    ["""| Doctrine d'alliance | Alliance doctrine | Doctrina de alianza | Bonus de production lié à l'alliance |""",
     """| Doctrine d'alliance | Alliance doctrine | Doctrina de alianza | Bonus de l'arbre de doctrine de votre alliance, payé en points de doctrine gagnés avec ses niveaux |
| Dynastie | Dynasty | Dinastía | Peuple choisi à l'arrivée dans un univers, définitif |
| Classe | Class | Clase | Métier choisi dans sa dynastie, porte l'arbre de talents |
| Maîtrise de classe | Class mastery | Maestría de clase | Progression dans sa classe, donne les points de classe |
| Talents | Talents | Talentos | Bonus achetés avec les points de talent |
| Crédits | Credits | Créditos | Monnaie de la Banque stellaire, propre à chaque univers, ne s'achète pas |
| Station stellaire | Stellar Station | Estación estelar | Dernière ligne de chaque système : banque et trésorerie d'alliance |
| Garnison | Garrison | Guarnición | Flotte qui monte la garde chez un allié (univers qui l'ouvrent) |
| Appels à l'aide | Calls for help | Llamadas de auxilio | Demande de renforts adressée à l'alliance (univers qui l'ouvrent) |
| Opération groupée | Grouped operation | Operación conjunta | Attaque menée à plusieurs (univers qui l'ouvrent) |
| Groupes de flotte | Fleet groups | Grupos de flota | Compositions enregistrées, lancées en un clic |
| Courant porteur | Updraft | Corriente favorable | Bonus de rattrapage sous la médiane de l'univers (univers qui l'ouvrent) |
| Trophées | Trophies | Trofeos | Récompenses de carrière par univers (univers qui les ouvrent) |
| Titres | Titles | Títulos | Titre porté sous son nom, gagné ou acheté |
| Point du jour | Daily point | Punto del día | Point stellaire à récupérer chaque jour en boutique |
| Codes cadeaux | Gift codes | Códigos de regalo | Codes publiés sur les réseaux, qui donnent des Points stellaires |
| Code promo | Promo code | Código promocional | Réduction en pourcentage sur un achat en euros |
| Atelier | Atelier | Taller | Cosmétiques proposés par les joueurs, ou faits sur mesure |
| Thèmes | Themes | Temas | Couleurs de l'interface, achetées en boutique |
| Vue Empire | Empire | Imperio | Toutes ses bases sur une page (Premium) |
| Favoris | Bookmarks | Favoritos | Positions marquées d'une étoile, avec une note |"""],
    ["""### Vaisseaux

Le jeu affiche le nom français dans toutes les langues. Les noms anglais sont provisoires et servent aussi au wiki espagnol en attendant la traduction officielle.

| Français (jeu) | Anglais (provisoire) | Code |
|---|---|---|
| Navette de fret | *Cargo Shuttle* | small_cargo |
| Cargo stellaire | *Stellar Freighter* | large_cargo |
| Pionnier spatial | *Space Pioneer* | colony_ship |
| Récupérateur | *Salvager* | recycler |
| Éclaireur | *Scout* | espionage_probe |
| Collecteur solaire | *Solar Collector* | solar_satellite |
| Intercepteur | *Interceptor* | light_fighter |
| Assaillant | *Assailant* | heavy_fighter |
| Corvette | *Corvette* | cruiser |
| Cuirassé | *Battleship* | battleship |
| Frappe-orbital | *Orbital Striker* | bomber |
| Prédateur | *Predator* | predator |
| Annihilateur | *Annihilator* | destroyer |
| Colossus stellaire | Stellar Colossus | battle_cruiser |

« Stellar Colossus » est déjà utilisé par les textes anglais du jeu.""",
     """### Vaisseaux

| Français | Anglais | Espagnol | Code |
|---|---|---|---|
| Navette de fret | Cargo Shuttle | Lanzadera de carga | small_cargo |
| Cargo stellaire | Stellar Freighter | Carguero estelar | large_cargo |
| Pionnier spatial | Space Pioneer | Pionero espacial | colony_ship |
| Récupérateur | Salvager | Recuperador | recycler |
| Éclaireur | Scout | Explorador | espionage_probe |
| Collecteur solaire | Solar Collector | Colector solar | solar_satellite |
| Intercepteur | Interceptor | Interceptor | light_fighter |
| Assaillant | Assailant | Asaltante | heavy_fighter |
| Corvette | Corvette | Corbeta | cruiser |
| Cuirassé | Battleship | Acorazado | battleship |
| Frappe-orbital | Orbital Striker | Bombardero orbital | bomber |
| Prédateur | Predator | Depredador | predator |
| Annihilateur | Annihilator | Aniquilador | destroyer |
| Colossus stellaire | Stellar Colossus | Coloso estelar | battle_cruiser |"""],
    ["""| Destruction de lune | Moon destruction | Destrucción de luna | destroy |""",
     """| Destruction de lune | Moon destruction | Destrucción de luna | destroy |
| Dépôt à la banque | Bank deposit | Depósito en el banco | bank_deposit |
| Don à l'alliance | Alliance donation | Donación a la alianza | alliance_deposit |
| Garnison | Garrison | Guarnición | station |
| Opération groupée | Grouped operation | Operación conjunta | operation |"""],
    ["""- **Champ de ruines** : c'est le nom que le jeu donne, en français, aux débris laissés par un combat.""",
     """- **Champ de ruines** : c'est le nom que le jeu donne, en français, aux débris laissés par un combat.
- **Stationnement ou Garnison ?** Le Stationnement (`deploy`) déplace vos vaisseaux vers une autre de vos planètes. La Garnison (`station`) les envoie monter la garde chez un allié, puis ils rentrent.
- **Crédits ou Points stellaires ?** Les Crédits de la Banque stellaire se gagnent en vendant des ressources et ne s'achètent pas. Les Points stellaires sont la monnaie de la boutique."""],
]
E['en/getting-started/glossary'] = [
    ["""1. The names below are **the ones the game displays**, recorded on 2 October 2026.""",
     """1. The names below are **the ones the game displays**, recorded on 2 October 2026 and reviewed on 5 December 2026."""],
    ["""3. **Ships are not translated yet**: the game shows their French name in every language. Until official names exist, the English wiki uses provisional translations, shown in italics.""",
     """3. **Ships are translated** since 24 October 2026: the game shows their name in each language. The English names are the ones the wiki already used as provisional names."""],
    ["""| Alliance doctrine | Doctrine d'alliance | Doctrina de alianza | Output bonus from your alliance |""",
     """| Alliance doctrine | Doctrine d'alliance | Doctrina de alianza | Bonus from your alliance's doctrine tree, paid with doctrine points earned from its levels |
| Dynasty | Dynastie | Dinastía | People chosen on arrival in a universe, final |
| Class | Classe | Clase | Calling chosen within your dynasty, carries the talent tree |
| Class mastery | Maîtrise de classe | Maestría de clase | Progress in your class, gives class points |
| Talents | Talents | Talentos | Bonuses bought with talent points |
| Credits | Crédits | Créditos | Stellar Bank currency, per universe, cannot be bought |
| Stellar Station | Station stellaire | Estación estelar | Last row of each system: bank and alliance treasury |
| Garrison | Garnison | Guarnición | Fleet standing guard at an ally's (universes that open it) |
| Calls for help | Appels à l'aide | Llamadas de auxilio | Request for reinforcements sent to the alliance (universes that open it) |
| Grouped operation | Opération groupée | Operación conjunta | Attack led by several players (universes that open it) |
| Fleet groups | Groupes de flotte | Grupos de flota | Saved compositions, launched in one click |
| Updraft | Courant porteur | Corriente favorable | Catch-up bonus below the universe's median (universes that open it) |
| Trophies | Trophées | Trofeos | Career rewards per universe (universes that open them) |
| Titles | Titres | Títulos | Title worn under your name, earned or bought |
| Daily point | Point du jour | Punto del día | Stellar point to collect every day in the shop |
| Gift codes | Codes cadeaux | Códigos de regalo | Codes posted on social networks, giving Stellar Points |
| Promo code | Code promo | Código promocional | Percentage discount on a purchase in euros |
| Atelier | Atelier | Taller | Cosmetics suggested by players, or made to order |
| Themes | Thèmes | Temas | Interface colours, bought in the shop |
| Empire | Vue Empire | Imperio | All your bases on one page (Premium) |
| Bookmarks | Favoris | Favoritos | Positions marked with a star, with a note |"""],
    ["""### Ships

The game shows the French name in every language. The English names are provisional and also serve the Spanish wiki until official translations are released.

| English (provisional) | French (in game) | Code |
|---|---|---|
| *Cargo Shuttle* | Navette de fret | small_cargo |
| *Stellar Freighter* | Cargo stellaire | large_cargo |
| *Space Pioneer* | Pionnier spatial | colony_ship |
| *Salvager* | Récupérateur | recycler |
| *Scout* | Éclaireur | espionage_probe |
| *Solar Collector* | Collecteur solaire | solar_satellite |
| *Interceptor* | Intercepteur | light_fighter |
| *Assailant* | Assaillant | heavy_fighter |
| *Corvette* | Corvette | cruiser |
| *Battleship* | Cuirassé | battleship |
| *Orbital Striker* | Frappe-orbital | bomber |
| *Predator* | Prédateur | predator |
| *Annihilator* | Annihilateur | destroyer |
| Stellar Colossus | Colossus stellaire | battle_cruiser |

"Stellar Colossus" is already used by the game's English texts.""",
     """### Ships

| English | French | Spanish | Code |
|---|---|---|---|
| Cargo Shuttle | Navette de fret | Lanzadera de carga | small_cargo |
| Stellar Freighter | Cargo stellaire | Carguero estelar | large_cargo |
| Space Pioneer | Pionnier spatial | Pionero espacial | colony_ship |
| Salvager | Récupérateur | Recuperador | recycler |
| Scout | Éclaireur | Explorador | espionage_probe |
| Solar Collector | Collecteur solaire | Colector solar | solar_satellite |
| Interceptor | Intercepteur | Interceptor | light_fighter |
| Assailant | Assaillant | Asaltante | heavy_fighter |
| Corvette | Corvette | Corbeta | cruiser |
| Battleship | Cuirassé | Acorazado | battleship |
| Orbital Striker | Frappe-orbital | Bombardero orbital | bomber |
| Predator | Prédateur | Depredador | predator |
| Annihilator | Annihilateur | Aniquilador | destroyer |
| Stellar Colossus | Colossus stellaire | Coloso estelar | battle_cruiser |"""],
    ["""| Moon destruction | Destruction de lune | Destrucción de luna | destroy |""",
     """| Moon destruction | Destruction de lune | Destrucción de luna | destroy |
| Bank deposit | Dépôt à la banque | Depósito en el banco | bank_deposit |
| Alliance donation | Don à l'alliance | Donación a la alianza | alliance_deposit |
| Garrison | Garnison | Guarnición | station |
| Grouped operation | Opération groupée | Operación conjunta | operation |"""],
]

# ---------------------------------------------------------------- Vous venez d'OGame ?
E['fr/getting-started/coming-from-ogame'] = [
    ["""mais beaucoup de règles changent : pas d'officiers, pas de matière noire, pas d'attaque groupée, un espionnage recalculé,""",
     """mais beaucoup de règles changent : pas d'officiers, pas de matière noire, des dynasties et des classes propres au jeu, un espionnage recalculé,"""],
    ["""- **Attaques groupées et défense alliée** : aucune mission ne les porte, et on ne peut pas stationner chez un allié.
""", ""],
    ["""- **Marchand, place de marché, échange de ressources**.
- **Classes de joueur et d'alliance**.
""", """- **Marchand payant et place de marché entre joueurs** : la Banque stellaire échange les ressources contre des Crédits, qui ne s'achètent pas (voir [Banque stellaire](/fr/economy/stellar-bank)).
- **Classes de joueur et d'alliance à la façon d'OGame** : Dynasty Nova a ses propres dynasties, classes et arbres de talents (voir plus bas).
"""],
    ["""- **Station de réparation** : récupère une part des vaisseaux détruits en défense, sans tirage.""",
     """- **Station de réparation** : récupère une part des vaisseaux détruits en défense, sans tirage.
- **Dynasties, classes et talents** : à l'arrivée dans un univers, vous choisissez une dynastie (définitive) et une classe parmi 10 ; votre niveau et votre maîtrise de classe donnent des points de talent (voir [Dynastie et talents](/fr/dynasty)).
- **Garnisons et opérations groupées**, dans les univers qui les ouvrent (fermées par défaut) : garde chez un membre de votre alliance ou d'une alliance liée par un pacte, appel à l'aide, attaque menée à plusieurs qui se rallie puis part en un seul vol. Ce n'est pas l'ACS : pas de flottes séparées qui se rejoignent en route."""],
    ["""- **Alliances enrichies** : niveau et expérience, 14 talents, trésorerie commune, missions d'alliance, pactes, guerres déclarées par vote, succession automatique d'un fondateur absent.
- **Campagne de 102 quêtes** en 7 grades.""",
     """- **Alliances enrichies** : niveau et expérience, arbre de doctrine, trésorerie commune, missions d'alliance, pactes, guerres déclarées par vote, succession automatique d'un fondateur absent.
- **Campagne de 90 quêtes** en 7 grades."""],
    ["""- **Phalange** : 5 000 hydrogène par scan, portée inchangée.""",
     """- **Phalange** : 5 000 hydrogène par scan. La portée est ramenée à la taille de la galaxie : chaque niveau couvre à peu près la même part de galaxie que dans OGame avec 499 systèmes (voir [Phalange de capteurs](/fr/espionage/sensor-phalanx))."""],
    ["""- **Pas d'ACS** : n'organisez pas une attaque groupée, elle n'existe pas.""",
     """- **Pas d'ACS** : une opération groupée se rallie puis part en un seul vol ; on ne joint pas une flotte déjà en route."""],
    ["""- [Glossaire et nomenclature](/fr/getting-started/glossary)
- [Liste des vaisseaux](/fr/fleet/ships)""", """- [Glossaire et nomenclature](/fr/getting-started/glossary)
- [Dynastie et talents](/fr/dynasty)
- [Liste des vaisseaux](/fr/fleet/ships)"""],
]
E['en/getting-started/coming-from-ogame'] = [
    ["""but many rules change: no officers, no dark matter, no alliance combat system, reworked espionage,""",
     """but many rules change: no officers, no dark matter, dynasties and classes of the game's own, reworked espionage,"""],
    ["""> Ship names are provisional English translations: the game still shows French names (see the [glossary](/en/getting-started/glossary)).
{.is-warning}

""", ""],
    ["""- **Grouped attacks (ACS) and allied defense**: no mission carries them, and you cannot station at an ally's.
""", ""],
    ["""- **Merchant, marketplace, resource trading**.
- **Player and alliance classes**.
""", """- **Paid merchant and player marketplace**: the Stellar Bank trades resources for Credits, which cannot be bought (see [Stellar Bank](/en/economy/stellar-bank)).
- **OGame-style player and alliance classes**: Dynasty Nova has its own dynasties, classes and talent trees (see below).
"""],
    ["""- **Repair Station**: recovers a share of the ships destroyed while defending, with no dice roll.""",
     """- **Repair Station**: recovers a share of the ships destroyed while defending, with no dice roll.
- **Dynasties, classes and talents**: on arrival in a universe, you choose a dynasty (final) and one of 10 classes; your level and class mastery give talent points (see [Dynasty and talents](/en/dynasty)).
- **Garrisons and grouped operations**, in universes that open them (closed by default): guard duty at a member of your alliance or of an alliance bound by a pact, calls for help, an attack led by several players that rallies then leaves as a single flight. It is not ACS: no separate fleets joining up on the way."""],
    ["""- **Richer alliances**: level and experience, 14 talents, shared treasury, alliance missions, pacts, wars declared by vote, automatic succession of an absent founder.
- **A 102-quest campaign** in 7 grades.""",
     """- **Richer alliances**: level and experience, doctrine tree, shared treasury, alliance missions, pacts, wars declared by vote, automatic succession of an absent founder.
- **A 90-quest campaign** in 7 grades."""],
    ["""- **Sensor phalanx**: 5,000 hydrogen per scan, unchanged range.""",
     """- **Sensor phalanx**: 5,000 hydrogen per scan. The range is scaled to the galaxy's size: each level covers roughly the same share of a galaxy as in OGame with 499 systems (see [Sensor phalanx](/en/espionage/sensor-phalanx))."""],
]

Path(__file__).with_name('2026-12-05-bases-divers.json').write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding='utf-8')
print('ok', sum(len(v) for v in E.values()), 'remplacements')
