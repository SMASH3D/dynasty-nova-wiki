import sys; sys.path.insert(0, sys.argv[1])
from esp_lib import *; from write import *

LV = 7
R = phalanx_range(LV)
mid = spans(covered_systems(50, LV))
edge = spans(covered_systems(5, LV))
assert R == 10 and mid == [(40, 60)] and edge == [(1, 15), (94, 99)]
assert 58 in covered_systems(50, LV) and 65 not in covered_systems(50, LV)
# Même portée avec ou sans le plancher de #913 au niveau 7 : l'exemple vaut en prod comme sur main.
assert phalanx_range(LV, floor=False) == R
FULL = phalanx_full_level()
assert FULL == 16
LEVELS = range(1, FULL + 1)
# Niveau 4 : 15 × 99 / 499 = 2,98 → 3 par l'échelle, relevé à 4 par le plancher (4 × 99 / 99).
assert phalanx_ladder(4) == 3 and phalanx_floor(4) == 4 and phalanx_range(4) == 4
# Galaxie de 10 systèmes : le plancher n'ajoute rien, 1 système jusqu'au niveau 8.
assert [phalanx_range(l, 10) for l in (1, 8, 9, 16)] == [1, 1, 2, 5] and phalanx_covered(16, 10) == 10


def body(lang):
    N = lambda x: n(x, lang)
    sp = lambda s: (f'{s[0]} à {s[1]}' if lang == 'fr' else f'{s[0]} to {s[1]}')
    P = lambda x: pct(x, lang)
    rows = [[l, N(phalanx_range(l)), N(phalanx_covered(l)), P(phalanx_share(l)), *[N(c) for c in phalanx_cost(l)]] for l in LEVELS]
    if lang == 'fr':
        return f'''# Phalange de capteurs

> **En bref** : la Phalange de capteurs se construit sur une lune. Elle balaie une planète de la même galaxie et montre toutes les flottes en route qui en partent ou s'y dirigent : composition, mission et horaires. Chaque balayage coûte {N(PHALANX_SCAN_COST)} hydrogène, pris sur la lune.
{{.is-info}}

<img src="/images/illustrations/facilities/phalange-de-capteur.jpg" width="180" alt="Phalange de capteurs">

> **Paramètre d'univers** : le nombre de systèmes par galaxie peut être différent selon l'univers.
> Par défaut : **fixé à la création de l'univers** · Redline : **{REDLINE_SYSTEMS} systèmes**
{{.is-info}}

## Règles

### Construire

1. La Phalange se construit **uniquement sur une lune**, après la **Base lunaire niveau 1**.
2. Le niveau N coûte {N(PHALANX_BASE_COST[0])} métal, {N(PHALANX_BASE_COST[1])} cristal et {N(PHALANX_BASE_COST[2])} hydrogène, multipliés par 2 à chaque niveau (× 2^(N − 1)). Elle n'a pas de niveau maximum : seules les cases de la lune la limitent.

### Balayer

3. La Phalange balaie une **planète** de la **même galaxie**, à portée. Elle ne peut **jamais viser une lune**.
4. **Portée** : un nombre de systèmes de part et d'autre de la lune, qui dépend du niveau **et de la taille de la galaxie** (formule ci-dessous). Plus la galaxie est petite, plus la portée est courte : à niveau égal, la part de la galaxie surveillée est à peu près la même, quelle que soit sa taille.
5. Sur une galaxie de {REDLINE_SYSTEMS} systèmes, comme sur Redline, chaque niveau ajoute au moins un système : portée 1 au niveau 1, 2 au niveau 2, 3 au niveau 3, 4 au niveau 4. Toute la galaxie est surveillée au niveau **{FULL}**.
6. La galaxie **boucle** sur ses systèmes : le dernier système est voisin du premier. Une lune proche d'un bord voit donc aussi les systèmes de l'autre bout.
7. La fiche de la Phalange affiche, niveau par niveau, sa portée, le nombre de systèmes surveillés et la part de la galaxie que cela représente.
8. Chaque balayage coûte **{N(PHALANX_SCAN_COST)} hydrogène**, pris sur la lune, même si aucune flotte n'est trouvée.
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

$$ P = \\max\\left(1,\\ \\operatorname{{arrondi}}\\left(\\frac{{(N^2 - 1) \\times S}}{{499}}\\right),\\ \\min\\left(N^2 - 1,\\ \\operatorname{{arrondi}}\\left(\\frac{{N \\times S}}{{99}}\\right)\\right)\\right) $$

- $P$ : portée, en systèmes de part et d'autre de la lune ;
- $N$ : niveau de la Phalange de capteurs ;
- $S$ : nombre de systèmes par galaxie dans l'univers ({REDLINE_SYSTEMS} sur Redline) ;
- arrondi : à l'entier le plus proche, une demie vers le haut.

Systèmes surveillés = 2 × $P$ + 1 (le système de la lune compris), sans dépasser $S$.

## Exemple chiffré

Votre lune est en [3:50:8] avec une Phalange niveau {LV}, dans une galaxie de {REDLINE_SYSTEMS} systèmes.
- Portée : ({LV}² − 1) × {REDLINE_SYSTEMS} / {PHALANX_REFERENCE_SYSTEMS} = {n(round((LV**2-1)*REDLINE_SYSTEMS/PHALANX_REFERENCE_SYSTEMS, 2), lang)}, arrondi à **{R} systèmes** de part et d'autre (le second terme, {LV} × {REDLINE_SYSTEMS} / {PHALANX_PUBLIC_SYSTEMS} = {LV}, est plus petit). Soit les systèmes **{sp(mid[0])}** de la galaxie 3 : {N(phalanx_covered(LV))} systèmes, {P(phalanx_share(LV))} de la galaxie.
- Vous pouvez balayer une planète en [3:58:5] pour {N(PHALANX_SCAN_COST)} hydrogène.
- Une planète en [3:65:5] est hors de portée. Une planète en [4:50:5] est dans une autre galaxie : impossible.
- Près du bord, la portée continue de l'autre côté : depuis [3:5:8], la même Phalange couvre les systèmes **{sp(edge[0])}** et **{sp(edge[1])}**.

## Données détaillées

Portée sur une galaxie de {REDLINE_SYSTEMS} systèmes (Redline), jusqu'au niveau qui surveille toute la galaxie. La Phalange n'a pas de niveau maximum.

{table(['Niveau', 'Portée (systèmes de chaque côté)', 'Systèmes surveillés', 'Part de la galaxie', 'Métal', 'Cristal', 'Hydrogène'], rows)}

## Pièges fréquents

- **Une flotte stationnée sur une lune échappe à la Phalange** : une lune ne se balaie pas, et le trafic de la lune n'apparaît pas sur le balayage de sa planète.
- **Le balayage est payé même vide** : {N(PHALANX_SCAN_COST)} hydrogène à chaque fois.
- **Prévoir l'hydrogène sur la lune** : le coût est prélevé sur la lune, qui ne produit rien. Apportez-y l'hydrogène par transport.
- **Pas de balayage d'une autre galaxie**, quel que soit le niveau.
- **La portée dépend de l'univers** : dans une galaxie plus petite que Redline, le même niveau voit moins de systèmes. Lisez la fiche du bâtiment dans votre univers.

## Pages liées

- [Les lunes](/fr/universe/moons)
- [Porte de saut](/fr/fleet/jump-gate)
- [Espionner](/fr/espionage/spying)
- [Coordonnées](/fr/universe/coordinates)
'''
    return f'''# Sensor phalanx

> **In short**: the Sensor phalanx is built on a moon. It sweeps a planet of the same galaxy and shows every fleet under way leaving it or heading for it: composition, mission and times. Each sweep costs {N(PHALANX_SCAN_COST)} hydrogen, taken from the moon.
{{.is-info}}

<img src="/images/illustrations/facilities/phalange-de-capteur.jpg" width="180" alt="Sensor phalanx">

> **Universe setting**: the number of systems per galaxy may differ from one universe to another.
> Default: **set when the universe is created** · Redline: **{REDLINE_SYSTEMS} systems**
{{.is-info}}

## Rules

### Building

1. The Phalanx can be built **only on a moon**, after **Lunar base level 1**.
2. Level N costs {N(PHALANX_BASE_COST[0])} metal, {N(PHALANX_BASE_COST[1])} crystal and {N(PHALANX_BASE_COST[2])} hydrogen, doubled at each level (× 2^(N − 1)). It has no maximum level: only the moon's fields limit it.

### Sweeping

3. The Phalanx sweeps a **planet** in the **same galaxy**, within range. It can **never target a moon**.
4. **Range**: a number of systems on each side of the moon, which depends on the level **and on the size of the galaxy** (formula below). The smaller the galaxy, the shorter the range: at a given level, the share of the galaxy watched is about the same, whatever its size.
5. On a galaxy of {REDLINE_SYSTEMS} systems, as on Redline, every level adds at least one system: range 1 at level 1, 2 at level 2, 3 at level 3, 4 at level 4. The whole galaxy is watched at level **{FULL}**.
6. The galaxy **wraps around** its systems: the last system is next to the first. A moon near one end therefore also sees the systems at the other end.
7. The Phalanx's sheet shows, level by level, its range, the number of systems watched and the share of the galaxy they make up.
8. Each sweep costs **{N(PHALANX_SCAN_COST)} hydrogen**, taken from the moon, even if no fleet is found.
9. A refused sweep (out of range, other galaxy, moon targeted, not enough hydrogen) costs nothing.
10. You cannot sweep while you are on vacation.

### What the sweep shows

11. Every fleet **under way** whose **departure or destination** is the planet, outbound or returning, enemy fleets included: their **ships**, their **mission**, where they leave from and where they go, and their **departure and arrival times**. It is the only way to learn when a fleet that is not yours left: everywhere else, the game only shows its arrival time.
12. The **cargo** stays hidden.
13. **Espionage** and **Recycling** missions do not show.
14. Fleets leaving the planet's **moon** or heading for it do not show either.
15. The swept player **is not warned**.
16. Some dynasty talents change the Phalanx (range, cost, extended sweep, memory) or fool it: see the [Oracle](/en/dynasty/classes/oracle) and the [Shadow](/en/dynasty/classes/shadow).

## Formula

$$ P = \\max\\left(1,\\ \\operatorname{{round}}\\left(\\frac{{(N^2 - 1) \\times S}}{{499}}\\right),\\ \\min\\left(N^2 - 1,\\ \\operatorname{{round}}\\left(\\frac{{N \\times S}}{{99}}\\right)\\right)\\right) $$

- $P$: range, in systems on each side of the moon;
- $N$: level of the Sensor phalanx;
- $S$: number of systems per galaxy in the universe ({REDLINE_SYSTEMS} on Redline);
- round: to the nearest whole number, a half rounding up.

Systems watched = 2 × $P$ + 1 (the moon's own system included), never more than $S$.

## Worked example

Your moon is at [3:50:8] with a level {LV} Phalanx, in a galaxy of {REDLINE_SYSTEMS} systems.
- Range: ({LV}² − 1) × {REDLINE_SYSTEMS} / {PHALANX_REFERENCE_SYSTEMS} = {n(round((LV**2-1)*REDLINE_SYSTEMS/PHALANX_REFERENCE_SYSTEMS, 2), lang)}, rounded to **{R} systems** on each side (the second term, {LV} × {REDLINE_SYSTEMS} / {PHALANX_PUBLIC_SYSTEMS} = {LV}, is smaller). That is systems **{sp(mid[0])}** of galaxy 3: {N(phalanx_covered(LV))} systems, {P(phalanx_share(LV))} of the galaxy.
- You can sweep a planet at [3:58:5] for {N(PHALANX_SCAN_COST)} hydrogen.
- A planet at [3:65:5] is out of range. A planet at [4:50:5] is in another galaxy: impossible.
- Near the edge, the range carries on from the other end: from [3:5:8], the same Phalanx covers systems **{sp(edge[0])}** and **{sp(edge[1])}**.

## Detailed data

Range on a galaxy of {REDLINE_SYSTEMS} systems (Redline), up to the level that watches the whole galaxy. The Phalanx has no maximum level.

{table(['Level', 'Range (systems on each side)', 'Systems watched', 'Share of the galaxy', 'Metal', 'Crystal', 'Hydrogen'], rows)}

## Common pitfalls

- **A fleet stationed on a moon escapes the Phalanx**: a moon cannot be swept, and the moon's traffic does not show on its planet's sweep.
- **The sweep is paid even when empty**: {N(PHALANX_SCAN_COST)} hydrogen every time.
- **Keep hydrogen on the moon**: the cost is taken from the moon, which produces nothing. Bring hydrogen there by transport.
- **No sweeping another galaxy**, whatever the level.
- **The range depends on the universe**: in a galaxy smaller than Redline's, the same level sees fewer systems. Check the building's sheet in your universe.

## Related pages

- [Moons](/en/universe/moons)
- [Jump gate](/en/fleet/jump-gate)
- [Spying](/en/espionage/spying)
- [Coordinates](/en/universe/coordinates)
'''


for lang in ('fr', 'en'):
    write(lang, 'espionage/sensor-phalanx', body(lang),
          description='Observer les flottes depuis une lune : portée, coût, ce qui est vu.' if lang == 'fr'
          else 'Watching fleets from a moon: range, cost, what is seen.')
