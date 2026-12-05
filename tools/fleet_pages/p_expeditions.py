import sys; sys.path.insert(0, sys.argv[1])
from fleet_lib import *; from write import *

# ExpeditionFindCap::forLeaderPoints
CAP = [(10_000, 200), (100_000, 2_500), (1_000_000, 6_000), (5_000_000, 9_000), (25_000_000, 12_000),
       (50_000_000, 15_000), (75_000_000, 18_000), (100_000_000, 21_000), (None, 25_000)]
# ExpeditionShipLadder::standard
LADDER = ['espionage_probe', 'small_cargo', 'light_fighter', 'large_cargo', 'heavy_fighter', 'cruiser', 'battleship', 'predator', 'bomber', 'destroyer']
# ExpeditionOutcomeWeights::default() (backend main b7bdc0cd7), dans l'ordre d'affichage du jeu
ODDS = [('resources', 40.0), ('nothing', 26.0), ('ships', 17.0), ('delay', 7.0), ('pirates', 5.5),
        ('aliens', 2.3), ('early_return', 2.0), ('black_hole', 0.2)]
# Libellés du jeu (pages/fleet.json, expedition.forecast.outcome.*)
OUT = {'resources': ('Ressources', 'Resources'), 'nothing': ('Rien', 'Nothing'), 'ships': ('Vaisseaux', 'Ships'),
       'delay': ('Retard', 'Delay'), 'pirates': ('Pirates', 'Pirates'), 'aliens': ('Inconnus', 'Unknowns'),
       'early_return': ('Retour anticipé', 'Early return'), 'black_hole': ('Trou noir', 'Black hole')}
# DepletionLevel : seuils et part gardée des chances (tout sauf « Rien »)
WEAR = [('Intacte', 'Untouched', 1.0), ('Exploitée', 'Exploited', 0.75), ('Épuisée', 'Depleted', 0.5)]
EXPLOITED_FROM, DEPLETED_FROM = 20, 40
# FindSize : part, facteur min et max (pair), multiplicateur de retard / diviseur de retour anticipé
SIZES = [('normale', 'normal', 0.89, 10, 50, 2), ('grande', 'large', 0.10, 50, 100, 3), ('énorme', 'huge', 0.01, 100, 200, 5)]
# FoundResource::fromRoll
RESOURCE_ODDS = [('métal', 'metal', 50, 1), ('cristal', 'crystal', 33, 2), ('hydrogène', 'hydrogen', 17, 3)]
# HostileFaction::shareFor / escortFor
HOSTILE = {
    'pirates': {'normal': (30, 'light_fighter', 5), 'large': (50, 'cruiser', 3), 'huge': (80, 'battleship', 2)},
    'aliens': {'normal': (40, 'heavy_fighter', 5), 'large': (60, 'predator', 3), 'huge': (90, 'destroyer', 2)},
}
HOLD_BONUS = 15  # HoldDuration::FIND_BONUS_PER_EXTRA_HOUR


def exp_points(fleet):
    return max(200, sum(S[c][7] * q for c, q in fleet) // 200)


def cap_for(top):
    for lim, c in CAP:
        if lim is None or top < lim:
            return c


def worn(keep):
    """ExpeditionOutcomeWeights::depleted() : chaque issue sauf « Rien » garde `keep`, le reste passe à « Rien »."""
    removed = sum(w * (1 - keep) for k, w in ODDS if k != 'nothing')
    return {k: (w + removed if k == 'nothing' else w * keep) for k, w in ODDS}


def boost(value, percent):
    """AllianceBonuses::boost()."""
    return value if percent == 0 else int(math.floor(round(value * (100 + percent) / 100, 6)))


def expected_factor():
    return sum(p * (lo + hi) / 2 for _, _, p, lo, hi, _ in SIZES)


def body(lang):
    fr = lang == 'fr'
    N = lambda x: n(x, lang)
    P = lambda x: pct(x, lang)

    def P3(x):
        s_ = f'{round(x, 3):.3f}'.rstrip('0').rstrip('.')
        return (s_.replace('.', ',') + ' %') if fr else (s_ + '%')
    plural = (lambda c: S[c][1] + 's') if fr else (lambda c: f'*{S[c][2]}s*')
    fleet = [('large_cargo', 50), ('espionage_probe', 1)]
    lv = {'combustion_drive': 6}
    pts = exp_points(fleet); cap = cap_for(500_000)
    hours = 3
    bonus = HOLD_BONUS * (hours - 1)
    d = distance(0, 0, 16 - 8)
    v = min(speed(c, lv) for c, q in fleet)
    t = duration(d, 100, v)
    leg = leg_fuel(d, 100, fleet, lv)
    hold = hold_fuel(hours, fleet, lv)
    total_fuel = 2 * leg + hold
    capa = sum(cargo(c, 0) * q for c, q in fleet)
    small = boost(10 * pts, bonus)
    big_normal = boost(50 * pts, bonus)
    huge = boost(200 * pts, bonus)
    avg = round(expected_factor() * pts * (100 + bonus) / 100)
    yield_ = round(40.0 / 100 * avg + 17.0 / 100 * avg / 2)
    crystal_small = small // 2
    # Tables
    caprows = []
    prev = 0
    for lim, c in CAP:
        if lim is None:
            caprows.append([(f'{N(prev)} ou plus' if fr else f'{N(prev)} or more'), N(c)])
        else:
            caprows.append([(f'moins de {N(lim)}' if fr else f'under {N(lim)}'), N(c)])
            prev = lim
    T_cap = table(['Points du meilleur joueur' if fr else "Top player's points", 'Plafond' if fr else 'Cap'], caprows)
    nm = (lambda c: S[c][1]) if fr else (lambda c: f'*{S[c][2]}*')
    T_lad = table(['Rang' if fr else 'Rank', 'Vaisseau' if fr else 'Ship'], [[i + 1, nm(c)] for i, c in enumerate(LADDER)])
    T_slots = table(['Cosmologie Appliquée' if fr else 'Astrophysics', 'Maintien maximal' if fr else 'Longest hold', 'Expéditions simultanées' if fr else 'Simultaneous expeditions'],
                    [[lvl, f'{lvl} h', math.isqrt(lvl)] for lvl in (1, 2, 3, 4, 6, 9, 12, 16)])
    tables = [worn(k) for _, _, k in WEAR]
    T_odds = table(['Résultat' if fr else 'Outcome'] + [w[0] if fr else w[1] for w in WEAR],
                   [[OUT[k][0 if fr else 1]] + [P3(tb[k]) for tb in tables] for k, _ in ODDS])
    T_hold = table(['Maintien' if fr else 'Hold', 'Bonus de trouvaille' if fr else 'Find bonus'],
                   [[f'{h} h', '+' + P(HOLD_BONUS * (h - 1))] for h in (1, 2, 3, 4, 6, 9)])
    T_size = table(['Ampleur' if fr else 'Size', 'Chance' if fr else 'Odds', 'Facteur (nombre pair)' if fr else 'Factor (even number)',
                    'Retard' if fr else 'Delay', 'Retour anticipé' if fr else 'Early return'],
                   [[(s[0] if fr else s[1]).capitalize(), P(round(s[2] * 100)), f'{s[3]} à {s[4]}' if fr else f'{s[3]} to {s[4]}',
                     f'+ {s[5]} × maintien' if fr else f'+ {s[5]} × hold', f'÷ {s[5]}'] for s in SIZES])
    T_res = table(['Ressource' if fr else 'Resource', 'Chance' if fr else 'Odds', 'Montant' if fr else 'Amount'],
                  [[(r[0] if fr else r[1]).capitalize(), P(r[2]), (f'équivalent métal ÷ {r[3]}' if fr else f'metal equivalent ÷ {r[3]}') if r[3] > 1 else ('équivalent métal' if fr else 'metal equivalent')] for r in RESOURCE_ODDS])
    hrows = []
    for fac, key in (('pirates', 'pirates'), ('aliens', 'aliens')):
        for s in SIZES:
            share, esc, q = HOSTILE[key][s[1]]
            spread = share // 10
            hrows.append([OUT[fac][0 if fr else 1], (s[0] if fr else s[1]).capitalize(), P(share), f'{share - spread} à {share + spread} %' if fr else f'{share - spread} to {share + spread}%',
                          f'{q} {plural(esc)}'])
    T_host = table(['Rencontre' if fr else 'Encounter', 'Ampleur' if fr else 'Size', 'Part typique' if fr else 'Typical share', 'Part tirée' if fr else 'Drawn share', 'Escorte' if fr else 'Escort'], hrows)
    ef = n(round(expected_factor(), 1), lang)
    if fr:
        return f'''# Expéditions

> **En bref** : au-delà de la dernière position de chaque système s'étend l'espace lointain. Une flotte qui y tient sa position revient parfois chargée de ressources ou de vaisseaux abandonnés, parfois retardée, ou tombe sur des pirates, des inconnus, voire un trou noir. Il faut la Cosmologie Appliquée pour partir.
{{.is-info}}

> **Paramètre d'univers** : les expéditions peuvent être ouvertes ou fermées selon l'univers.
> Par défaut : **ouvertes** · Redline : **ouvertes**
{{.is-info}}

<img src="/images/illustrations/research/cosmologie-appliquee.jpg" width="180" alt="Cosmologie Appliquée">

## Règles

### Partir
1. Il faut **Cosmologie Appliquée niveau 1** au minimum.
2. La cible est l'**espace lointain** du système : la position qui suit la dernière (16 sur Redline). Seuls l'Expédition et le Recyclage peuvent y aller.
3. La flotte ne peut pas être composée **uniquement d'Éclaireurs** ; un Éclaireur peut accompagner n'importe quelle autre coque. Le Collecteur solaire ne vole jamais.
4. Vous choisissez la **durée de maintien**, par heure entière : de 1 h jusqu'à autant d'heures que votre niveau de Cosmologie Appliquée.
5. **Expéditions simultanées** = partie entière de la racine carrée du niveau de Cosmologie Appliquée. Elles comptent toutes vos expéditions de l'univers, à l'aller, sur place ou au retour. Chacune occupe **aussi** un emplacement de flotte.
6. **Hydrogène** : l'aller, le retour et le maintien sont payés au départ. Le maintien coûte $\\lceil h \\times C / 10 \\rceil$, où $h$ est le nombre d'heures et $C$ la somme des consommations de base des vaisseaux envoyés (consommation × nombre). Aucun talent d'économie de carburant ne s'applique au maintien. Tout l'hydrogène du voyage doit tenir dans les soutes avec la cargaison.

### Sur place
7. **Chaque heure de maintien au-delà de la première ajoute {HOLD_BONUS} %** à la trouvaille. Les heures s'additionnent : +15 % pour 2 h, +30 % pour 3 h, +45 % pour 4 h. Le bonus s'applique **après le plafond** des points d'expédition (règle 16). La durée ne change **pas les chances** de chaque résultat. En contrepartie, la flotte reste absente plus longtemps, brûle plus d'hydrogène sur place (règle 6), et un éventuel retard s'allonge d'autant (règle 13).
8. **Rappel** : une flotte rappelée pendant son maintien refait tout le trajet de l'aller pour rentrer et ne rapporte **rien**, ni résultat ni rapport.
9. Une zone trop visitée **s'use**. On compte les expéditions résolues sur l'espace lointain d'un même système dans les 24 heures, tous joueurs confondus :
   - moins de {EXPLOITED_FROM} : zone **Intacte** ;
   - de {EXPLOITED_FROM} à {DEPLETED_FROM - 1} : zone **Exploitée**, chaque résultat autre que « Rien » garde **75 %** de sa chance ;
   - {DEPLETED_FROM} ou plus : zone **Épuisée**, chaque résultat autre que « Rien » garde **50 %** de sa chance.

   Ce qui est retiré passe à « Rien » (table plus bas). Si la flotte emporte au moins un **Éclaireur**, le rapport indique l'état de la zone.

### Résultats
Avant le départ, l'écran *Préparer la flotte* affiche les **chances de chaque issue** pour la zone visée, telle qu'elle est usée à ce moment, et le **gain moyen** estimé par expédition pour la flotte choisie.

10. **Ressources** : un seul type de ressource par trouvaille : métal (50 %), cristal (33 %) ou hydrogène (17 %). Le montant, en équivalent métal, vaut **facteur × points d'expédition** (règle 16), augmenté du bonus de maintien (règle 7). Il est divisé par 2 pour le cristal et par 3 pour l'hydrogène. La trouvaille est limitée par la **soute libre** : le surplus est perdu, et le rapport le signale.
11. **Facteur** : chaque rencontre a une **ampleur**. Normale 89 % du temps (facteur de 10 à 50), grande 10 % (50 à 100), énorme 1 % (100 à 200). Le facteur est un nombre pair tiré au hasard dans sa plage. En moyenne, il vaut {ef}.
12. **Vaisseaux** : des vaisseaux abandonnés rejoignent votre flotte, pour une valeur égale à la moitié d'une trouvaille de ressources. Ils ne prennent pas de place dans la soute. Vous pouvez trouver jusqu'au rang qui suit celui de votre meilleur vaisseau à bord (table plus bas). Jamais de Colossus stellaire, de Pionnier spatial, de Récupérateur ni de Collecteur solaire, qui ne comptent pas non plus pour le rang. Les vaisseaux trouvés rapportent leurs points militaires.
13. **Retard** : le retour est allongé de 2, 3 ou 5 fois la durée de maintien choisie, selon l'ampleur (normale, grande, énorme). Ce retard s'écoule **d'abord** : la flotte reste où elle est, puis vole vers sa base. Les talents qui changent la vitesse en vol n'y touchent pas. **Retour anticipé** : la durée du retour est divisée par 2, 3 ou 5, selon l'ampleur.
14. **Pirates** et **Inconnus** (les aliens) : un vrai combat contre une flotte calquée sur la vôtre. Pour chaque type de vaisseau, elle en aligne une part de votre nombre, tirée une fois pour toute la flotte (table plus bas), plus une escorte fixe. Les pirates arrondissent à l'inférieur, les Inconnus au supérieur. Les pirates combattent avec vos recherches de combat moins 3 niveaux, les Inconnus avec 3 niveaux de plus. Vous recevez un rapport de combat ; les survivants gardent leur cargaison, sans pillage. Les débris (10 % des vaisseaux détruits, des deux camps) restent sur l'espace lointain.
15. **Trou noir** : la flotte entière et sa cargaison sont perdues. **Rien** : la flotte rentre comme elle est partie.

### Taille des trouvailles
16. **Points d'expédition** = coût en métal + cristal des coques envoyées, divisé par 200 (arrondi à l'inférieur, **200 au minimum**), plafonné selon les points du **meilleur joueur humain** de l'univers (table plus bas). Le jeu affiche le plafond en vigueur, par exemple « jusqu'à 2,5k points dans cet univers ». Plus la flotte est grande, plus elle rapporte, jusqu'au plafond ; la durée de maintien ajoute ensuite son bonus (règle 7).

## Exemple chiffré

50 Cargos stellaires et 1 Éclaireur partent de [2:40:8] vers l'espace lointain [2:40:16], avec Propulseur Chimique 6, à 100 %, pour {hours} heures de maintien. Le meilleur joueur de l'univers a 500 000 points.
- Distance : 1 000 + 5 × 8 = **{N(d)}**. Vitesse de la flotte : celle du Cargo, 7 500 × 1,6 = {N(v)}. Trajet : **{N(t)} s** ({hms(t, lang)}) à l'aller comme au retour.
- Hydrogène : {N(leg)} par trajet, soit {N(2 * leg)} pour l'aller-retour, plus le maintien $\\lceil 3 \\times 2\\,501 / 10 \\rceil$ = {N(hold)} : **{N(total_fuel)}** payés au départ. Ils voyagent dans les {N(capa)} de soute.
- Coût des coques : 50 × (6 000 + 6 000) + 1 000 = 601 000 en métal et cristal. Points d'expédition : 601 000 / 200 = **{N(pts)}**, sous le plafond de **{N(cap)}** (meilleur joueur sous 1 000 000 de points).
- Maintien de {hours} heures : +{bonus} %. Une trouvaille de ressources d'ampleur normale vaut de 10 × {N(pts)} × 1,3 = **{N(small)}** à 50 × {N(pts)} × 1,3 = **{N(big_normal)}** en équivalent métal, et jusqu'à **{N(huge)}** pour une rencontre énorme. En cristal, la plus petite donne {N(crystal_small)}.
- Trouvaille moyenne : {ef} × {N(pts)} × 1,3 ≈ **{N(avg)}**. Dans une zone intacte, le gain moyen par expédition vaut 40 % de cette trouvaille plus 17 % de sa moitié (les vaisseaux) : environ **{N(yield_)}** en équivalent métal, pertes non comptées.
- Avec Cosmologie Appliquée 5 : jusqu'à 5 heures de maintien et **{math.isqrt(5)}** expéditions simultanées.

## Données détaillées

### Maintien et expéditions simultanées

{T_slots}

### Bonus de maintien

{T_hold}

### Chances de chaque résultat, selon l'état de la zone

{T_odds}

La colonne « Intacte » est celle que le jeu affiche avant le départ sur une zone peu visitée. Certains talents font passer une part de « Rien » à « Ressources » (voir [L'arbre commun](/fr/dynasty/common-tree)).

### Ampleur des rencontres

{T_size}

L'ampleur fixe le facteur d'une trouvaille de ressources ou de vaisseaux, l'allongement d'un retard, le raccourcissement d'un retour anticipé et la taille de la flotte ennemie.

### Ressource trouvée

{T_res}

### Pirates et Inconnus

{T_host}

Exemple : 100 Cuirassés rencontrent des pirates d'ampleur normale. La part tirée est entre 27 et 33 % ; à 30 %, la flotte pirate compte 30 Cuirassés et 5 Intercepteurs d'escorte.

### Plafond des points d'expédition

{T_cap}

### Rang des vaisseaux trouvés

{T_lad}

Exemple : une flotte dont le meilleur vaisseau est un Cuirassé (rang 7) peut trouver jusqu'au Prédateur (rang 8). Une flotte sans vaisseau de cette table compte comme rang 1.

## Pièges fréquents

- **Rester plus longtemps rapporte, mais se paie** : +15 % de trouvaille par heure au-delà de la première, contre une flotte immobilisée plus longtemps, plus d'hydrogène sur place et un retard éventuel plus long. Les chances, elles, ne bougent pas.
- **Une expédition sur quatre ne rapporte rien** : « Rien » sort dans 26 % des cas dans une zone intacte, et 8 % des départs finissent en combat ou dans un trou noir.
- **Prévoyez de la soute** : une trouvaille de ressources qui ne rentre pas est perdue, et l'hydrogène du voyage occupe déjà une partie des soutes.
- **Changez de système** : l'espace lointain très fréquenté s'use dès 20 expéditions en 24 heures, quel que soit le joueur qui l'a visité. Dans une zone épuisée, « Rien » sort près de deux fois sur trois.
- **Un rappel annule tout** : la flotte rentre bredouille, après un retour aussi long que l'aller.
- **Le trou noir existe** : n'envoyez pas votre flotte principale.

## Pages liées

- [Les missions](/fr/fleet/missions)
- [Déplacements](/fr/fleet/movement)
- [Liste des vaisseaux](/fr/fleet/ships)
- [Liste des technologies](/fr/research/technologies)
- [Coordonnées](/fr/universe/coordinates)
- [Champs de ruines](/fr/combat/debris)
'''
    return f'''# Expeditions

> **In short**: past the last position of every system lies deep space. A fleet holding position there sometimes comes back loaded with resources or abandoned ships, sometimes late, or runs into pirates, unknowns, even a black hole. You need Astrophysics to go.
{{.is-info}}

> **Universe setting**: expeditions can be open or closed depending on the universe.
> Default: **open** · Redline: **open**
{{.is-info}}

<img src="/images/illustrations/research/cosmologie-appliquee.jpg" width="180" alt="Astrophysics">

## Rules

### Setting off
1. You need **Astrophysics level 1** at least.
2. The target is the system's **deep space**: the position after the last one (16 on Redline). Only Expedition and Recycling can go there.
3. The fleet cannot be **Scouts only**; a Scout may join any other hull. The Solar Collector never flies.
4. You pick the **hold duration**, in whole hours: from 1 h up to as many hours as your Astrophysics level.
5. **Simultaneous expeditions** = the integer part of the square root of your Astrophysics level. They count all your expeditions in the universe, flying out, holding or coming back. Each one **also** takes a fleet slot.
6. **Hydrogen**: the way out, the way back and the hold are paid at departure. The hold costs $\\lceil h \\times C / 10 \\rceil$, where $h$ is the number of hours and $C$ the sum of the base consumption of the ships sent (consumption × count). No fuel-saving talent applies to the hold. All the trip's hydrogen must fit in the holds alongside the cargo.

### In deep space
7. **Each hour of hold beyond the first adds {HOLD_BONUS}%** to the find. Hours add up: +15% for 2 h, +30% for 3 h, +45% for 4 h. The bonus applies **after the cap** on expedition points (rule 16). The duration does **not change the odds** of each outcome. In return, the fleet stays away longer, burns more hydrogen on site (rule 6), and any delay grows accordingly (rule 13).
8. **Recall**: a fleet recalled during its hold flies the whole way out again to get home and brings back **nothing**, neither outcome nor report.
9. An over-visited area **wears out**. The game counts the expeditions resolved in the same system's deep space over 24 hours, all players combined:
   - under {EXPLOITED_FROM}: area **Untouched**;
   - {EXPLOITED_FROM} to {DEPLETED_FROM - 1}: area **Exploited**, every outcome other than "Nothing" keeps **75%** of its odds;
   - {DEPLETED_FROM} or more: area **Depleted**, every outcome other than "Nothing" keeps **50%** of its odds.

   What is taken away goes to "Nothing" (table below). If the fleet carries at least one **Scout**, the report gives the area's state.

### Outcomes
Before departure, the fleet preparation screen shows the **odds of each outcome** for the target area, as worn as it is at that moment, and the estimated **average gain** per expedition for the chosen fleet.

10. **Resources**: a single resource type per find: metal (50%), crystal (33%) or hydrogen (17%). The amount, in metal equivalent, is **factor × expedition points** (rule 16), raised by the hold bonus (rule 7). It is divided by 2 for crystal and by 3 for hydrogen. The find is capped by **free cargo space**: the excess is lost, and the report says so.
11. **Factor**: every encounter has a **size**. Normal 89% of the time (factor 10 to 50), large 10% (50 to 100), huge 1% (100 to 200). The factor is an even number drawn at random within its range. On average it is {ef}.
12. **Ships**: abandoned ships join your fleet, worth half a resource find. They take no cargo space. You can find up to the rank right above your best ship aboard (table below). Never a Stellar Colossus, Space Pioneer, Salvager or Solar Collector, which do not count for the rank either. Found ships bring their military points.
13. **Delay**: the way back is lengthened by 2, 3 or 5 times the chosen hold duration, by size (normal, large, huge). The delay runs **first**: the fleet stays where it is, then flies home. Talents that change speed in flight do not touch it. **Early return**: the way back is divided by 2, 3 or 5, by size.
14. **Pirates** and **Unknowns** (the aliens): a real battle against a fleet modelled on yours. For each ship type it fields a share of your count, drawn once for the whole fleet (table below), plus a fixed escort. Pirates round down, Unknowns round up. Pirates fight with your combat research minus 3 levels, Unknowns with 3 levels more. You get a battle report; survivors keep their cargo, no plunder. Debris (10% of the ships destroyed, both sides) stays in deep space.
15. **Black hole**: the whole fleet and its cargo are lost. **Nothing**: the fleet comes back as it left.

### Size of finds
16. **Expedition points** = metal + crystal cost of the hulls sent, divided by 200 (rounded down, **200 at least**), capped by the points of the universe's **top human player** (table below). The game shows the cap in force, for example "up to 2.5k points in this universe". The bigger the fleet, the more it brings back, up to the cap; the hold duration then adds its bonus (rule 7).

## Worked example

50 Stellar Freighters and 1 Scout fly from [2:40:8] to deep space [2:40:16], with Combustion Drive 6, at 100%, for a {hours}-hour hold. The universe's top player has 500,000 points.
- Distance: 1,000 + 5 × 8 = **{N(d)}**. Fleet speed: the Freighter's, 7,500 × 1.6 = {N(v)}. Trip: **{N(t)} s** ({hms(t, lang)}) each way.
- Hydrogen: {N(leg)} per leg, so {N(2 * leg)} for the round trip, plus the hold $\\lceil 3 \\times 2{{,}}501 / 10 \\rceil$ = {N(hold)}: **{N(total_fuel)}** paid at departure. It travels in the {N(capa)} of cargo space.
- Hull cost: 50 × (6,000 + 6,000) + 1,000 = 601,000 in metal and crystal. Expedition points: 601,000 / 200 = **{N(pts)}**, under the cap of **{N(cap)}** (top player under 1,000,000 points).
- {hours}-hour hold: +{bonus}%. A normal-size resource find is worth from 10 × {N(pts)} × 1.3 = **{N(small)}** to 50 × {N(pts)} × 1.3 = **{N(big_normal)}** in metal equivalent, and up to **{N(huge)}** for a huge encounter. In crystal, the smallest gives {N(crystal_small)}.
- Average find: {ef} × {N(pts)} × 1.3 ≈ **{N(avg)}**. In an untouched area, the average gain per expedition is 40% of that find plus 17% of half of it (the ships): about **{N(yield_)}** in metal equivalent, losses not counted.
- With Astrophysics 5: up to 5 hours of hold and **{math.isqrt(5)}** simultaneous expeditions.

## Detailed data

### Hold and simultaneous expeditions

{T_slots}

### Hold bonus

{T_hold}

### Odds of each outcome, by area state

{T_odds}

The "Untouched" column is what the game shows before departure on a quiet area. Some talents move part of "Nothing" to "Resources" (see [Common tree](/en/dynasty/common-tree)).

### Encounter size

{T_size}

The size sets the factor of a resource or ship find, how much a delay adds, how much an early return cuts and the size of the hostile fleet.

### Resource found

{T_res}

### Pirates and Unknowns

{T_host}

Example: 100 Battleships meet normal-size pirates. The drawn share is between 27 and 33%; at 30%, the pirate fleet has 30 Battleships and an escort of 5 Interceptors.

### Expedition points cap

{T_cap}

### Rank of found ships

{T_lad}

Example: a fleet whose best ship is a Battleship (rank 7) can find up to a Predator (rank 8). A fleet with no ship from this table counts as rank 1.

## Common pitfalls

- **Staying longer pays, at a price**: +15% find per hour beyond the first, against a fleet tied up longer, more hydrogen on site and a longer delay if one happens. The odds do not move.
- **One expedition in four brings nothing**: "Nothing" comes up 26% of the time in an untouched area, and 8% of departures end in a battle or a black hole.
- **Keep cargo space free**: a resource find that does not fit is lost, and the trip's hydrogen already takes part of the holds.
- **Switch systems**: a busy deep space wears out from 20 expeditions in 24 hours, whoever visited it. In a depleted area, "Nothing" comes up almost two times in three.
- **A recall cancels everything**: the fleet comes home empty-handed, after a way back as long as the way out.
- **Black holes exist**: do not send your main fleet.

## Related pages

- [Missions](/en/fleet/missions)
- [Fleet movement](/en/fleet/movement)
- [Ships list](/en/fleet/ships)
- [Technologies](/en/research/technologies)
- [Coordinates](/en/universe/coordinates)
- [Debris fields](/en/combat/debris)
'''


for lang in ('fr', 'en'):
    write(lang, 'fleet/expeditions', body(lang), description=("Explorer l'espace lointain : conditions, résultats et taille des trouvailles." if lang == 'fr' else 'Exploring deep space: conditions, outcomes and size of finds.'))
