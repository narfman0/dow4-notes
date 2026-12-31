<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/weapon-effects.md. Edit the source, then run tools/sync.py. -->

# Shots, colours and effects of a pack's own

Plan, tables, budget, open points: `dow4-factions/docs/effects-plan.md`. Code: `plugin/Shots.cs`, `EffectColour.cs`, `Extras.cs`, `EffectTest.cs`; pack file `pack/effects.json`.
On `main` since 2026-12-31 for 0.7.0, Eldar only (approved by the owner); the other packs are a task of their own.

## How it works

- A gun's look comes from the `WeaponData` handed to `VisualPuppetWeaponFactory.CreateVisualWeapon`; its sound from `CombatSoundModule.TryGetWeaponData`. Hand both a copy that names another
  weapon's look. Never change the shared object: the stock faction and the simulation read it.
- Recolour through an asset id of its own that resolves to the same effect: the game then fills a separate pool, coloured once when made. Tinting a pooled effect in place colours the stock
  factions too.
- A hue painted into a texture does not change (bolter tracer, red core of the plasma hit). Take another effect.
- Another size (`hitSize`): scale start size, start speed and shape of every particle system once when the pool makes it. The object's own scale is reset by the game at every start.
- `damage` places count from the model's lowest point: the hull of a skimmer hangs 2 m above its ground, places counted from the ground sit under it.
- Black smoke on the dark maps only reads when it is dense: `Smoke_Damage_Building` at 0.2 to 0.45 of its size. Exhaust smoke made larger only gets thinner.
- A config switch read after the setting that depends on it does nothing: `OwnEffects = false` left glow and fire on. Prove a switch by the counters (`effects: N started`) of a run with it off.
- A figure's health is not in `ModelInstanceVfxController` for hidden donors (always 1). Ask `CombatSystem` on the simulation thread: member id first, then the damage model.
- Hidden abilities (`AbilityExecution.Hidden`: healing, repairs) also send start messages: leave them out, else half the army glows.

## Tools

- `tools/effect_sheet.py orders|sheets`: any looks and effects side by side in one run. `~#rrggbb` behind a name shows it recoloured.
- `tools/effect_cost.py orders|read`: one saved battle, loaded again with effects off, shots, on. Compare windows of the SAME launch in pairs; single windows differ by up to 5 ms.
- `tools/effect_film.py orders|make`: before and after from the game's own camera. Wait until `box_away.sh` has ended before `make`: the frames are copied last, and a half-copied set gives a short film.

- Trying effects on real models: a pack copy with `effects_<x>.json` tables and the orders `own table <x>`, `health <unit> <share>`, `shot`: a dozen variants in one launch of 3 min. Sizes side by side:
  `fx <id>~#rrggbb~x0.5`, filmed with `screen n name seconds`, because a burst is gone before a `shot` comes.

## Traps

- `determinism.sh` runs at low quality, where the packs' effects are off by design, and without a picture setting the camera drifts into a map corner (edge scrolling). Give
  `PICTURE="1920x1080 medium"` and `look` orders in `GRANT`, else SAME proves nothing. Before believing SAME read the recording's `shots: N guns ..., sound asked N` and `effects: N started`.
- `health` and `fell` are no commands, a replay lacks them. In `determinism.sh` put `health` into `GRANT`, sorted by tick, and leave out orders that wait (`move` of a squad in a fight held the script
  up for 1800 ticks): the health must be written at the SAME tick in recording and replay, else DIVERGED is the test's own fault. Compare `tick N (planned N)` in both logs.
- Stopping your own queued run with a pattern that also stands in your command line kills your shell: put the steps in a script file first.
