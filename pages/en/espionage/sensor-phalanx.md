---
wiki_id: 124
locale: "en"
path: "espionage/sensor-phalanx"
url: "https://wiki.dynastynova.com/en/espionage/sensor-phalanx"
title: "Sensor phalanx"
description: "Watching fleets from a moon: range, cost, what is seen."
tags: ["espionage", "moon"]
published: true
created: "2026-10-02T13:11:48.294Z"
updated: "2026-12-05T17:05:55.373Z"
game_version: "Serveur 2.1.0 · Client 3.1.0"
---

# Sensor phalanx

> **In short**: the Sensor phalanx is built on a moon. It sweeps a planet of the same galaxy and shows every fleet under way leaving it or heading for it: composition, mission and times. Each sweep costs 5,000 hydrogen, taken from the moon.
{.is-info}

<img src="/images/illustrations/facilities/phalange-de-capteur.jpg" width="180" alt="Sensor phalanx">

> **Universe setting**: the number of systems per galaxy may differ from one universe to another.
> Default: **set when the universe is created** · Redline: **99 systems**
{.is-info}

## Rules

### Building

1. The Phalanx can be built **only on a moon**, after **Lunar base level 1**.
2. Level N costs 20,000 metal, 40,000 crystal and 20,000 hydrogen, doubled at each level (× 2^(N − 1)). It has no maximum level: only the moon's fields limit it.

### Sweeping

3. The Phalanx sweeps a **planet** in the **same galaxy**, within range. It can **never target a moon**.
4. **Range**: a number of systems on each side of the moon, which depends on the level **and on the size of the galaxy** (formula below). The smaller the galaxy, the shorter the range: at a given level, the share of the galaxy watched is about the same, whatever its size.
5. On a galaxy of 99 systems, as on Redline, every level adds at least one system: range 1 at level 1, 2 at level 2, 3 at level 3, 4 at level 4. The whole galaxy is watched at level **16**.
6. The galaxy **wraps around** its systems: the last system is next to the first. A moon near one end therefore also sees the systems at the other end.
7. The Phalanx's sheet shows, level by level, its range, the number of systems watched and the share of the galaxy they make up.
8. Each sweep costs **5,000 hydrogen**, taken from the moon, even if no fleet is found.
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

$$ P = \max\left(1,\ \operatorname{round}\left(\frac{(N^2 - 1) \times S}{499}\right),\ \min\left(N^2 - 1,\ \operatorname{round}\left(\frac{N \times S}{99}\right)\right)\right) $$

- $P$: range, in systems on each side of the moon;
- $N$: level of the Sensor phalanx;
- $S$: number of systems per galaxy in the universe (99 on Redline);
- round: to the nearest whole number, a half rounding up.

Systems watched = 2 × $P$ + 1 (the moon's own system included), never more than $S$.

## Worked example

Your moon is at [3:50:8] with a level 7 Phalanx, in a galaxy of 99 systems.
- Range: (7² − 1) × 99 / 499 = 9.52, rounded to **10 systems** on each side (the second term, 7 × 99 / 99 = 7, is smaller). That is systems **40 to 60** of galaxy 3: 21 systems, 21% of the galaxy.
- You can sweep a planet at [3:58:5] for 5,000 hydrogen.
- A planet at [3:65:5] is out of range. A planet at [4:50:5] is in another galaxy: impossible.
- Near the edge, the range carries on from the other end: from [3:5:8], the same Phalanx covers systems **1 to 15** and **94 to 99**.

## Detailed data

Range on a galaxy of 99 systems (Redline), up to the level that watches the whole galaxy. The Phalanx has no maximum level.

| Level | Range (systems on each side) | Systems watched | Share of the galaxy | Metal | Crystal | Hydrogen |
|---|---|---|---|---|---|---|
| 1 | 1 | 3 | 3% | 20,000 | 40,000 | 20,000 |
| 2 | 2 | 5 | 5% | 40,000 | 80,000 | 40,000 |
| 3 | 3 | 7 | 7% | 80,000 | 160,000 | 80,000 |
| 4 | 4 | 9 | 9% | 160,000 | 320,000 | 160,000 |
| 5 | 5 | 11 | 11% | 320,000 | 640,000 | 320,000 |
| 6 | 7 | 15 | 15% | 640,000 | 1,280,000 | 640,000 |
| 7 | 10 | 21 | 21% | 1,280,000 | 2,560,000 | 1,280,000 |
| 8 | 12 | 25 | 25% | 2,560,000 | 5,120,000 | 2,560,000 |
| 9 | 16 | 33 | 33% | 5,120,000 | 10,240,000 | 5,120,000 |
| 10 | 20 | 41 | 41% | 10,240,000 | 20,480,000 | 10,240,000 |
| 11 | 24 | 49 | 49% | 20,480,000 | 40,960,000 | 20,480,000 |
| 12 | 28 | 57 | 58% | 40,960,000 | 81,920,000 | 40,960,000 |
| 13 | 33 | 67 | 68% | 81,920,000 | 163,840,000 | 81,920,000 |
| 14 | 39 | 79 | 80% | 163,840,000 | 327,680,000 | 163,840,000 |
| 15 | 44 | 89 | 90% | 327,680,000 | 655,360,000 | 327,680,000 |
| 16 | 51 | 99 | 100% | 655,360,000 | 1,310,720,000 | 655,360,000 |

## Common pitfalls

- **A fleet stationed on a moon escapes the Phalanx**: a moon cannot be swept, and the moon's traffic does not show on its planet's sweep.
- **The sweep is paid even when empty**: 5,000 hydrogen every time.
- **Keep hydrogen on the moon**: the cost is taken from the moon, which produces nothing. Bring hydrogen there by transport.
- **No sweeping another galaxy**, whatever the level.
- **The range depends on the universe**: in a galaxy smaller than Redline's, the same level sees fewer systems. Check the building's sheet in your universe.

## Related pages

- [Moons](/en/universe/moons)
- [Jump gate](/en/fleet/jump-gate)
- [Spying](/en/espionage/spying)
- [Coordinates](/en/universe/coordinates)
