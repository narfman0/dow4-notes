# Shots, colours and effects of a pack's own

Plan, tables, budget, open points: `dow4-factions/docs/effects-plan.md`. Code: `plugin/Shots.cs`, `EffectColour.cs`, `Extras.cs`, `EffectTest.cs`; pack file `pack/effects.json`.
Look at git for whether the branch `effects-sample` (Eldar) is merged: it waits for the owner's yes to the film.

## How it works

- A gun's look comes from the `WeaponData` handed to `VisualPuppetWeaponFactory.CreateVisualWeapon`; its sound from `CombatSoundModule.TryGetWeaponData`. Hand both a copy that names another
  weapon's look. Never change the shared object: the stock faction and the simulation read it.
- Recolour through an asset id of its own that resolves to the same effect: the game then fills a separate pool, coloured once when made. Tinting a pooled effect in place colours the stock
  factions too.
- A hue painted into a texture does not change (bolter tracer, red core of the plasma hit). Take another effect.
- A figure's health is not in `ModelInstanceVfxController` for hidden donors (always 1). Ask `CombatSystem` on the simulation thread: member id first, then the damage model.
- Hidden abilities (`AbilityExecution.Hidden`: healing, repairs) also send start messages: leave them out, else half the army glows.

## Tools

- `tools/effect_sheet.py orders|sheets`: any looks and effects side by side in one run. `~#rrggbb` behind a name shows it recoloured.
- `tools/effect_cost.py orders|read`: one saved battle, loaded again with effects off, shots, on. Compare windows of the SAME launch in pairs; single windows differ by up to 5 ms.
- `tools/effect_film.py orders|make`: before and after from the game's own camera. Wait until `box_away.sh` has ended before `make`: the frames are copied last, and a half-copied set gives a short film.

## Traps

- `determinism.sh` runs at low quality, where the packs' effects are off by design, and without a picture setting the camera drifts into a map corner (edge scrolling). Give
  `PICTURE="1920x1080 medium"` and `look` orders in `GRANT`, else SAME proves nothing. Before believing SAME read the recording's `shots: N guns ..., sound asked N` and `effects: N started`.
- Write `health` and `fell` orders only in film runs: they are no commands, a replay lacks them.
- Stopping your own queued run with a pattern that also stands in your command line kills your shell: put the steps in a script file first.
