---
wiki_id: 202
locale: "en"
path: "fleet/orbit"
url: "https://wiki.dynastynova.com/en/fleet/orbit"
title: "Orbit"
description: "Keep your fleet and its cargo safe in the orbit of its base: durations, hydrogen cost, recall and limits."
tags: ["fleet"]
published: true
updated: "2026-12-13T17:24:30.208Z"
created: "2026-12-13T17:24:28.748Z"
---

# Orbit

> **In short**: the Orbit mission lifts a fleet and its cargo into the orbit of the base it leaves, out of reach of a raid, for a chosen duration. The climb and the way down take 5 minutes each. Only the stay costs hydrogen: the fleet's base consumption divided by 50, per hour. It is the way to keep your fleet safe when you have no other base or no moon.
{.is-info}

> **Universe setting**: the mission may be open or closed, and its durations, cost and delays may differ from one universe to another.
> Default: **open**, durations **1, 2, 4 and 8 h**, cost **base consumption ÷ 50 per hour**, climb and way down **5 min**, refused under attack **30 min** before impact · Redline: **same**
{.is-info}

## Rules

1. The mission starts from the Fleet page, **Orbit** tile. The target is the base you leave: there is no destination to pick. A moon goes into its own orbit just like a planet.
2. You pick the **length of the stay** among the universe's: 1, 2, 4 or 8 h by default.
3. The **climb** takes 5 minutes whatever speed you choose; so does the **way down**. No speed talent shortens them.
4. **Hydrogen**: there is no flight hydrogen. Only the stay is paid, at departure:

   $$H = \left\lceil \frac{h \times C}{50} \right\rceil$$

   - $H$: hydrogen paid at departure;
   - $h$: length of the stay, in hours;
   - $C$: sum of the base consumptions of the ships sent (consumption × number, see [Ships](/en/fleet/ships)).

   No fuel-saving talent or alliance bonus lowers this cost. This hydrogen takes room in the holds, like any fuel: the [Navigator](/en/dynasty/classes/navigator)'s *Fuel Hold* talent reduces that room, never the amount.
5. **Cargo**: the fleet carries whatever its holds take, on top of the hydrogen of the stay. What is in orbit cannot be plundered.
6. In orbit, the fleet **does not fight** and plunders nothing. It does not defend its base: an attack landing during the stay finds the base without that fleet.
7. **Refused under attack**: the climb is refused if an attack you can see coming hits the base within **30 minutes**. To flee an attack already announced, use the other missions and the Navigator's and Oracle's talents.
8. **Recall**: the **Come down** button brings the fleet back.
   - While climbing, it comes down in as long as it has already climbed, and **all** the hydrogen of the stay is given back.
   - In orbit, it comes down in 5 minutes, and the hydrogen of the **whole hours** it will not stay is given back. An hour begun is due.
9. At the end of the stay, the fleet comes down on its own in 5 minutes and unloads its cargo. A **Back from orbit** report says so.
10. The fleet takes a **fleet slot** until it is back. Like any fleet, it leaves a base with an Orbital Dock and comes back to a base that must still be yours, with an Orbital Dock, or it is lost (see [Movement](/en/fleet/movement)).
11. The mission is **not covert**: a sensor phalanx sees the climb, the stay and the way down.

## Worked example

100 Battleships and 20 Stellar Freighters go into orbit for **4 hours**.
- Base consumption: 100 × 500 + 20 × 50 = **51,000**.
- Hydrogen of the stay: 4 × 51,000 / 50 = **4,080**, paid at departure.
- Holds (without Hyperspace Technology): 100 × 1,500 + 20 × 25,000 = 650,000. That leaves 650,000 − 4,080 = **645,920** for the cargo.
- The fleet is away 5 min + 4 h + 5 min, that is **4 h 10 min**.
- Recalled with 2 h 30 of the stay left: 2 whole hours will not be spent, and **2,040** hydrogen is given back (4,080 × 2 / 4). It is docked 5 minutes later.

For comparison: the same fleet on a 4-hour [expedition](/en/fleet/expeditions) would pay 4 × 51,000 / 10 = 20,400 hydrogen to hold, plus the way there and back.

## Detailed data

| | Orbit |
|---|---|
| Target | The base it leaves (planet or moon) |
| Durations | 1, 2, 4 or 8 h (universe setting) |
| Climb, way down | 5 min each, fixed |
| Hydrogen | Stay only: base consumption × hours / 50, rounded up |
| Fight, plunder | None |
| Recall | **Come down**: all given back while climbing, whole hours left given back in orbit |
| Refused | If a visible attack hits the base within 30 min |
| Seen by a phalanx | Yes |
| Report | Back from orbit |

## Common pitfalls

- **Leave before the alert**: the climb is refused within the 30 minutes before an announced attack. Going into orbit is something you do before logging off, not at the last moment.
- **Defences stay on the ground**: only the fleet goes up. A base without its fleet can still be attacked, and resources left unloaded can be plundered.
- **Load the cargo**: what stays on the ground is not protected. The holds must take the hydrogen of the stay on top of the cargo.
- **An hour begun is due**: recalled after 10 minutes in orbit on a 1-hour stay, the fleet gives nothing back.
- **Match the stay to your absence**: a fleet that came down before you are back is docked again, so exposed.

## Related pages

- [Missions](/en/fleet/missions)
- [Movement](/en/fleet/movement)
- [Expeditions](/en/fleet/expeditions)
- [Ships](/en/fleet/ships)
- [Navigator](/en/dynasty/classes/navigator)
