---
wiki_id: 96
locale: "en"
path: "economy/terraformer-and-logistics"
url: "https://wiki.dynastynova.com/en/economy/terraformer-and-logistics"
title: "Planetary Modulator and Logistics Center"
description: "Enlarging your planet and your storage."
tags: ["economy"]
published: true
created: "2026-10-02T13:10:52.271Z"
updated: "2026-10-15T18:52:56.632Z"
game_version: "Serveur 2.1.0 · Client 3.1.0"
---

# Planetary Modulator and Logistics Center

> **In short**: two buildings to go further on a planet. The **Planetary Modulator** adds fields once the planet is full. The **Logistics Center** enlarges the whole storage capacity by 10% per level and opens garrison places to your allies. Neither has a maximum level.
{.is-info}

<img src="/images/illustrations/facilities/modulateur-planetaire.jpg" width="180" alt="Planetary Modulator"> <img src="/images/illustrations/facilities/centre-logistique.jpg" width="180" alt="Logistics Center">

## Rules

### Planetary Modulator
1. Requirements: **Molecular Assembler 1** and **Energy Science 12**. No maximum level. Planets only.
2. Each level adds **5 fields**, plus **1 field at even levels**. The Modulator itself takes one field per level: the net gain is 4 fields at odd levels and 5 at even levels. Some talents add one more field per level.
3. Level 1 cost: **50,000 crystal and 100,000 hydrogen**, no metal. The cost doubles at each level.
4. It also needs a **required energy**: 1,000 at level 1, doubled at each level. It is not used up: the planet's energy production simply has to reach that threshold when the construction starts.
5. A **full** planet always accepts a Modulator upgrade, since it is the only way to free up room.

### Logistics Center
6. Requirement: **Quantum Computing 2**. No maximum level. Planets only.
7. Each level enlarges the planet's storage capacity by **10%**, Planetary Base included, with no ceiling: +100% at level 10, +150% at level 15. This bonus adds to the alliance and talent bonuses (see [Storage](/en/economy/storage)).
8. Level 1 cost: **20,000 metal and 40,000 crystal**. The cost doubles at each level.
9. **Garrison places**: a planet hosts the fleet of **1 ally** without a Logistics Center, and one more ally every 2 levels (1 + integer part(level / 2)). The building alone reaches the ceiling of **8 places** at level 14; beyond that, a level only adds storage. The Extended garrisons alliance talent adds places, still within the limit of 8. An ally takes a single place, however many fleets they have. The effect only applies to the planet the Center stands on.

> **Universe setting**: garrisons (and grouped operations) are opened universe by universe; while they are closed, garrison places are of no use.
> Default: **closed** · Redline: **open**
{.is-info}

## Worked example

**Planetary Modulator level 4** on a 163-field planet
- Fields added: 5 + 6 + 5 + 6 = **22**. The Modulator takes 4: **18 more fields** for your other buildings, 185 fields in all.
- Total cost of the 4 levels: 750,000 crystal and 1,500,000 hydrogen. Required energy to start level 4: 8,000.

**Logistics Center level 3** with an Alloy Depot level 2 (40,000) and the Planetary Base (10,000)
- Bonus: +30% on 50,000, so **65,000 metal**.

## Detailed data

### Planetary Modulator

| Level | Crystal | Hydrogen | Required energy | Fields added | Net gain | Total fields added |
|---|---|---|---|---|---|---|
| 1 | 50,000 | 100,000 | 1,000 | +5 | +4 | 5 |
| 2 | 100,000 | 200,000 | 2,000 | +6 | +5 | 11 |
| 3 | 200,000 | 400,000 | 4,000 | +5 | +4 | 16 |
| 4 | 400,000 | 800,000 | 8,000 | +6 | +5 | 22 |
| 5 | 800,000 | 1,600,000 | 16,000 | +5 | +4 | 27 |
| 6 | 1,600,000 | 3,200,000 | 32,000 | +6 | +5 | 33 |
| 7 | 3,200,000 | 6,400,000 | 64,000 | +5 | +4 | 38 |
| 8 | 6,400,000 | 12,800,000 | 128,000 | +6 | +5 | 44 |
| 9 | 12,800,000 | 25,600,000 | 256,000 | +5 | +4 | 49 |
| 10 | 25,600,000 | 51,200,000 | 512,000 | +6 | +5 | 55 |
| 11 | 51,200,000 | 102,400,000 | 1,024,000 | +5 | +4 | 60 |
| 12 | 102,400,000 | 204,800,000 | 2,048,000 | +6 | +5 | 66 |
| 13 | 204,800,000 | 409,600,000 | 4,096,000 | +5 | +4 | 71 |
| 14 | 409,600,000 | 819,200,000 | 8,192,000 | +6 | +5 | 77 |
| 15 | 819,200,000 | 1,638,400,000 | 16,384,000 | +5 | +4 | 82 |

### Logistics Center

| Level | Metal | Crystal | Storage bonus | Garrison places |
|---|---|---|---|---|
| 1 | 20,000 | 40,000 | +10% | 1 |
| 2 | 40,000 | 80,000 | +20% | 2 |
| 3 | 80,000 | 160,000 | +30% | 2 |
| 4 | 160,000 | 320,000 | +40% | 3 |
| 5 | 320,000 | 640,000 | +50% | 3 |
| 6 | 640,000 | 1,280,000 | +60% | 4 |
| 7 | 1,280,000 | 2,560,000 | +70% | 4 |
| 8 | 2,560,000 | 5,120,000 | +80% | 5 |
| 9 | 5,120,000 | 10,240,000 | +90% | 5 |
| 10 | 10,240,000 | 20,480,000 | +100% | 6 |
| 11 | 20,480,000 | 40,960,000 | +110% | 6 |
| 12 | 40,960,000 | 81,920,000 | +120% | 7 |
| 13 | 81,920,000 | 163,840,000 | +130% | 7 |
| 14 | 163,840,000 | 327,680,000 | +140% | 8 |
| 15 | 327,680,000 | 655,360,000 | +150% | 8 |
| 16 | 655,360,000 | 1,310,720,000 | +160% | 8 |

## Common pitfalls

- **The Modulator costs mostly hydrogen**: 100,000 from level 1, then twice as much at each level. A cold planet pays for it more easily.
- **Required energy climbs fast**: 512,000 at level 10, over 16 million at level 15. Plan your power plants.
- **The Logistics Center does not stop at level 10**: each level still adds 10%, but its cost doubles every time.
- **The Modulator takes room too**: count the net gain, not the fields added.

## Related pages

- [Planets: size, temperature, type](/en/universe/planets)
- [Storage](/en/economy/storage)
- [Buildings list](/en/economy/buildings)
- [Energy](/en/economy/energy)
