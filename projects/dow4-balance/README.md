<!-- Copy of ~/workspace/dow4-balance/README.md. Edit the source, then run tools/sync.py. -->

# Dawn of War IV: faction balance

How strong the modded factions of [dow4-factions](https://github.com/narfman0/dow4-factions) are against the stock four and
against each other, measured, and the tools that measure it.

## How strong each faction is

% stronger than the four stock factions for the same money, with the packs' numbers of 29 December 2026
(`tools/pack_table.py` makes this table):

| faction | simulator, 2,400 random armies | early | late | real fights | simulator, those same armies | real fights fought |
|---|---|---|---|---|---|---|
| Sisters of Battle | **+9** | +8 | +9 | +8 (±7) | +10 | 44 |
| Death Guard | **+8** | +11 | +4 | +6 (±9) | +6 | 39 |
| Chaos Space Marines (30 December) | **+4** | +5 | +4 | +10 (±8), old numbers | +12 | 41 |
| Emperor's Children (30 December) | **+3** | +3 | +2 | +4 (±8), old numbers | +2 | 44 |
| Inquisition (30 December) | **+3** | +5 | +1 | -7 (±6), old numbers | -10 | 96 |
| Adeptus Custodes | **+4** | +5 | +4 | +5 (±6) | +5 | 96 |
| Thousand Sons | **+4** | +4 | +4 | +4 (±10) | +3 | 34 |
| Tyranids (31 December, two units fewer) | **+3** | +1 | +4 | +16 (±9), old numbers | +17 | 40 |
| *Space Marines (stock)* | *+3* | *+3* | *+3* | *0, the yardstick* | | |
| Eldar (30 December) | **+3** | +2 | +4 | +9 (±8), old numbers | +7 | 45 |
| Chaos Daemons | **+3** | +4 | +1 | +3 (±10) | +4 | 38 |
| Tau Empire | **+2** | +4 | +1 | -3 (±8) | -4 | 46 |
| *Orks (stock)* | *+2* | *+2* | *+2* | *0, the yardstick* | | |
| World Eaters (30 December) | **+0** | +1 | -0 | +14 (±8), old numbers | +15 | 40 |
| *Adeptus Mechanicus (stock)* | *-0* | *-1* | *+0* | *0, the yardstick* | | |
| Dark Eldar | **-1** | -0 | -2 | -6 (±6) | -5 | 96 |
| Imperial Guard | **-2** | -2 | -2 | | | |
| *Necrons (stock)* | *-5* | *-4* | *-6* | *0, the yardstick* | | |

How to read it:

- **The bold column is the best estimate.** The real fights are few per faction, and which armies were drawn moved them by about
  5 points: fighting the *same* armies, the simulator lands within 2 points of the real result (all 13 inside the real fights' range).
- Compare with the stock rows, not with zero: the simulator puts the Space Marines at +3 and the Necrons, which it underrates, at -5.
  Differences under about 5 points mean nothing.
- So nothing is far off. Sisters and Death Guard are the ones to look at for being too strong, Dark Eldar for
  being too weak; in the real fights also World Eaters (too strong, with the old numbers:
  their prices went up on 30 December).
- "Same money" takes the stock four as level with each other (`data/rates.json`), because their economies differ.
- **31 December: ten packs sell one squad more** (their flamer squad), which the table above does not count. `battle.py pack <id> --n 1000`,
  before and after, ±1: Chaos +3 / +4, World Eaters 0 / +1, Death Guard +4 / +4, Thousand Sons +4 / +5, Emperor's Children +2 / +4,
  Eldar +4 / +6, Sisters +5 / +6, Inquisition +3 / +4, Custodes +3 / +3, Votann +1 / +3.
  How the prices were found: [flamer-squads.md](https://github.com/narfman0/dow4-factions/blob/main/docs/passes/flamer-squads.md).
- **31 December: seven packs sell a transport**, also not counted above. Same command, before / after, ±1: Chaos +4 / +4, World Eaters +1 / +2, Death Guard +4 / +4,
  Thousand Sons +5 / +5, Emperor's Children +4 / +4, Sisters +6 / +6, Tau +3 / +2. Only the hull as a fighter: what carrying squads is worth the simulator does not know.
  The hulls: [transports-plan.md](https://github.com/narfman0/dow4-factions/blob/main/docs/transports-plan.md#result-of-step-4-rhino-and-devilfish).
- Pack against pack is not measured yet. Early = headquarters and first production building, late = everything.

## How far to trust the simulator

`sim/` fights by the game's own combat rules, read out of its code; no number is tuned per unit or faction. Checked against 1,275
fights in the real game (`sim/battle.py check`):

- Right winner in 86 % of all fights, 83 % of those with a pack; 69 % of the close ones.
- Single fights are still off by 0.31 on average (margin: share of its worth an army keeps, minus the enemy's). The simulator's own luck
  explains 0.08 of that. How much luck the real game has is not known: no fight was fought twice there.
- Missing rules were found by looking at where it differed from these same fights, so they are not a fully independent test.
- Known to be off: Necrons too weak, Deffkoptas too strong, Skitarii Vanguard too weak.

## Computer players' build orders

`sim/economy.py` plays one computer player's economy second by second: income and its tax, upkeep, prices, build times, what each building sells and when, and the
build order itself, a stock faction's or a pack's (`pack/ai.json`, [dow4-factions docs/ai](https://github.com/narfman0/dow4-factions/blob/main/docs/ai/README.md)).
That gives the army a build order has at minute 3, 6, 10, 15 and 20. `tools/plan_fights.py` lets those armies fight against the ones the stock factions have
at the same level and minute.

    python3 tools/plan_fights.py --level hard --packs csm,tau     # own build order beside the old one (the donor's)
    python3 tools/plan_fights.py --levels                         # are the easier levels easier?
    python3 tools/economy_check.py runs.json                      # squads made by minute, logs beside simulator

Results of 31 December, all fifteen packs, 100 armies a side: `results/plans-{medium,hard,insane}.txt`, `results/plans-levels.txt`.

**How good is it?** `results/economy-check.txt` compares it with what stock computer players made in 233 matches (`data/ai_matches.json` keeps when a slot
holds its points):

- On "hard", on a map without income cut: the worth of all squads made is within 35 % of the logs from minute 6 on for Space Marines, Orks and Mechanicus; Necrons
  make only half of what they should after minute 15. That is one to three computer players per faction, so the logs' own spread is as large.
- Guard and Tau with their own build orders on "hard", one match without gifts (31 December, two slots each): the worth of the army standing at minute 10 is 81 and 80 in the
  log, 110 and 101 here; at minute 20 131 and 178 against 181 and 172. A builder on the way, or a dead one, is not in the simulator.
- On "insane" the logs come from maps that cut income: Space Marines and Orks up to 30 % too poor, Mechanicus 70 % too rich until minute 10 and right after,
  Necrons 40 % too poor from minute 15.
- On "medium" there are logs for Orks, Mechanicus and Necrons, none for Space Marines.
- Fitted to those logs, not derived: how fast squads die (4 to 12 % a minute, 15 to 33 % on insane), when points are taken, what refilling squads costs, the Necron income.

**What it cannot judge:** the map, points gained or lost because a build order is braver, retreats, turrets, commanders, abilities used on order, upgrades of single
squads, research, stratagems, attacks from two sides. The Necrons beat everybody in it (80 to 90 %), stock factions too, because their computer player has nearly
twice the army of the others by the game's own rating (seen in a match as well); so a pack's share "against all four" is about 10 points lower than against the other three.

`private/economy.json` comes from your own copy of the game (`tools/extract_economy.py`).

## What is here

- `data/fights/`: 1,275 squad fights fought in the real game (no AI, open ground, armies for a set budget). `stock1`/`stock2`: the
  stock factions against each other; `packs1`/`packs2`: the 13 packs against the stock factions. They check the simulator.
  `x`/`y`: factions, `wx`/`wy`: worth of the armies, `a`/`b`: [unit, health at the start, health at the end] per squad.
  The Custodes were re-priced on 29 December; the results hold the new prices, `packs1.plan.jsonl` still the old ones.
- `data/fights/packs/`: the packs' `pack.json` and `units.json` as they were in those fights; `check` always uses these.
- `data/rates.json`: how much budget each stock faction needs to be level with the Space Marines (their economies differ).
- `tools/avatar_calc.py`: an avatar (an `altars` unit of a pack) alone against armies of his price, mixed ones and ones that kill armour. `check` compares with
  real fights (56 against mixed, 56 against anti-armour armies on 2026-12-31: same winner in 79 to 88 %), `even` tries other numbers. Not counted: his button, the ground he leaves behind.
- `tools/arena_plan.py`: draws armies and makes a list of fights. `tools/arena_report.py`: exchange rates, matchup matrix, units.
  `tools/arena_selftest.py`: checks the statistics on made-up fights. `tools/balance_calc.py`: pack units against their donors on paper.
- `sim/battle.c`, `sim/battle.py`: the simulator; all 1,275 fights eight times over take 4 to 10 seconds.
- `sim/packs.py`: reads a pack's `units.json` the way the plugin does. Checked against the running game: health, damage, speed, squad
  sizes and prices of all 215 units the packs share with their donors come out the same.
- `tools/sim/`: the first simulator, tuned on real fights instead of built from the rules. Beaten, kept for comparison.

Fighting in the real game needs the arena mode of dow4-factions (`[Test] Arena=true`; README there, "The arena").

## Use

    python3 sim/battle.py pack tyr                   # how strong a pack is, now and as of its last commit; about five seconds
    python3 sim/battle.py check                      # against the real fights
    python3 tools/arena_plan.py private/unitcards.json plan.jsonl --pairs all --n 24 --rates data/rates.json
    python3 sim/battle.py run plan.jsonl out.jsonl   # fight that plan
    python3 sim/battle.py units                      # what the simulator made of every unit

**To balance a pack:** clone its repository next to this one, change numbers in its `pack/units.json`, run `battle.py pack <id>`. The game is
not needed. `$DOW4_PACKS` names another folder of packs. All combat keys of `units.json` count, `stealth`, `style` and `silent`
included; a pack that uses keys the simulator does not know is left out with a message. Not in the fights: squad leaders bought later (`leaders`)
and units an ability calls (`calls`).


Needs Linux, gcc with OpenMP, Python 3 with numpy, and the unit numbers.

### When a faction changes

1. **Numbers in `units.json`:** run `battle.py pack <id>` before committing the pack; it shows the last commit beside the change.
2. **A new pack:** the same; a repository beside this one, `../dow4-<name>/pack`, is found by itself.
3. **A pack is "left out", or a key is "not known":** the plugin can do something the simulator cannot yet. Add the key to `sim/packs.py`
   the way the plugin's `Units.cs` applies it, and to `add()` in `sim/battle.py` if it changes fighting. The same when the plugin
   changes how it applies a key.
4. **After any change to the simulator:** `battle.py check`, before and after.
5. **The table above:** put the `all`, `early` and `late` of the pack's `now` row in its simulator columns, here and in the README of
   dow4-factions, and mark its real fights as fought with the old numbers. `tools/pack_table.py` does not do this: it always uses
   the packs as they were in the real fights.
6. **After a game patch:** make the two files below again.

### Unit numbers

They belong to the game and are not in this repository. Two files in `private/` (ignored by git), both made from your own copy:

- `unitcards.json`: every stock unit with its price as the running game has it; written by the arena mode of dow4-factions.
- `sim_data.json`: weapons, projectiles, abilities and so on from the asset files; written by `tools/extract.py` (what it needs is at its top).

Both hold for one version of the game and need making again only after a patch.

## What is not here

The game's files, code and unit tables. Nothing here is made or endorsed by the game's makers.

A pack's own abilities (`units.json` `"abilities"`) count as far as they work unasked: members that come back, and areas that
strengthen their own side (damage dealt and damage taken only). Abilities somebody has to use are left out, like the stock ones.

Not measured: commanders, abilities used by hand, upgrades, map control, retreating and reinforcing. The economy only as far as the section on build orders says.
