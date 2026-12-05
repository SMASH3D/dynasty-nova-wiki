---
wiki_id: 188
locale: "en"
path: "economy/updraft"
url: "https://wiki.dynastynova.com/en/economy/updraft"
title: "Updraft"
description: "The catch-up bonus for late joiners: more production, faster buildings and research up to the universe's median."
tags: ["economy"]
published: false
updated: "2026-12-05T17:10:20.380Z"
created: "2026-12-05T17:10:18.657Z"
---

# Updraft

> **In short**: the Updraft helps players lagging behind join the pack. While your economy and research points stand below the median of the established players, your mines produce more and your buildings and research go faster. The further behind you are, the stronger the bonus; it disappears once you reach the median.
{.is-info}

> **Universe setting**: the Updraft is off by default and is turned on universe by universe, with its maximum bonus.
> Default: **off** (maximum bonus **100%** once on) · Redline: **not recorded**
{.is-info}

## Rules

1. **Reference**: the median of the economy and research points of the universe's **established players**, that is, active within the last 7 days and joined more than 14 days ago. Military points do not count.
2. **Your bonus** = maximum bonus × (1 − your points / reference), rounded to the percent. With no points at all, you get the maximum bonus; at the reference or above, nothing.
3. Your counted points are also your economy and research points only: losing a fleet does not raise the bonus.
4. The rate is **set for the day** and recomputed every night. The Updraft screen shows tomorrow's rate at your current points.
5. The bonus applies to three things, on top of all your other bonuses:
   - your **mines' production** ("Updraft" line of the production breakdown);
   - your buildings' **construction speed**;
   - your **research speed**.
6. It affects neither the Planetary Base's income, nor ship and defense build times, nor demolitions.
7. It does not count against the talent ceilings: it is added after them, and never takes their room.
8. It stops at the reference, and the reference rises with the universe: it helps you join the others, not overtake them.

## Worked example

A universe with a maximum bonus of 100%, reference of **200,000 points**. You have **50,000**:
- Bonus: 100% × (1 − 50,000 / 200,000) = **+75%**.
- A Mineral Excavator 13, producing 1,346 metal per hour, produces 1,009 more, with no other bonus.
- A building that would take 4,204 seconds takes 4,204 / 1.75 = **2,403 seconds**.
- At 150,000 points, the bonus drops to **+25%**; at 200,000, it stops.

## Common pitfalls

- **The bonus drops as you progress**: that is the point, it measures the gap left.
- **One day behind**: today's rate is the one computed overnight, so today's gains only count tomorrow.
- **Off by default**: if it does not show in your production breakdown, the universe has not turned it on.

## Related pages

- [Resources](/en/economy/resources)
- [Economy formulas](/en/economy/formulas)
- [Build queues](/en/economy/build-queue)
