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
| Tyranids | **+8** | +9 | +7 | +16 (±9) | +17 | 40 |
| Death Guard | **+8** | +11 | +4 | +6 (±9) | +6 | 39 |
| World Eaters | **+6** | +9 | +3 | +14 (±8) | +15 | 40 |
| Chaos Space Marines (30 December) | **+4** | +5 | +4 | +10 (±8), old numbers | +12 | 41 |
| Emperor's Children | **+5** | +7 | +4 | +4 (±8) | +2 | 44 |
| Eldar | **+5** | +5 | +5 | +9 (±8) | +7 | 45 |
| Adeptus Custodes | **+4** | +5 | +4 | +5 (±6) | +5 | 96 |
| Thousand Sons | **+4** | +4 | +4 | +4 (±10) | +3 | 34 |
| *Space Marines (stock)* | *+3* | *+3* | *+3* | *0, the yardstick* | | |
| Chaos Daemons | **+3** | +4 | +1 | +3 (±10) | +4 | 38 |
| Tau Empire | **+2** | +4 | +1 | -3 (±8) | -4 | 46 |
| *Orks (stock)* | *+2* | *+2* | *+2* | *0, the yardstick* | | |
| *Adeptus Mechanicus (stock)* | *-0* | *-1* | *+0* | *0, the yardstick* | | |
| Inquisition | **-1** | +1 | -2 | -7 (±6) | -10 | 96 |
| Dark Eldar | **-1** | -0 | -2 | -6 (±6) | -5 | 96 |
| Imperial Guard | **-2** | -2 | -2 | | | |
| *Necrons (stock)* | *-5* | *-4* | *-6* | *0, the yardstick* | | |

How to read it:

- **The bold column is the best estimate.** The real fights are few per faction, and which armies were drawn moved them by about
  5 points: fighting the *same* armies, the simulator lands within 2 points of the real result (all 13 inside the real fights' range).
- Compare with the stock rows, not with zero: the simulator puts the Space Marines at +3 and the Necrons, which it underrates, at -5.
  Differences under about 5 points mean nothing.
- So nothing is far off. Sisters, Tyranids and Death Guard are the ones to look at for being too strong, Dark Eldar and Inquisition for
  being too weak; in the real fights also World Eaters (too strong).
- "Same money" takes the stock four as level with each other (`data/rates.json`), because their economies differ.
- Pack against pack is not measured yet. Early = headquarters and first production building, late = everything.

## How far to trust the simulator

`sim/` fights by the game's own combat rules, read out of its code; no number is tuned per unit or faction. Checked against 1,275
fights in the real game (`sim/battle.py check`):

- Right winner in 86 % of all fights, 83 % of those with a pack; 69 % of the close ones.
- Single fights are still off by 0.31 on average (margin: share of its worth an army keeps, minus the enemy's). The simulator's own luck
  explains 0.08 of that. How much luck the real game has is not known: no fight was fought twice there.
- Missing rules were found by looking at where it differed from these same fights, so they are not a fully independent test.
- Known to be off: Necrons too weak, Deffkoptas too strong, Skitarii Vanguard too weak.

## What is here

- `data/fights/`: 1,275 squad fights fought in the real game (no AI, open ground, armies for a set budget). `stock1`/`stock2`: the
  stock factions against each other; `packs1`/`packs2`: the 13 packs against the stock factions. They check the simulator.
  `x`/`y`: factions, `wx`/`wy`: worth of the armies, `a`/`b`: [unit, health at the start, health at the end] per squad.
  The Custodes were re-priced on 29 December; the results hold the new prices, `packs1.plan.jsonl` still the old ones.
- `data/fights/packs/`: the packs' `pack.json` and `units.json` as they were in those fights; `check` always uses these.
- `data/rates.json`: how much budget each stock faction needs to be level with the Space Marines (their economies differ).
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

Not measured: commanders, abilities used by hand, upgrades, economy, map control, retreating and reinforcing.
