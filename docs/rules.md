# Ashvale: Final Rules

**Scenario:** The Long Winter.  
**Version:** 0.1, first playtest.  
**Format:** 2–4 players, one evening, local game; SSH and long mode later.

This is the public English version of the rules. It fixes the base game. Where a design choice remains, section 20 lists it with a recommendation. The numbers are starting values and should be tuned after the first playtests.

The Russian working draft lives in `docs/local/rules.md` and is not published.

---

## 1. Overview

- Players control houses in a valley facing a long winter.
- The map, houses, goals, and most events are generated from a seed.
- Only the rules, the opening, and the ending conditions are fixed.
- The core is deterministic: seed + orders + choices produce the same result.
- The game is not about destroying everyone. It is about who survives, and at what cost.

## 2. Time

- **One turn is 12 hours.**
- Turns alternate: **day → night → day → night**.
- The base game is **9 days, 18 turns**. That is 2–3 hours for 2–4 players.
- A longer multi-session mode comes later. It adds days, not more orders per turn.

Day and night are different phases, not two identical turns.

### Day

- Production.
- Two orders (command points, CP).
- Construction, recruitment, diplomacy.
- Movement, capture, combat, work.
- The main event of the day.

### Night

- No production.
- One night order per house.
- Food and fuel upkeep.
- Cold check.
- Night events, raids, recovery.
- Finale check.

If a player gives no order, squads stay in place and garrison, and the house does nothing. Forgetting an order should not punish the player.

## 3. Houses and Players

- Each player controls one house.
- There are exactly as many houses as players: 2–4.
- House archetypes: **Terraces, Forge, Pass Watch, Archive**.
- Players choose archetypes at setup. With 2 players, choose 2 of 4; with 3, choose 3; with 4, use all.

| House | Strength | Weakness |
|---|---|---|
| Terraces | food, population | fuel, army |
| Forge | fuel, goods | food |
| Pass Watch | mobility, initiative, tolls | food, production |
| Archive | influence, healing, knowledge | army |

Archetype starting bonuses are in section 13. They are deliberately small: an archetype is a lean, not a verdict.

## 4. Map

### Size

The map is hexagonal.

- 2 players — 13 hexes;
- 3 players — 16 hexes;
- 4 players — 19 hexes.

Formula: `7 + 3 × N`, where N is the number of players. There are exactly N houses, with no neutral dummy houses.

### Starting holdings

Each house starts with:

- its home hex;
- one adjacent hex chosen by the player;
- 4 population;
- 3 named units;
- 5 food, 4 fuel, 2 goods;
- Influence 3;
- no buildings.

The starting adjacent hex is chosen from the home's neighbors. If you want a more uniform start, it can be assigned by archetype; that is a balance question, not a rule.

### Terrain

| Hex | Production | Special |
|---|---|---|
| Lowland | 2 food | — |
| Forest | 2 fuel | — |
| Ridge | 1 goods | +1 defense, movement 2 |
| Marsh | 1 food | movement 2 |
| Hot Spring | 1 fuel | heats; field squads do not freeze here |
| Pass | 1 goods | fast route, +1 defense |
| Ruins | 1 goods | hidden tag, event |
| Mine | 2 goods | — |
| Granary | 3 food | — |
| Tower | 1 goods | vision, +1 initiative |

Home hex: **2 food, 1 fuel, +2 defense, one building slot.**

### Hidden tags

Special sites have hidden tags. They remain secret until the site is explored:

`signal`, `buried_cache`, `mass_grave`, `old_road`, `shrine`, `wreck`, `frozen_lake`, `deserter_camp`, `plague_pit`, `cult`, `hot_spring`, `mine`.

A tag is not decoration. It is a hook for the event director. No tag, no event.

### Generation invariants

- The graph is connected.
- Houses are at least 3 hexes apart.
- Each house has at least 2 neighbors and two resource types within distance 2.
- The map has at least one Hot Spring and one Pass.
- There are at least 4 hidden tags.
- No house gets more than 40% of the special sites.
- Starting food covers 15–30% of consumption, no more.

### Control

- An empty hex is captured by a squad with the **Capture** order.
- A hex with an enemy must be cleared first.
- A controlled hex produces at the start of the next day.
- If an enemy squad is on the hex, it does not produce.
- A captured home hex is a captured house; see section 12.

## 5. Population, Units, Squads

### Population

**Population** is the abstract body of residents: they eat, work the hexes, grow, and die. They are not tracked by name.

- Start: 4.
- Maximum: 8.
- Growth: at the end of the day, if food was sufficient and at least 2 food remains in storage, spend 2 food and gain +1 population.
- Loss: food or fuel shortage, cold, events.

### Units

A **unit** is a named resident who can do dangerous work. Units are not all of the population; they are its notable part. They are not counted in the population number and do not replace it.

- Start: 3 units per house.
- Maximum: 6.
- Recruitment: 1 population + 2 food + 2 goods, only at the home hex, costs 1 CP.
- New unit: Condition 2, Morale 2, Skill 1, role of your choice, random trait.

Each unit has:

- **Condition 0–3.** Health, fatigue, cold, and wounds in one track.
- **Morale 0–3.** Fear, despair, willingness to take risks.
- **Skill 0–3.** How good the unit is at its role.
- **Role:** Worker, Guard, Scout.
- **Trait.** One positive or negative feature.

### Condition

- **3** — fine.
- **2** — tired, no penalty.
- **1** — wounded or frozen: −1 to combat and work.
- **0** — down: cannot act, cannot be in a squad.

Recovery happens only at the home hex through the **Rest** or **Heat** night order: +1 Condition to all units at home, up to 3. A unit at 0 returns after a night of recovery.

### Morale

- **3** — confident: +1 to combat.
- **2** — normal.
- **1** — shaken: −1 to combat and work.
- **0** — broken: refuses risky orders (Capture, Raid), but can defend and work.

Morale recovers through **Rest**, events, victories, and good conditions.

### Skill and roles

- **Worker** — +1 to work, repair, and foraging. Only a squad with a Worker can build or repair.
- **Guard** — +1 to defense.
- **Scout** — +1 to movement and vision; reveals hidden tags.

Skill does not grow by itself in the MVP. Experience and training come later, otherwise veterans quickly break the balance.

### Traits

One trait per unit. Examples:

- **Cold-blooded** — ignores the first night of frostbite.
- **Afraid of the dark** — −1 to combat at night.
- **Stubborn** — +1 Morale when defending home, −1 when retreating.
- **Keen** — reveals tags within radius 1.
- **Limping** — −1 to movement.
- **Merciful** — +1 Influence when helping others.

Traits should give character and a small modifier, not five more stats.

## 6. Squads

A **squad** is 1–3 units and the only recipient of orders. Players do not order individual units.

- Form and disband a squad only at the home hex, for free.
- Units in a squad must be on the same hex.
- The squad leader is the unit with the highest Skill or the one chosen by the player.
- Squad speed is that of the slowest unit: usually 1; a lone Scout is 2.
- Squad attack and defense are the sum of its units' values.
- Squad work is the sum of Skills and role bonuses.
- The first wound goes to the leader. If the leader is down, the next highest Skill takes it.
- A house can have at most 3 squads.

### Damage and being downed

- Each wound reduces **Condition** by 1.
- At 0, the unit is down and cannot act.
- If the whole squad is beaten and cannot retreat, the units are captured.
- Permanent death happens only through an event, execution, or a direct player choice. In ordinary combat, units are downed, not killed.

This is deliberate: in one evening, a player should survive a loss, not lose the whole game to one roll.

## 7. Orders

### Day: 2 CP

**Squad orders — 1 CP each:**

- **Capture** — move up to speed, fight defenders, occupy the hex.
- **Patrol** — move up to speed, control and observe, without capturing an enemy hex.
- **Work** — on the current hex: build, repair, or forage.
- **Raid** — attack an adjacent enemy hex without capturing it; steal resources, damage a building, −1 Influence.
- **Garrison/Rest** — default, 0 CP. The squad stays in place and defends.

**House actions — 1 CP each:**

- **Recruit** — a new unit.
- **Diplomacy** — propose a pact, gift resources, send aid.
- **Special** — search ruins, perform a ritual, heal, or take an event action.

An event choice is free but is part of the day's order packet. If the player does not specify it, the default choice applies.

### Night: 1 order

- **Heat** — spend 2 fuel; the house counts as heated, all units at home gain +1 Condition, and one cold consequence of the night is canceled.
- **Watch** — +2 to home defense, detects hidden approaches and raids; units do not recover.
- **Rest** — all units at home gain +1 Condition and +1 Morale; home defense −1.
- **Shadow** — one field squad may move or raid at night; other field squads lose 1 Condition; home defense −1.

The night order is chosen after the day, when its results are visible.

## 8. Economy

### Resources

- **Food** — population, units, growth.
- **Fuel** — heating, field operations, construction.
- **Goods** — construction, recruitment, repairs.
- **Influence 0–5** — reputation, not a resource. It is not spent, but it affects events and the final score.

Start: 5 food, 4 fuel, 2 goods, Influence 3.

### Production

At the start of the day, each controlled hex produces its resource. The home hex produces 2 food and 1 fuel. If an enemy squad is on the hex, it does not produce.

Cold: at effective cold 4+, each house loses 1 food per day (not below 0).

Storage:

- food — 10;
- fuel — 8;
- goods — 8.

Granary: +5 food cap. Hearth: +4 fuel cap. Excess is lost.

### Upkeep

At night, a house pays:

- **Food:** `ceil(population / 2) + ceil(units / 2)`.
- **Fuel:** `1 + 1 if effective cold >= 4 + 1 if >= 7`.

Hearth reduces fuel use by 1 (minimum 1). A Hot Spring next to the home counts as heating.

If food is short: each missing point costs 1 population; if there is no population, it costs 1 Condition from a unit.  
If fuel is short: the same.  
If population reaches 0, the house does not disappear: its units keep playing, but growth stops.

### Growth and recruitment

- Growth: at the end of the day, if food is not in deficit and at least 2 food remains, spend 2 food, +1 population (maximum 8).
- Recruitment: 1 population + 2 food + 2 goods. The unit appears at the home hex with Condition 2, Morale 2, Skill 1.

### Influence

- Start 3, maximum 5.
- +1 for a gift or aid (at most once per day).
- −2 for breaking a pact.
- −1 for raiding.
- Some events require Influence 3+.
- Influence is not spent: it is reputation, not currency.

## 9. Construction

A squad with a Worker builds on its hex with the **Work** order. The house pays the resource cost. One building per hex.

| Building | Cost | Effect |
|---|---|---|
| Hearth | 2 goods + 1 fuel | −1 fuel use, the house is heated |
| Granary | 2 goods | +5 food cap, +1 food per day |
| Palisade | 3 goods | +2 defense on the hex |
| Forge | 3 goods + 1 fuel | +1 goods per day |

Repairing a damaged building costs 1 goods and a **Work** order. A damaged building gives no effect, but the hex still produces.

## 10. Movement, Combat, Raiding

### Initiative

Houses act in initiative order. Base 0; Pass Watch +1; a controlled Tower +1. Ties by `fraction_id`. Orders are still simultaneous: players do not see each other's orders before resolution.

### Combat

A unit's combat value:

`1 + Skill + Morale bonus − Condition penalty + role bonus`

- Morale 3: +1; Morale 2: 0; Morale 1: −1; Morale 0: −2 and refuses risky orders.
- Condition 3–2: 0; Condition 1: −1; Condition 0: cannot act.
- Guard: +1 defense.
- Scout: +1 movement and vision.
- Worker: +1 work.

Squad attack is the sum of combat values. Defense is the sum plus fortifications:

- Palisade +2;
- home hex +2;
- Ridge +1;
- Pass +1.

Comparison:

- Attack greater than defense: the defender takes 1 wound; at a difference of 3+, 2 wounds.
- Attack less than or equal to defense: the attacker takes 1 wound and retreats; at a difference of −3 or less, 2 wounds.
- The winner at a difference of 0–1 also takes 1 wound.
- If all defenders are down, the attacker occupies the hex.
- If the attacker cannot retreat, the squad is captured.

Wounds go to the leader, then the next highest Skill.

### Raiding

A squad attacks an adjacent enemy hex. On success:

- steal 2 resources (food/fuel/goods);
- damage one building;
- gain −1 Influence;
- do not occupy the hex.

### Field and night

A field squad at night:

- at effective cold 5+, loses 1 Condition (except on a Hot Spring);
- at cold 7+, loses 2 Condition;
- **Shadow** allows it to act, but does not cancel the cold.

Winter therefore favors returning home instead of keeping an army in the field around the clock.

## 11. Diplomacy

### Treaties

For the MVP there are two treaties:

- **Truce** — neither side may attack the other for 2 days.
- **Trade Pact** — each participant gains +1 goods per day.

A proposal is a **Diplomacy** action (1 CP). The other side accepts or declines for free at the start of the next day. Treaties are public.

Breaking a pact: −2 Influence, all treaties with the breaker are void, flag `oathbreaker`, and betrayal events become more likely.

### Gifts and aid

- Gift 1–2 resources: +1 Influence (at most once per day).
- Send food or fuel during a crisis: +1 Influence.
- Refusing aid does not by itself reduce Influence; consequences come through events and flags.

### Relations

The MVP has no separate numeric trust track. Relations are expressed through:

- treaties;
- Influence;
- flags (`oathbreaker`, `turned_away_refugees`, `shared_hearth`);
- events and rumors.

This is deliberate: fewer numbers, more causes.

## 12. Home, Captivity, Exile

- Capturing the home hex is capturing the house.
- The house loses its stockpiles and buildings.
- Population is considered scattered: population becomes 0.
- Units that were at home retreat to an adjacent free or friendly hex with Condition 1. If there is nowhere to retreat, they are captured.
- Field squads survive and become exiles.
- A house in exile produces nothing, but it can retake its home or receive another hex by pact.
- If a house has neither a home nor units, it is eliminated.

A player should not be knocked out mid-evening by one mistake. Exile is a hard but playable state.

## 13. Archetypes

The starting bonuses are small. The numbers are for the first playtest.

| House | Bonus | Penalty |
|---|---|---|
| Terraces | +1 population, +1 food on the home hex | −1 starting fuel |
| Forge | +1 fuel on the home hex, +1 starting goods | −1 starting food |
| Pass Watch | +1 initiative, +1 goods while controlling the Pass | −1 starting goods |
| Archive | +1 Influence, +1 healing (Rest heals two units instead of one) | −1 starting food |

"Archive heals two units" is an exception to the normal recovery rule. If that is too complex, replace it with +1 Influence and +1 choice in events.

## 14. Cold, Day, and Night

### Base

- Start: cold 2.
- At the end of each day except the first, cold +1.
- Events and weather may speed it up or slow it down.
- Base 10 is the finale.

### Effective cold

- Day: `base + weather`.
- Night: `base + 1 + weather`.
- Weather: −1, 0, or +1 for the day; the next day's forecast is a range.

### Thresholds

- **4+** — each house loses 1 food per day; field squads begin to freeze at night.
- **7+** — fuel use +1; a house without a Hearth loses 1 population overnight unless it spends 2 fuel.
- **9+** — each house spends 2 fuel or loses 1 population; field squads lose an additional Condition.
- **10** — finale.

### Heating

- Hearth: the house is always heated, fuel use −1.
- Adjacent Hot Spring: the house is heated.
- Night order **Heat**: 2 fuel, the house is heated, units gain +1 Condition, and one cold consequence is canceled.

### Thaws

Weather may give −1 for a day. That is a window for a march or construction, but the base does not fall. Winter does not retreat; it gives a pause.

## 15. Events

### Director

- 1 event per day; 20% of days are quiet.
- A template cooldown of 3–5 days.
- No more than 2 events from one family per game.
- Major threats are telegraphed a day ahead.
- The leader gets more challenges; the trailing player gets more opportunities.

### Weight formula

```
weight = base
       + cold * cold_factor
       + resource_pressure
       + relation_pressure
       + strategic_pressure
       - cooldown_penalty
       - repetition_penalty
       + drama_bonus
```

Weight is relative mass, not probability.

### Families

1. **Cold** — frost, fuel hunger, the long night, a thaw.
2. **Hunger** — crop failure, theft, riot, despair.
3. **Strangers** — refugees, exile, raid, alliance.
4. **Politics** — grievance, ultimatum, betrayal, reconciliation.
5. **Ruins** — rumor, expedition, discovery, consequences.
6. **Strangeness** — signal, answer, cult, mystery. Rare, around 10%.

### Reactions

- An event has 2–4 choices.
- There is always a "do nothing" option, but it has a cost.
- The target house chooses; global events resolve automatically.
- The MVP has no collective voting.
- The choice is part of the day's orders; no choice means the default.
- Consequences may be delayed through flags.

### Examples

**First Snow.** Condition: cold 4+, first day of winter. Choices: heat early (−2 fuel, warmth for 2 days), conserve (production −1), ignore (flag `frost_damage`).

**Refugees at the Pass.** Accept: −2 food, +1 population, +1 Influence, flag `refugees_accepted`. Refuse: −2 Influence, flag `turned_away_refugees`. Exploit: +1 food, −3 Influence, flag `exploited_refugees`.

**Signal.** Send an expedition: −2 fuel, risk, flag `signal_heard`. Record and stay silent: +1 Influence, no discovery. Destroy the tower: +1 Influence with neighbors, flag `signal_destroyed`.

**Shared Hearth.** Each house may contribute 1 fuel. If enough is contributed, everyone is heated and gains +1 Influence. If not, cold +1 and flag `failed_hearth`.

**Frozen Stranger.** Take in: −1 food, a chance of help or `spy`. Leave: −1 Influence, flag `left_stranger`. Search: +1 goods, −2 Influence, risk.

**Betrayal.** If a pact is broken, the victim chooses: confront (the pact breaks, casus belli), pretend not to notice (flag `secret_plot`), or buy peace (−2 Influence, flag `bought_peace`).

## 16. Secret Goals

Each player has one secret goal. Goals are not written for a specific map; they are bound to the generated world. Other players do not know your goal.

Examples:

1. Control a Hot Spring at the finale.
2. Stockpile 8 fuel.
3. Keep all starting units alive.
4. Have a pact with every other house at the finale.
5. Control 5 hexes.
6. Find and hold the Archive.
7. Build 3 buildings.
8. End with Influence 5.
9. Avenge a betrayal: capture the betrayer's home.
10. Accept refugees and keep +1 population.
11. Hold the Pass at the finale.
12. Have the largest population.

Selection rules:

- goals must not be mutually exclusive in a "everyone survives" / "everyone dies" way;
- goals may conflict over resources and sites;
- if a goal references a site that is not on the map, it is replaced;
- a goal must be achievable in 9 days.

### Triggering the finale with a goal

Some goals can be **revealed** when their condition is met. The player declares this at the end of a day. Then the **Last Frost** begins: 2 days (4 turns) remain, after which the finale is scored.

- A revealed goal is no longer secret.
- If several players reveal goals at the same time, the Last Frost starts once.
- After the Last Frost begins, no new goals can trigger the finale.
- Goals that are only checked at the finale ("keep all units alive") cannot trigger the Last Frost; they are simply scored at the end.

## 17. Finale and Scoring

### When the game ends

1. **Last Frost.** Base cold reaches 10.
2. **Goal.** A player reveals a completed goal; the finale follows 2 days later.
3. **Domination.** One house controls all home hexes.
4. **Host.** The host ends the game manually.
5. **Limit.** 9 days; if nothing else triggers, the finale comes after the night of day 9.

### Score

Three categories, 10 points each.

**Survival (0–10):**

- population: `min(5, population)`;
- food: `min(2, food // 3)`;
- fuel: `min(2, fuel // 3)`;
- +1 if no starting unit died or was captured.

**Legacy (0–10):**

- secret goal: 4 if completed;
- special sites controlled: 1 each, maximum 3;
- buildings: 1 each, maximum 3;
- minus 1 per scar (minimum 0).

**Oaths (0–10):**

- Influence: 0–5;
- active treaties: 1 each, maximum 2;
- +3 if you never broke a pact.

Scars: 1 for the capture of your home hex, 1 for an event with mass death. Scars do not heal.

The highest total wins. Ties: fewer scars, then more Influence, then a draw/shared victory.

### Chronicle

At the end, the game produces a text, not just a score table:

- 8–12 key events;
- names of houses, units, and places;
- choice and consequence;
- delayed flags that fired;
- epithets for houses: "The house that shared", "The house that closed its gates".

The chronicle may be incomplete and biased: rumors, false versions, and silence are part of the story.

## 18. Determinism

- One master seed.
- Separate streams: `map`, `events`, `combat` (if combat is deterministic, `combat` is only needed for rare events).
- No global `random`.
- All iterations use `sorted()`.
- The core has no time and no network.
- Tie-breaks by `fraction_id`, then `province_id`.
- The log records the seed, day, orders, event choices, and schema version.
- Any rule change that breaks replay raises the version.

## 19. MVP Boundaries

**Included:**

- 2–4 players, 9 days, 18 turns;
- 13–19 hex map;
- 4 archetypes;
- population, 3 resources, Influence;
- named units, squads, roles, Condition, Morale;
- construction, recruitment, movement, deterministic combat, raiding;
- 2 treaties;
- 6 event families, 12–18 templates, flags;
- secret goals, Last Frost, scoring, chronicle;
- deterministic replay and saving.

**Not included:**

- fog of war;
- collective voting;
- artifacts and relics;
- a second scenario;
- AI opponents;
- a web client;
- asynchronous mode;
- modding;
- multi-session long mode.

## 20. Decisions Left to You

These are the forks I did not close silently. Each has a recommendation.

### 1. What are units?

- **A. House elite (recommended).** 3–6 named people; population is separate. Easier for one evening, less card management.
- **B. All adult residents.** Every person is a unit. Deeper, but with 4 players that is 30+ cards and a lot of micro.

### 2. Who takes a wound in a squad?

- **A. The leader, then the next highest Skill (recommended).** Clear, creates stories, needs no extra UI.
- **B. A random unit.** Simpler, but the player may feel it is unfair.
- **C. An assigned "shield".** More tactical, but adds micromanagement.

### 3. Unit death

- **A. Wounds and captivity; death only through events (recommended).** A player does not lose the evening to one fight.
- **B. Permanent death at 0 Condition.** Harsher, but risks knocking a player out early.

### 4. Fog of war

- **A. None, only hidden tags (recommended for the MVP).** Simpler TUI, more focus on decisions.
- **B. Fog on adjacent hexes.** More atmospheric, but needs vision and more rules.

### 5. Treaties

- **A. Two: Truce and Trade (recommended for the MVP).**
- **B. Three: add Mutual Aid.** Deeper, but requires a reaction on another player's turn.

### 6. Goal finale

- **A. Last Frost for 2 days (recommended).** Gives the others a chance and reduces the feeling of being cheated.
- **B. Instant victory.** Faster, but can feel unfair.

### 7. Cold pacing

- **A. Start 2, +1 at the end of the day, weather ±1 (recommended).** 8–10 days, predictable for the first playtest.
- **B. Slower, 12–15 days.** More room, but a longer evening.
- **C. Faster, 6–7 days.** Harsher, but less time to develop.

### 8. Number of houses and map

- **A. N houses, `7 + 3N` hexes (recommended).** No neutral dummies; the map fits the table.
- **B. Always 4 houses and 19 hexes.** Simpler generator, but half the map is empty with two players.

### 9. Archetypes

- **A. Players choose (recommended).** More control and table conversation.
- **B. Random.** Faster, but may give an unfair start.

### 10. Night orders

- **A. Four: Heat, Watch, Rest, Shadow (recommended).** Night feels like a separate phase.
- **B. Three, without Shadow.** Simpler, but night is less interesting.
- **C. One generic "night mode".** Even simpler, but almost no decisions.

---

## 21. First Playtest Checklist

1. Is the pace too slow: do 18 turns fit in 2–3 hours, or does it drag?
2. Does night become a formality? If so, merge day and night into one turn.
3. Are squad leaders and the first wound too strong?
4. Is there enough food and fuel by days 5–7?
5. Do houses lose population to cold too quickly?
6. Does Pass Watch dominate because of initiative?
7. Is squad management boring by turn 10?
8. Is the Last Frost too easy or too hard to trigger?
9. Does exile break the pace of the game?
10. Is there too much text in events for a TUI?

If any of these fail, cut a mechanic instead of adding a new one.
