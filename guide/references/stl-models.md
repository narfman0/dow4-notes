<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/stl-models.md. Edit the source, then run tools/sync.py. -->

# 3D-print STLs as unit models

A printable sculpt can become a unit stand-in (`models/override/<model>.tyrm`) without a new rig: keep our model's skeleton
and clips, bake the sculpt's detail into maps. Filmed in the game walking and fighting: Swarmlord, Old One Eye and a Norn (walkers,
`fit.py <model>`, 3-7 min a build, 26-34k triangles). Zoanthrope (floats, `pilot.py`): filmed moving and in a fight.
The Norn is the Carnifex's melee upgrade (`upg_tyr_deffdread_melee`).

## The four Tyranid units are in the normal pack (owner's decision, 2026-12-27)

- Zoanthrope, Swarmlord, Old One Eye (sculpts by VOD) and Norn (Kaitech) ship in the public Tyranid zip, credited in both CREDITS.md. The
  art stays git-ignored in `dow4-tyranids/out/`; only tables are committed.
- Their GLBs are `out/glb/stl_<model>.glb` and `mapping.json` says `"source": "stl_<model>"`: with the old source name a pack rebuild
  would convert the old mod's model over them. `pack_models.py <repo> <model>` rebuilds them. `pack_paint.py` cannot: their `.paint` files come
  from `~/.cache/dow4-build/stl/paint_stl.py` (by hue: bone, purple, green).
- `~/workspace/local-tyranids-stl` (branch `stl-local`) was the local-only home before; not needed any more.

The owner's collection: `Media/Art/Warhammer 40000/<faction>/` on the file server (Tyranids 33 GB). In
`Tyranids/other/VOD/*.7z` the kits have separate parts lying in place. Pilot script, GLB and picture:
`~/.cache/dow4-build/stl/`.

Art policy: a sculpt is other people's work: local only unless the owner says so for that unit (he did for the four above).

Chaos kits (29 GB, `Chaos/`) were measured and rendered for the four legion factions: verdict per kit in
`dow4-factions/docs/chaos-legions-plan.md` "Print kits". There is no Mortarion anywhere on the share, and the Fulgrim there is a
one-piece serpent. Better kits of both, downloaded by the owner: `~/.cache/dow4-build/stl/{mortarion,fulgrim}/`. Mortarion floats (no legs to
walk on), Fulgrim is a four-armed serpent on a coil. A Bambu `.3mf` is a zip: its parts lie turned for printing, so each needs a rotation
too (`mortarion/unpack.py`); render the body upside down as well before judging it.
Lessons of these two kits: a part whose shells are all fused is split at its creases (`mortarion/seg2.py`, numbers drawn by `num.py`), then
painted and weighted per region; a keyed wrist is settled by trying each hand on each wrist (`mortarion/wrist.py`); where plug and socket
disagree by a tilt, trust the socket (the maker levels parts for printing); chains, tendrils and wing tips swing better on springs with a
floor in `anim.py` than on hand keys; `anim.py --cross` proves that a weapon misses the body. No bones called thigh/calf/foot on a
legless model, or the plugin forces two-legged paired moves on it. `pack_override.py` needs `--maxmap 2048`, and drops `"aim": []` from the
json each time.

Custodes kits (`Adeptus Custodes/`, ~100 archives): 17 part sets rendered, verdict per kit, roster and stages in
`dow4-factions/docs/custodes-plan.md`; sheets, part boxes and the scripts that pull and render a kit set (`pull.py`, `kits.py`,
`sheet.py`) in `~/.cache/dow4-build/custodes/`. UA has no Custodes models (`legio_custodes` is one banner texture). Polearm rig:
`dow4-inquisition` `grey_knight` (`melee_*_halberd`), sword and shield: `purifier`, heavy polearm: `terminator`.

Votann kits (`Votann/`, loose STLs, one maker, The Exotic Greeble): roster, verdict per kit and stages in `dow4-factions/docs/votann-plan.md` (branch
`votann` until merged); sheets and the pull-and-render script in `~/.cache/dow4-build/votann/`. None lies assembled: seat the parts first.

- An STL that imports with 0 faces and no error: compare the header's triangle count (bytes 80-83) with (file size - 84) / 50. Where they differ write
  the real count into the header of the COPY; Blender then loads it. Check the face count of every part before judging a kit.
- Pull one kit at a time and delete it after its render: `ai` is nearly full and other sessions' runs swing its free space by 10 GB and more.
- `kits.py` + `sheet.py`: give `sheet.py` an output name ending in `.png` and keep the json beside it as `<name>.png.json`, else saving fails.

## Own skeleton and own clips (no rig to borrow)

The owner prefers downloaded kits that we rig and animate in Blender. Worked example, a winged scythe bearer from one fused static mesh:
`~/.cache/dow4-build/stl/anim/` (`rig.py` skeleton, weights, pose maths, checks, film; `clips.py` pose tables; about 20 s a round). It
converted to `.tyrm`; not seen in the game yet.

- Place joints from a front and side render with a grid drawn over it. Apply the importer's parent transform to the mesh BEFORE removing
  the parents, else axes are swapped and region masks pick nothing (check the printed vertex counts).
- Weights: choose the region first (wing, prop, arm side), then distance to that region's bones, then smooth over the surface; props rigid.
- Cut the faces that join a fused prop to a foot or robe, else a thread hangs between them.
- Key hands, feet, prop direction and blade direction in world space with two-bone reach; monotone curves keep planted feet planted.
- Print the lowest body point every third frame (and the prop's): a death sinks into the floor unseen in a wide shot.
- Model sites (Cults3D, Thingiverse, Printables, MyMiniFactory, Thangs) block the browser: read listings through the Wayback Machine, let
  the owner download. Sketchfab: API with his token. Render before believing a title (a "Daemon Primarch" was a bust).
- Blender MCP adds only a live window to headless scripts; not installed.

Full multi-part kit, Magnus: `~/.cache/dow4-build/stl/magnus/` (`seats.py`, `assemble.py`, `shells.py`, `build.py`, `skeleton.py`, `clips.py`, `anim.py`, `stage.py`).
Copy this set for the next kit.

- Parts that lie apart: match flat peg faces with opposite socket faces (bin by normal and plane, vote on the translation). Makers often shift parts by a
  round amount (25.4 mm, or a quarter of it) along one axis: look for that before placing by eye.
- Paint by connected shell: number the shells, render them numbered, give each a zone; a zone is a dark and a light colour mixed by pointiness, times AO.
- Delete small ornament shells from the low mesh only (they stay in the normal map), but keep claws, fingers and spikes that make the outline:
  a size limit took the toe claws. Compare a close-up of feet and hands with the kit picture.
- Assign armour shells to bones by shell number, not by side of the body: a plate that crosses the middle line gets torn.
- After any change to the mesh run the floor check again: new claws sank under the floor in poses that had passed.
- Cloth hanging in front must be pushed ahead of the body in a forward fall, else it flips through the floor.
- `--fast` (512 maps) for weights and poses, the 2048 bake only when those are right.
- Look at any part fast: `bash ~/.cache/dow4-build/stl/b.sh ~/.cache/dow4-build/stl/views.py -- <out.png> <size> F,R,B,L,T <file.stl|file.npz>...` (one row per
  file, clean headless Blender). `b.sh` runs any other script the same way and prints only `PART` lines and errors.
- A body without walking legs (floating, serpent) needs motion of its own: wingbeat and bob, or a wave through the coil. Do not name bones
  `thigh`/`calf`/`foot` there: the plugin takes the full humanoid name set as a two-legged fighter and forces paired moves on it.
- Two kits at once: one worker per kit in its own folder, each told the finished examples, the kit's state and part names, the exact clip names,
  the size yardstick, the paint colours and the checks. Workers never launch the game; the coordinator films the result.

Angron (`Angron (Forge).zip`, World Eaters), rigged with 9 clips: `~/.cache/dow4-build/stl/angron/` (`final.sh` = bake, clips, GLB, film; `game.sh` = queued game films). Use the
unsupported STLs. Best set to copy for a kit sculpted in a lunge with weapons, wings, tail and hanging pieces:

- Bind the skeleton in the sculpted pose (`skeleton.py`, joints in kit mm; check with `bones.py`). `anim.py` turns pelvis, chest, hooves, weapons and wing fingers from
  their sculpted frames to neutral ones, so clips are written for an upright body: no separate unbending step is needed.
- `physics()`: chains, skulls, tassels and loincloth are weights on links under gravity that bump into limb capsules and the floor; wings and tail are springs with
  air drag and membrane tension, limp when `lm` = 1. Wing springs need damping near half critical, else they crumple in the run.
- A physics loop does not close by itself: blend the last 16 frames into the cycle before; single moves blend into their own first frame.
- `--opt` moves weapon keys until the weapon misses the body and wrist and forearm stay under about 60 and 80 degrees (2 min for six clips). Rerun it after changing arm keys.
- Legs are named `leg1..3`/`hoof` on purpose: `thigh`/`calf`/`foot` would switch on two-legged paired moves.
- Decimated parts are cached in `low/`: a new paint job is one 5 min bake.
- The owner keeps a kit model as an override beside the pack's model (`out/override/models`, and on 9900x), and asked for Angron as a separate public zip:
  `DoW4WorldEaters-Angron-optional.zip` on the world-eaters v0.4.0 release holds only `models/override/angron.*` and a README with credit and removal offer.
  Other kits stay local until he asks for them too. A new release of that pack needs the optional zip uploaded again.

- All parts lie in place except the right wing and its `Arm1`, which the maker re-saved centred; `seats.json` holds their shifts. `seat.py` finds
  such a shift by FFT voting of facing surfaces: check it on a part that is already in place (it must answer zero) before trusting it.
- Every part is one fused shell: weapon, fist and arm together, leg armour with the leg. `zones()` in `paint.py` cuts axe and sword by coordinates.
- He is in a lunge with the left hoof on the (separate) rubble base: without the base that hoof hangs in the air until the legs are unbent.
- `paint.py -- before|after|low <res> <samples> <views>` renders pack model, sculpt and a 34k game-weight bake on one stage.
- Decimate from the original STL, not from a vertex-clustered light mesh: those have non-manifold edges and stop at 1.2 million triangles unseen
  (print the count). Join the low parts BEFORE `smart_project`: across separate objects the UVs overlap and parts bake over each other.

## Vehicles from print kits (hovering tanks, jetbike)

Worked example: `~/workspace/dow4-custodes/art/vehicles/` (`vehicle.py` builder, `vkits.py` one table per kit: placement, paint zones, bones, clips).
`build.sh <model>` on `9900x`, about 1 min a model. Seen in Blender only, not yet in the game.

- Look first for whole `Body`/`Pod` files in the kit: they beat the cut print halves. Halves stand on their joint: turn front halves +90 and rear
  halves -90 about x.
- Seat parts by numbers, not by eye: `sect.py` draws cut outlines side by side (rail against groove, spigot against ring), `flats.py` lists flat
  faces with their planes, `rim.py` finds peg ends, `probe.py` prints a height table, `seat.py` lays a loose part on a posed copy of itself.
  Rail and groove of equal length settle the shift along the hull.
- `vehicle.py -- <model> --place` writes the assembled parts for `grid.py` (view U = from below). Look at that before any bake.
- Winglets on round pegs keep the print's turn: rotate them about the peg until their length runs with the hull (`along`).
- Parts that move against each other must be separate parts in the table (split by shell with `cut`), else the hidden-face removal and the bake mix them.
- Hidden faces go before the final decimation (rays against everything on the same bone only, so nothing opens when a turret turns).
- Read paints from the infantry's `kits.py` at build time: a copied palette went stale within the hour.
- `look.py` clip `aim<yaw>/<pitch>` turns turret and gun: check that barrels clear the hull. `check.py` reads the finished GLB (seams, bones, maps).

## Walkers with rigid armour (dreadnoughts)

Worked example with its own README: `~/workspace/dow4-custodes/art/dreads/` (Achillus, Telemon; not seen in the game yet).

- The Dark Crusade dreadnought rig is too squat for a Contemptor kit and has only 7 clips: own skeleton, own pose tables, one bone per part.
- CAD kits: collapsing the STL directly tears it (long slivers). Voxel-remesh the part first (0.2 mm), then collapse; bake from the untouched STL.
- Colours held by points run across big flat CAD faces: split long edges before painting, and do not decimate afterwards.
- Pieces of equal size swap their shell numbers between scripts: tell twins apart by place, never by number.
- Scattered parts plus one posed figure: closest-point fits of every part onto the pose (many starts; allow a change of size, print parts differ
  from the posed ones), then solve the joints from the two differently bent sides.
- A two-handed polearm cannot point forward past a wide hull: let hips and hull turn the cut, take one hand off for chops and thrusts, and bring
  the blade up between the grips, else the butt passes through the body. Count triangle overlaps per frame to find it.
- Give the foot by its lowest sole point and derive the ankle: soles then never sink. Raise the greave's hem a little.

## Armoured infantry onto a borrowed rig

Worked example with all scripts: `dow4-custodes/art/` (`kits.py` = files, joints, zones, clips per model; `fit_human.py -- <model> [--fast]`;
`look.py` = clip pictures; `install.py <model>` = into the pack with height and clip names). About 1-2 min a model with `--fast`, 3-5 min full.

- Read the joints off `grid.py` pictures (three sides with a millimetre grid), scale by leg length, pose the kit limb by limb onto the rig's
  rest pose. Armour bends only near the joint (narrow weight band); pads, plume, wings and weapon hang on one bone.
- Kit in one piece (Sisters, Trajann): role `fused`; arms are cut out by distance to the arm bones, the head by height. Close the surface
  (voxel remesh) BEFORE cutting a part away, never after: cut first and the remesh throws the open shell out.
- Touching parts (plume on axe, blade on pad) grow threads between two bones: drop the faces that bridge far-apart bones.
- The GLB exporter writes only actions on NLA tracks. Loop names must contain idle/move/run/walk.
- Pink base models = `.teamcolour` files without `badge_name`/`banner_name`.
- Judge a sheet of rest, idle, run, strike, death per model before the game; then `UnitFilm`.
- Films: `UnitFilm=<unit id>=<model>` needs the MODEL name (`custodian_guard`), not the unit stem; `unit_film.sh` passes the stem, which only
  works where both are equal (heroes). "no such unit, left out" and 0 frames is that fault.
- Set `moveSpeed` for EVERY walking model: without it 3 m/s is assumed and an infantry run made for 6 m/s whirls at double speed.
  `dow4-custodes/art/footspeed.py` measures all move clips of a pack at once (real foot bones, not `marker_foot`).
- Guns beside a keel need `arc` in `aim`, else they turn all the way round through the hull. Read a worker's report for such limits.
- A pack with third-party sculpts carries its own `CREDITS.md`; `package_pack.py` puts it in the zip.
- Who made an unnamed kit: compare file checksums with the archives that do name their maker.

## Choosing a sculpt

- Render every candidate before planning with it (all parts as they lie, front and side, plus the largest part): file names and
  part counts do not show a fused pose, a serpent body or parts that all sit at the origin.

- Check first what Battlesector and Space Marine 2 already cover (`tools/battlesector.json`, `tools/sm2.json`, and the sm2
  worktree's uncommitted changes): those come with their own rigs, clips and colours and beat an STL. Use STLs for units no
  game source has.
- Take kits whose parts are separate files AND already lie in assembled position; load all parts and compare the boxes. Skip
  `Supported` folders (print supports) and one-piece posed statues (legs fused to a base, arms to the body).
- Compare limb count and rest pose with our rig on one sheet before starting. A unit the roster lacks needs a donor unit,
  not only a model; donors that share one of our models today (`donor` lists in `sources.json`) are the cheap places.

## Method

1. One uniform scale plus offset that puts neck on neck; the height box should come out near the old model's.
2. Count connected shells per part (numpy label propagation over edges): limbs often fall into upper arm / forearm / claw by
   themselves, so each shell gets one bone. Joint place = where neighbouring shells touch.
3. Tails and spines: distance along the surface (Dijkstra over a kNN graph) binned into a centre line. Stepping along the
   direction loops for ever in a curled tail.
4. Move edit-bone heads WITHOUT changing their direction: clips are stored relative to the rest pose, so they carry over.
5. Decimate per part (budget per part, ~20-25k in all), smart UV on one sheet, bake from the sculpt with Cycles: base colour
   (emission material: palette ramp over `Pointiness`, second colour by normal or position), normal, AO; ORM picture by hand.
   An STL has no colours at all: this palette is the hand work of each model. Match it to our old model's scheme.
6. `glb2tyrm.py` with the clip names of `mapping.json`; the override needs no `.json` when names and height stay.
7. Render old and new in the same clips side by side, then one sandbox run from a snapshot whose `out/models/override/` holds
   the file (`basepics.sh` pattern with its own `PRE` and `ROOTDIR`): `loaded model tyr/<x> (override)` in `factions.log`.

8. When the model goes into the pack, replace everything that belongs to the old one: `.tyrm`, `.paint`, portrait, card and cut-out
   (`tools/pack_cards.sh <pack> <model>`). An old `.paint` follows the old texture layout and would smear the army colours; none at all
   leaves the unit in its own colours under every scheme.
9. Army colours: `~/.cache/dow4-build/stl/paint_stl.py <pack> <model>=<glb>` splits the baked palette by hue into the three shares (bone,
   chitin, green) and saves `share_<model>.npy`; `pack_paint.write` makes the `.paint`. Look at its recoloured texture, then run a match
   with another scheme (`Colours.tyr=Behemoth`): only the texture check has been seen so far.

Blender's `bpy_prop_collection` takes no slice step: use `range`.

## Walkers and posed kits (`fit.py`)

A kit sculpted mid-stride must be unbent onto the rig's REST pose; moving joints into it adds the kit's pose to every clip.

- Look for a closer rig first: `out/ua/` holds Ultimate Apocalypse models the pack does not use (swarmlord, old_one_eye,
  tyrant_guard, hierophant, lictor_alpha) with their own clips. A two-legged, four-armed kit fits the swarmlord rig.
- Bends: surface distance from the limb's root gives a centre line, a least-squares polyline gives the joints (`limbs.py`).
- Legs go exactly onto the rig's joints so feet stay planted. Arms and tail take the rig's directions but the kit's lengths,
  starting at the kit's own socket.
- Hoof: sculpted size, upright, turned about the vertical only, sole at z 0. Stretching it like a limb gives swollen, tilted feet.
- Hips and tail in one piece: the first segment follows the pelvis at the sculpted angle, then eases into the rig's tail.
- A part lying away from the rest: check whether an alternative part is already in place, then try the part's own
  orientation on the centre line. A free 6-axis contact fit finds false seats; judge against the kit maker's pictures.
- David Martin's Swarmlord and Old One Eye kits lie flat for printing, every part apart: use the VOD kits.
- A new model needs entries in a snapshot's `mapping.json` (`models` and the three `units` key forms), not an override: an
  override only replaces a model name that exists.
