<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/unit-film.md. Edit the source, then run tools/sync.py. -->

# Filming units in a running battle (proof for the owner)

Weapon in the wrong hand, slow-motion blows, resizing a unit, a melee film: `melee-hands-and-blows.md`.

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
- Ordinary soldiers dying one by one: `Deaths=<slot>><unit>><foe>` with `DeathsHealth=1`, a pack copy with `hp` 0.05 and `SPEED=1` (four scenes, 100 s).
  The default `DeathsHealth` kills the soldiers at once in the gap before the second picture and only the leader is filmed falling; at speed 5 there are 2 pictures a second.
- A head over a hollow collar looks like shadow from the front: turn figures from print kits to both sides before calling them whole. Steel parts
  down in a collar render black in the game although Blender shows them grey: judge such a repair by a game picture, and take the armour's colour.
- That `hp` goes on the unit's own entry in `units` (`"id": "unit_wea_angron", "hp": ...`): a `stats` rule named after the donor does not reach a
  primarch. Check `md_<unit> hp 17500->N` in `factions.log`. Three Shoota squads take only about 35 points in 16 s, so use 0.001 (about 17 health) or less on the FIRST take:
  with 0.01 two commanders outlived the scene. No `died at` / `downed hero` line in `factions.log` = the take proves nothing about the fall.
- `sandbox busy for 7200 s` in `<run>.film.log` = the run never started, while the summary line still counts frames of an OLD run in the same folder.
  Move the old folder away before queuing, and check the time stamps in `factions.log`.
- After a death the unit's own model goes back to the pool far away: a camera that follows it swings off. Aim at the fallen body's object.
- A slot whose AI type is set to None (`UnitFilm`, `GroupShot`) gets NO headquarters, so nothing can be bought there. When the test needs
  the base, leave the AI on and skip `SkirmishAIPlanner.Plan` for that slot (`TwoHeroes.NoPlan`).
- `GetEntitiesOfIdentifier` finds heroes but no squads: for enemies use `GetBattleSlotEntities(slot, Unit)` and filter by place.
- Overlay state `Sync` is no proof of a blow (the director also turns and moves units in it): ask `CodiMoves.For(inst).Strike`.
- Open ground near slot 3's base on OrkTest: (332;-338).
- `UnitFilm=<unit>=<model>`: name the model of the squad's FIRST member (the ordinary soldier). With the leader's model every scene is left out
  ("model ... not drawn, left out") and the run films nothing; the leader stands in the picture anyway.
- `unit_film.sh` uses one word for both the unit id and the model. Where they differ (`unit_tyr_warrior` = model `tyranid_warrior`, `unit_tyr_rippers` =
  `ripper_swarm`) it films nothing; call `tools/boxmatch.sh` with `UnitFilm=<unit id>=<model>` yourself. Names: `mapping.json`.
- A unit that is one vehicle (the primarchs) is not listed under its unit id: `UnitFilm` finds it by the model drawn for it. "no such unit,
  left out" with the unit on screen means that lookup failed.
- Flat blue or red shapes on units standing in the open are the film camera's doing: the game's outline counts scenery that this camera hides.
  Check a normal screenshot (game camera) before looking for a model fault, and cut around those seconds.
- A flash or effect nobody can place: `[Test] EffectWatch=22` names every particle effect that starts within that many metres of the filmed
  unit, with time and scene path. Find the owner before calling it a left-over of the donor: bright green-white bursts at the usual film spot
  (104;-300) are the Kustom Mega-Kannon of the Ork base beside it.
- One take is a sample: the same unit struck all through one fight and hardly at all in the next. Read the log's actions before judging. In multi-unit films, match `unit film NN` and entity number to `STRIKE`: a different copy may fight off-camera while the subject stays idle. Refilm that unit alone. Check the full `ai <pack>: phase` lines (not a truncated search result) for inherited donor upgrades and `composition` ids even if the removed unit never spawns.
- The simulation has its own thread. Reading or ordering through `KingArt.BattleLib.Battle.*` from the display thread can stop the match
  with "An unexpected error has occurred" (`Collection was modified` in `CombatSystem.GetMaxHealth`). Queue the work and run it in a prefix
  of `Battle.ComputeTick`. `BuyUpgrade` itself still reads health from the display thread every 5 s: test use only.
- When units vanish all at once look at the AutoPlay screenshot and Player.log for that dialog before blaming the rules.
- Encode off the display thread: copy the pixels, compress in plain .NET threads.
- Before a plugin push: one full AI match of the changed pack and one of another pack. The AI may never build the unit you changed, so
  film that one as well, from the unpacked zip.

## Films inside a script (`PlayerOrders`)

`film name seconds x,y|unit [distance height heading aim]` (`plugin/StageFilm.cs`), cut with `tools/stage_film.py <run> <out.mp4> "name=caption*speed@from-to" ...`. The game needs about a
second to come down from speed 5, so wait 60-110 ticks after `film` before the order that is to be seen. `wait` over 800 ticks is given up: split it.

## An ability film for the owner

The raw film of a pass (`out/passes/<pack>/film*/film.mp4`, `index.txt`) is evidence for the review, not yet what he should watch.

1. When writing the film script, give passive abilities no scene of their own, or a caption with the ability's NAME: they show nothing and come out captioned with the id
   (`abi_...`, `by_hand`).
2. Before sending, make a contact sheet and look: `ffmpeg -i film.mp4 -vf "fps=1/5,scale=420:-2,tile=6x7" -frames:v 1 sheet.png`. Units visible, captions readable?
3. Cut the empty scenes. Do NOT cut by the times in `index.txt`: the captions run late against it, 1.5 s near the start and 5 s or more later on. Read the real change
   from a strip around each edge, `-ss <T> -t 6 -vf "fps=2,crop=iw*0.45:ih*0.06:0:0,scale=420:-2,drawtext=text='%{eif\:t*10+<T>*10\:d}':x=340:y=4:fontcolor=red:fontsize=18,tile=1x12"`
   (red = tenths of a second), then
   `-vf "select='not(between(t,a,b)+between(t,c,d))',setpts=N/FRAME_RATE/TB,scale=1280:-2" -c:v libx264 -crf 29 -maxrate 1200k -bufsize 2400k -pix_fmt yuv420p -movflags +faststart -an`.
4. Look at the joints once more, since a few frames of the cut scene are easily left. Tell him the length and which scenes were cut and why.

## README pictures of bought weapons, without buying them

The pack has a unit per weapon (`unit_<id>_intercessor_stalker_boltrifle`, `..._sgt-hammer`). Run the showcase with `ShowcaseOnly=units`, every other `unit_` id of
`twins_<id>.tsv` with a `$` behind it in `ShowcaseSkip`, and `UnitPositions` (example: `dow4-factions/out/passes/votwep/runE.sh`; one run is about 4.5 min).

- Commanders come first and cannot be skipped: they take the first five positions.
- Such a unit can carry the weapon on EVERY member although the upgrade gives it to one. It shows the look, never who gets the weapon.
- Near (113,-300) allied Gretchin walk through the picture; (145,-300) and (157,-319) were clear. A commander with an aura lights up all beside him: put him far off.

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

## A model's size changed: today beside new

`tools/size_test.sh pair|drive|rings|film` (dow4-factions; branch `tank-size` until the Guard's tank sizes are merged): old and new hull in one match with the game's own tank between them,
factory exit, squads beside it, a 20 m passage, selection rings. `tools/tank_sizes.py <pack repo>...` lists sizes against the donor's footprint without the game.

- A hull much larger than the donor's footprint hides the selection ring: select it on the game's own screen. Cure: `"ring"` in `mapping.json` (times the donor's ring).
- Shots start at the hidden donor's gun unless the model has `"muzzle"` in `mapping.json`, so every new or rebuilt vehicle/walker model needs it: `tools/muzzles.py --missing`
  names those without, add the gun-to-joint line in `tools/muzzles.json`, `--write`, then LOOK at `--pictures <dir>`. In a match: `tools/muzzle_test.sh`, log lines `barrel check` (`docs/muzzles.md`).
- For a fair size comparison use the camera heading square to the row; a turned one makes the nearer side larger.
- `raise bdg_..._production4_s1` makes no Knight; `build con_..._production4_s1` does. Films of a fight at 13 m are mostly white flashes: look for the muzzle in the `walk` scene.

## How the overlay shows it (plugin code on main)

- Strikes: the Combat Director stages close combat, and neither the donor's layers nor its weapons' states show it.
  `CodiMoves.cs` reads the action it plays (postfix of `SyncPuppet.UpdateFrame`) and starts one `melee` clip per strike action.
  `Rotation`/`Idle`/`Path` actions are not strikes: a unit the director turns for 9 s stands in idle; that is the game's choice.
- A model that walks backwards: `references/faction-packs.md` "Parity check" step 3. A white box for a card: there, "Stock units of another faction".
- Unit panel: the donor's picture there is a filmed 3D portrait (`UIPortraitData`), no picture key, and `CutOutImage` is never drawn. Clear
  `PortraitData` after `InfoCardViewModel.RefreshPortraitData` and put an `Image` beside the `RawImage` of
  `ContextMenuAnimatedPortraitBinding`. Pictures: `cards/cut/<model>.png` (`make_cards.py`), else the card.
- Sliding feet: measure the clip's planted-foot speed in Blender at game size (`~/.cache/dow4-build/stl/footspeed.py`) and write that as
  `moveSpeed`; do not guess. `run`/`runSpeed`/`maxRate` for fast units. Carnifex rig: 1.55 m/s only, so slow the unit in `units.json` and
  tell the owner, since that is a balance change.
- Legs too fast or too slow, without the game: `dow4-factions/tools/leg_speed.py <pack repo>` measures the clip's own speed at game size = the right
  `moveSpeed`, and says WRITE / DIFFERS / BY EYE (`--override` for stand-in models, `--joints` for the ones it cannot read). A model without `moveSpeed`
  counts as 3 m/s while most run clips are made for 4-12, so every model with a `move` clip needs the value, in `mapping.json` AND the `mapping` block of
  `sources.json` (`pack_check.py` 2f lists missing ones; 3 written out = looked at). Floating models get their unit's run speed. Findings: `docs/leg-speed.md`.
- Film walking, retreat and fight of several units in one run: `[Test] UnitFilmScenes=walk,retreat,fight` (fights last, enemies 24 m away); the log line
  gives speed, clip and clip rate each second. A retreat goes at run speed, so its legs are those of the walk. Do not take a unit's speed from the `state ... Move ->` log lines: they are written while it
  brakes and read low; use `dow4-decomp/data/sim_data.json`. Flyers and rows with `ok` False need a look by eye.
- `glb2tyrm.py` loops a clip only when its name contains idle, move, run or walk: rename a charge clip before converting.

## Jerky or cheap-looking animation

Look at how the plugin poses the models before touching the clips. In this order:

1. Pose rate (`Overlay.Update`, `every`). The body's position moves every frame, so a pose set only every 2nd or 3rd frame reads as stutter.
   Distance steps must be judged against the real game camera: in a followed match it stood 105-143 m from the units, so steps at 45 and 90 m put
   82-100 % of the models on screen at every 3rd frame. Posing is cheap (about 0.3 ms a frame for 100 overlays at that reduced rate), so save by
   measured cost, not by distance.
2. Blends. A blend out of a frozen last pose stops the body at every state change, and an idle that restarts through a blend falters at every loop.
   Let the old clip play on under the blend, and wrap a closed idle without one.
3. Keys. `.tyrm` clips hold 30 a second, joined by straight lines. A curve through the neighbouring keys cuts the error by a quarter to a third for
   walks, runs, attacks and idles (measured by dropping every 2nd key and rebuilding it). It is the smallest of the three.
4. Clip data: `/usr/bin/python3 scripts/clip_scan.py` (this skill) lists clip lengths, joints and open loop seams for every built model of all packs.
   Seams were fine except the Trygon's walk.
5. What smoothing cannot give: pack rigs have a median of 21-44 joints, a stock marine 117. Say so when he asks about quality.

- Steps 1-3 are on local branch `smooth-anim` (`[Test] Smooth=false` = the old way; the status log then has a `poses smooth|old way:` line with
  camera distance and share of models per rate). Look at git and at `out/runs/smooth-*` for whether it was seen in the game before calling it proven.
- Compare old and new at `SPEED=1` with `Follow=<pack id>` and `Census=true`: frame time from the `pace:` line, cost from the `status:` line.
