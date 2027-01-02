<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/unit-upgrades.md. Edit the source, then run tools/sync.py. -->

# Upgrades that turn one unit into another

- A donor variant behind an upgrade (`unit_ork_deffdread_melee` behind `upg_ork_deffdread_melee`) is a cheap place for a new
  unit: own model, card, name, text and `stats` rule, no build option needed.
- Registering an upgrade refills its simulation effects from the authoring objects, so ids rewritten before are donor ids
  again. The bought unit then is the DONOR's (stats, name) and only looks right, because the model mapping also matches donor
  ids. `Hive.RepairUpgrades` puts them back after registration (log: `after registration N upgrades named donor ids again`).
  Lesson: read rewritten data back AFTER registration, and never take the right model on screen as proof of the right unit.
- An upgrade that swaps the whole squad (`asintercessor` -> `asintjumppack`) lands on a unit with its own `stats`, mapping, name, card and voice lines. Compare both rules:
  different multipliers can make the upgrade lower the squad's health. The owner dislikes a squad turning into somebody else under a plain equipment name (Berzerkers ->
  Raptors); the same figure with the new gear is the default, another unit only where the upgrade's name says so.
- Same figure with other gear: `"graft"` in `pack/sources.json` (`tools/pack_graft.py`, run by `pack_convert.sh`) makes it out of two converted models of the pack: parts off,
  parts and clips of the other on. A model that only lends gets `"lender": true`; its glb stays in `out/glb`, its `.tyrm` and cards leave `out/`, else the release zip ships them.
- An `extra` squad shares its donor's upgrades, so its leader turns into the donor's leader when he buys a weapon. `"bought"` in the `extra` entry gives it copies of its own.
  Worked example for both: `dow4-factions/docs/jump-packs.md`.
- Price and time: units.json `"upgrades": { "<donor upgrade id prefix>": { "cost": 2.0, "time": 1.5 } }`. A unit's own `cost`
  does nothing for a unit that has no build option.
- Test: `[Test] BuyUpgrade=<unit id>:<upgrade id>:<unit id it becomes>` with `BuyAt`, together with `Showcase`. It buys through
  `Game.StartUpgrade`, as the player's button does; `NEW UNIT` in factions.log gives the id and the health. The replacement
  keeps the old unit's entity number, so compare unit ids, not numbers.
- Upgrades that swap a MODEL inside a squad (big shoota, sergeant's weapon) carry a list of models they may take out, matched by id. Squads
  with own numbers are made of `md_<pack>_*` copies, so the list must name those copies, else the game greys the upgrade out with no log line.
  `plugin/Wargear.cs` does it; check with `tools/pack_check.py` section 8, test with `tools/wargear_test.sh`. An empty list means any model.
  Never copy a weapon that an ability names by id (sergeants' plasma pistol). `dow4-factions/docs/weapon-upgrades.md`.
- What vanishes is not always dead. A weapon upgrade makes a NEW entity (new number) and removes the old one: commanders and the Kastelan get a
  new vehicle in the same unit, dreadnoughts, tanks, walkers and some squads become another unit. All end in `UnitSystem.RemoveMember(entity,
  EntityRemovalType)`: `FatalDamage` = death, `Replace` / `Converted` = swapped. Ask that, never "the entity is gone". `Wargear.OnRemove` does.
- Which units have such upgrades, and whether a run left a body: `tools/swap_upgrades.py` (`--md`, `--log <factions.log>`); test with
  `tools/swap_test.sh`, the fault back with `[Test] SwapBodies=true`. A commander's weapon place is always taken, so an order needs
  `Game.ReplaceUpgrade`; `StartUpgrade` is sent and silently does nothing (test builds before `dbdda07`).
- Once a leader's weapon is in, the other one is refused for stock squads too: compare with a stock run before calling it a fault.
- Code: on `main` of dow4-factions (`Hive.RepairUpgrades`, `Units.PriceUpgrade`, `SpawnTest.Buy`). Before pushing from a worktree
  look at `git log origin/main..HEAD`: local `main` often carries another session's unpushed commit; rebase onto `origin/main`.
