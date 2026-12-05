---
wiki_id: 187
locale: "en"
path: "combat/garrisons-and-operations"
url: "https://wiki.dynastynova.com/en/combat/garrisons-and-operations"
title: "Garrisons and grouped operations"
description: "Defend an ally with a garrison, attack together with a grouped operation."
tags: ["combat"]
published: false
updated: "2026-12-05T17:10:17.113Z"
created: "2026-12-05T17:10:15.365Z"
---

# Garrisons and grouped operations

> **In short**: a **garrison** is a fleet you send to stand guard at a member of your alliance: it fights beside them if their planet or moon is attacked. A **grouped operation** gathers several players of the alliance into one attack, which strikes at once. Either way there is only one battle, and everyone fights in it with their own research and talents.
{.is-info}

> **Universe setting**: garrisons, calls for help and grouped operations open universe by universe, together. Every universe that existed on November 9, 2026 has them open; a universe created afterwards starts closed.
> Default: **closed** · Redline: **open**
{.is-info}

## Rules

### Who can do it
1. You must be an alliance member past its settling-in period, and so must the host. Members of an alliance bound by an **alliance pact** in force for **24 hours** can also stand guard and join an operation.
2. The **alliance station** opens access: tier 1 for garrisons and calls for help, tier 2 for grouped operations. The host's station counts for a garrison, the operation leader's for an operation: an ally joins even if their own station is not at tier 2.
3. You cannot stand guard at a player under newcomer protection, unless you are protected yourself.

### The garrison (Garrison mission)
4. The garrison flies to one of the host's planets or moons for a **watch** chosen at departure: **1, 2, 4, 8, 12 or 24 h**. When it ends, the fleet comes home on its own; its owner can recall it at any time, and the host can send it away.
5. **Watch hydrogen**, paid at departure along with the round trip:
$$H = \left\lceil \frac{h \times C}{10} \right\rceil$$
   - $h$: watch length in hours; $C$: total consumption of the fleet's ships (see [Ship list](/en/fleet/ships)).
   - The Thrifty watch alliance talent takes off 25% per level. Recalled or sent away, the garrison gets back the share of the hours not stood.
6. **Places**: a planet or moon takes in $1 + \lfloor L / 2 \rfloor$ garrisons, plus those of the Extended garrisons alliance talent, **8 at most**. One place is one player: their fleets at the same host count once.
   - $L$: Logistics Center level of the hosting planet or moon.
7. The host chooses, body by body, whom to take in: **Open** (their alliance and its allies, the default), **Alliance only**, **On call** (only during a call for help) or **Closed**.
8. A garrison flies home at once if either player leaves the alliance, if the alliance is dissolved, if the pact ends, or if the host abandons the planet or goes on vacation.

### In battle
9. On every attack on the guarded body, the host, its defenses and every garrison on watch at the moment of impact fight together, in **one battle** (see [How combat works](/en/combat/how-combat-works), rules 20 to 22). Fleets in formation on an operation's rally planet defend it the same way. A moon destruction faces them too.
10. Each garrison fights with **its owner's** research, doctrines and talents.
11. A garrison's destroyed ships leave debris in the host's field. The **host's** [Repair Station](/en/economy/repair-station) salvages the same share of them as of its own, and hands them straight back to the garrison. The host's **Common rampart** alliance talent adds **10 points** to that share for an ally's garrison.
12. Plunder only takes from the attacked planet's stock: a garrison only loses its destroyed ships.
13. Each garrison owner gets the [battle report](/en/combat/battle-report) from the defender's side.

### Calling for help
14. Facing an incoming hostile fleet, the player can **call for help**: the call shows in the alliance channel and in every member's bell. It shows the attacker, never the number of ships. With no attack under way, **Ask for a watch** opens a **2-hour** call.
15. One open call per planet or moon, and **at most 3 calls per member over a rolling 24 hours**. A withdrawn call still counts.

### The grouped operation
16. Any member can open an operation and become its **operation leader**, with their docked ships: they set the target (planet or moon), the rally point (one of their planets), the departure time and who may join.
17. **Gathering**: participants send their fleet to the rally point (Grouped operation mission), between **30 minutes and 12 hours** before departure. A garrison or ships already there fall into formation without flying. The hydrogen for the assault and the way home is set aside in advance, counted at full speed; the surplus is handed back at departure.
18. **Departure**: at least **2 participants** must be in formation. Before departure, a participant can withdraw, the leader can send them away or cancel everything; afterwards, only the leader can recall the operation. If the leader leaves the alliance, the operation is cancelled. Newcomer protection is checked for every participant, when opening, when joining and at departure.
19. The whole formation flies **as one flight**, lasting as long as the formation's longest trip, and strikes at once. Each fleet keeps its owner's speed bonuses, plus the leader's alliance Interstellar command.
20. **Rendezvous on the target** mode: each player leaves from home, in **2 waves at most**, and the whole group strikes at the same second. The first wave must leave within the set delay; a faster wave is slowed down; a slower wave can push the impact back by at most **30%** of the flight left. The leader recalls the whole group.
21. **Places**: **3 players** including the leader, then 4, 6, 8 or 10 with the Offensive coordination alliance talent.
22. Each participant fights with their own research and talents. The [loot](/en/combat/plunder), taken only on a victory, is shared by the value of the ships brought (plunder rules 11 to 14), then everyone flies straight home.
23. **Attack limit**: against a player, an operation counts as **2 attacks** on a budget of each alliance involved, equal to the universe's [attack limit](/en/players/attack-limit) (doubled when the two alliances are at war). That budget does not touch members' solo attacks. An alliance launches at most **2 operations per 24 hours** against the same target; against the AI, only that limit applies.

### Alliance doctrine talents
24. The **host's**: Extended garrisons, **+1 place** per level (2 levels); Common rampart, **+10 points** of salvage for garrisons.
25. The **garrison owner's**: Thrifty watch, **25%** less watch hydrogen per level (2 levels); Alert network, **+10%** speed per level for a fleet answering a call for help (2 levels).
26. The **operation's**: Offensive coordination, 4, 6, 8 then 10 participants (4 levels); Rapid mobilisation, shortest gathering cut by **10 minutes** per level (2 levels); Interstellar command, **+10%** speed on the assault flight.

## Worked example

**Garrison places**
- Planet with no Logistics Center: 1 + 0 = **1** place.
- Logistics Center level 4: 1 + 2 = **3** places; with Extended garrisons level 2: **5**.
- Logistics Center level 10: **6** places. From level 14, the building alone reaches the cap of **8**.

**Watch hydrogen**: 20 Battleships (consumption 500 each, so 10,000) for 8 h.
- 8 × 10,000 / 10 = **8,000** hydrogen, on top of the flight.
- With Thrifty watch level 2 (−50%): **4,000**.
- With no talent, recalled after 3 hours on watch: 5 of the 8 hours not stood, **5,000** given back.

**Attack limit** (default universe, 6 attacks per 24 hours)
- An operation uses 2 of the alliance's budget: 4 would remain, but the alliance can only launch **one more operation** against that player within 24 hours.
- At war, the budget rises to 12; the cap of 2 operations per 24 hours does not change.

## Common pitfalls

- **A garrison does not stop the host from being plundered**: if the defending side loses, the host's stock is plundered as usual.
- **Arriving after the impact is useless**: only garrisons already on watch when the attack lands fight, and a watch ending before the impact does not count.
- **A withdrawn call still counts** among the 3 calls per 24 hours.
- **Nobody leaves alone**: an operation without 2 participants in formation does not take off.

## Related pages

- [How combat works](/en/combat/how-combat-works)
- [Reading a battle report](/en/combat/battle-report)
- [Plunder](/en/combat/plunder)
- [Attack limit](/en/players/attack-limit)
- [Repair Station](/en/economy/repair-station)
