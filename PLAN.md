# Wiki joueurs Dynasty Nova : plan de travail

Version 3, 2 octobre 2026 (réponses de l'équipe intégrées). Univers de référence : **Redline** (vitesses ×1).
Données brutes et sources : [DONNEES.md](DONNEES.md).

Légende : ✅ confirmé (équipe ou jeu) · 🔶 à vérifier · ❌ manquant.
Chaque question porte un identifiant (`economy-01`, `fleet-03`…) : il suffit de répondre « economy-01 : … ».

---

## 1. Ce que la collecte a changé

**Confirmé par le jeu, en plus de ton brief**
- Catalogues complets : 17 bâtiments (+3 lunaires), 17 recherches, 14 vaisseaux, 10 défenses et missiles, avec coûts, prérequis, statistiques, tirs rapides et niveaux maximum.
- **Formules de coût, de durée et de production identiques à OGame** (vérifiées sur plusieurs niveaux), sauf la consommation du Condensateur (moitié de celle d'OGame).
- **Statistiques des vaisseaux et défenses identiques à OGame.** Nouveauté : le facteur de distorsion (`warpFactor`).
- **Niveaux maximum** propres à Dynasty Nova (Centre d'innovation 12, Dock orbital 12, Fabrique d'automates 10, entrepôts 20, recherches de 8 à 25).
- Lunes, Base lunaire, Phalange, Porte de saut, Destruction de lune : **existent**.
- Station de réparation : récupère 31,5 % à 37,8 % des vaisseaux détruits.
- Missiles : les défenses détruites par missile sont **perdues définitivement**.
- Pillage : 50 % du stock à chaque attaque, taux fixe (`combat-05`).
- Mode vacances : 48 h minimum, conditions de départ.
- Abandon de colonie et dégradation des planètes abandonnées : règles chiffrées.
- Alliances riches : pactes, fair-play, guerres votées, station, talents, missions d'alliance.
- Univers PvP : boutique uniquement cosmétique.
- Didacticiel : 7 paliers de quêtes.
- 8 missions de flotte. **Ni attaque groupée ni défense alliée** (`fleet-05`).

**Points de vigilance**
- Les **vaisseaux n'ont pas de nom traduit** : l'interface EN et ES affiche les noms français (question `glossary-01`).
- Les noms EN des recherches ne correspondent pas aux noms FR et ES (`glossary-02`).
- Protection des débutants : le texte du jeu fait foi, le plus fort est aussi protégé (`players-03`).
- Wiki : l'espagnol n'est pas activé, et la création de pages est encore refusée (§6).

---

## 2. Conventions multilingues

1. Un seul chemin en anglais, identique dans les langues : `/fr/fleet/ships`, `/en/fleet/ships`, `/es/fleet/ships`. Wiki.js relie automatiquement les traductions.
2. Les noms des unités sont ceux qu'affiche le jeu dans chaque langue (table dans [DONNEES.md §1](DONNEES.md)). Le code technique est donné entre parenthèses à la première mention dans les pages « chiffres ».
3. Tant que les vaisseaux ne sont pas traduits, les pages EN utilisent les noms anglais provisoires (§8), avec le nom français affiché en jeu entre parenthèses.
4. Valeurs dépendant de l'univers : toujours dans l'encart standard « paramètre d'univers » (§8).
5. Rédaction FR d'abord, puis EN et ES dès validation.

---

## 3. Arborescence

Chaque page porte un identifiant de page (P-xx). Abréviations : *[B]* = ton brief, *[J]* = relevé dans le jeu.

### `home`
| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-00 | `home` | Accueil | Portail par profil : débutant, ancien d'OGame, joueur « chiffres ». Lien Discord. | ✅ | |

### `getting-started`, bien démarrer
| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-01 | `getting-started` | Bien démarrer (index) | Sommaire de la rubrique. | | |
| P-02 | `getting-started/first-steps` | Premiers pas | Les premières actions, appuyées sur le didacticiel et la FAQ du jeu. | Quêtes, FAQ [J] | `start-01` |
| P-03 | `getting-started/tutorial-quests` | Le didacticiel (quêtes) | Les 7 paliers, objectifs, récompenses, expérience. 90 quêtes depuis la fusion des quêtes de niveaux consécutifs (Backend #835, 15 novembre 2026), réalignée le 5 décembre 2026. | Quêtes [J] | `start-02`, `start-03` |
| P-04 | `getting-started/interface` | L'interface | Menus, barre de ressources, cartes de bâtiments. | Textes d'aide [J] | captures d'écran |
| P-05 | `getting-started/glossary` | Glossaire et nomenclature | Table FR / EN / ES / code / OGame. **Rédigée FR + EN le 2 octobre, à valider.** | [J] complet | |
| P-06 | `getting-started/coming-from-ogame` | Vous venez d'OGame ? | Toutes les différences, tenues à jour. | [B] + [J] | `ogame-01` |
| P-07 | `getting-started/faq` | FAQ | Questions courtes, renvois. | FAQ du jeu [J] | |

### `universe`, univers et planètes
| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-10 | `universe` | Univers (index) | | | |
| P-11 | `universe/universes` | Les univers | Paramètres d'un univers, Redline, calendrier. | Code + [J] | `universe-13` |
| P-12 | `universe/coordinates` | Coordonnées | `[galaxie:système:position]`, 9 × 99 × 15, plus l'espace lointain au-delà de la position 15. | [B] + [J] | `universe-03` |
| P-13 | `universe/galaxy-view` | La vue galaxie | Lignes, statuts, débris, quota d'attaques, sondage rapide, partage de position. | [B] + [J] | `universe-04` |
| P-14 | `universe/planets` | Planètes : taille, température, type | Cases, température, types, bonus de position, ordre des planètes (#803, 5 décembre 2026). | [J] partiel | `universe-05`, `universe-06` |
| P-15 | `universe/colonization` | Coloniser | Pionnier spatial, Cosmologie appliquée, emplacements de colonie. | [B] + [J] | `universe-07` |
| P-16 | `universe/abandoning-a-planet` | Abandonner une colonie | Conditions, conséquences, dégradation. | [J] complet | |
| P-17 | `universe/moons` | Les lunes | Formation, Base lunaire, cases, diamètre. **Rédigée d'après le code le 15 octobre 2026, non publiée.** Cases lunaires du Symbiote retirées le 17 octobre 2026 (rééquilibrage). Publiée ; revue le 5 décembre 2026 (Dock orbital nécessaire pour partir, plus de niveau maximum). | Code | |

### `economy`, ressources et bâtiments
| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-20 | `economy` | Économie (index) | | | |
| P-21 | `economy/resources` | Les ressources | Métal, cristal, hydrogène, production continue. | [B] + [J] | |
| P-22 | `economy/energy` | L'énergie | Sources, consommation, déficit proportionnel, taux de fonctionnement. | [B] + [J] | `economy-01`, `economy-02` |
| P-23 | `economy/storage` | Le stockage | Capacités, arrêt de production quand c'est plein. | [J] complet | |
| P-24 | `economy/buildings` | Liste des bâtiments | Tableau : rôle, coût niv. 1, facteur, niveau max, prérequis. | [J] complet | `economy-03` |
| P-24b | `economy/building-levels` | Annexe : les bâtiments niveau par niveau | Coût, énergie, production de chaque niveau (50 au plus), générée par `tools/building_tables.py`. | Code (DONNEES §4) | `formula-01`, `formula-02`, `formula-06` |
| P-25 | `economy/formulas` | Formules de l'économie | Coûts, durées, production, points. | [J] vérifié | `economy-04` |
| P-26 | `economy/build-queue` | Files de construction | 2 ordres (5 en Premium), annulation, remboursement. | [J] | `economy-05`, `economy-06` |
| P-27 | `economy/demolition` | Démolir un bâtiment | Retour au niveau précédent, case libérée. | [J] | `economy-07` |
| P-28 | `economy/repair-station` | Station de réparation | Part récupérée par niveau. | [J] complet | `economy-08` |
| P-29 | `economy/terraformer-and-logistics` | Modulateur planétaire et Centre logistique | Effets, places de garnison du Centre logistique (audit du 5 décembre 2026). | [J] coûts | `economy-09`, `economy-10`, `economy-13` |
| P-118 | `economy/updraft` | Courant porteur | Bonus de rattrapage (Backend#759) : référence médiane des joueurs installés, formule, taux du jour, production, construction, recherche. Rédigée d'après le code le 5 décembre 2026, publiée le 5 décembre 2026 sur décision du responsable. | code | `economy-12` |

### `research`, recherche
| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-30 | `research` | Recherche (index) | En bref et sommaire. Réécrite d'après le code le 15 octobre 2026, auditée le 5 décembre 2026 (file commune, plus de maximum). | code | |
| P-31 | `research/technologies` | Liste des technologies | Tableau : effet, coût niv. 1, facteur, max, prérequis ; formule de durée, une étude à la fois, Second centre d'innovation, énergie de Manipulation Gravitationnelle, changements de moteur. Réécrite d'après le code le 15 octobre 2026 (`tools/research_pages/`). Auditée le 5 décembre 2026 : plus de niveau maximum sauf Diplomatie Stellaire (#749), une seule file de recherche par univers (#867), second laboratoire (#859, #914), vue Empire (#821), Récupérateur au Moteur Magnétique 17. | code | `research-05` |
| P-32 | `research/tech-tree` | Arbre technologique | Schéma Mermaid des prérequis entre technologies, chemins complets calculés pour les 14 vaisseaux, 10 défenses, bâtiments et 17 technologies, déblocages. Réécrite d'après le code le 15 octobre 2026, auditée le 5 décembre 2026 (Centre d'innovation et Dock orbital sans maximum, noms du 15 novembre). | code | |
| P-33 | `research/stellar-collaboration` | Collaboration Stellaire | Réseau de Centres d'innovation (`ResearchNetworkCalculator`), talents du Théoricien, gains et coûts. Réécrite d'après le code le 15 octobre 2026, auditée le 5 décembre 2026 (sans maximum, un réseau par étude). | code | `research-04` |

### `fleet`, flotte
| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-40 | `fleet` | Flotte (index) | Sommaire avec une ligne par page. Réécrite d'après le code le 15 octobre 2026. | code | |
| P-41 | `fleet/ships` | Liste des vaisseaux | 14 vaisseaux : coûts, durées de base, statistiques, changements de moteur, prérequis, points militaires. Réécrite d'après le code le 15 octobre 2026. | code | |
| P-42 | `fleet/rapid-fire` | Tirs rapides | Table complète, mécanique de la chaîne. Réécrite d'après le code le 15 octobre 2026. | code | `combat-01` |
| P-43 | `fleet/orbital-dock` | Dock orbital (chantier) | Files parallèles, paiement unité par unité (seule la première unité en stock, commande en file sans le stock, 5 décembre 2026), livraison, durées, annulation, blocages, Dock sans niveau maximum. Rédigée d'après le code le 15 octobre 2026, publiée le 15 octobre 2026. | code | `fleet-01`, `fleet-09`, `formula-04` |
| P-44 | `fleet/movement` | Déplacements | Emplacements, vitesse 1 à 100 %, carte circulaire, durée, hydrogène dans les soutes, bonus, rappel, retour. Réécrite d'après le code le 15 octobre 2026. | code | `fleet-02`, `fleet-03`, `fleet-04` |
| P-45 | `fleet/missions` | Les missions | Les 8 missions, les 2 dépôts à la Station stellaire (banque, don à l'alliance) et, depuis le 5 décembre 2026, Garnison et Opération groupée (renvoi vers la page des opérations de la rubrique Alliances). Réécrite d'après le code le 15 octobre 2026. | code | `fleet-05` |
| P-46 | `fleet/expeditions` | Expéditions | Espace lointain, conditions, résultats et leurs chances (affichées en jeu, publiées le 5 novembre 2026 ; tailles et usure à republier, `fleet-12`), taille des trouvailles, bonus de durée (+15 % par heure), zone usée à 20 et épuisée à 40 (5 novembre 2026). Réécrite d'après le code le 15 octobre 2026. | code | `fleet-06`, `patch-03`, `patch-04` |
| P-148 | `fleet/fleet-groups` | Groupes de flotte | Compositions enregistrées avec mission, vitesse, cargaison, cible, lancement en un clic, quota 1 / 12 avec Premium. Rédigée d'après le code le 5 décembre 2026, publiée le 5 décembre 2026 sur décision du responsable (aspect Premium à arbitrer, `fleet-19` ; question toujours ouverte). | code | `fleet-19` |
| P-47 | `fleet/jump-gate` | Porte de saut | Recharge, coût, lunes du joueur seulement, talents. Réécrite d'après le code le 15 octobre 2026. | code | `fleet-07` |
| P-164 | `fleet/orbit` | Mise en orbite | Mission propre au jeu (ORB-401) : flotte et cargaison en orbite de leur base 1, 2, 4 ou 8 h, montée et descente de 5 min, séjour à consommation de base ÷ 50 par heure, refus sous attaque visible à 30 min, rappel « Redescendre » qui rend les heures entières non passées, visible à la phalange. Rédigée d'après le code le 12 décembre 2026 (Backend#951, Frontend#1700), publiée le 13 décembre 2026 (mission en prod), avec un lien depuis `fleet`, `fleet/missions` (13e mission) et une ligne au changelog. | code | |

### `defense`, défense
| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-50 | `defense` | Défense (index) | Résumé de la rubrique. **Réécrite d'après le code le 15 octobre 2026.** | code | |
| P-51 | `defense/defenses` | Liste des défenses | 8 défenses : coûts, statistiques, prérequis, durées par niveau de Dock, file, paiement, tirs rapides subis. **Réécrite d'après le code le 15 octobre 2026** (`tools/defense_pages`). | code | |
| P-52 | `defense/shield-domes` | Barrière et Dôme | Uniques, rôle, résistance face aux Ogives. **Réécrite d'après le code le 15 octobre 2026.** | code | |
| P-53 | `defense/missiles` | Missiles | Arsenal, cases, portée, vol, cibles, interception, dégâts et ordre des cibles. **Réécrite d'après le code le 15 octobre 2026**, `defense-03` tranchée. | code | |

### `combat`, combat
| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-60 | `combat` | Combat (index) | | | |
| P-61 | `combat/how-combat-works` | Déroulement d'un combat | Statistiques effectives, rounds, tirs rapides, boucliers, explosions. Réécrite d'après le code le 15 octobre 2026. | code | |
| P-62 | `combat/battle-report` | Lire un rapport de combat | Contenu, vue partielle, partage. Réécrite d'après le code le 15 octobre 2026. | code | captures |
| P-63 | `combat/plunder` | Pillage | 50 % fixe, soute, talents. Réécrite d'après le code le 15 octobre 2026. Part du butin de l'Amiral citée le 17 octobre 2026. | code | |
| P-64 | `combat/debris` | Champs de débris (« Champ de ruines » en jeu) | Taux réglables, formation et taille des lunes. Réécrite d'après le code le 15 octobre 2026. | code | |
| P-65 | `combat/defense-rebuild` | Reconstruction des défenses | Tirage à 70 % par unité, L'Héritage, plafond 85 %. Réécrite d'après le code le 15 octobre 2026. | code | |
| P-66 | `combat/simulator` | Simulateur | Import de rapport, hypothèses, 50 combats, limites. Réécrite d'après le code le 15 octobre 2026. | code | |
| P-67 | `combat/moon-destruction` | Destruction de lune | Colossus, deux tirages, talents. Réécrite d'après le code le 15 octobre 2026. | code | |
| P-68 | `combat/garrisons-and-operations` | Garnisons et opérations groupées | Garnison, places, accueil, combat à plusieurs, récupération par la Station de l'hôte, appel à l'aide, opération groupée (rassemblement, rendez-vous, places, butin, limite d'attaques), talents de doctrine. Rédigée d'après le code le 5 décembre 2026, publiée le 5 décembre 2026 sur décision du responsable (fonction fermée par défaut, ouverte sur Redline, réglage d'univers `grouped-operations`). | code | |

### `espionage`, espionnage
| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-70 | `espionage` | Espionnage (index) | Réécrite d'après le code le 15 octobre 2026. | [E] | |
| P-71 | `espionage/spying` | Espionner | Éclaireur, sondage rapide, détail, interception, vision partagée d'alliance, alerte. **Réécrite d'après le code le 15 octobre 2026.** | [E] | `spy-05` |
| P-72 | `espionage/spy-report` | Lire un rapport d'espionnage | Sections, mention « Niveau d'espionnage insuffisant », historique, alerte d'intrusion. **Réécrite d'après le code le 15 octobre 2026.** | [E] | |
| P-73 | `espionage/sensor-phalanx` | Phalange de capteurs | Portée rapportée à la taille de la galaxie (#889, #913), coût, prérequis, invisibilités. **Réécrite d'après le code le 15 octobre 2026, revue le 5 décembre 2026.** | [E] | |

### `players`, joueurs et règles
| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-80 | `players` | Joueurs (index) | | | |
| P-81 | `players/rankings` | Classements et points | 4 classements de joueurs et 2 d'alliance, 1 point par 1 000 ressources du coût de catalogue, tous les vaisseaux au militaire. Réécrite d'après le code le 15 octobre 2026 (`tools/players_pages`). | [J] + code | |
| P-82 | `players/beginner-protection` | Protection des débutants | Protection nouvel arrivant (7 jours, fixe), paliers de points, inactivité. Réécrite d'après le code le 15 octobre 2026. | [J] + code | |
| P-83 | `players/attack-limit` | Limite d'attaques | 6 par tranche fixe de 24 h, missiles compris, destruction de lune exclue. Réécrite d'après le code le 15 octobre 2026. | [J] + code | |
| P-84 | `players/vacation-mode` | Mode vacances | 48 h min, conditions, univers privé gelé. Réécrite d'après le code le 15 octobre 2026. | [J] + code | |
| P-85 | `players/inactivity` | Inactivité | Délai par univers, activité par univers, succession du fondateur. Réécrite d'après le code le 15 octobre 2026. | [J] + code | `players-14` |
| P-86 | `players/alliances` | Alliances | Fonder, recrutement, intégration, rangs, fonctions et droits, succession, identité, dissolution. Réécrite d'après le code le 15 octobre 2026 ; audit du 5 décembre 2026 (promotion automatique, candidatures, profil public, bannière spéciale, départs et progression, dissolution différée). | code | `players-07` |
| P-87 | `players/pacts-and-wars` | Pactes, fair-play et guerres | Pactes, violations, fair-play de 0 à 100, votes de tous les membres, guerres et score. Réécrite d'après le code le 15 octobre 2026 ; diplomatie complète le 5 décembre 2026 (buts de guerre, mise, traités, caution, casier, chronique, dividendes de paix, bilan de guerre). | code | `players-13`, `war-01` |
| P-88 | `players/alliance-missions` | Missions et station d'alliance | Trésorerie par convois, entraide, station à 3 paliers, missions V2 (inscription, effort relatif), talents. Réécrite d'après le code le 15 octobre 2026 ; missions et récompenses réalignées sur le réglage du 21 octobre 2026 ; audit du 5 décembre 2026 (aide 72 h et refus, plafond 120 h / 100 %, effort par part, deux missions, 21 talents, plafond d'XP des missions par palier). | [J] + code | `players-08`, `players-12`, `alliance-01`, `alliance-02` |
| P-89 | `players/messages-and-reports` | Messagerie et rapports | Chat, rapports gardés 7 jours, partage (30 jours), réglages des rapports. Réécrite d'après le code le 15 octobre 2026. | [J] + code | |
| P-90 | `players/game-rules` | Règlement | | | `players-09` |

Nouvelle page (15 octobre 2026, non publiée) :

| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-106 | `economy/stellar-bank` | Banque stellaire | Vendre et acheter des ressources contre des Crédits, cours, taxe, livraisons. | code | `bank-01` |

Nouvelle page (16 octobre 2026, non publiée jusqu'à la mise en production de la suppression de compte) :

| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-115 | `players/account-deletion` | Supprimer son compte | Demande depuis les Paramètres, 7 jours sous protection, annulation (lien du mail, 48 h, 30 jours), alliances, ce qui disparaît, abonnements. | code, publiée le 21 octobre 2026 | |
| P-117 | `players/account-credentials` | Pseudo, e-mail et mot de passe | Onglet Compte des Paramètres, mot de passe actuel exigé, pseudo gratuit tous les 7 jours (identifiant de connexion, « Anciennement » et réservation 30 jours, anciens liens), adresse par code de 6 chiffres valable 30 minutes, ancienne adresse prévenue, 24 h entre deux changements, autres sessions fermées au changement de mot de passe, rien pendant une suppression. Rédigée d'après le code le 27 octobre 2026 (CRD-402), non publiée, à publier après la fusion de Backend#666 et Frontend#1395. Audit du 5 décembre 2026 : #666 et #1395 sont en production, règle du « @ » ajoutée (Backend#674), prête à publier. | code | |

Nouvelle page (5 décembre 2026, non publiée) :

| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-161 | `players/achievements-and-trophies` | Hauts faits, trophées et titres | Hauts faits et leur classement, trophées de carrière (paliers, points stellaires une fois par compte, décroissance sur une même cible), 3 insignes et un titre par univers, accord des titres. Fonctions d'univers fermées par défaut. Rédigée d'après le code le 5 décembre 2026, publiée le 5 décembre 2026 sur décision du responsable. | code | `players-15` |
| P-162 | `players/gifts-and-pushing` | Dons, pushing et trésorerie d'alliance | Pushing interdit sans seuil chiffré, compte joué par un autre et reprise de compte interdits, circuits permis (convoi vers la trésorerie 5 000 000 par ressource, aide 50 000 par membre et ×5 pour l'alliance sur 24 h glissantes, demande 72 h, mission Entraide à 25 %, échange équilibré), sanctions et contestation (CGU 3.2, 4.1, 4.2, 6, 7). Rédigée d'après le code et les CGU le 7 décembre 2026, après une réclamation pour pushing (« rien n'était noté dans le wiki »), publiée le 13 décembre 2026. ⚠️ La règle 3 (« pas de seuil chiffré ») contredit P-163 (tolérance de 48 h de production) depuis la mise en prod des règles du push : à réaligner. | code + CGU | `players-17` |

Nouvelle page (12 décembre 2026, non publiée jusqu'à la mise en production des règles du push) :

| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-163 | `players/push-trades-and-moons` | Push, échanges et lunes | Ce qui compte (20 % de points d'écart, transports, débris recyclés), déductions (retours, relais 72 h, combat mené ensemble), tolérance de 48 h de production sur 7 jours, jauge, avertissement, « tout donner puis arrêter », motif, contrat d'échange (80 à 125 %, 72 h), tentatives de lune (offerte, prépayée, croisée, entre alliés 1 par semaine et par paire), verrou d'abandon. Rédigée d'après le code des branches `feat/push-contracts` (Backend#948 et suivantes) le 12 décembre 2026, publiée le 13 décembre 2026 (règles en prod). | code | |

### `misc`, divers
| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-91 | `misc` | Divers (index) | | | |
| P-92 | `misc/maintenance` | Maintenance | | [B] + [J] | `misc-01` |
| P-93 | `misc/premium` | Premium, boutique, Points stellaires | PvP = cosmétique seulement. | [J] | `misc-02` |
| P-94 | `misc/empire-and-bookmarks` | Vue Empire et favoris | Favoris avec note, page Favoris, envoi de flotte vers un favori. | [J] + note de version | |
| P-95 | `misc/referral` | Parrainage | | [J] | `misc-03` |
| P-160 | `misc/shop-and-cosmetics` | Boutique et cosmétiques | Ce qui se vend, où se porte chaque cosmétique (par univers, par compte), vitrines et Collection, Atelier, codes cadeaux et codes promo. Rédigée d'après le code le 5 décembre 2026, publiée le 5 décembre 2026 sur décision du responsable, sans lien depuis les index. | code | `misc-08` |
| P-97 | `misc/changelog` | Historique du wiki | | | |

### `dynasty`, dynastie et talents (ajoutée le 6 octobre 2026, non publiée jusqu'à la sortie)
| ID | Chemin | Page | Contenu | Sources | Manque |
|---|---|---|---|---|---|
| P-100 | `dynasty` | Dynastie et talents (index) | Modèle dynastie + classe + arbre commun, sommaire. | Code [E] | |
| P-101 | `dynasty/dynasties` | Les dynasties | L'Héritage, L'Accord, Le Chœur ; traits et classes exclusives. | Code [E] | |
| P-102 | `dynasty/classes` | Les classes | Les 10 classes, maîtrise, changement de classe (changement offert par un rééquilibrage ajouté le 5 décembre 2026). | Code [E] | |
| P-103 | `dynasty/talents` | Les talents | Deux arbres, points par niveau, portes, brouillon, réinitialisation, plafonds et accents. Réécrite d'après le code le 15 octobre 2026. Réinitialisations offertes par un rééquilibrage ajoutées le 17 octobre 2026. Audit du 5 décembre 2026 : Arsenal et Courant porteur hors plafonds, opérations groupées, onglet Talents du profil. | Code [E] | `dynasty-04`, `dynasty-21`, `dynasty-22` |
| P-104 | `dynasty/common-tree` | L'arbre commun | Prospérité, Exploration, Logistique, builds à 50 points. Réécrite d'après le code le 15 octobre 2026. Audit du 5 décembre 2026 : second centre d'innovation (#859, #914). | Code [E] | `dynasty-23`, `dynasty-24`, `dynasty-46` |
| P-105 à P-114 | `dynasty/classes/<code>` | Un arbre de classe par page | `admiral`, `builder`, `energist`, `theorist`, `navigator`, `shadow`, `archivist`, `veteran`, `symbiote`, `oracle` : 3 branches × 9 rangées, exemples, builds à 25 points. Réécrites d'après le code le 15 octobre 2026 ; Bâtisseur, Amiral, Théoricien et Symbiote mis à jour du rééquilibrage le 17 octobre 2026, à pousser à sa sortie en production. Audit du 5 décembre 2026 : Bâtisseur (Coup de maître 3 %, Première coulée bornée, notifications), Navigateur, Archiviste, Amiral, Théoricien, Énergéticien (libellés). | Code [E] | `dynasty-05` à `dynasty-20`, `dynasty-30` à `dynasty-46` |
| P-116 | `dynasty/experience` | Expérience et niveau | Les deux sources d'XP (quêtes, record de points), ce qui fait monter les points, ce qui ne rapporte rien (combats, pillage, recyclage, missions d'alliance), pertes et reconstruction, niveau, maîtrise de classe, seuils des 50 niveaux. Demandée par un joueur (Shary, 23 octobre 2026). Rédigée d'après le code le 24 octobre 2026, publiée le 30 octobre 2026. | Code [E] | |

[E] = code du jeu fourni par l'équipe (règles « déduites du code », AGENTS §4). Détail des données : [DONNEES.md §18](DONNEES.md).

Pages par unité (17 bâtiments, 17 recherches, 14 vaisseaux, 10 défenses) : plus tard, sous `economy/buildings/<code>`, `research/technologies/<code>`, `fleet/ships/<code>` et `defense/defenses/<code>`. Les pages de liste suffisent pour le lancement.

---

## 4. Modèle de page

En bref · encart « paramètre d'univers » si besoin · Règles · Exemple chiffré · Données détaillées · Pièges fréquents · Pages liées. **Aucune mention d'OGame**, sauf sur P-06 « Vous venez d'OGame ? », qui ne traite que de ce en quoi Dynasty Nova se démarque. Titres de section dans les trois langues :

| FR | EN | ES |
|---|---|---|
| En bref | In short | En resumen |
| Règles | Rules | Reglas |
| Exemple chiffré | Worked example | Ejemplo numérico |
| Données détaillées | Detailed data | Datos detallados |
| Pièges fréquents | Common pitfalls | Errores frecuentes |
| Pages liées | Related pages | Páginas relacionadas |

---

## 5. Ordre de rédaction (lots 1 et 2 inversés)

**Lot 1, pages catalogue et débutant (données du jeu complètes)**
1. P-05 Glossaire
2. P-41 Vaisseaux, P-42 Tirs rapides
3. P-51 Défenses, P-53 Missiles
4. P-24 Bâtiments, P-25 Formules
5. P-31 Technologies, P-32 Arbre technologique
6. P-03 Didacticiel, P-02 Premiers pas
7. P-06 Vous venez d'OGame ?
8. P-15 Coloniser, P-16 Abandonner, P-14 Planètes
9. P-04 Interface

**Lot 2, règles déjà confirmées**
10. P-82 Protection des débutants (après `players-03`), P-81 Classements
11. P-64 Débris, P-65 Reconstruction
12. P-12 Coordonnées, P-13 Vue galaxie
13. P-83 Limite d'attaques, P-84 Vacances, P-92 Maintenance
14. P-21 Ressources, P-22 Énergie, P-23 Stockage
15. P-73 Phalange, P-47 Porte de saut (débloquées) ; P-17 Lunes bloquée (`universe-09`)
16. P-86 à P-89 Alliances
17. P-93 Premium

**Lot 3, après les réponses de l'équipe**
18. Espionnage (P-71, P-72), Combat (P-61, P-63, P-67)
19. Déplacements et missions (P-44, P-45, P-46)
20. P-90 Règlement, P-85 Inactivité, P-11 Univers
21. Pages par unité, FAQ, index des rubriques

---

## 6. Création sur le wiki

- `wiki-01` ✅ Droits actifs. Arborescence créée le 2 octobre 2026 (FR et EN, non publiée).
- `wiki-02` : espagnol en attente. Les pages ES seront créées dès l'activation.
- `wiki-05` ⏳ **Menu de navigation** : il est en mode statique et ne contient que « Accueil » (mon compte n'a pas accès à sa configuration). À régler par un administrateur : Administration > Navigation > mode **« Arborescence du site »** (Site Tree), qui liste automatiquement rubriques et pages dans chaque langue. En attendant, l'accueil FR et EN contient l'index complet.
- `wiki-06` ✅ Droit `write:assets` actif ; 67 illustrations et 4 captures en ligne. (Ancien point : : le compte peut créer des dossiers de médias mais pas y déposer de fichiers (« You are not authorized to upload files »). À donner : le droit `write:assets` au groupe « Membre ». Dossier prêt : `/game/client-3-1-0`. Plan des images : [assets/manifest.json](assets/manifest.json).)
- `wiki-04` ⏳ Sur les pages EN, l'interface du wiki affiche des clés brutes (« page.unpublished », « actions.edit », « comments.title »). L'administrateur doit installer le pack de langue anglais (Administration > Langues > English > télécharger).
- `wiki-03` ✅ : pages **non publiées** jusqu'à validation.
- [tools/create-tree.js](tools/create-tree.js) a créé les 70 pages squelettes en FR et en EN (accueil exclu), non publiées. Il ignore les pages existantes : on peut le relancer avec `es` quand la langue sera activée.

## 7. Questions pour l'équipe

✅ = répondu · ⏳ = en attente de l'équipe de développement · ⚠️ = réponse à clarifier.

### Généraux
- `general-01` ✅ Pas de liste officielle des divergences avec OGame.
- `general-02` ✅ Les formules peuvent être publiées.
- `general-03` ✅ Le wiki couvre **tous les univers**. Tout paramètre réglable par univers est signalé par l'encart standard (§8).

### Accueil
- `home-01` ✅ Discord : https://discord.gg/nmt2bse7cR

### Bien démarrer
- `start-01` ✅ Conseil officiel : se laisser guider par les quêtes.
- `start-02` ✅ L'expérience servira à la progression du personnage (fonctionnalité à venir).
- `start-03` ✅ Pas de palier après le 7e. Les quêtes ne rapportent de Points stellaires dans aucun univers.
- `start-04` ⏳ (5 décembre 2026) Quelles fonctions coupées par défaut sont ouvertes sur Redline : garnisons et opérations groupées (`grouped-operations`), Courant porteur (`updraft`), trophées, titres, musique, effets sonores, notifications web ? Les pages FAQ, glossaire et « Vous venez d'OGame ? » disent « dans les univers qui les ouvrent (fermées par défaut) » faute de connaître la valeur Redline, au lieu de l'encart d'univers.

### Glossaire
- `glossary-01` ✅ Les vaisseaux seront traduits. En attendant, le wiki utilise une traduction anglaise des noms français (§8). **5 décembre 2026** : Les vaisseaux sont traduits dans le jeu depuis Frontend #1366 (24 octobre 2026), avec exactement les noms anglais provisoires du §8 ; le glossaire est corrigé. Reste à retirer l'avertissement « noms provisoires » des pages EN des autres rubriques (vaisseaux, flotte, combat…), hors de ce lot.
- `glossary-02` ✅ On reprend les noms du jeu tels quels, même incohérents entre langues.

### Vous venez d'OGame
- `ogame-01` ✅ Liste officielle fournie (DONNEES §13).

### Univers
- `universe-01` ✅ Type d'univers (andromeda, orion, quantum, vega) et biome (1 à 8) : tirés au hasard, purement cosmétiques. Biome de planète (1 à 6) : cosmétique aussi.
- `universe-02` ✅ (code, 15 octobre 2026) Le code ne porte ni liste ni calendrier : chaque univers est créé avec sa date d'ouverture, et le jeu les affiche à l'écran Univers (compte à rebours, inscriptions fermées). Seuls les univers privés ont une date de fin. P-11 renvoie à cet écran ; tenir une liste dans le wiki reste un choix éditorial. (Question : Liste et calendrier des univers.)
- `universe-03` ✅ Révisé par le code (15 octobre 2026) : **la carte boucle** sur les galaxies et sur les systèmes depuis le 9 octobre 2026 (Backend #509, #513), plus court des deux sens ; les positions ne bouclent pas. Distance entre galaxies : 20 000 × écart. P-12 corrigée. (Ancienne réponse : la carte n'est pas circulaire.)
- `universe-04` ✅ PvE = combats contre des joueurs non humains. Des planètes non joueurs existent sur la bêta, équilibrage en cours.
- `universe-05` ✅ Table par position (taille moyenne ± 15, température, types), planète mère à 163 cases. Voir [DONNEES.md §3](DONNEES.md).
- `universe-06` ✅ Plus une planète est proche du soleil, plus elle est chaude et plus les Capteurs photovoltaïques produisent. Plus elle est loin, plus elle est froide et plus le Condensateur produit d'hydrogène. ✅ Formules : Condensateur × (1,44 − 0,004 × Tmax), Collecteur Tmax / 4 + base, Capteurs × (1 + T actuelle / 100). Les +23 % de ma planète sont confirmés (T = 23 °C).
- `universe-07` ✅ Cosmologie appliquée 1 = planète mère + 1 colonie, puis 1 colonie de plus tous les 2 niveaux. ✅ Confirmé par le code (15 octobre 2026) : planètes = 1 + partie entière((N + 1) / 2), lunes non comptées.
- `universe-08` ✅ Comme OGame : 1 % par 100 000 débris, plafond 20 %.
- `universe-09` ✅ Comme OGame. ✅ (code, 15 octobre 2026) Base lunaire : 20 000 métal, 40 000 cristal, 20 000 hydrogène au niveau 1, facteur 2, aucun prérequis, pas de niveau maximal ; premier bâtiment obligatoire d'une lune, non démolissable ; 3 cases ouvertes et 1 occupée par niveau, plafond partie entière((diamètre / 1 000)²). P-17 rédigée d'après le code, laissée non publiée pour relecture.

### Économie
- `economy-01` ✅ Taux de fonctionnement par pas de 10 %.
- `economy-02` ✅ Le Collecteur solaire produit selon la position (température).
- `economy-03` ⚠️ (code, 5 décembre 2026) Réponse caduque : depuis Backend#749 (8 novembre 2026, migration Version20270419090000), aucun bâtiment ni recherche n'a de niveau maximal, sauf la Base planétaire (1) et Diplomatie Stellaire (8). P-24, P-24b, P-23, P-28, P-29 et P-25 corrigées ; annexe P-24b prolongée jusqu'au premier niveau dont le coût dépasse 100 milliards (50 au plus). (Ancienne réponse : niveaux maximum définitifs, aller plus haut ne débloquerait rien.)
- `economy-04` ✅ Hydrogène : 10 × N × 1,1^N × (1,44 − 0,004 × Tmax).
- `economy-05` ✅ 80 % × (temps restant / durée totale) pour bâtiments et recherches ; 80 % des unités non livrées pour vaisseaux et défenses ; rien pour une commande encore en file.
- `economy-06` ✅ Les ordres en file sont payés au lancement.
- `economy-07` ✅ La démolition retire les points, ne coûte et ne rend rien, dure la moitié du temps de construction.
- `economy-08` ✅ Règles complètes (part, délai 30 min à 12 h, vaisseaux hors stock pendant la réparation). ✅ Le wiki s'arrête au niveau 10. ⚠️ (code, 5 décembre 2026) Niveau maximal levé (#749) : coefficient connu jusqu'au niveau 20 (57 % dès le 18, inchangé au-delà) ; P-28 donne les 20 niveaux. Corrigé aussi : les vaisseaux en réparation restent comptés dans les points ; l'Assembleur moléculaire double la vitesse de réparation (#633) ; abandon possible et blocage du mode vacances (#907, main seulement). ✅ (code, 19 décembre 2026, Backend#985) Formule de durée en KaTeX et cadence par niveau sur P-28 ; lecture par l'espionnage (paliers, Lecture de combat, Mouchard) et éviction en débris ajoutées à P-28, P-72 (rapport d'espionnage) et à l'Ombre : à pousser après la sortie de Backend#985 / Frontend#1749.
- `economy-09` ✅ Le Modulateur planétaire ajoute des cases. Il ne consomme pas d'énergie en fonctionnement. ✅ 5 cases par niveau, +1 aux niveaux pairs (table complète). ✅ 1 000 énergie requise au niveau 1 : seuil de production, non consommé.
- `economy-10` ✅ Le Centre logistique agrandit les entrepôts de 10 % par niveau et n'est plus un prérequis de Diplomatie Stellaire. P-29 rédigée.

### Recherche
- `research-01` ✅ Effets détaillés (DONNEES §11.1). Calcul Quantique : 1 + niveau emplacements de flotte. Cosmologie : bases = 1 + partie entière((N + 1) / 2), ce qui confirme `universe-07`. Confirmé et complété par le code le 15 octobre 2026 (DONNEES §5, « Relevé dans le code ») : Plasma 1 / 0,66 / 0,33 % par niveau, Science Énergétique (Réacteur), portée des missiles, changements de moteur.
- `research-02` ✅ N meilleurs Centres des autres bases au niveau N, s'ils sont au moins au niveau du Centre local. Confirmé par le code le 15 octobre 2026 (`ResearchNetworkCalculator`) : réseau fixé au lancement, Centre local d'au moins 1, talents du Théoricien en plus.
- `research-03` ⏳ (code, 15 octobre 2026) Le Récupérateur doit passer au Moteur Magnétique au niveau 17 de cette recherche (`ship.reactor_upgrades`), mais Moteur Magnétique plafonne au niveau 15 : ce changement de moteur est inatteignable. Voulu (seul le passage à la Navigation Transdimensionnelle 15 compte) ou niveau à corriger ? Le wiki ne cite que le passage atteignable. **Tranchée par le code le 5 décembre 2026** ✅ : depuis Backend#749 (8 novembre 2026), Moteur Magnétique n'a plus de niveau maximum, donc le passage du Récupérateur au Moteur Magnétique 17 (vitesse 4 000, consommation 600) est atteignable ; avec Navigation Transdimensionnelle 15, le moteur le plus avancé l'emporte (`ReactorUpgrades::bestReachedWith()`). Les deux passages sont dans la page.
- `research-04` ⏳ (texte du jeu, 15 octobre 2026) L'aide du réseau en jeu (`pages.research.network.description`, FR et EN) parle « du Centre d'innovation le plus avancé de votre empire », alors que la Collaboration Stellaire en met jusqu'à N en réseau (N = son niveau). À remonter à l'équipe ; le wiki suit le code. Revu le 5 décembre 2026 (front ac2b4b08e) : le texte dit toujours « Le Centre d'innovation le plus avancé de vos bases », toujours ⏳.

### Flotte
- `fleet-01` ✅ (corrigé par le code le 15 octobre 2026) Une commande de vaisseaux ou de défenses est vérifiée en entier quand elle est passée, puis chaque unité est payée à son entrée en production (voir `fleet-09`) ; bâtiments et recherches payés au lancement. P-43 et P-41. (Ancienne réponse : payés par unité à la mise en file.) **⚠️ 5 décembre 2026** : changé par Backend#898 (2 décembre 2026) : seule la première unité doit être en stock quand la commande démarre sur un chantier libre, une commande en file (ou des unités ajoutées) n'est plus vérifiée sur le stock ; la première unité impayable à son tour abandonne la commande. P-43 et P-41 corrigées.
- `fleet-02` ✅ Statistique réservée, **sans effet** (toujours lue par aucun calcul, code du 15 octobre 2026).
- `fleet-03` ✅ (code, 15 octobre 2026) Vitesse réglable de **1 % à 100 %, par pas de 1** (l'ancien pas de 10 % est périmé). Formules de distance, durée et consommation confirmées ; la carte est circulaire pour galaxies et systèmes, et l'hydrogène du voyage occupe la soute (DONNEES « Flotte (code, 15 octobre 2026) »). Retour payé au départ, sauf Colonisation et Stationnement.
- `fleet-04` ✅ (code, 15 octobre 2026) Rappel possible à l'aller et pendant le maintien d'une expédition, jamais au retour ni pour un dépôt à la Station stellaire. Retour en autant de temps que l'aller déjà volé. L'hydrogène n'est pas remboursé (sauf talent).
- `fleet-05` ✅ (code, 5 décembre 2026) Garnison (`station`) et Opération groupée (`operation`) existent depuis Backend#657, #660, #661, ouvertes aux alliances liées par un pacte d'alliance (#793), mode Rendez-vous (#806) ; interrupteur d'univers `grouped-operations`, fermé par défaut, ouvert sur les univers existants (Redline). P-45 et P-44 mises à jour ; la page de règles complète revient à la rubrique Alliances. (Ancienne réponse : le terme « Attaque groupée » existe dans les traductions du jeu) Attaque groupée et défense alliée possibles **uniquement au sein d'une alliance**. ⏳ L'équipe vérifie si c'est implémenté : elles n'apparaissent pas dans les 8 missions du jeu. Non documenté d'ici là. Complément (audit Alliances) : Les attaques groupées existent : opérations groupées (deux modes) et garnisons, réservées aux membres d'une alliance et aux alliés d'un pacte d'alliance, derrière un interrupteur d'univers (ouvert sur Redline). Page P-68 `combat/garrisons-and-operations` (lot Combat), non publiée.
- `fleet-06` ✅ (code, 15 octobre 2026) Note de version : espace lointain, résultats possibles, taille des trouvailles, épuisement. Durée, nombre simultané, plafond lié au meilleur joueur et seuils d'épuisement (10 et 25 sur 24 h) tirés du code et publiés. Les probabilités des résultats, des tailles et l'effet chiffré de l'épuisement sont des tirages cachés : **retirés** de P-46 (voir `fleet-12`).
- `fleet-07` ✅ Table de recharge, coût, prérequis (DONNEES §11.6), confirmés par le code le 15 octobre 2026 ; sauts entre lunes du même joueur seulement, pas de niveau maximum.

### Défense
- `defense-01` ✅ Barrière et Dôme : 70 % de chances de reconstruction. L'équipe confirme pour toutes les défenses : « chaque unité de défense détruite a 70 % de chance d'être réparée ». Voir `combat-09`.
- `defense-02` ✅ 10 cases par niveau ; Intercepteurs 1 case, Ogives 2.
- `defense-03` ✅ (code, revérifié le 5 décembre 2026 : `MissileRange`, `MissileFlight`, `MissileBarrage`, `SiloCapacity` inchangés depuis le 15 octobre) Portée : 5 × Moteur Magnétique − 1 systèmes, dans la même galaxie seulement, distance mesurée sur l'anneau des systèmes. Vol : 30 s par système, 30 s au moins. Interception : une Contre-ogive abat une Ogive, sans tirage, avant les dégâts, et elle est consommée. Dégâts : 12 000 × (1 + 0,1 × Systèmes Offensifs) par Ogive arrivée, mis en commun, dépensés sur bouclier + coque de chaque défense par ordre de résistance (cible désignée d'abord), unités entières seulement, lignes trop chères sautées. Seuls changements : Arsenal balistique sans niveau maximal (#749), limite d'attaques doublée en guerre (#724), rapport partageable (#762). Voir DONNEES §7.

### Combat
- `combat-01` ✅ Même fonctionnement qu'OGame (tours, tirs, cibles, tirs rapides).
- `combat-02` ✅ Règle du 1 %, absorption puis coque, régénération à chaque round. Barrière et Dôme : boucliers individuels, pas global.
- `combat-03` ✅ (code, revérifié le 5 décembre 2026) Les dégâts de coque ne durent que le temps du combat : seuls les boucliers se rechargent entre les rounds, et après le combat le jeu ne garde que les quantités (`BattleOutcome`), donc une unité survivante repart intacte. Vaut aussi pour les garnisons et les opérations groupées. Écrit sur P-61, règle 16.
- `combat-04` ✅ (code, 5 décembre 2026) Le taux de 50 % est une constante du code (`LootRate::STANDARD_PERCENT`), pas un paramètre d'univers ; P-63 n'a plus d'encart. Il est modifié par les talents (Part du butin de l'Amiral #585, cibles abandonnées, Percée sur un match nul, abris du défenseur, plancher 30 %) et, pour une opération groupée, par la moyenne pondérée des talents des participants (`LootRate::forFormation`). Pas d'ordre : réduction proportionnelle si la soute est trop petite. L'ancienne incohérence (encart d'univers) est levée.
- `combat-05` ✅ Taux fixe de 50 %, dégressif de fait sur le stock. La limite d'attaques fonctionne par tranche de 24 h fixe (pas glissante).
- `combat-06` ✅ Les vaisseaux civils détruits produisent des débris. ✅ Les débris ne disparaissent jamais.
- `combat-07` ✅ Reconstruction des défenses : 70 % fixe.
- `combat-08` ✅ Formules OGame, un combat d'abord, tirages sur victoire nette (DONNEES §11.4).
- `combat-09` ✅ Tirage indépendant à 70 % par unité. **P-65 débloquée.** (ta question) Reconstruction : chance de 70 % par unité, ou 70 % arrondi à l'inférieur ? Avec 2 Barrières détruites, combien reviennent ? ⚠️ `defense-01` (« 70 % de chances ») et `combat-07` (« fixe ») se contredisent. Le brief disait « 10 canons détruits → 7 reconstruits ».

### Espionnage
- `spy-01` ✅ Formule et paliers (DONNEES §11.5). Revérifié dans le code le 15 octobre 2026 : inchangé ; les talents d'alliance comptent aussi dans le risque (DONNEES « Espionnage (code, 15 octobre 2026) »).
- `spy-02` ✅ Formule bornée 5 à 25 %, un tirage pour toute la vague.
- `spy-03` ✅ Le joueur espionné est prévenu. Précisé par le code le 15 octobre 2026 : sans nom si la vague passe, identifié ou localisé si elle est abattue ; pas d'alerte sur une planète abandonnée, en vacances ou si le joueur a désactivé ces alertes.
- `spy-04` ✅ Portée niveau² − 1 systèmes, 5 000 hydrogène par scan. ⚠️ corrigé le 15 octobre 2026 : la portée boucle sur les systèmes de la galaxie (le code mesure la distance par le plus court côté de l'anneau), contrairement à « carte non circulaire » ; missions Espionnage et Recyclage invisibles, trafic de la lune invisible. ⚠️ Révisé par le code le 5 décembre 2026 : la portée n'est plus niveau² − 1. Depuis Backend#889 (en prod) elle vaut max(1, arrondi((N² − 1) × S / 499)), S = systèmes par galaxie ; Backend#913 (main seulement) ajoute le plancher min(N² − 1, arrondi(N × S / 99)). Sur 99 systèmes : 1, 2, 3, 4, 5, 7, 10… toute la galaxie au niveau 16. P-73 réécrite.
- `spy-05` ⏳ **Éditoriale, au responsable** : la formule du contre-espionnage (5 à 25 %) est publiée depuis le 2 octobre (`spy-02`) et la réécriture la garde. La consigne « pas de probabilités ni de tirages cachés » invite à la retirer ; un talent de l'Ombre affiche d'ailleurs ce risque en jeu. La réécriture ne publie pas les chances du second tirage (identifié ou localisé). Garder la formule, ou ne donner que la fourchette 5 à 25 % et les cas à risque nul ? Toujours ouverte au 5 décembre 2026 : la formule reste publiée telle quelle (non tranché). Le code ne la change pas ; précision ajoutée à P-71 : les garnisons d'alliés ne comptent pas dans $V$.
- `spy-06` ⏳ **Éditoriale, au responsable** : le code mesure toutes les distances sur une carte qui boucle (galaxies et systèmes), alors qu'AGENTS.md §4 et plusieurs pages disent « la carte n'est pas circulaire ». P-73 suit le code ; AGENTS.md n'est pas modifié dans ce lot (fichier commun aux rubriques). ✅ (5 décembre 2026) AGENTS.md §4 dit désormais « la carte boucle sur les galaxies et les systèmes », conforme au code ; les pages Univers et Espionnage le suivent. Reste un écart hors rubrique : voir `universe-15`.

### Joueurs
- `players-01` ✅ Classement général = économie + recherche + militaire. ✅ (code, 15 octobre 2026) Tous les vaisseaux comptent au militaire, civils compris ; points sur le coût de catalogue.
- `players-02` ✅ Les points baissent quand on perd des unités ou qu'on démolit.
- `players-03` ✅ **Le texte du jeu fait foi** : on ne peut attaquer ni un joueur beaucoup plus faible, ni un joueur beaucoup plus fort, selon la tranche du plus faible. Le brief est corrigé.
- `players-04` ✅ Les espionnages ne comptent pas. Guerres et pactes ne changent ni le combat, ni le pillage, ni la limite.
- `players-05` ✅ L'inactivité ne s'accumule pas pendant les vacances. ✅ Pas de durée maximale, pas de fin automatique. ✅ (code, 15 octobre 2026) Nuance : sans effet pour les attaques, mais la succession du fondateur compte les jours de vacances (perte du siège à 14 jours) ; écrit sur P-84 et P-85.
- `players-06` ✅ Un seul palier, 14 jours par défaut (paramètre d'univers). Pas de suppression ni d'abandon automatique.
- `players-07` ✅ 10 à 50 membres selon la Diplomatie Stellaire du fondateur, +6 avec Ambassades.
- `players-08` ✅ 14 talents (DONNEES §11.7).
- `players-09` ✅ **Aucun règlement publié.** P-90 bloquée tant que l'équipe n'a pas rédigé de règlement (`rules-01`).

### Note de version du 2 octobre 2026
- `patch-01` ✅ (code, 15 octobre 2026) ~~Les 7 jours sont un paramètre d'univers.~~ Non : 7 jours en dur (`NewcomerProtection::DURATION_DAYS`), identiques dans tous les univers. ✅ Les deux protections se cumulent : une attaque doit passer l'une et l'autre (puis la limite d'attaques).
- `patch-02` ⏳ (remonté à l'équipe ; 5 décembre 2026 : le code attache le Premium au compte, valable dans tous les univers, PvP compris, et l'échange de 350 points ne vérifie pas le mode de l'univers ; l'aide du jeu, `pages/help.json` `pvpLongDescription`, dit toujours « aucun avantage de jeu ») Le Premium (files de 5 ordres au lieu de 2) s'obtient avec 350 Points stellaires. Or l'aide du jeu dit qu'en PvP les Points stellaires ne servent qu'au cosmétique, « sans aucun avantage de jeu ». Le Premium est-il disponible dans les univers PvP ? Faut-il corriger le texte de l'aide ?
- `patch-03` ✅ L'Éclaireur n'est pas perdu. Cosmologie Appliquée est requise. Durée sur place, nombre d'expéditions simultanées et coût en hydrogène connus (DONNEES §10).
- `patch-04` ⏳ La note 3.5.0 annonce « Premium : une expédition simultanée de plus pour les abonnés ». C'est un avantage de jeu, alors que le wiki présente le Premium comme du confort et affirme qu'aucun achat ne donne d'avantage de jeu en PvP. L'avantage s'applique-t-il aux univers PvP ? Faut-il nuancer la section « Aucun pay to win » ? (Non reporté dans le wiki en attendant.)

### Nouvelles questions (2 octobre 2026)
- `players-10` ✅ 7 jours sur Redline (constaté, confirmé le 2026-10-06), réglable par univers ; 14 jours par défaut. (Ancienne question : Inactivité : 14 jours par défaut selon l'équipe, mais l'univers Redline renvoie `inactivityDays: 7`. Redline est-il réglé à 7 jours ?)
- `rules-01` ✅ (P-90 bloquée jusqu'à un texte officiel) Qui rédige le règlement (multicompte, sitting, push, partage de compte) et la page de conditions d'utilisation ? Le wiki ne publiera rien tant qu'il n'existe pas de texte officiel.
- `text-01` ✅ Le texte sur le pillage est jugé correct (50 % à chaque fois, donc dégressif de fait). Ne pas parler de l'indicateur d'inactivité. Reste à corriger : DONNEES §11.9.
- `moon-01` ✅ P-47 et P-73 débloquées. (Question : Porte de saut et Phalange sont maintenant entièrement documentées. Peut-on débloquer P-47 et P-73 ? P-17 Lunes reste bloquée faute de données sur la Base lunaire.)

### Formules à confirmer par l'équipe (déduites des valeurs du jeu, pas encore confirmées)

Règle : aucune de ces formules ne va dans le wiki avant confirmation. Les pages concernées n'affichent que des valeurs relevées en jeu.

- `formula-01` ✅ (code, 15 octobre 2026) Exact : mines 30, 20 et 10 × N × 1,1^N, consommation 10 × N × 1,1^N, Condensateur × (1,44 − 0,004 × Tmax), Capteurs 20 × N × 1,1^N × (1 + T actuelle / 100). Rédigé sur P-21, P-22 et P-25. (Question initiale : ⏳ Production et consommation des mines. Les valeurs du jeu suivent : Excavateur minéral 30 × N × 1,1^N métal/h ; Extracteur cristallin 20 × N × 1,1^N cristal/h ; Capteurs photovoltaïques 20 × N × 1,1^N énergie (avant bonus de température) ; consommation d'énergie 10 × N × 1,1^N pour l'Excavateur, l'Extracteur et le Condensateur. Est-ce exact ? Le Condensateur produit-il 10 × N × 1,1^N × (1,44 − 0,004 × Tmax) ?)
- `formula-02` ✅ (code) Exact : 5 000 × partie entière(2,5 × e^(20N/33)), plus 10 000 de la Base planetaire. P-23 et P-25. (Question initiale : ⏳ Capacité des entrepôts : les valeurs suivent 5 000 × partie entière(2,5 × e^(20 × N / 33)), plus 10 000 de la Base planetaire. Est-ce exact ?)
- `formula-03` ✅ (code) Corrigé : (métal + cristal + **hydrogène**) / (2 500 × (1 + Fabrique) × 2^Assembleur) heures ÷ vitesse construction, puis ÷ (1 + bonus de vitesse). P-25. (Question initiale : ⚠️ (audit du 15 octobre 2026 : le code compte métal + cristal + **hydrogène**, voir DONNEES §4 ; statut à trancher dans le lot des formules) Durée de construction d'un bâtiment : les valeurs suivent (métal + cristal) / (2 500 × (1 + Fabrique d'automates) × 2^Assembleur moléculaire) heures, divisé par la vitesse construction de l'univers. Est-ce exact ?)
- `formula-04` ✅ (code) Durée de base de l'unité (catalogue) / ((1 + Dock orbital) × 2^Assembleur) ÷ vitesse chantier, puis ÷ bonus de vitesse, au moins 1 s. Navette de fret : 5 400 s de base, 1 080 s au Dock 4. P-25. (Question initiale : ⏳ (ex `fleet-08`) Durée de construction des vaisseaux et défenses au Dock orbital : quelle formule ? Exemple relevé : une Navette de fret avec Dock orbital 4 et Assembleur 0 prend 1 080 s.)
- `formula-05` ✅ (code) Partie entière(Tmax / 4 + 20) par Collecteur, jamais négatif. P-22 et P-25. (Question initiale : ⏳ Collecteur solaire : l'équipe indique « Tmax / 4 plus sa base d'énergie ». La base vaut-elle 20 (35 relevés à Tmax = 60 °C) ?)
- `formula-06` ✅ (code) Exact, arrondi à l'inférieur par ressource ; l'énergie requise suit le même facteur sauf la Station de réparation (2,5). P-24 et P-25. (Question initiale : ⏳ Coût des bâtiments et recherches : coût du niveau N = coût du niveau 1 × facteur^(N − 1), avec les facteurs relevés (1,5 ; 1,6 ; 1,75 ; 1,8 ; 2 ; 3 ; 5) ? Arrondi appliqué ?)
- `moon-02` ⏳ **À clarifier pour compléter P-73** : coût de construction et prérequis de la Phalange de capteur. P-73 est rédigée sans ces données, et P-17 Lunes reste bloquée faute de données sur la Base lunaire (`universe-09`). ✅ (code, 5 décembre 2026) Phalange : 20 000 métal, 40 000 cristal, 20 000 hydrogène au niveau 1, facteur 2, prérequis Base lunaire 1 (migrations Version20260918090000 et Version20260921090000), sans niveau maximum. P-17 et P-73 étaient déjà publiées ; complétées.

### Nouvelles questions (2 octobre 2026, fin de journée)
- `universe-10` ✅ Position ramenée sur une échelle de 15. (Question : Les systèmes comptent de 9 à 20 positions selon l'univers : comment se répartissent taille moyenne, température et types quand un système n'a pas 15 positions ? (P-14 ne donne que la table à 15 positions.))
- `universe-11` ✅ Pionnier consommé ; la colonie démarre avec les ressources embarquées. (Question : Le Pionnier spatial est-il consommé à la colonisation ? Sa cargaison est-elle déchargée sur la nouvelle colonie ? Avec quelles ressources démarre une colonie ?)
- `players-11` ✅ Oui. (Question : Les missiles tirés (Ogives) font-ils baisser les points militaires du tireur ?)
- `fleet-09` ✅ (code, 15 octobre 2026) Une commande de vaisseaux ou de défenses n'est acceptée que si la planète peut la payer en entier quand elle est passée ; chaque unité est ensuite payée quand elle entre en production, et la commande s'arrête si l'unité suivante ne peut pas être payée (`Base::startNextUnit`). Rédigé sur P-26. (Question initiale : ⏳ Paiement des vaisseaux et défenses : « payés par unité à la mise en file » (`fleet-01`) ou « payés à leur tour, abandonnés sans frais si la base ne peut pas payer » (liste du 2 octobre) ? Un texte du jeu évoque une commande coupée « faute de ressources pour l'unité suivante ». Bloque P-43 avec `formula-04`.) **⚠️ 5 décembre 2026** : changé par Backend#898 (2 décembre 2026) : seule la première unité doit être en stock quand la commande démarre sur un chantier libre, une commande en file (ou des unités ajoutées) n'est plus vérifiée sur le stock ; la première unité impayable à son tour abandonne la commande. P-43 et P-41 corrigées.
- `misc-05` ✅ L'attaque aboutit ; seuls les nouveaux départs sont bloqués. (Question : Une flotte d'attaque qui arrive pendant une maintenance : combat différé, annulé, ou retour automatique ?)

- `economy-11` ✅ (code, 15 octobre 2026) Oui, il s'applique aux 10 000 de la Base planetaire, et il s'**additionne** aux autres bonus (Entrepôts fédérés, talents) : DONNEES §4, « Relevé dans le code ». Page `economy/storage` FR et EN complétée. (Question : Le bonus du Centre logistique (+10 % par niveau) s'applique-t-il aussi aux 10 000 de la Base planetaire ? Se cumule-t-il avec le talent Entrepôts fédérés (addition ou multiplication) ?)
- `economy-12` ⏳ (5 décembre 2026) Le Courant porteur (`updraft`, Backend#759) est-il activé sur Redline, et avec quel bonus maximal (défaut 100 %) ? P-118 affiche « non relevé » en attendant.
- `economy-13` ⏳ (5 décembre 2026) Le drapeau `grouped-operations` (garnisons et opérations groupées) est-il bien ouvert sur Redline ? La migration de Backend#785 l'a ouvert sur tous les univers existants le 9 novembre 2026 ; P-29 l'écrit « ouvertes » sur cette base.

- `universe-12` ✅ (code, 15 octobre 2026) Oui, mais **sans arrondi** : la position est lue sur 15 (1 + (p − 1) × 14 / (n − 1)) et le bonus interpolé entre les deux positions voisines ; taille, types et température utilisent, eux, la position arrondie. Pas réglable par univers. Planète mère exclue (sauf part accordée par un talent de dynastie). (Question : Le bonus de position suit-il aussi la mise à l'échelle sur 15 positions dans les univers de 9 à 20 positions ? Est-il réglable par univers ?)
- `universe-13` ⏳ Valeurs Redline non relevées : expéditions (ouvertes ?) et événements cosmiques (météorites, pluies de comètes, impacts géants ; fermés par défaut). P-11 indique « ouvertes » pour les expéditions d'après la note de version. Toujours ouverte au 5 décembre 2026 (pas d'accès à `/universes/{id}`), voir aussi `universe-14`.
- `universe-14` ⏳ (5 décembre 2026) Le Courant porteur (`updraftRule`, Backend#759) est coupé par défaut, bonus maximal 100 % une fois activé (borné à 300 %). Est-il activé sur Redline, et à quel maximum ? P-11 indique « non relevé ».
- `universe-15` ⚠️ (5 décembre 2026) `getting-started/coming-from-ogame` (FR et EN) écrit « Carte circulaire : les distances ne passent jamais par le bord de la galaxie », ce qui contredit le code (la carte boucle, Distance) et P-12. Hors de la rubrique Univers : à corriger par la rubrique Bien démarrer.

### Alliances et banque (15 octobre 2026)
- `players-12` ✅ (responsable, 15 octobre 2026) Oui : encart « Par défaut : fermées · Redline : ouvertes » ajouté à P-88. (Question : Les missions d'alliance sont-elles ouvertes sur Redline ? Elles s'ouvrent univers par univers (fermées par défaut, réglage du back-office) ; la page P-88 dit seulement que l'onglet peut manquer.)
- `players-13` ✅ (responsable, 15 octobre 2026) Oui, c'est écrit sur P-87 (règle 3), FR et EN. (Question **éditoriale** : un membre en période d'intégration qui viole un pacte ne coûte aucun point de fair-play à son alliance. Faut-il l'écrire dans le wiki ?)
- `players-14` ⏳ (éditoriale, 15 octobre 2026) L'indicateur « Inactif » est maintenant affiché aux joueurs (badge de la fiche joueur au classement ; aussi calculé pour la galaxie). `text-01` demandait de ne pas en parler tant qu'il n'était pas affiché. Le wiki doit-il le décrire sur P-85 et P-81 ? (Non écrit en attendant.) Audit du 5 décembre 2026 : toujours affiché (fiche joueur et galaxie), rien d'écrit ; reste à trancher.
- `players-15` ⏳ (5 décembre 2026) Sur Redline, quelles fonctions d'univers sont ouvertes : `trophies` (ouvert le 25 octobre 2026 d'après le responsable), `achievements`, `grouped-operations`, `encounters` ? Les encarts de P-83 (opérations), P-89 (retours de la Forge et du boss mondial) et P-161 n'affichent que « fermées par défaut » ou « à confirmer ».
- `players-16` ⏳ (éditoriale, 5 décembre 2026) Les exports de données (rapports, classement, compta d'alliance, bilan de la dynastie, fichier XLSX) sont réservés au Premium (Backend#910, pas encore en production). Faut-il les décrire dans le wiki (P-81, P-89), sachant qu'il s'agit d'un achat ? Non écrit en attendant. Même question pour le vocabulaire : le jeu dit désormais « dynastie » là où les pages Joueurs disent encore « empire » (Frontend#1581) ; à harmoniser par le responsable, la rubrique `dynasty` portant déjà ce mot.
- `players-17` ⏳ (éditoriale, 7 décembre 2026) P-162 dit qu'il n'y a **pas de seuil chiffré** au pushing (les CGU parlent seulement de transfert « déséquilibré ») et propose comme ordre de grandeur les plafonds de l'aide de la trésorerie (50 000 par membre et par 24 h, 200 000 avec Réseau d'assistance 3). Le responsable veut-il annoncer un repère (par exemple une part des points du receveur), ou garder l'appréciation au cas par cas ? Règle 18 et piège « J'en avais parlé à un modérateur » : à valider par le responsable (un signalement après coup ne vaut pas autorisation, une absence de refus non plus).
- `war-01` ⏳ (5 décembre 2026) Les pénalités de fair-play d'une trêve rompue (25) et d'une tranche de réparations incomplète (2) ne passent pas par le plafond de 30 points par jour des violations de pacte (`Alliance::penaliseFairPlay()`) : est-ce voulu ? P-87 ne cite le plafond que pour les violations de pacte.
- `bank-01` ✅ (responsable, 15 octobre 2026) On laisse comme ça : rien ne change dans le jeu ni dans P-106. (Question **éditoriale** : la boutique appelle « Crédits » l'onglet des packs de Points stellaires et « Ajouter des crédits » sa recharge, alors que les Crédits de la Banque stellaire ne s'achètent pas. Risque de confusion avec un achat qui donnerait un avantage de jeu (voir `patch-04`). P-106 précise que les deux n'ont rien à voir ; à trancher par le responsable, et à remonter à l'équipe (DONNEES §11.9).)

### Divers
- `misc-01` ✅ Les flottes en vol arrivent normalement pendant une maintenance.
- `misc-02` ✅ Prix et contenu du Premium connus (DONNEES §13).
- `misc-03` ✅ 30 Points stellaires quand le filleul atteint 100 points.
- `misc-04` ✅ Consigne levée le 2 octobre au soir : page P-96 `misc/private-universes` créée et publiée.
- `misc-06` ✅ (code, 5 décembre 2026) Semaine : Escouade 4,99 €, Flotte 6,99 €, Armada 12,99 € ; mois : 9,99 €, 19,99 €, 39,99 € (`PlanTier::weeklyPrice()`, `monthlyPrice()`). Durée fixe : 7 jours au moins (`FixedTerm::MINIMUM_DAYS`), jour commencé compté, prix du mois / 30 par jour, −10 % dès 90 jours (`PlanTier::fixedTermPrice()`). Écrit dans P-96. (Question : En partie répondue par les actualités du jeu : formules Escouade (25), Flotte (75), Armada (200), à partir de 4,99 € la semaine. Reste : prix de chaque formule à la semaine et au mois, et de la durée fixe (minimum de jours, remise) ?)
- `misc-07` ⚠️ (5 décembre 2026) Prix des packs de Points stellaires : le wiki disait 25 pour 0,49 €, 200 pour 3,99 €, 500 pour 9,99 € (réponse de l'équipe du 2 octobre) ; les migrations du 5 et 6 septembre 2026 (DYN-301, DYN-302) les ont passés à 100 pour 1,99 €, 275 pour 4,99 €, 600 pour 9,99 €, et les textes de la boutique annoncent 100, 275 et 600 points. P-93 est corrigée d'après le code : à confirmer par l'équipe (une table modifiée à la main en production différerait).
- `misc-08` ⚠️ (5 décembre 2026) Prix des cosmétiques : la grille par défaut du code (`ShopPriceGrid::defaults()`) met les skins de planète à 50, 75, 125, 150 Points stellaires, alors que l'actualité du 3 octobre annonçait 50, 75, 100, 125 ; chaque objet porte son propre prix, réglable par l'équipe. P-93 et P-160 disent seulement « le prix dépend de la rareté et s'affiche sur la fiche ». Faut-il publier une grille de prix, et laquelle ?
- `misc-09` ⏳ (commercial, 5 décembre 2026, à ne pas trancher) Un univers privé en durée fixe se paie au prix du mois / 30 par jour : 7 jours d'Escouade coûtent 2,33 €, moins que la semaine en abonnement (4,99 €). Voulu ? P-96 donne la règle et un exemple à 90 jours, sans comparer.
- `patch-05` ⏳ (éditorial et commercial, 5 décembre 2026, à ne pas trancher) La page Premium du jeu liste aujourd'hui, en plus de ce que dit P-93 : 12 groupes de flotte au lieu de 1 (`FleetGroupQuota`, Backend #826, en production), une expédition simultanée de plus (`fleet-15`, `patch-04`), l'enregistrement et l'application des builds de talents (`dynasty-21`), l'onglet Technologies de la vue Empire (#821), la couronne et le liseré doré (cosmétique), l'export Excel des rapports, du classement, de la compta d'alliance et du bilan (Backend #910, sur `main` seulement). P-93 renvoie à la page Premium du jeu sans les énumérer. Lesquels publier, et comment, au regard de « pas de pay to win » ?

---

### Dynastie et talents (6 octobre 2026)
- `dynasty-01` ✅ Le wiki n'annonce aucune date de sortie. Les pages restent non publiées tant que la fonctionnalité n'est pas en jeu ; les modifications des pages existantes sont prêtes dans `edits/2026-10-06-dynasty-release.json`, à appliquer à ce moment-là.
- `dynasty-02` ✅ Ce n'est pas du pay to win : changer de classe ou réinitialiser un arbre ne donne aucune puissance de plus. Les pages donnent les prix sans les présenter comme un avantage.
- `dynasty-03` ✅ Le wiki emploie les noms du jeu, d'après les traductions du client (Centre d'innovation, Récupérateur, Capteurs photovoltaïques, Collecteur solaire, Condensateur d'hydrogène, Dock orbital, Éclaireur…). Les noms des talents restent ceux qu'affiche le jeu.
- `dynasty-04` ✅ Le plafond de classe compte l'arbre commun : Vétéran 15 points (pillage 35 %), Oracle 10 points (pillage 40 %, La cache s'ajoute à Coffres enterrés). Code corrigé (Backend #476). Question initiale : Protection contre le pillage : plafond de classe de 15 points pour le Vétéran (arbre commun compris) ; le plafond de 5 de l'Oracle porte-t-il sur La cache seule ou sur le total ?
- `dynasty-05` ✅ (code) En relatif : × 0,75. Question initiale : Amiral, Vétéran : La lune tient et Briseur de lunes baissent-ils le risque de 25 % en relatif (27 % → 20 %) ou en points ?
- `dynasty-06` ✅ (code) Multiplicatif : part de la Station de réparation × 1,2. Question initiale : Amiral : le « +20 % d'efficacité » de Chantier de démontage s'ajoute-t-il en points à la part de la Station de réparation, ou la multiplie-t-il ?
- `dynasty-07` ✅ Tous les vaisseaux non civils ; le code exclut le Collecteur solaire. Question initiale : Amiral : quels vaisseaux comptent comme « vaisseaux de combat » (Chantier de guerre, Économie de guerre, Rapaces) ? Seulement la catégorie combat (Intercepteur, Assaillant, Corvette, Cuirassé) ou aussi Frappe-orbital, Prédateur, Annihilateur, Colossus stellaire ?
- `dynasty-08` ✅ 24 h glissantes. Remorquage depuis une lune : impossible, une lune n'a pas de Station de réparation (code, 15 octobre 2026). Question initiale : Vétéran : le cycle de 24 h de Pluie d'acier est-il glissant ou calendaire ? Amiral : Remorquage pour une flotte partie d'une lune ?
- `dynasty-09` ⚠️ (code, 15 octobre 2026) Le code relève 49 % de **tous** les Collecteurs détruits (Station de réparation décomptée), pas 49 % de la part hors débris ; le texte du jeu dit l'inverse. Voir `dynasty-30`. Réponse initiale : 49 % de la part qui ne part pas en débris. Question initiale : Énergéticien : La nuit est courte (49 %) s'applique-t-elle à tous les Collecteurs solaires détruits ou seulement à la part qui ne part pas en débris ? Revérifié (5 décembre 2026) : code inchangé (`SatelliteRepair::raisedCount`, part de tous les Collecteurs détruits, Station déduite), texte du jeu inchangé : reste ⚠️, voir `dynasty-30`.
- `dynasty-10` ✅ Le cycle de température suit le mois du calendrier (formule dans DONNEES §18) ; pages `universe/planets` FR et EN précisées. Question initiale : Énergéticien : Plein midi parle du « maximum du mois ». Le cycle mensuel de la température des Capteurs photovoltaïques n'est pas décrit sur le wiki (`economy/energy` parle de la température actuelle).
- `dynasty-11` ✅ Retard comblé ne double que Fonds d'archives (10 + 15 × 2 = 40 %), comme le dit le texte. Code corrigé (Backend #476). Question initiale : Archiviste : Retard comblé double-t-il seulement Fonds d'archives ou toute la vitesse des niveaux connus (plafond de 25 % dans le code) ?
- `dynasty-12` ✅ (code) Additif, après le plafond de 25 % ; ressources créées au retour, le champ n'est pas vidé davantage ; Indemnité ressource par ressource. Question initiale : Archiviste : Épaves fraîches (+20 %) s'ajoute-t-il ou se multiplie-t-il avec Ferrailleur et Tri des métaux ? L'Indemnité est-elle versée ressource par ressource ?
- `dynasty-13` ✅ Civile = n'augmente ni la puissance militaire ni la vitesse des vaisseaux. Question initiale : Théoricien : quelles recherches sont « civiles » pour Prototype ?
- `dynasty-14` ✅ Formation serrée nivelle les vitesses : tous les vaisseaux sauf le plus rapide +15 %, plafonnés au plus rapide (le code, qui n'accélère que le plus lent, donne la même vitesse de flotte). Question initiale : Navigateur : effet exact de Formation serrée sur une flotte de plus de deux types de vaisseaux.
- `dynasty-15` ✅ Depuis le décollage. Question initiale : Navigateur : la fenêtre de retour de Décollage d'urgence (1 h à 3 h) compte-t-elle depuis le décollage ou depuis l'impact ?
- `dynasty-16` ✅ (code) Après les bornes. Question initiale : Ombre : le seuil de 15 % de Prudence se compare-t-il à la chance avant ou après les bornes de 5 % et 25 % ?
- `dynasty-17` ✅ Quand les sondes devraient être détruites, une partie revient. Nuance à ajouter à `espionage/spying` à la sortie. Plafond de survie de l'Ombre à 41 % : l'arbre l'atteint bien (code, 15 octobre 2026 ; la remarque « 27 % » était fausse). Question initiale : Ombre : Sondes larguées et Coques muettes contredisent la règle « toute la vague tombe » de `espionage/spying` ; à nuancer sur cette page à la sortie.
- `dynasty-18` ✅ Pas de limite : Écouter loin et Lecture des hangars se cumulent (2 paliers). Code corrigé (Backend #476). Question initiale : Ombre : Écouter loin (trait de L'Accord) et Lecture des hangars ne se cumulent pas (un palier plus tôt au plus par catégorie). Voulu ?
- `dynasty-19` ✅ Ajoutée à `fleet/missions` FR et EN (60 s, jusqu'à 6 min avec l'Oracle). Question initiale : Oracle : l'alerte d'attaque de base (60 s avant l'impact, d'après le code) n'est décrite sur aucune page du wiki.
- `dynasty-20` ✅ Se cumule avec la case des niveaux pairs. Question initiale : Symbiote : la case de plus par niveau de Modulateur planétaire (Terraformeur vivant) se cumule-t-elle avec la case de plus aux niveaux pairs ?

### Flotte (15 octobre 2026)
- `fleet-10` ⏳ (équipe, code) La Destruction de lune ne repasse pas, au départ, les contrôles de l'Attaque (tir ami, protections, limite d'attaques) : seule la vue galaxie retire la mission. Voulu ? Rien n'est écrit dans le wiki. Toujours vrai au 5 décembre 2026 (`SendFleetHandler` : défenseur, protections et limite d'attaques lus pour l'Attaque seulement).
- `fleet-11` ✅ (code, 5 décembre 2026) C'était un bogue, corrigé par Backend#632 (24 octobre 2026) : seul le rapport est sauté, la flotte rentre. Rien à écrire. (Question initiale : (équipe, code) Un joueur qui a désactivé les rapports de recyclage : `RecycleArrivalResolver::resolve()` s'arrête avant de renvoyer la flotte, qui semble rester sur place. Bogue ?)
- `fleet-12` ✅ (décision du responsable, 21 octobre 2026) Les probabilités des tirages se publient : résultats d'expédition, tailles de trouvaille, ressource trouvée, épuisement chiffré, force des pirates et des aliens. Elles sont attendues par les joueurs. À republier sur P-46 avec les valeurs **actuelles du code** (celles de DONNEES §11.3 datent du 2 octobre). Règle reportée dans `AGENTS.md` §4. **5 novembre 2026** : chances de chaque résultat republiées sur P-46 d'après l'écran du jeu (DONNEES §23.1). Restent à republier avec les valeurs actuelles : tailles de trouvaille, ressource trouvée, effet chiffré de l'usure, force des pirates et des aliens. (Question initiale : Les probabilités des résultats d'expédition, des tailles de trouvaille, de la ressource trouvée et l'effet chiffré de l'épuisement étaient publiés sur P-46 ; ce sont des tirages cachés : retirés le 15 octobre 2026. Faut-il aussi les retirer de DONNEES §11.3 (dépôt public) ? Et publier la force typique des flottes pirates et aliens (part de votre flotte selon la taille) ?) **5 décembre 2026** : tailles de trouvaille, ressource trouvée, effet chiffré de l'usure, force et escorte des pirates et des Inconnus republiés sur P-46 d'après le code (DONNEES, audit du 5 décembre 2026).
- `fleet-13` ✅ (textes du jeu, transmis par le responsable le 5 novembre 2026) La durée de maintien augmente la trouvaille : +15 % par heure au-delà de la première. Le texte du jeu a été réécrit en ce sens ; P-46, la FAQ et « Vous venez d'OGame ? » corrigées (DONNEES §23). (Question initiale : durée de maintien et chances, page et annonce contradictoires.)
- `fleet-14` ✅ (code, 5 décembre 2026) Bonus **additif** : +15 % × (heures − 1) (`HoldDuration::findBonus()`), appliqué **après** le plafond des points (`ExpeditionFindValue::ofFactor()`), plancher de 200 points maintenu (`ExpeditionPoints::FLOOR`). La durée ne change pas les chances (`ExpeditionOutcomeRoller`). Zone Exploitée (20) : chaque issue sauf Rien garde 75 % ; Épuisée (40) : 50 %, le reste va à Rien (`DepletionLevel::oddsKept()`) ; l'écran affiche les chances de la zone visée (`ExpeditionForecast`). Publié sur P-46. (Question initiale : (5 novembre 2026, code) Nouvelles règles d'expédition (DONNEES §23) : le bonus de +15 % par heure est-il additif (×1,30 à 3 h) ou composé (×1,3225) ? S'applique-t-il avant ou après le plafond des points ? Le plancher de 200 points existe-t-il toujours ? La durée change-t-elle aussi les chances de chaque résultat ? Effet chiffré de la zone usée (20) et épuisée (40) à republier avec `fleet-12` : les chances affichées en jeu (DONNEES §23.1) changent-elles selon l'état de la zone ?)
- `fleet-15` ⏳ (5 novembre 2026, écran du jeu) L'écran d'expédition affiche « Premium : une expédition simultanée de plus, en plus de celles de la recherche ». C'est un avantage de jeu lié à un achat, contraire à la page Premium (« aucun achat ne donne d'avantage de jeu ») : est-ce voulu ? Faut-il l'ajouter aux pages Premium et Expéditions, ou est-ce un texte à corriger en jeu ? Non publié en attendant. Toujours dans le code au 5 décembre 2026 (`ExpeditionSlots::PREMIUM_BONUS` = 1) : toujours non publié.
- `fleet-16` ⏳ (5 décembre 2026, code) Deux autres missions existent : Forge Silencieuse (`instance`) et Boss mondial (`world_boss`), sans vol, derrière l'interrupteur d'univers `encounters` (fermé par défaut). Sont-elles ouvertes sur Redline, et faut-il une page sur les combats de boss ? Non écrit d'ici là.
- `fleet-17` ⏳ (5 décembre 2026, textes du jeu) Le jeu nomme les aliens d'expédition « Inconnus » (« Unknowns ») dans l'écran de préparation et les rapports, « Aliens » dans l'export de données. P-46 dit désormais « Inconnus (les aliens) ». À aligner ailleurs (FAQ, « Vous venez d'OGame ? ») si validé.
- `fleet-18` ⏳ (5 décembre 2026) P-45 et P-44 renvoient vers `players/alliances` pour les règles des garnisons et opérations groupées : à remplacer par le chemin de la page que rédige la rubrique Alliances.
- `fleet-19` ⏳ (5 décembre 2026, code, commercial) Groupes de flotte : 1 groupe, 12 avec Premium, et sans Premium seul le premier se lance (`FleetGroupQuota`). Confort ou avantage lié à un achat ? P-148 l'écrit tel quel, non publiée en attendant l'arbitrage (avec `patch-04`, `fleet-15`).
- `fleet-20` ⏳ (5 décembre 2026, code) Le Dock orbital et les recherches de moteur n'ont plus de niveau maximum (Backend#749) : le changement de moteur du Récupérateur au Moteur Magnétique 17 devient atteignable. Les tableaux par niveau et `research/technologies` (rubriques Économie, Recherche) doivent suivre.

### Dynastie et talents, réécriture d'après le code (15 octobre 2026)
- `dynasty-21` ⏳ (éditorial et commercial, responsable) **Builds enregistrés** : enregistrer un arbre (2 emplacements) et passer gratuitement d'un build à l'autre est réservé au Premium ; lire un lien partagé est ouvert à tous (DONNEES §18). Non décrit dans le wiki : à publier ou non, et comment, au regard de « pas de pay to win » (`patch-04`) ? Revérifié (5 décembre 2026) : toujours réservé au Premium (`User::ensureTalentBuildsAvailable`). Nouveau : les arbres validés de chaque joueur sont lisibles par tous sur son profil (onglet Talents, Backend #697), ce que la page Talents dit désormais ; les builds enregistrés restent non décrits. Toujours ⏳.
- `dynasty-22` ✅ (code) Un ultime de classe ne demande que sa branche pleine, sans niveau ; le niveau 40 ne vaut que pour l'arbre commun. Pages `dynasty/talents`, `dynasty/classes/oracle` corrigées.
- `dynasty-23` ✅ (code) Arbre commun : la rangée 8 de Logistique est une clé (Chargement prioritaire), pas un choix. Page `dynasty/common-tree` et `tools/talent_diagrams.py` corrigés (la forme des arbres est lue dans l'export du code).
- `dynasty-24` ✅ (code) Fonderie à plasma : +50 % de l'effet du Plasma (niveau ×1,5), et non +20 %.
- `dynasty-25` ✅ (code) Écouter loin : la section flotte s'ouvre un niveau d'espionnage effectif plus tôt (2 au lieu de 3), cumulable avec Lecture des hangars.
- `dynasty-26` ✅ (code) La rotation Halden et Le diapason s'ajoutent après le plafond de classe : production talents et trait jusqu'à 27 % (plafond total 45 % inchangé), dégâts sur tirs rapides 15,5 % pour un Amiral de L'Accord. La règle « un trait ne déplace que la valeur de départ » ne vaut que pour Rien ne se perd.
- `dynasty-27` ⏳ Jeunes mondes n'a d'effet qu'avec Comptoirs pionniers, seul nœud qui lit l'état « jeune ». Voulu ? Le texte du jeu ne le dit pas. Revérifié (5 décembre 2026) : code et textes du jeu inchangés, toujours ⏳.
- `dynasty-28` ⏳ Arche : la vitesse des colonisations (+25 %) est présentée « hors budget » dans le code, mais reste bornée par le plafond total de 60 %. Voulu ? Revérifié (5 décembre 2026) : code et textes du jeu inchangés, toujours ⏳.
- `dynasty-29` ⏳ Stock de sécurité verse au-dessus de la capacité sans limite ; Expéditions (+20 %) s'applique après le plafond de trouvaille. Voulu ? Revérifié (5 décembre 2026) : code et textes du jeu inchangés, toujours ⏳.
- `dynasty-30` ⚠️ La nuit est courte (Énergéticien) : 49 % de tous les Collecteurs détruits (code) ou de la part hors débris (texte du jeu, `dynasty-09`) ? La page décrit le code. Revérifié (5 décembre 2026) : le code relève toujours une part de tous les Collecteurs détruits (`SatelliteRepair`), le texte du jeu parle toujours de la part hors débris. Reste ⚠️ (statut corrigé) ; la page décrit le code.
- `dynasty-31` ⏳ Bâtisseur : Première coulée versée sans limite d'entrepôt ; réserve du chantier perdue au-delà de la durée d'un bâtiment (pas d'un vaisseau) ; Rattrapage accepte le niveau égal à celui de la planète mère (le texte dit « sous »). Voulu ? (5 décembre 2026) : **Première coulée tranchée par le code** : depuis Backend #592 (17 octobre 2026), le versement s'arrête à la capacité des entrepôts, le reste est perdu ; page Bâtisseur corrigée. Restent ⏳ la réserve du chantier et le niveau égal de Rattrapage (code inchangé).
- `dynasty-32` ⏳ Énergéticien : l'électrolyse est coupée pendant la charge des Accumulateurs. Voulu ? Revérifié (5 décembre 2026) : toujours le cas (`Base`, électrolyse sautée tant que `EnergyReserveUse::CHARGING`), plafond de 3 fois la mine rétabli par Backend #896 après sa levée par #748. Toujours ⏳ (intention).
- `dynasty-33` ⏳ Vétéran : Casemates à +30 % (Arsenal +35 %) voulu ? Pertes par missiles non remboursées par la Relève ; Rappel des réservistes n'avance que la commande en cours (le texte dit « la file ») ; Production en série inutile avec Brancards rapides (plafond commun de 15 %). Revérifié (5 décembre 2026) : code et textes du jeu inchangés, toujours ⏳.
- `dynasty-34` ⏳ (non publié) Vétéran, Branle-bas de combat : se déclenche dès l'envoi de l'attaque, avant l'alerte. Fuite d'information possible : à trancher avant toute mention. Revérifié (5 décembre 2026) : rien de publié, toujours ⏳.
- `dynasty-35` ⏳ Théoricien : prototypes et Révolution s'appliquent à Calcul Quantique et Cosmologie Appliquée (la Spécialité les exclut) ; Double prototype sur le Banc d'essai ; Veille de nuit et Partage des résultats presque sans effet sous le plafond de 10 %. Voulu ? (5 décembre 2026) : depuis Backend #864, prototype d'étude et Banc d'essai tournent côte à côte et la recherche compte le meilleur des deux (page Théoricien corrigée) ; le reste est inchangé, toujours ⏳.
- `dynasty-36` ⏳ Archiviste : Au coude à coude et Bibliothèque d'alliance comptent bots, joueurs en vacances et inactifs ; l'Alerte d'épave resonne à chaque ajout au-dessus de 50 000. Voulu ? (5 décembre 2026) : depuis Backend #734, la Bibliothèque d'alliance est relue aussitôt (validation des talents, build appliqué, arrivée ou départ d'un membre, recherche terminée par un allié) ; page Archiviste corrigée. Le comptage des bots, vacanciers et inactifs est inchangé, toujours ⏳.
- `dynasty-37` ⏳ Navigateur : Fret assuré ne joue que pour une flotte anéantie dans son attaque ou sa destruction de lune (le texte parle de transports) ; Décollage d'urgence peut viser une lune et rentrer après la fenêtre ; libellé de Portes chaudes (« plus vite » pour « recharge réduite »). Revérifié (5 décembre 2026) : code et textes du jeu inchangés, toujours ⏳.
- `dynasty-38` ⏳ Ombre : Retour de sonde prévient l'espion (« activité repérée »), alors que le texte du jeu dit le contraire. La chance d'être tracé (détection + Filature) et l'activité des bots dans le Rapport d'activité restent non publiées. Revérifié (5 décembre 2026) : code et textes du jeu inchangés, toujours ⏳.
- `dynasty-39` ⏳ Oracle : libellés de Balayage réflexe (« ce qui y reste ») et de Lecture des classements (« au lieu d'un refus ») contredits par le code ; Repli éclair sur le trajet retour à confirmer. Revérifié (5 décembre 2026) : code et textes du jeu inchangés, toujours ⏳.
- `dynasty-40` ⏳ Symbiote : libellés de Soleil d'hiver et Sang-froid ; Transplantation garde la taille et prend la température de la nouvelle position. Voulu ? Revérifié (5 décembre 2026) : code et textes du jeu inchangés, toujours ⏳.
- `dynasty-41` ⏳ Amiral : Le maître de cadence ne se cumule pas avec Salves ni Salve de siège ; Ligne de ravitaillement ne peut jouer que sur un match nul (une défaite détruit la flotte). Reformuler les textes du jeu ? Revérifié (5 décembre 2026) : code et textes du jeu inchangés, toujours ⏳.
- `dynasty-42` ⏳ (éditorial) Le Chœur : ses deux classes n'ont ni arbre ni nom affiché par le client ; le wiki ne les nomme plus (« Essaim », « Rémanence » étaient des traductions du wiki).
- `research-05` ⏳ (code, 5 décembre 2026) Le **Courant porteur** (`UpdraftRule`, Backend#759) accélère aussi les recherches, hors plafond ; coupé par défaut, réglé par univers (jusqu'à +100 % par défaut). Est-il allumé sur Redline, et avec quel maximum ? L'encart de `research/technologies` dit « à confirmer ». Une page dédiée au Courant porteur reste à prévoir (rubrique économie ou joueurs).
- `research-06` ⏳ (texte du jeu, 5 décembre 2026) Le même talent s'appelle « Second centre d'innovation » dans l'arbre et la file (`talents.json`, `components/constructionQueue.json`) et « Second laboratoire » dans la vue Empire (`pages/empire.json`, `research.labs.secondLab*`, EN « Second laboratory »). À harmoniser côté jeu ; le wiki garde « Second centre d'innovation ».
- `dynasty-43` ⏳ (5 décembre 2026, texte du jeu) Écran des talents, `page.abilities.howTo.silo` (FR) : « Se règle sur le Arsenal balistique, page Défenses. » Lire « sur l'Arsenal balistique ». À remonter à l'équipe du client.
- `dynasty-44` ⏳ (5 décembre 2026) **Arsenal** (équipement gagné contre les boss, `GearBonuses`, DYN-431) et **Courant porteur** (rattrapage, TWD, coupé par défaut) s'ajoutent au-delà de tous les plafonds de talents et d'alliance (`PlayerBonuses::geared`, `updraft`). Ni l'un ni l'autre n'a de page : la page Talents les cite seulement. À rédiger par les rubriques concernées (économie, combats de boss) ? Les combats de boss sont-ils publiables (flag `encounters`, valeur sur Redline inconnue ici) ?
- `dynasty-45` ⏳ (5 décembre 2026, éditorial) Changement de classe offert aux Bâtisseurs après la baisse de Coup de maître (Backend #885, migration `Version20270911090000`) : 14 jours à compter de la mise en ligne de la migration, date exacte inconnue du code. La page Classes dit « fin novembre 2026, 14 jours à compter de sa mise en ligne » : donner la date de fin ?
- `dynasty-46` ⏳ (5 décembre 2026) Second centre d'innovation : la recherche qui y tourne n'occupe plus de place de la file (Backend #914, **seulement sur `main`**, pas en production au 5 décembre). La page Arbre commun et la page Théoricien le disent déjà : à pousser à la sortie de #914, ou retirer la phrase d'ici là.
- `combat-10` ✅ (code, 5 décembre 2026) Le réglage `grouped-operations` est fermé par défaut, mais la migration Version20270617090000 (9 novembre 2026) l'a ouvert pour tous sur chaque univers existant : Redline est ouvert. Les univers créés ensuite naissent fermés. Encart de P-68 : « Par défaut : fermés · Redline : ouverts ».
- `combat-11` ⚠️ (5 décembre 2026) Vitrine publique : la fenêtre « Exposer ce combat » dit qu'on n'y verra jamais « les débris », mais depuis Backend#823 (14 novembre) la vitrine affiche le champ de débris en un total arrondi et le Hall of Fame a un onglet « Plus gros champs de débris ». Le wiki (P-62) suit le code ; le texte du jeu (`battleShowcase.json`, `share.hidden`) est à corriger.
- `combat-12` ⏳ (éditorial, 5 décembre 2026) L'équipement de l'Arsenal (onglet du profil, gemmes serties par type de vaisseau, pièces du commandant) ajoute des pourcentages d'attaque, de bouclier et de coque dans tous les combats, PvP compris (`ShipCombatBoosts`, `CombatStatBoosts`). Il tombe des boss (fonction `encounters`, fermée par défaut). P-61 le mentionne sans chiffre ; faut-il une page dédiée, et ces objets peuvent-ils s'acheter (point pay to win à vérifier) ?

### Alliances, audit du 5 décembre 2026
- `alliance-01` ⚠️ (code, 5 décembre 2026) L'arbre de doctrine compte 21 talents pour 58 points (Backend#657, migration `Version20270203094517`), mais les niveaux ne donnent que 50 points (`AllianceExperience::LAST_REWARDED_LEVEL = 45`). `AllianceStanding::of()` ne trouve donc aucun niveau qui paie l'arbre (`firstLevelGranting(58)` = null) : l'arbre ne peut jamais être complet et le prestige est inatteignable, avec les cosmétiques qui en dépendent (emblèmes Épée, Diamant, Trophée, Flamme ; bannières Constellation, Pulsar, Singularité). Le backlog (GROUPED_ATTACKS_BACKLOG.md §3) prévoyait « niveau 53 pour le finir ». Voulu ? Le wiki écrit seulement que l'arbre coûte 58 points pour 50 donnés, sans parler du prestige.
- `alliance-02` ⏳ (5 décembre 2026) Les chiffres des missions (objectifs, récompenses, plafonds, bases des missions) sont réglables par univers (`AllianceMissionEconomies::for()`, `tunedBy()`). Quelles valeurs sont en vigueur sur Redline ? Le wiki donne les défauts de `config/services.yaml` et un encart sans valeur Redline.
- `alliance-03` ⚠️ (éditoriale, 5 décembre 2026) La fonction Stratège donne le droit `MANAGE_GROUPED_ATTACKS`, que rien ne lit : tout membre ouvre une opération. Le jeu la décrit « Opérations groupées autorisées ». Le wiki (P-86, règle 12) dit qu'elle ne donne aucun droit de plus. Faut-il corriger le libellé du jeu ou donner un rôle à la fonction ?
- `alliance-04` ⏳ (commerciale, 5 décembre 2026) La bannière spéciale de l'alliance (Backend#785) est un cosmétique acheté en boutique (« Elles s'obtiennent en boutique ») posé sur toute l'alliance. Purement visuel ; le wiki le décrit sans parler d'achat. À valider.

## 8. Conventions issues des réponses

### Encart « paramètre d'univers » (`general-03`)

À placer à chaque endroit où une valeur dépend de l'univers. Les valeurs Redline sont celles relevées le 2 octobre 2026.

FR :
```markdown
> **Paramètre d'univers** : cette valeur peut être différente selon l'univers.
> Par défaut : **50 %** · Redline : **50 %**
{.is-info}
```

EN :
```markdown
> **Universe setting**: this value may differ from one universe to another.
> Default: **50%** · Redline: **50%**
{.is-info}
```

Paramètres d'univers repérés : vitesses (économie, construction, recherche, chantier, flotte), taille de la carte, ressources de départ, paliers de protection des débutants et durée d'inactivité, limite d'attaques, taux de débris (vaisseaux, défenses), formation des lunes, règles d'abandon, part pillée.

### Noms anglais provisoires des vaisseaux (`glossary-01`)

Traduction des noms français, à utiliser dans les pages EN (et ES tant que le jeu n'a pas ses noms). Une note sur chaque page EN précise que le jeu affiche encore le nom français.

| Code | FR (jeu) | EN (provisoire) |
|---|---|---|
| small_cargo | Navette de fret | Cargo Shuttle |
| large_cargo | Cargo stellaire | Stellar Freighter |
| colony_ship | Pionnier spatial | Space Pioneer |
| recycler | Récupérateur | Salvager |
| espionage_probe | Éclaireur | Scout |
| solar_satellite | Collecteur solaire | Solar Collector |
| light_fighter | Intercepteur | Interceptor |
| heavy_fighter | Assaillant | Assailant |
| cruiser | Corvette | Corvette |
| battleship | Cuirassé | Battleship |
| bomber | Frappe-orbital | Orbital Striker |
| predator | Prédateur | Predator |
| destroyer | Annihilateur | Annihilator |
| battle_cruiser | Colossus stellaire | Stellar Colossus |

- « Stellar Colossus » est déjà le nom qu'utilisent les textes anglais du jeu (destruction de lune).
- `glossary-03` ✅ Vaisseau : **Interceptor**. Missile : **Interception Missile** dans le wiki EN (le jeu affiche « Interceptors »). Remplacé le 15/11/2026 : le jeu renomme le missile « Contre-ogives » (EN « Anti-Ballistic Missiles »), repris tel quel dans le wiki.


---

## 9. État des pages (2 octobre 2026, fin de journée)

**Publication le 2 octobre 2026 (16:35 à 16:39 UTC)** : 130 pages publiées (65 FR, 65 EN). Restent non publiées les 5 pages bloquées, en FR et en EN. L'accueil FR (`fr/home`) et l'accueil EN (`en/home`, ancienne page de test réutilisée) sont réécrits le 2 octobre (portail et index complet). L'espagnol attend `wiki-02`.

**Publiées** : P-96, P-29, P-02, P-03, P-05, P-06, P-07, P-11, P-12, P-13, P-14, P-15, P-16, P-21, P-22, P-23, P-24, P-26, P-27, P-28, P-31, P-32, P-33, P-41, P-42, P-44, P-45, P-46, P-47, P-51, P-52, P-53, P-61, P-62, P-63, P-64, P-65, P-66, P-67, P-71, P-72, P-73, P-81, P-82, P-83, P-84, P-85, P-86, P-87, P-88, P-89, P-92, P-93, P-94, P-95, P-97, et les 10 pages de rubrique.

**Rubrique `dynasty` (6 octobre 2026)** : 15 pages FR et 15 pages EN rédigées en local (P-100 à P-114), **non créées sur le wiki** (pas de clé d'API sur ce poste) et non publiées tant que la fonctionnalité n'est pas en jeu (`dynasty-01`). À la sortie : `create`, application de `edits/2026-10-06-dynasty-release.json` (déplacements, didacticiel, reconstruction des défenses, accueil), ligne d'historique FR et EN, publication.

**Expérience et niveau (24 octobre 2026)** : P-116 rédigée en FR et EN, non publiée, à créer (`create`) après fusion. À sa publication : lien depuis l'index `dynasty` (FR et EN), et la question de la FAQ peut pointer vers elle plutôt que vers Talents et Classes. La FAQ (P-08) reçoit dès maintenant une rubrique « Niveau et talents ».

**Audit Recherche (5 décembre 2026)** : P-30 à P-33, FR et EN, régénérées par `tools/research_pages/` contre le backend `origin/main` b7bdc0cd7 et le front ac2b4b08e. Pages déjà publiées : à pousser (`push`) après fusion. La place hors file du second laboratoire et la durée annoncée au second laboratoire (règle 8 de `research/technologies`) viennent de Backend#914 et Frontend#1659, sur `main` mais pas encore en production (2.62.0) : pousser après la sortie.
**Audit Économie (5 décembre 2026)** : P-20 à P-29 et P-106 revues contre le backend `origin/main` b7bdc0cd7 ; P-23, P-24, P-24b, P-25, P-26, P-28, P-29, P-106, P-21 et P-22 modifiées (FR et EN), toujours publiées, à pousser après fusion ; P-118 `economy/updraft` créée non publiée. P-26 (second centre d'innovation) et P-28 (abandon des vaisseaux, mode vacances) décrivent Backend#914 et #907, en `main` seulement : à pousser à la sortie de la version suivante.
**Audit Dynastie et talents (5 décembre 2026)** : branche `audit/dynastie`, toutes les pages de la rubrique restent publiées ; 11 pages FR et 10 pages EN modifiées par les générateurs (Classes, Talents, Arbre commun, Amiral, Archiviste, Bâtisseur, Énergéticien, Navigateur, Symbiote, Théoricien, et Vétéran en FR) et Expérience retouchée à la main (FR et EN). Les générateurs reprennent aussi les retouches faites à la main depuis le 30 octobre (index, Oracle, Ombre : pages inchangées). À pousser après fusion ; la phrase sur la file de recherche du second centre attend la sortie de Backend #914 (`dynasty-46`).
**Audit Flotte (5 décembre 2026)** : P-40 à P-47 réalignées sur le backend `origin/main` b7bdc0cd7 (FR et EN, générateur `tools/fleet_pages/`) ; P-148 Groupes de flotte rédigée, non publiée.
**Audit Combat et Défense (5 décembre 2026)** : P-50 à P-53 et P-60 à P-67 revues contre le backend `origin/main` b7bdc0cd7 ; P-61, P-62, P-63, P-66, P-67, P-51, P-53 et l'index P-60 modifiées (FR et EN), toujours publiées. P-68 Garnisons et opérations groupées rédigée en FR et EN, non publiée, sans lien depuis l'index (`combat-10`). La règle 11 de P-66 (champs vides du simulateur) suit Backend#908, en `main` mais pas encore en production.
**Audit Alliances (5 décembre 2026)** : P-86 et P-88 réécrites (FR et EN, publiées, à pousser après fusion) ; elles renvoient vers P-68 `combat/garrisons-and-operations` (lot Combat) pour les garnisons et opérations groupées. Touche-à-tout (Backend#905) n'est que sur `main` : la règle du tableau des missions attend la sortie.
**Audit Joueurs (5 décembre 2026)** : P-80, P-81, P-82, P-83, P-84, P-87, P-89 et P-115 modifiées (FR et EN), publiées, à pousser après fusion ; P-117 prête à publier ; P-161 rédigée (FR et EN), non publiée, à créer (`create`) après fusion. P-84 cite l'abandon des vaisseaux en réparation, qui n'est qu'en `main` (Backend#907) : à pousser après la sortie.

**Bloquées** :
| Page | Bloquée par |
|---|---|
| P-00 Accueil | Page déjà publiée : modification à faire avec ton accord |
| P-04 Interface | Captures d'écran FR et EN à fournir |
| P-17 Lunes | Publiée le 15 octobre 2026 (FR et EN) |
| P-25 Formules de l'économie | Publiée le 15 octobre 2026 (FR et EN) |
| P-43 Dock orbital | Publiée le 15 octobre 2026 (FR et EN) |
| P-90 Règlement | `rules-01` : aucun texte officiel |

**Source des pages** : `wiki/pages/<langue>/<chemin>.md`, une copie locale de chaque page (142 fichiers) avec un front matter (`wiki_id`, `path`, `url`, `title`, `updated`…). **Toute modification se fait d'abord en local**, puis est rejouée sur le wiki :
1. écrire la liste de remplacements dans `wiki/edits/<date>-<sujet>.json` ;
2. `python3 tools/apply_edits.py edits/<fichier>.json` (pages locales) ;
3. rejouer la même liste sur le wiki (GraphQL `pages.update`) ;
4. comparer les empreintes (`tools/body_hash.py` en local, SHA-256 du contenu distant) et reporter `updated` dans le front matter.

**Audit Espionnage et Univers (5 décembre 2026)** : P-11 à P-17 et P-70 à P-73 revues contre le backend main b7bdc0cd7, FR et EN, toutes déjà publiées (P-17 Lunes comprise, publiée le 15 octobre ; rien à débloquer). Seule la portée de la phalange niveaux 2 à 4 dépend d'une PR absente de la prod (#913).
**Audit Bien démarrer et Divers (5 décembre 2026, backend `origin/main` b7bdc0cd7, front ac2b4b08e)** : P-02, P-03, P-06, P-07, P-05 (glossaire), P-92, P-93, P-94, P-95, P-96 réalignées en FR et EN, toujours publiées (à pousser après fusion). P-160 `misc/shop-and-cosmetics` créée, non publiée. P-00 (accueil) non touchée (PR #26), P-04 toujours bloquée (captures), P-97 laissée au coordinateur. Seul le bouton « Ouvrir les packs » de P-03 dépend d'une PR absente de la production (Backend #909).

**Dons et pushing (7 décembre 2026)** : P-162 rédigée (FR et EN), créée et publiée le 13 décembre 2026, liée depuis l'index `players`, ligne de l'historique ajoutée.

**Règles du push (12 décembre 2026)** : P-163 rédigée en FR et EN, créée et publiée le 13 décembre 2026 (règles en prod), liée depuis l'index `players` (FR et EN). P-14 `universe/abandoning-a-planet` reçoit le verrou d'abandon (règle 15), poussée le même jour. P-164 `fleet/orbit` publiée le même jour, liée depuis `fleet` et `fleet/missions`.
