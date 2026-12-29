<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/unit-upgrades.md. Edit the source, then run tools/sync.py. -->

# Upgrades that turn one unit into another

- A donor variant behind an upgrade (`unit_ork_deffdread_melee` behind `upg_ork_deffdread_melee`) is a cheap place for a new
  unit: own model, card, name, text and `stats` rule, no build option needed.
- Registering an upgrade refills its simulation effects from the authoring objects, so ids rewritten before are donor ids
  again. The bought unit then is the DONOR's (stats, name) and only looks right, because the model mapping also matches donor
  ids. `Hive.RepairUpgrades` puts them back after registration (log: `after registration N upgrades named donor ids again`).
  Lesson: read rewritten data back AFTER registration, and never take the right model on screen as proof of the right unit.
- Price and time: units.json `"upgrades": { "<donor upgrade id prefix>": { "cost": 2.0, "time": 1.5 } }`. A unit's own `cost`
  does nothing for a unit that has no build option.
- Test: `[Test] BuyUpgrade=<unit id>:<upgrade id>:<unit id it becomes>` with `BuyAt`, together with `Showcase`. It buys through
  `Game.StartUpgrade`, as the player's button does; `NEW UNIT` in factions.log gives the id and the health. The replacement
  keeps the old unit's entity number, so compare unit ids, not numbers.
- Code: on `main` of dow4-factions (`Hive.RepairUpgrades`, `Units.PriceUpgrade`, `SpawnTest.Buy`). Before pushing from a worktree
  look at `git log origin/main..HEAD`: local `main` often carries another session's unpushed commit; rebase onto `origin/main`.
