<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/unit-film.md. Edit the source, then run tools/sync.py. -->

# Filming units in a running battle (proof for the owner)

1. Film: `[Test] UnitFilm=<unit id>=<model>|...` with `UnitFilmFoes`, `SpawnUnits`, `UnitPositions`, `BuyUpgrade` (dow4-factions main):
   upgrade, walk and fight per unit, 20-24 pictures a second in real time. Ready calls: `scripts/unit_film.sh <id>:<repo dir>:<model>...`
   (walk and fight, one run per unit, `FOES=` for the enemies) and `~/.cache/dow4-build/stl/run2/film.sh <run>` (upgrades). Start them in the
   background: they queue behind other sessions' matches (often 10-30 min; never disturb those).
   Do not stage a fight with plain `SpawnUnits` + `EnemyUnits`: the skirmish AI walks the unit off before the enemy stands there, while
   `UnitFilm` takes the AI off the slot and gives the orders itself.
2. The run installs the DLL and pack tables when its turn comes, not when it is queued: finish the build first, and check for compile
   errors before queuing, or the old build is filmed.
3. Read `factions.log`: states per scene (`Idle`/`Move`/`Melee`), `close combat ... STRIKE`, `SWAP`, `unit panel`; and Player.log for
   `SimulationException`.
4. Look at frames and at the game's own screen (`uf_hud_*.png`) enlarged: a card "served" in a log is not proof of what the panel shows.
5. Cut: `~/.cache/dow4-build/stl/cut2.py <run folder> <out.mp4>` (real time stamps, captions, waits sped up and labelled). Say in the
   caption or report when a scene comes from another take. Delete the raw `uf_*.rgbz` afterwards (several GB a run).

- Quick look: `scripts/film_strips.py <run dir>` makes a contact sheet and a small video per film; `--at <s>` shows the seconds around a death
  (`died at N s` in `factions.log`).
- Filming a death: a copy of the pack (`pack/` copied, `out` linked) with a tiny `hp` for the unit in `units.json` (0.006 for a primarch), and
  squads of shooting Orks (`unit_ork_shootaboy_shoota_default`) as `FOES`: melee squads lose to him, and a Deff Dread kills him but stands on
  the body. A leader who still wins gets eight squads with one Deff Dread among them. A scene lasts 16 s, and 7 s more after a death.
- That `hp` goes on the unit's own entry in `units` (`"id": "unit_wea_angron", "hp": ...`): a `stats` rule named after the donor does not reach a
  primarch. Check `md_<unit> hp 17500->N` in `factions.log`. Three Shoota squads take only about 35 points in 16 s, so use 0.001 (about 17 health) or less on the FIRST take:
  with 0.01 two commanders outlived the scene. No `died at` / `downed hero` line in `factions.log` = the take proves nothing about the fall.
- `sandbox busy for 7200 s` in `<run>.film.log` = the run never started, while the summary line still counts frames of an OLD run in the same folder.
  Move the old folder away before queuing, and check the time stamps in `factions.log`.
- After a death the unit's own model goes back to the pool far away: a camera that follows it swings off. Aim at the fallen body's object.
- A unit that is one vehicle (the primarchs) is not listed under its unit id: `UnitFilm` finds it by the model drawn for it. "no such unit,
  left out" with the unit on screen means that lookup failed.
- Flat blue or red shapes on units standing in the open are the film camera's doing: the game's outline counts scenery that this camera hides.
  Check a normal screenshot (game camera) before looking for a model fault, and cut around those seconds.
- A flash or effect nobody can place: `[Test] EffectWatch=22` names every particle effect that starts within that many metres of the filmed
  unit, with time and scene path. Find the owner before calling it a left-over of the donor: bright green-white bursts at the usual film spot
  (104;-300) are the Kustom Mega-Kannon of the Ork base beside it.
- One take is a sample: the same unit struck all through one fight and hardly at all in the next. Read the log's actions before judging.
- The simulation has its own thread. Reading or ordering through `KingArt.BattleLib.Battle.*` from the display thread can stop the match
  with "An unexpected error has occurred" (`Collection was modified` in `CombatSystem.GetMaxHealth`). Queue the work and run it in a prefix
  of `Battle.ComputeTick`. `BuyUpgrade` itself still reads health from the display thread every 5 s: test use only.
- When units vanish all at once look at the AutoPlay screenshot and Player.log for that dialog before blaming the rules.
- Encode off the display thread: copy the pixels, compress in plain .NET threads.
- Before a plugin push: one full AI match of the changed pack and one of another pack. The AI may never build the unit you changed, so
  film that one as well, from the unpacked zip.

## Group picture: commander, unit and building together

`scripts/groupshots.sh <id>:<repo>:<leader model>:<unit id>:<unit model>:<building id>:<building model>` (about 4.5 min a pack; `OVERRIDE=1` for the
better local models). Plugin side: `[Test] GroupShot`, `GroupShotHeading`, `GroupShotDistance`, `GroupShotPitch`, `UnitAngle`, `StructAngle`
(`plugin/GroupShot.cs`; if main lacks it, look for it uncommitted in the checkout).

1. Try one pack, put its views on one contact sheet and look, then queue the rest: place and angles carry over to every pack.
2. Pick the view where all three face the camera and no lamp post, statue or Ork stands in front. `NOT DRAWN` in the log = a model is missing.
3. Take the packs whose commander is final first; one that is still being built waits for his new model.

- `Game.SpawnUnit` and `SpawnStructure` take their angle in RADIANS: degrees passed raw give facings that look random.
- Stay in slot 1's half of the map, since elsewhere is fogged and dark, but 60 m or more from its base: the Orks there walk into the picture.
- Build and run in separate steps, the run only after `0 Error(s)`: a failed build leaves the old DLL in place, and the run then films the old
  code without any warning.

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
