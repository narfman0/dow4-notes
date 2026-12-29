<!-- Copy of ~/workspace/dow4-necromunda/docs/plan.md. Edit the source, then run tools/sync.py. -->

# Necromunda gang campaign for Dawn of War IV

Plan, 2026-12-27, second version. The source is public; no release yet.

Decided by the owner: one unit per fighter, permanent death, the real houses, one gang to start with, the enemy is the
same gang in other colours, everything runs on `ai`.

Evidence marks: **[seen]** ran in our sandbox, **[read]** seen in the game's code or data only, **[open]** unknown.

## 1. What a session looks like

1. Hive map: pick a district next to your turf. Each shows its owner, income and the kind of fight.
2. Crew screen: choose who goes, up to 10 fighters. Wounded ones sit out.
3. Fight: 8-12 minutes, no base building, only the fighters you brought.
4. Aftermath: who fell and what it cost them, experience, loot, turf changes hands.
5. Market: hire, buy gear, pay the medic. Rivals make their moves. Back to 1.

## 2. The gang

**Changed 2026-12-28: four original gangs** (`core/gangs.json`) take the place of the houses named below: The Lantern Marsh,
Kiln Nine, The Quiet Meridian and The Ninth Bell, with names, colours and backgrounds of our own. The rest of this section is
the older plan.

**House Orlock first.** The game ships ordinary humans with guns (guardsmen, veterans, a commander), and a steady gunline
is the house those bodies suit best. Escher and Van Saar follow, then Goliath, Cawdor and Delaque.

- **Look:** the game's own human models in gang colours. Yours and the rival crew differ by colour only.
- **Rival:** another Orlock crew, same fighter types, own names and roster.
- **Fighter types to start:** leader, champion, ganger, novice, each on a shipped model and weapon.
- **Not in the plan:** sculpting look-alikes of the official miniatures. Later houses differ by colours, weapons, numbers
  and play style on shipped models.
- **Rules:** our own numbers in one JSON file, tuned for this game. No tables or text from the rulebooks. The story,
  characters and districts are ours too.

## 3. Maps

Three hive worlds have content; a fourth, `TheMadmansLabyrinth`, is an empty stub [read]. All are installed on `ai`.

| Level | World | Shipped layouts to use as canvas (metres) |
|---|---|---|
| Underhive | `HiveCity_Slums` | `c04m02` 578 x 592, `c03m15` 712 x 634, `Skirmish_4P_01` 754 x 821 |
| Hive city | `HiveCity_Manufactorum` | `2P_01_reduced9` 345 x 345, `Wave_Defense_02` 345 x 344, `c02m13` 408 x 505, `2P_02` 503 x 390 |
| Spire | `HiveCity_HighStratum` | `c02m16` 521 x 665, `c03m12` 512 x 688, `mp_2p_01` 711 x 674 |

- These are army maps; a ten-fighter fight wants about 150-200 m. `ModifyPlayableArea` cuts a window [seen in a mission].
- Doors, bridges, ramps and barricades are per-zone variants chosen in config, so one canvas gives several battlefields.
- The simulation is one ground level: no stacked walkways to fight on.

First playable: one battlefield. Later eight: three Underhive, three hive city, two Spire. Fight types: turf war, ambush,
raid on a store, rescue, hold the line, heist, boss showdown.

## 4. Managing the gang

One fighter = one single-model unit with a name. At battle start the plugin makes a private copy of a unit per fighter
and sets health, damage, weapon and name from the roster. Copying and rescaling units then is what the faction plugin
does already [seen]; from human donors it is [open], and so is a one-man squad in cover, melee and the interface.

| Thing | Rule (first guess) |
|---|---|
| Experience | For taking part, takedowns and objectives. A level gives one stat step or one skill of two offered |
| Falling in a fight | Rolled afterwards: fine / out for 1-3 fights / lasting scar / captured / dead |
| Death | Permanent |
| Capture | A rescue fight appears, or pay the ransom |
| Money | Turf income, loot. Spent on hiring, gear, medic |
| Gear | One weapon, one armour, two extras per fighter |
| Rivals | Each keeps a simple roster and turf, and acts once per turn |

**Storage.** Our own ledger, one JSON file per campaign. The game's Crusade mode has unit slots, experience, recovery
countdowns, upgrade slots, areas and saves [read], so it gets one short test. If it takes a custom config, its map and
turns replace ours. If it resists, we lose only the test.

**Screens.** The developers' ImGui layer works in the retail game [seen, through their editor]: first crew screen there,
a proper one once the loop is fun.

## 5. Machines

Only `ai`. Tests run in its windowless sandbox, shared with the faction work, one run at a time. The owner plays the first
version on `ai` as well (Radeon 5600/5700 class card; expect low to medium settings, not measured).

### Testing without the graphics

Three layers, fastest first. Each question goes to the fastest layer that can answer it.

| Layer | Answers | Cost |
|---|---|---|
| **Rules** (`core/`, `tools/core.sh`): no game, no Unity | injuries, experience, money, hiring, who snowballs | 1,000 campaigns of 12 turns in 1.4 s |
| **Repeat fights in one running game** (not built) | weapons, health, cover, how long a fight lasts | one start, then only the fights |
| **Full start with pictures** (`tools/gangtest.sh`) | colours, names, screens, crashes | 95-110 s to the first shot, 155-172 s in all |

- The fight in the first layer is a stand-in: no map, cover, movement or weapon ranges. It judges the campaign, not a fight.
- The game's own combat cannot be taken out: it is compiled into the game, and one function (`Game.SetupBattle`) makes both
  the battle and its view [read]. The battle does run on its own thread, and the code has a `RestartScenario` [read], which
  is the way into the second layer [open].
- First finding of the rules layer: with the first-guess numbers one side holds every district after 12 turns in 99 % of the
  campaigns. Winning pays twice (money and a stronger crew), so the losing side needs something back.

## 6. Order of work

Times are the agent's own, for writing plus sandbox runs at 3-8 minutes each, without waiting for the sandbox or playing.

| Stage | Result | Gate | Time |
|---|---|---|---|
| **0. Four tests** | see below | each answered from a run | 1-1.5 h |
| **1. First playable** | Orlock against a recoloured rival crew, one map, three linked fights, crew screen, injuries, market | **you play it** | 1.5-2.5 h |
| **2. Maps and fights** | eight battlefields, seven fight types | each won and lost once by script | 2-3 h |
| **3. More houses** | Escher and Van Saar, then the rest | one accepted before the next | after stage 1 |
| **4. Whole campaign** | hive map, rivals, story, endings | full run by script, then by hand | 2-3 h |
| **5. Finish** | voices, films, balance, zip without game files | your word to publish | later |

Stage 0, riskiest first:

1. **One-man unit.** Ten single human units fight ten others in another colour: spawning, cover, fighting, dying.
2. **Round trip.** Read a roster, spawn those fighters with own names, health and weapons, write back who fell.
3. **Crusade.** Does a custom config show up, start, and accept our map?
4. **Small map.** A 180 m window: do camera, minimap and movement hold up?

If test 1 fails, a fighter becomes a leader with two followers; the rest stands.

## 7. Risks

- **The enemy brain.** The skirmish AI is built around bases. Gang fights need scripted groups and attack-move orders
  [seen]; good flanking and retreating is [open].
- **Pace.** Units die at army speed: fighters need more health and slower kills.
- **Colours.** That the shipped humans take the slot colour strongly enough to tell two crews apart is [open]; test 1 shows it.
- **Saving mid-fight** with copied units is untested. Saving between fights only is the safe first version.
- **Game updates** can break hooks. Single player only.

Packs live in `packs/<house>/`, never `pack/`: the faction tools install every `../dow4-*/pack/` into every test run.
