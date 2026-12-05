---
wiki_id: 107
locale: "en"
path: "fleet/expeditions"
url: "https://wiki.dynastynova.com/en/fleet/expeditions"
title: "Expeditions"
description: "Exploring deep space: conditions, outcomes and size of finds."
tags: ["fleet"]
published: true
created: "2026-10-02T13:11:13.809Z"
updated: "2026-11-05T12:59:34.272Z"
game_version: "Serveur 2.1.0 · Client 3.1.0"
---

# Expeditions

> **In short**: past the last position of every system lies deep space. A fleet holding position there sometimes comes back loaded with resources or abandoned ships, sometimes late, or runs into pirates, unknowns, even a black hole. You need Astrophysics to go.
{.is-info}

> **Universe setting**: expeditions can be open or closed depending on the universe.
> Default: **open** · Redline: **open**
{.is-info}

<img src="/images/illustrations/research/cosmologie-appliquee.jpg" width="180" alt="Astrophysics">

## Rules

### Setting off
1. You need **Astrophysics level 1** at least.
2. The target is the system's **deep space**: the position after the last one (16 on Redline). Only Expedition and Recycling can go there.
3. The fleet cannot be **Scouts only**; a Scout may join any other hull. The Solar Collector never flies.
4. You pick the **hold duration**, in whole hours: from 1 h up to as many hours as your Astrophysics level.
5. **Simultaneous expeditions** = the integer part of the square root of your Astrophysics level. They count all your expeditions in the universe, flying out, holding or coming back. Each one **also** takes a fleet slot.
6. **Hydrogen**: the way out, the way back and the hold are paid at departure. The hold costs $\lceil h \times C / 10 \rceil$, where $h$ is the number of hours and $C$ the sum of the base consumption of the ships sent (consumption × count). No fuel-saving talent applies to the hold. All the trip's hydrogen must fit in the holds alongside the cargo.

### In deep space
7. **Each hour of hold beyond the first adds 15%** to the find. Hours add up: +15% for 2 h, +30% for 3 h, +45% for 4 h. The bonus applies **after the cap** on expedition points (rule 16). The duration does **not change the odds** of each outcome. In return, the fleet stays away longer, burns more hydrogen on site (rule 6), and any delay grows accordingly (rule 13).
8. **Recall**: a fleet recalled during its hold flies the whole way out again to get home and brings back **nothing**, neither outcome nor report.
9. An over-visited area **wears out**. The game counts the expeditions resolved in the same system's deep space over 24 hours, all players combined:
   - under 20: area **Untouched**;
   - 20 to 39: area **Exploited**, every outcome other than "Nothing" keeps **75%** of its odds;
   - 40 or more: area **Depleted**, every outcome other than "Nothing" keeps **50%** of its odds.

   What is taken away goes to "Nothing" (table below). If the fleet carries at least one **Scout**, the report gives the area's state.

### Outcomes
Before departure, the fleet preparation screen shows the **odds of each outcome** for the target area, as worn as it is at that moment, and the estimated **average gain** per expedition for the chosen fleet.

10. **Resources**: a single resource type per find: metal (50%), crystal (33%) or hydrogen (17%). The amount, in metal equivalent, is **factor × expedition points** (rule 16), raised by the hold bonus (rule 7). It is divided by 2 for crystal and by 3 for hydrogen. The find is capped by **free cargo space**: the excess is lost, and the report says so.
11. **Factor**: every encounter has a **size**. Normal 89% of the time (factor 10 to 50), large 10% (50 to 100), huge 1% (100 to 200). The factor is an even number drawn at random within its range. On average it is 35.7.
12. **Ships**: abandoned ships join your fleet, worth half a resource find. They take no cargo space. You can find up to the rank right above your best ship aboard (table below). Never a Stellar Colossus, Space Pioneer, Salvager or Solar Collector, which do not count for the rank either. Found ships bring their military points.
13. **Delay**: the way back is lengthened by 2, 3 or 5 times the chosen hold duration, by size (normal, large, huge). The delay runs **first**: the fleet stays where it is, then flies home. Talents that change speed in flight do not touch it. **Early return**: the way back is divided by 2, 3 or 5, by size.
14. **Pirates** and **Unknowns** (the aliens): a real battle against a fleet modelled on yours. For each ship type it fields a share of your count, drawn once for the whole fleet (table below), plus a fixed escort. Pirates round down, Unknowns round up. Pirates fight with your combat research minus 3 levels, Unknowns with 3 levels more. You get a battle report; survivors keep their cargo, no plunder. Debris (10% of the ships destroyed, both sides) stays in deep space.
15. **Black hole**: the whole fleet and its cargo are lost. **Nothing**: the fleet comes back as it left.

### Size of finds
16. **Expedition points** = metal + crystal cost of the hulls sent, divided by 200 (rounded down, **200 at least**), capped by the points of the universe's **top human player** (table below). The game shows the cap in force, for example "up to 2.5k points in this universe". The bigger the fleet, the more it brings back, up to the cap; the hold duration then adds its bonus (rule 7).

## Worked example

50 Stellar Freighters and 1 Scout fly from [2:40:8] to deep space [2:40:16], with Combustion Drive 6, at 100%, for a 3-hour hold. The universe's top player has 500,000 points.
- Distance: 1,000 + 5 × 8 = **1,040**. Fleet speed: the Freighter's, 7,500 × 1.6 = 12,000. Trip: **3,268 s** (54 min 28 s) each way.
- Hydrogen: 297 per leg, so 594 for the round trip, plus the hold $\lceil 3 \times 2{,}501 / 10 \rceil$ = 751: **1,345** paid at departure. It travels in the 1,250,005 of cargo space.
- Hull cost: 50 × (6,000 + 6,000) + 1,000 = 601,000 in metal and crystal. Expedition points: 601,000 / 200 = **3,005**, under the cap of **6,000** (top player under 1,000,000 points).
- 3-hour hold: +30%. A normal-size resource find is worth from 10 × 3,005 × 1.3 = **39,065** to 50 × 3,005 × 1.3 = **195,325** in metal equivalent, and up to **781,300** for a huge encounter. In crystal, the smallest gives 19,532.
- Average find: 35.7 × 3,005 × 1.3 ≈ **139,462**. In an untouched area, the average gain per expedition is 40% of that find plus 17% of half of it (the ships): about **67,639** in metal equivalent, losses not counted.
- With Astrophysics 5: up to 5 hours of hold and **2** simultaneous expeditions.

## Detailed data

### Hold and simultaneous expeditions

| Astrophysics | Longest hold | Simultaneous expeditions |
|---|---|---|
| 1 | 1 h | 1 |
| 2 | 2 h | 1 |
| 3 | 3 h | 1 |
| 4 | 4 h | 2 |
| 6 | 6 h | 2 |
| 9 | 9 h | 3 |
| 12 | 12 h | 3 |
| 16 | 16 h | 4 |

### Hold bonus

| Hold | Find bonus |
|---|---|
| 1 h | +0% |
| 2 h | +15% |
| 3 h | +30% |
| 4 h | +45% |
| 6 h | +75% |
| 9 h | +120% |

### Odds of each outcome, by area state

| Outcome | Untouched | Exploited | Depleted |
|---|---|---|---|
| Resources | 40% | 30% | 20% |
| Nothing | 26% | 44.5% | 63% |
| Ships | 17% | 12.75% | 8.5% |
| Delay | 7% | 5.25% | 3.5% |
| Pirates | 5.5% | 4.125% | 2.75% |
| Unknowns | 2.3% | 1.725% | 1.15% |
| Early return | 2% | 1.5% | 1% |
| Black hole | 0.2% | 0.15% | 0.1% |

The "Untouched" column is what the game shows before departure on a quiet area. Some talents move part of "Nothing" to "Resources" (see [Common tree](/en/dynasty/common-tree)).

### Encounter size

| Size | Odds | Factor (even number) | Delay | Early return |
|---|---|---|---|---|
| Normal | 89% | 10 to 50 | + 2 × hold | ÷ 2 |
| Large | 10% | 50 to 100 | + 3 × hold | ÷ 3 |
| Huge | 1% | 100 to 200 | + 5 × hold | ÷ 5 |

The size sets the factor of a resource or ship find, how much a delay adds, how much an early return cuts and the size of the hostile fleet.

### Resource found

| Resource | Odds | Amount |
|---|---|---|
| Metal | 50% | metal equivalent |
| Crystal | 33% | metal equivalent ÷ 2 |
| Hydrogen | 17% | metal equivalent ÷ 3 |

### Pirates and Unknowns

| Encounter | Size | Typical share | Drawn share | Escort |
|---|---|---|---|---|
| Pirates | Normal | 30% | 27 to 33% | 5 *Interceptors* |
| Pirates | Large | 50% | 45 to 55% | 3 *Corvettes* |
| Pirates | Huge | 80% | 72 to 88% | 2 *Battleships* |
| Unknowns | Normal | 40% | 36 to 44% | 5 *Assailants* |
| Unknowns | Large | 60% | 54 to 66% | 3 *Predators* |
| Unknowns | Huge | 90% | 81 to 99% | 2 *Annihilators* |

Example: 100 Battleships meet normal-size pirates. The drawn share is between 27 and 33%; at 30%, the pirate fleet has 30 Battleships and an escort of 5 Interceptors.

### Expedition points cap

| Top player's points | Cap |
|---|---|
| under 10,000 | 200 |
| under 100,000 | 2,500 |
| under 1,000,000 | 6,000 |
| under 5,000,000 | 9,000 |
| under 25,000,000 | 12,000 |
| under 50,000,000 | 15,000 |
| under 75,000,000 | 18,000 |
| under 100,000,000 | 21,000 |
| 100,000,000 or more | 25,000 |

### Rank of found ships

| Rank | Ship |
|---|---|
| 1 | *Scout* |
| 2 | *Cargo Shuttle* |
| 3 | *Interceptor* |
| 4 | *Stellar Freighter* |
| 5 | *Assailant* |
| 6 | *Corvette* |
| 7 | *Battleship* |
| 8 | *Predator* |
| 9 | *Orbital Striker* |
| 10 | *Annihilator* |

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
