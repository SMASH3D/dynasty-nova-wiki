---
wiki_id: 95
locale: "en"
path: "economy/repair-station"
url: "https://wiki.dynastynova.com/en/economy/repair-station"
title: "Repair Station"
description: "Recovering part of the ships destroyed while defending."
tags: ["economy"]
published: true
created: "2026-10-02T13:10:50.356Z"
updated: "2026-12-05T17:05:45.411Z"
game_version: "Serveur 2.1.0 · Client 3.1.0"
---

# Repair Station

> **In short**: after a battle in which your planet lost ships in defense, the Repair Station recovers part of them and gives them back repaired, after 30 minutes to 12 hours. The recovered share grows with its level. It takes no field.
{.is-info}

> **Universe setting**: the recovered share depends on the universe's debris rate, and repair time on its shipyard speed.
> Default: debris **30%**, shipyard **×1** · Redline: debris **30%**, shipyard **×1**
{.is-info}

<img src="/images/illustrations/facilities/station-de-reparation.jpg" width="180" alt="Repair Station">

## Rules

1. The Station steps in after **any battle in which your planet defends and loses ships**, whether you win or lose the battle.
2. It recovers part of the destroyed ships: **share = level coefficient × (1 − debris rate)**. The coefficient goes from 45% at level 1 to 57% from level 18; it no longer rises past level 20. Some talents raise it.
3. The share applies **to each ship type separately**, rounded down: a few losses may recover nothing.
4. **There is no roll**: the share is fixed.
5. **Time**: the Station repairs **10 structure points per second per level**, doubled at each **Molecular Assembler** level and multiplied by the universe's shipyard speed. The time is between **30 minutes and 12 hours**. Some talents speed repairs up and lower the minimum time. All ships from one battle come back together, in a single block.
6. During the repair, the ships are **off the planet**: they do not defend, cannot be destroyed or plundered, and do not count in your fleets. They **still count in your points**, since you never lost them. They come back intact.
7. A repair **cannot be cancelled**. You can, however, **give up** all or part of the ships under repair, from the planet's Fleet page ("Repairs in progress"): they are lost for good, with no resources back and no debris field, and your points drop accordingly.
8. While one of your Stations is repairing ships, you cannot go into [vacation mode](/en/players/vacation-mode): wait for the repair to end or give the ships up.
9. Demolishing the Station does not stop a repair in progress.
10. Recovered ships appear in the battle report's **losses**, with a note.
11. The Station **takes no field** and uses no energy while running; energy is only a threshold to build it.
12. **Defenses** are not concerned: they have their own rebuild (see [Defense rebuild](/en/combat/defense-rebuild)).

### What other players see

13. Ships under repair do not show in the fleet of a [spy report](/en/espionage/spy-report), but the report has a **Repair Station** section, read by tiers:
    - from the **Fleet** tier (3): whether the station is empty or busy;
    - from the **Buildings** tier (7): when each repair comes back into service;
    - with the [Shadow](/en/dynasty/classes/shadow)'s **Combat Reading** talent: those times from the Fleet tier, and the ships each repair brings back (rounded if the target has Veiled Fleet).
14. A **Bug** left in orbit sends a report when a repair comes back into service, as it does for a fleet leaving or returning.
15. If the owner leaves the universe with no grace period (excluded by the team, or a game-controlled opponent withdrawn), the ships still under repair are destroyed: their cost goes to the planet's debris field, at the universe's debris rate, along with the abandonment losses.

## Worked example

You lose **100 Interceptors** in defense, with a Repair Station level 4, on Redline:
- Recovered share: 50% × (1 − 30%) = **35%**, so **35 Interceptors**.
- Structure to repair: 35 × 4,000 = 140,000. Speed: 10 × 4 = 40 per second, so 3,500 seconds: about **58 minutes**.
- With a Molecular Assembler level 1, the speed doubles (80 per second): 1,750 seconds, raised to the **30-minute** minimum (1,800 seconds).
- Had you lost only 2 Interceptors: 35% of 2 = 0.7, rounded to **0**: nothing is recovered.

## Detailed data

| Level | Coefficient | Recovered share (debris 30%) |
|---|---|---|
| 1 | 45% | 31.5% |
| 2 | 48% | 33.6% |
| 3 | 49% | 34.3% |
| 4 | 50% | 35% |
| 5 | 51% | 35.7% |
| 6 | 52% | 36.4% |
| 7 | 53% | 37.1% |
| 8 | 53% | 37.1% |
| 9 | 54% | 37.8% |
| 10 | 54% | 37.8% |
| 11 | 55% | 38.5% |
| 12 | 55% | 38.5% |
| 13 | 55% | 38.5% |
| 14 | 56% | 39.2% |
| 15 | 56% | 39.2% |
| 16 | 56% | 39.2% |
| 17 | 56% | 39.2% |
| 18 | 57% | 39.9% |
| 19 | 57% | 39.9% |
| 20 | 57% | 39.9% |

Past level 20, the coefficient stays at 57%. Requirement: Orbital Dock 2. Level 1 cost: 200 metal, 50 hydrogen, 50 required energy; the cost is multiplied by 5 at each level, the required energy by 2.5. No maximum level.

### Repair time

$$
\text{time} = \frac{S}{10 \times N \times 2^{A} \times v}
$$

- $S$: structure points of all the ships recovered in the battle;
- $N$: Repair Station level;
- $A$: Molecular Assembler level;
- $v$: the universe's shipyard speed.

The time is rounded up to the second, then shortened by the talents that speed repairs up, and finally brought between 30 minutes (less with some talents) and 12 hours. The Station's sheet in the game shows its pace at the current and next level.

| Level | Structure points per second (Assembler 0) | Time for 1,000,000 points (Assembler 0, shipyard ×1) |
|---|---|---|
| 1 | 10 | 12 h 00 min (cap) |
| 2 | 20 | 12 h 00 min (cap) |
| 3 | 30 | 9 h 15 min |
| 4 | 40 | 6 h 56 min |
| 5 | 50 | 5 h 33 min |
| 6 | 60 | 4 h 37 min |
| 7 | 70 | 3 h 58 min |
| 8 | 80 | 3 h 28 min |
| 9 | 90 | 3 h 05 min |
| 10 | 100 | 2 h 46 min |
| 11 | 110 | 2 h 31 min |
| 12 | 120 | 2 h 18 min |
| 13 | 130 | 2 h 08 min |
| 14 | 140 | 1 h 59 min |
| 15 | 150 | 1 h 51 min |
| 16 | 160 | 1 h 44 min |
| 17 | 170 | 1 h 38 min |
| 18 | 180 | 1 h 32 min |
| 19 | 190 | 1 h 27 min |
| 20 | 200 | 1 h 23 min |

## Common pitfalls

- **Small losses recover nothing**: rounding is done per ship type.
- **Ships under repair do not defend you**: a new attack meanwhile finds an emptier orbit.
- **The return can be read**: a spy who reaches the Buildings tier knows exactly when your ships come back; an attack can be timed just before.
- **A repair blocks vacation mode**: giving the ships up is the only way to leave before it ends.
- **The cost climbs very fast**: ×5 per level, for a coefficient that gains only a few points.

## Related pages

- [Ships list](/en/fleet/ships)
- [Reading a battle report](/en/combat/battle-report)
- [Reading a spy report](/en/espionage/spy-report)
- [Debris fields](/en/combat/debris)
- [Defense rebuild](/en/combat/defense-rebuild)
- [Vacation mode](/en/players/vacation-mode)
