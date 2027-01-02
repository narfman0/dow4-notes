<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/building-remakes.md. Edit the source, then run tools/sync.py. -->

# Remaking pack buildings in Blender

New geometry for the packs' old low-poly buildings: same building, better shape. Shape shows at the game camera;
sharper textures alone do not (see `faction-packs.md`, "Raising model quality").

## What the owner wants

- **New building work (doors, clips, extras) goes only into sculpts of our own** ("I only want to invest in our own sculpts"). Our remakes count as our
  own, also where they follow a Dawn of War design: "of course it should be dow lore accurate and inspired". Not ours: the Imperial Guard's buildings
  (Ultimate Apocalypse, Soulstorm) and the Tyranids' (Retribution); leave them out unless they get buildings of our own first.
- **Building animation is one pass per building:** going up, working (making a unit, upgrading) and the door are made together, one faction at a time, so that no model is opened three times.
  Weapon effects are a separate job, and no release waits for this. Start with ONE sample building and its film; the rest of that faction follows his yes, the other packs after that.
  Propose it concretely: for each state what he will see on that very building, in order (floor and towers, ribs, walls, lamps last), not "more visual appeal".
- **Buildings of a new faction get their movement from the start,** not in a later pass: a door that opens on every building that makes units, construction and work clips, and the faction's own sign of life running
  all the time (Genestealer Cults: pulsating violet glow). Plan the hollow hall and the moving parts into the first draft, and show a film from the game with the HQ and one unit building before the rest.
- Do not promise frame rate from leaner building models or LODs: measured, next to nothing (under "Limits"). The dearest part of a building is the donor's lamps, not its triangles.
- Before/after pictures of EVERY new model before anything is accepted. Nothing goes into a pack until he has said yes to
  that faction's full set; the in-game check comes after that.
- Iterate in the asset server viewer, not in the game. The game is for frame rate and the final check.
- One subagent per faction. "Blender MCP" = scripted headless Blender on `ryza`; say so.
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

## Units with the same kit

`Kit(race, model)` takes any model of `mapping.json`: a tank (150 bones) and an infantryman (99 bones, 13 clips) built with skeleton, pose and mapped clips intact.
Every part hangs on ONE bone (no blended weights), and `compare.jpg` shows idle only, so infantry also needs a sheet of its movements.
- The old pictures have light, shadow and dirt painted into the colour (Predator 5/50/95 %: 15/56/131); a remake comes out cleaner (34/71/147). The game lights both itself (normal map, mask map).
  `tools/remake/grime.py`: `grime(K, 1.25, lift=1.25, rusty=.75)` right after `materials(K)` paints soot, runs, rust and mud in. Darkening alone looks flat: `lift` lightens open plates so the seams
  stand out, but 1.7 and more loses black armour. Worked example with side-by-side sheets, 1 minute a try: `~/.cache/dow4-build/concepts/tripo/ua1/grime/` (`try.py`, `look.py`).
- **QA before showing anything (owner asked for it after finding the Grey Knight's hands on backwards):** `tools/remake/qa.sh <race>/<model>`, then read `qa.jpg` picture by picture yourself, also when
  a worker reports `gates ok`. The distance numbers and a "fits better mirrored" test both missed the backwards hand. First use also found a filled-in door recess, glaring signs and a grating too bright.
- **Compare looks at the size they have in a match before recommending one.** Close-ups oversell: grime alone was hard to tell from the old Chaos tanks at match size, while the miniature look (`concept-review.md`, "Keeping the
  tabletop look") still stood out. `~/.cache/dow4-build/concepts/style/truesize.py` scales the 45-degree `game` renders to the measured match camera (78 m across the picture) and sets old and new side by side; `WIDTH = 3840`
  fits his 2160-high screen. It is still Blender light: say so, and leave dark paint to be judged in a match.
- The miniature look goes ON TOP of a finished remake, so remake and look are two stages of one job, not rival workflows. When two chats got a yes to different looks, put both on one sheet and ask for one answer.
- **Blender first (owner, twice):** shapes, grime, hands and movement are judged in Blender; a match comes last and only for what Blender cannot show.
- Results of the first test: tanks clearly better, Grey Knight small to moderate (his silver looks like stone, the old painted metal reads better). Owner approved the Predator.
A worker can decline a unit that is recognisably a Games Workshop character design (Dark Eldar Warrior): report it, do not rephrase the brief to get round it.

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
plugin. Measured (`dow4-factions/docs/building-performance.md`, 4K high, RTX 5070 Ti): half the triangles saves ~0.2 ms of 20.7 with one base
on the screen, 0.75 ms of 24.6 with 123 buildings; off the screen buildings cost nothing.

- **Thinning a finished model:** `tools/thin_tyrm.py` keeps points and pictures; down to half it looks the same close up, at a quarter it breaks.
  Below that, or for a mesh of many small statues, thin AND bake the pictures anew (`tools/thin_rebake.py`, no recipe needed).
- **Measuring frame cost:** `tools/building_cost.sh` with `PICTURE="3840x2160 high" NOWS=1`. At 1080p the processor is the limit and the frame time shows nothing;
  a "now" window between every two ways takes the match's swing out. A test on the other place of `mars` throws whole windows off (24 ms, then 40): read the "calm windows" column.
- **LODs on a skinned model:** `Levels.cs` is the switch for real use. With Unity's `LODGroup`, `updateWhenOffscreen` on skins the hidden levels too and eats the gain.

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

### Own design without any stand-in (Genestealer Cults, `art/buildings` of dow4-genestealer-cults)

- `CKit` takes the box in metres; `build.sh <model> draft` renders the unbaked model in 1 to 2 minutes, so all shape rounds happen before the first bake (5 to 9 minutes on `srv`).
- Copy the recipe to a folder under `~/workspace/dow4-*` and `cd` there before calling `blender_away.py`: a path outside it (also the current folder) keeps the job off `srv`. Each parallel call needs its own copy folder.
- `finish` joins points in the same place, whatever part they belong to: parts on two door leaves that touch become a sheet across the open gate.
- Linked motion (crank, rod, beam): work out every part's matrix from the crank and check six moments of the loop side by side; separate sine curves drift apart.
- Halls look black through an open gate: give inner walls a weak glow of their own (0.2 to 0.3).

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

## Doors (units walk out instead of popping up)

Read `dow4-factions/docs/building-doors.md` first. The game starts every new unit in the MIDDLE of the
building and walks it out along the donor's route, so a model needs a hollow hall from behind the middle to the gate, high enough for the largest unit, floor at
the height of the donor's floor collider. `K.door(...)` + `with K.on(name)` in kit.py, clip "door", mapping `"stages": {"door": "door"}`.

- After a change to a model render its menu card: `TINT=<r,g,b> tools/pack_cards.sh <repo> <model>` rewrites EVERY card of the pack, and without the pack's
  own `TINT` (Votann 52,60,68) in the wrong background. Compare with the old `out/cards` and put all other cards back.
- Test and film with `tools/door_test.sh` (stock, packs, door, show, still). On OrkTest a raised building near slot 1 stayed out of the picture; Deep Desert 4P works and is brighter.
- To see a building on the player's own screen, let the player own it (pack on slot 1) or an ally. An enemy's lies in the fog, and a squad set down for sight shoots it to pieces. Look at the picture before
  believing a "0 pixels moved": bare ground stands still too.
- `produce <unit>` takes the first building that offers it, which can be the HQ: check the building named in the log line before judging the film.
- Turn the building so that the gate faces the game's camera (Deep Desert slot 1: turn 225), else the usual view hides the door.
- Comparing frame times of two models: start both runs together on `mars`'s two places; runs at different times differed by 30 % for the same scene.

## Construction and work (pattern for all factions, owner's yes of 2027-01-01: the Votann barracks, on `main`)

Stage clips `build`, `make`, `work`, `study` (`K.part`, `K.key` in kit.py), `"work"` lines in `effects.json`; check the model without the game with `tools/remake/stages.py`, in it with `tools/work_test.sh`.

- Sparks, steam and light need `PICTURE="... medium"`: at the lowest effects quality the plugin starts none, and a `low` film looks as if the table were wrong.
- `"for"` of a building line takes the `bdg_` id, never the model name: a wrong one is silent. Look for `effects: Work on ...` in the log.
- Try several effects in ONE run: `pack/effects_a.json` ... and the order `own table a` (`work_test.sh tables`). Delete those files before a commit.
- An own light: `Light.intensity` in candela after `InitDefaultHDAdditionalLightData`, disabled until its strength is set. `HDAdditionalLightData.intensity` does nothing in this Unity version and the light flashes once. 20,000 to 40,000 cd read from the usual camera.
- `Stages.HideLights` runs twice a second over everything under the donor: whatever we hang there must be skipped by name, or it flickers for one frame. Check films for one-frame changes of brightness, not only for jumps.
- Glow colours come out paler in the game than in Blender: 255,76,10 reads as forge orange, 255,134,44 as pale yellow.
- Frame time of our effects: order `blink <name> <seconds>` (`work_test.sh many`): drawn and not drawn by turns of 0.3 s, compared with the turns beside it; good to about 0.2 ms on `mars`. Whole windows with and without, seconds apart, swing by up to 10 ms (speed change, other runs): four runs of them decided nothing. Make walkers, because for a squad the game flies a gunship over each hall, and give them up with `cancel <unit> all` (several `cancel`s in one tick hit the same one).
- What hangs under a donor object must be destroyed in `Extras.Clear`, not only forgotten: the object goes back to the game's pool and comes back after "load" with our lamp still on it. So test every new light or effect with save and load WHILE it is on (`work_test.sh light`).
- `art/install_buildings.py` rewrites the whole `mapping.json`: put the hand-written file back afterwards and edit the one entry. (Votann's saves only when an entry changed.)
- **A stage clip must hold only the joints it moves.** Blender's exporter writes every joint into every clip and the plugin lays all that are not at rest over the idle pose, so `make` freezes an idle movement (breathing growth) or squashes what `work` brought out. Cure: `only_own` in the Genestealer Cults pack's `art/install_buildings.py` (drops channels that do not change).
- **Parts that are there only at times leave a black stain in the baked shadows:** move them aside while baking (`_bake` in the same pack's `art/buildings/common_cult.py`).
- In a film run ask for a unit that only this hall makes: `produce` goes to the first building that offers it, often the headquarters.
- **Vehicles on a lift:** `"stages": {"door": "door", "lift": 1.1}` keeps the gate shut until 1.1 s of the unit's own coming-out clip are left; units without such a clip open it at once.
- **Measure before modelling a gate:** `door_test.sh ways` gives each unit's path and floor height; take the vehicle's size from `docs/tank-sizes.md`. The hall may have to grow to the stock building's size, and a gate close to where units first appear cannot open in time: put it at the end of a tunnel, or let the leaves slide fast (0.6 s).
- **Votann is the worked example for a whole pack:** `common_votann.py` (`pieces`, `lamps`, `study`, `bar`), all modes of `work_test.sh` (its header lists them).

### Opening a solid front (Chaos HQ: roof and gable split into two jaws)

- Sort what the recipe builds into a left and a right joint inside `emit`, and cut solids that lie across x = 0 with `bisect_plane` + `holes_fill`, a 2-3 cm joint between the halves. The recipe's own shapes stay unchanged, so the idle look does too (`HQ.half()` in `bld_hq.py`).
- Bake with each half moved far aside on its own, or the hall behind it and the inner sides come out black.
- After every build check two things by script on the GLB: triangles whose corners hang on different joints (welded parts tear open) and triangles inside the lane with the clip `door` at its end (`lane.py` beside that model does both).
- `stages.py` can take its ground height from the sunken first frame of `build`: parts that wait below the ground then seem to stand there at 0 %. Measure in the rest pose before changing any `sink`.

### Stage clips on a model that aims (posts, turrets)

- `staged.SKit` keeps the old skeleton and puts the new joints beside it. Prove after each build that the fire clip has the same channels, times and values as the accepted GLB and that bind matrices, parents and the standing pose are equal: the pictures do not show a recoil that is off by 20 cm.
- The nodes of an aim model stand in frame 1 of the fire clip, not in the rest pose (turret 12 cm forward). A build key on an old bone, and any joint hung under one (`K.under`), has to start from that pose.
- Write stage clips at the scene's own frame rate (24 with imported clips), never a fixed 30, or they run 25 % long.
- Glow or a cupola on the turning part needs `K.under(name, yaw)`, else it stays behind when the gun turns.
- `audit.py` reads `~/workspace` whatever `DOW4_WS` says, and turns the yaw in the first clip: with a `build` clip every gun has size 0 there and it crashes. Use the fire clip.
- Plates set round an empty middle show nothing between them: let a plain dark body rise first and bake it aside (`K.aside`).

### Staging building tests: what wasted runs

- Print the orders before queueing a new mode (replace the final `exec` by an `echo "$ORDERS"`): a clash with the script's own variables (`N` counts the orders) or a missing camera argument costs a whole place in the line.
- An order that was "sent" proves nothing: look for `PAID` or `work ... makes`. Tanks need the upgraded building (`_s2`).
- Never raise a building within 20 m of the own headquarters: destroying it takes the headquarters along, the match ends and the run sits at the result screen until its time limit.
- `raze` takes the OLDEST building of an id, so a spare one raised for its conditions goes first.
- A requisition post is bought on the taken point with the stock id: `upgrade bdg_com_requisition_s1 upg_spm_listeningpost`.
- On 2v2 maps slot 2 is an ally: give `foes` slot 3, or guns stay silent.
- Search films for jumps per tile, then look at the hits: welding light and gunfire trigger it, and the game's camera shakes when a gunship passes (ground and building move alike).
