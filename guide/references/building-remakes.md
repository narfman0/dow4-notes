<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/building-remakes.md. Edit the source, then run tools/sync.py. -->

# Remaking pack buildings in Blender

New geometry for the packs' old low-poly buildings: same building, better shape. Shape shows at the game camera;
sharper textures alone do not (see `faction-packs.md`, "Raising model quality").

## What the owner wants

- Before/after pictures of EVERY new model before anything is accepted. Nothing goes into a pack until he has said yes to
  that faction's full set; the in-game check comes after that.
- Iterate in the asset server viewer, not in the game. The game is for frame rate and the final check.
- One subagent per faction. "Blender MCP" = scripted headless Blender on `ai`; say so.
- Sheets go to him faction by faction as they pass review, with a compare link, the biggest and smallest gain, what is
  being fixed and what changed on purpose.

## Where things are

- Kit: `tools/remake/` on `dow4-factions` main (change it there, no branch). `GUIDE.md` is the
  worker's brief (loop, quality bar, limits, traps): every worker reads it first, and new traps go in there.
- Recipes and models: `~/workspace/dow4-<race>/out/remake/` (`<model>.py`, `common_<race>.py`, `<model>/compare.jpg`,
  `report.json`). Git-ignored: art never enters a repository or release.
- Compare page: `compare.html?a=dow4-factions/<race>&b=dow4-factions/<race>-remake` in the LAN model viewer (address: SKILL.md,
  "Hosting") (arrow keys change the building). `#<model>.glb@<view>` opens one; views `game close front left back top`.

## Order of work

1. `build.sh <recipe> [fast|final]` builds, checks the gates and photographs old and new. Fast takes ~15 s, final (2048 px)
   4-5 min. Five slots are shared by all callers, not first come first served: run finals in the background, one per
   command, because a foreground timeout kills a build that is still queueing.
2. `audit.py <race>[/<model>]` (run from `dow4-factions-remake`): texture overlap, inside-out parts, clips against
   `mapping.json`, movement and loop gap, share of vertices that turn with the aim bone.
3. Look at every picture yourself (below), then `publish.sh <race>` (takes only final builds without a failed gate) and
   send the sheet.
4. After acceptance: list the model names in `dow4-<race>/out/remake/accepted.txt` and run `tools/pack_models.py
   ../dow4-<race>`. It builds those from their remakes; take a name out and run it again to get the old model back. The
   plugin sizes a model by the bounds of its rest pose, so the script writes the OLD model's height into the new file:
   without that some remakes are drawn at another scale. Compare height, footprint and ground level of the old and new
   `.tyrm` files before the match: a wrong scale is cheap to see there and easy to miss in a photo. Update `mapping.json`: add the name of a new own clip (a model
   listed with `"idle": []` never plays one); an idle name a static model lost is only reported, not an error.
   **A building that had no pack model (cover walls):** the plugin draws a model at the donor's own origin and never centres it, so build it on
   the donor's ground plan or squads take cover beside it. Read that plan from the donor's idle prefab with UnityPy (mesh vertices by world
   transform, seen from above; `dow4-factions/out/passes/dae/models/donor_footprint.py`). The census size includes the ground plate and reads
   larger than the wall. A finished piece repeated along that line keeps the original's `.paint` file valid, since its texture layout is the same.
5. In-game check: one `basepics.sh` run per faction (~5 min each), then compare the plugin's photo of each building with an
   older run's. The showcase leaves out drop-in pieces (`structures left out` in `factions.log`), so those are NOT covered;
   `aim check` lines only exist for guns that found a target. Name both gaps in the report. The isolated Steam and test
   copy are shared with other sessions: a run queues, look before stopping anything.

## Limits

Triangles follow the game's own finished buildings, counted from the `_idle` prefabs of the local extract:

| Kind | Stock range | Stock median | Our limit |
|---|---|---|---|
| HQ | 33-194k | 52k | 45k |
| Production | 7-117k | 57k | 45k |
| Listening post | 21-58k | 38k | 30/35/40k by tier |
| Turret | 5-38k | 22k | 25k |
| Generator, node | 1-16k | 9k | 15k |
| Cover, banner | - | - | 12k |

Stock building bodies have NO LODs (only small props have LODGroups; the meshes carry one level), and neither has our
plugin. A base of 17 buildings at ~43k each cost nothing measurable against the old models (19.9 and 20.0 ms a frame,
one run each, RX 5700 XT, 1080p medium).

## Running the workers

- State FIDELITY in every message, follow-ups included: "recognisably the SAME building: same outline, parts, places,
  colours, facing", what the work is for (the owner's own mod, art stays local), and "if you do not want to do this as
  described, say so and build nothing; never substitute something else". A follow-up that only said "same style" got
  invented designs back from two of eight workers.
- A few minutes after dispatch read the first `assistant|` lines of each live transcript: a worker that changes the
  brief announces it there, long before its report.
- Off-brief work: stop the worker, move its models AND shared files to `out/remake-own-designs` (so `publish.sh` cannot
  pick them up), start a fresh worker with the existing `common_<race>.py`, and tell the owner, including the reason the
  worker gave.
- Three buildings first as a style test, then batches of 5-7. `delegate_task` `continue` keeps a worker's knowledge of its
  own parts; `steer` adds a correction while it runs. Send the next batch before reviewing the last one.
- About 25 buildings an hour with eight workers, reviews and corrections included less. Give the owner that figure, not
  a guess from the build time.
- Tier 2/3 and weapon variants = the tier 1 function plus additions; two mapping names with one mesh share one function.
  Skip models no `mapping.json` key uses.
- After an edit to a shared `common_*.py`, finished models built before it may differ on a rebuild: compare its time with
  the start time in `<model>.log`.
- vision_analyze refuses a path after three looks: copy `compare.jpg` to a new name each round.

## Own design instead of a remake

Worked example: `~/workspace/dow4-votann/art/buildings/` (`common_votann.py` = `VKit`) and `art/install_buildings.py`.

- Only box, height, aim bones come from a stand-in: `VKit` reads them from another pack's repo, scales the height for tier 2/3
  (`tall=`) and gives a static stand-in its own yaw and pitch bone (`guns=`, movers with a parent set in `_own_clip`).
- `K.mover` pivots are world coordinates: inside `K.at(...)` transform them, or the part wobbles off its axis.
- Models that look to +y in Blender are backwards for the game (forward is -y): their `aim` entry needs `"front": 180`. The
  Daemonhunter turret is one. Its buildings have their gates at +y too, so give both ends a gate.
- `pack_paint.py` needs `pack/sources.json` and rewrites `schemes.json`; for a pack without UA sources call its `building()` and
  `write()` as `install_buildings.py` does.
- The compare page frames the camera on the left model: for taller tiers point `out/surface/<model>.glb` at the new GLB.
- `audit.py` turns the yaw bone about its LOCAL y: heights it prints for own bones that lie flat mean nothing; look at `turnclose.py`.

## Reviewing

A worker's "clearly better" and `gates ok` say nothing about likeness. Compare old and new part by part, and send back:

- too clean or pale: lost grime, rust, wear, dark seams (flat at the `game` view);
- parts that changed the outline or vanished: spear heads, blunt horn heads turned into points, hanging chains, teeth,
  a coloured door;
- blocky patterns on feathers or cloth, lumpy hoses, blotches where scrollwork was;
- dark parts turned light (guns, wings, figures).

What gains least is a building whose old model was already detailed or well shaped; say so instead of overselling it.
Guns: `blender -b --python tools/remake/turn.py -- <glb> <out.png> <yaw bone> 50` shows old and new turned; look for
anything detached. A part that hangs under a bone BETWEEN the yaw and the pitch bone needs its mount on that bone too.
Turn each gun to the FULL arc its `mapping.json` entry allows, both ways, close up (`turnclose.py <glb> <out.png> <yaw bone>
<degrees> <side 1|-1> <elevation>`): a gunner tied to the yaw bone but standing away from the pivot swings out over the edge
and hangs in the air, which no audit and no picture at rest shows. Fix = stand him close behind the pivot.

## Kit traps

- Insetting an outline past its shortest edge makes it cross itself: smudged wedges in the bake.
- `K.revolve`/`K.loft` close open profiles with a cap that hides a bowl's floor or a ring's hole: `caps=False`, and for a
  ring repeat the first profile point at the end.
- Parts with an edge shared by more than two faces are skipped by the inside-out check (`NEW WARNING`): look for black there.
- Two materials on one flat surface bake a saw-tooth line: step them ~1 cm.
- `K.skull`, `K.chain` and bevelled boxes eat the budget: use the lean versions in the common files, bevel only parts over
  ~0.3 m.
- Dark specks in a fast build are sampling noise; fine texture is judged with `PX=2048 build.sh X.py fast`.
- Round parts with 8 sides or fewer come out faceted: 10 or more for horns.
- `aim()` changes its reference direction near vertical and pinches hand-made hoses: pass a fixed `up`.
- A leaning model: fit the axis from its foot points, model it upright, tilt the whole frame.
- Keep each `<model>.blend`: it holds the final layout with the named materials, which later masks (army colours,
  `references/army-painter.md`) are baked from.
