<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/unit-film.md. Edit the source, then run tools/sync.py. -->

# Filming units in a running battle (proof for the owner)

1. Film: `[Test] UnitFilm=<unit id>=<model>|...` with `UnitFilmFoes`, `SpawnUnits`, `UnitPositions`, `BuyUpgrade` (dow4-factions main):
   upgrade, walk and fight per unit, 20-24 pictures a second in real time. Ready call: `~/.cache/dow4-build/stl/run2/film.sh <run>`; start
   it with `systemd-run --user` because it queues behind other sessions' matches (often 10-30 min; never disturb those).
2. The run installs the DLL and pack tables when its turn comes, not when it is queued: finish the build first, and check for compile
   errors before queuing, or the old build is filmed.
3. Read `factions.log`: states per scene (`Idle`/`Move`/`Melee`), `close combat ... STRIKE`, `SWAP`, `unit panel`; and Player.log for
   `SimulationException`.
4. Look at frames and at the game's own screen (`uf_hud_*.png`) enlarged: a card "served" in a log is not proof of what the panel shows.
5. Cut: `~/.cache/dow4-build/stl/cut2.py <run folder> <out.mp4>` (real time stamps, captions, waits sped up and labelled). Say in the
   caption or report when a scene comes from another take. Delete the raw `uf_*.rgbz` afterwards (several GB a run).

- A unit that is one vehicle (the primarchs) is not listed under its unit id: `UnitFilm` finds it by the model drawn for it. "no such unit,
  left out" with the unit on screen means that lookup failed.
- One take is a sample: the same unit struck all through one fight and hardly at all in the next. Read the log's actions before judging.
- The simulation has its own thread. Reading or ordering through `KingArt.BattleLib.Battle.*` from the display thread can stop the match
  with "An unexpected error has occurred" (`Collection was modified` in `CombatSystem.GetMaxHealth`). Queue the work and run it in a prefix
  of `Battle.ComputeTick`. `BuyUpgrade` itself still reads health from the display thread every 5 s: test use only.
- When units vanish all at once look at the AutoPlay screenshot and Player.log for that dialog before blaming the rules.
- Encode off the display thread: copy the pixels, compress in plain .NET threads.
- Before a plugin push: one full AI match of the changed pack and one of another pack. The AI may never build the unit you changed, so
  film that one as well, from the unpacked zip.

## How the overlay shows it (plugin code on main)

- Strikes: the Combat Director stages close combat, and neither the donor's layers nor its weapons' states show it.
  `CodiMoves.cs` reads the action it plays (postfix of `SyncPuppet.UpdateFrame`) and starts one `melee` clip per strike action.
  `Rotation`/`Idle`/`Path` actions are not strikes: a unit the director turns for 9 s stands in idle; that is the game's choice.
- Unit panel: the donor's picture there is a filmed 3D portrait (`UIPortraitData`), no picture key, and `CutOutImage` is never drawn. Clear
  `PortraitData` after `InfoCardViewModel.RefreshPortraitData` and put an `Image` beside the `RawImage` of
  `ContextMenuAnimatedPortraitBinding`. Pictures: `cards/cut/<model>.png` (`make_cards.py`), else the card.
- Sliding feet: measure the clip's planted-foot speed in Blender at game size (`~/.cache/dow4-build/stl/footspeed.py`) and write that as
  `moveSpeed`; do not guess. `run`/`runSpeed`/`maxRate` for fast units. Carnifex rig: 1.55 m/s only, so slow the unit in `units.json` and
  tell the owner, since that is a balance change.
- `glb2tyrm.py` loops a clip only when its name contains idle, move, run or walk: rename a charge clip before converting.
