<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/stl-models.md. Edit the source, then run tools/sync.py. -->

# 3D-print STLs as unit models

A printable sculpt can become a unit stand-in (`models/override/<model>.tyrm`) without a new rig: keep our model's skeleton
and clips, bake the sculpt's detail into maps. Filmed in the game walking and fighting: Swarmlord, Old One Eye and a Norn (walkers,
`fit.py <model>`, 3-7 min a build, 26-34k triangles). Zoanthrope (floats, `pilot.py`): filmed moving and in a fight.
The historical Norn was the Carnifex’s melee upgrade (`upg_tyr_deffdread_melee`); the current upgrade uses the Tyrant Guard.

## Finding a kit in his library

0. "I have an X", "do we have an X", "use one of mine" means this library first, not Downloads. Never answer "there is none" from a `find` over the share: the hits drown in films, fonts and
   books and `head` cuts them off. The kits' own preview pictures (`Previews/*.png` in the zip, `unzip -p` over ssh) make a sheet for his choice in a minute.
1. Search the catalogue, not the folders: `git pull` in `~/workspace/model-index`, then `docs/catalog.json` (`t` title, `p` paths, `c` maker, `l` terms, `s` bytes, `th` thumbnails under
   `docs/thumbs/`; some fields are missing on some entries, use `.get`). Titles hide the subject ("Keres" = Lord of Change, "the-ultimate-radical-centrist" = winged Daemon Prince), so match
   the paths too and judge by picture: `/usr/bin/python3 scripts/kit_catalog_sheet.py <out.jpg> "<search>"...` draws one labelled sheet.
   He shortens makers' handles: an odd word in a question about models or licences is probably a maker, so match it against `c` and the paths before reading it any other way.
   Asked for a maker's terms, go through ALL of that maker's archives (text files, cards, `.3mf` metadata): one kit can state what another leaves out. Then read his shop and profile pages
   (MyMiniFactory, Cults3D, Patreon, Thangs): a general statement there often covers what the kit leaves open. Say whether the words found are about this kit or the shop as a whole.
   Credit is not permission: with "personal use only" the unit may stay in the private game, but is held out of zip, repository and viewer until the maker agrees or the owner decides knowing the
   terms. Hand him a ready message to the maker, and do not let a release wait for the answer.
2. `ssh srv unzip -l` on the best ones. Wanted: unsupported parts in separate files. Pull only those with `unzip -p` over ssh into `~/.cache/dow4-build/<topic>/kits/`, not whole archives.
3. `/usr/bin/python3 scripts/kit_merge.py <out.npz> <parts>...` joins the parts as they lie, thins them and prints every part's box; then `views.py` (below) with several `.npz` in one call.
   A pile round the origin = laid out for printing, to be seated by hand.
4. A rough seat is enough for a choice: read front and back of each part off a four-view picture, turn all to one facing, put pegs into sockets by the printed numbers, look again.
5. Show him ONE sheet: a row per kit, front and three-quarter view, tinted, name, maker and state of the parts as caption. Say what is only rough or left out, the terms, the work still to come
   (colours, skeleton, clips), and which one you would take first.
6. Note picks, makers, terms and archive paths on the board task, and delete the parts of kits not proposed. Leave out files marked as leaked from a paid shop.

Chaos giants rendered so far, in `Chaos/Daemons/01_HQ/` unless noted; none rigged yet:

- Great Unclean One, reposed (jimjimjimmyjim, CC): one closed body per pose, `walking1.STL` strides; weapons in a 3mf
- Bloodthirster `Manzazuu+Demon+Lord` (jason Andrew, CC BY-NC): parts apart, several heads and weapons; rough seats in `~/.cache/dow4-build/avatars/kits/asm_t2.py`
- Lord of Change "Keres" (Landon Alumbaugh, CC BY-NC): in place except the outer wings
- Keeper of Secrets (Jo_Ba, CC BY-NC-SA): in place, four arms, slight from above
- Winged Daemon Prince (EmanG, no terms in the archive, `Chaos Space Marines/other/`): in place, wings and sword apart

## Four Tyranid units from kits (pattern only)

Treat these builds as historical examples, not reusable Tyranid outputs: their rigs and clips are from withdrawn mods. For the standalone Norn sculpt exception in SKILL.md, start with the assembled, baked `~/.local/share/dow4-nids/norn.glb` (Kaitech, *Space Alien Big N*), not a fresh kit assembly or the original GLB as a drop-in. The library original is `Media/Art/Warhammer 40000/Tyranids/other/kaitech/Kaitech Norn.zip` on `srv`; use the internal title as well as the maker’s name to look up the terms. Keep the archived comparison model in `~/.local/share/dow4-archive/norn-sculpt` and the fitting scripts in `~/.cache/dow4-build/stl` out of clean-ups.

- Zoanthrope, Swarmlord, Old One Eye (sculpts by VOD) and Norn (Kaitech) shipped in the public Tyranid zip, credited in both CREDITS.md. The
  art stays git-ignored in `dow4-tyranids/out/`; only tables are committed.
- Their GLBs are `out/glb/stl_<model>.glb` and `mapping.json` says `"source": "stl_<model>"`: with the old source name a pack rebuild
  would convert the old mod's model over them. `pack_models.py <repo> <model>` rebuilds them. `pack_paint.py` cannot: their `.paint` files come
  from `~/.cache/dow4-build/stl/paint_stl.py` (by hue: bone, purple, green).
- `~/workspace/local-tyranids-stl` (branch `stl-local`) was the local-only home before; not needed any more.

The owner's collection: `Media/Art/Warhammer 40000/<faction>/` on the file server (Tyranids 33 GB). In
`Tyranids/other/VOD/*.7z` the kits have separate parts lying in place. Pilot script, GLB and picture:
`~/.cache/dow4-build/stl/`.

Art policy: a sculpt is other people's work: local only unless the owner says so for that unit or pack (he did for the four above and for the whole
Custodes pack). What goes out is the finished, baked model; original STLs never enter a repo or zip, and unpacked copies are deleted after the build.
`CREDITS.md` names kit, maker, page and licence; CC BY-NC-SA also needs a link, a note of our changes and the same licence on the converted model.
Kits whose maker forbids sharing stay out; kits with no licence found go in and are listed as such, in the notes too.
Before telling him a kit's maker or terms are unknown, read the text files inside its archive (`unzip -l`, then `LICENSE.txt`, `README.txt`,
`attribution_card.html`; a `.3mf` has `<metadata>` fields): the archive usually names maker and licence.
Where the terms differ per kit give him one table (kit, terms, may it go public), publish what the terms allow, and offer a short message to the
maker for the rest: free non-commercial fan mod, converted game model only, credit and link, no print files.

| Chaos leader kit | Maker | Terms |
|---|---|---|
| Magnus | SebTheis, Thingiverse 3102374 | CC BY-NC-SA 3.0: may ship with credit, link, list of changes, same licence |
| Fulgrim | terxpl, Cults3D | private use only |
| Mortarion | loveofthegame, Cults3D | private use only; both he and Fulgrim ship in their packs, settled by the owner: do not raise it again |
| Abaddon | Alexander Domenech Muñoz (`abaddon/b`) | file says only "cc", variant and page not found: his decision |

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

Genestealer Cults kits (`Genestealer Cult/`, 42 archives, leaders in `other/VoD/`): roster, verdict and licence per kit in `dow4-factions/docs/genestealer-cults-plan.md`; sheets
and the unpack-and-render script (`go.sh`, reads single parts out of the zips over ssh) in `~/.cache/dow4-build/gsc/`. No kit for Aberrants or Metamorphs.

Guard kits lie in `Imperial Guard/<01_HQ ... 08_Lord of War>/`, not in the nearly empty `Astra Militarum/`. The file name starts with the regiment and unit
(`Krieg - Combat Engineer Squad_...`, also `DKoK`, `Kreig`, `trench`, `shovel`): search for all spellings. About 60 are Krieg: infantry, Grenadiers, Engineers, Death Riders,
heavy weapons, leaders, carriage crews. Known by file name only; long coats and wide strides are the risk on a borrowed skeleton.

- A licence with ND (no derivatives) rules a kit out of any download: a rigged game model is an altered version.
- VoD zips hold each part twice, the second with a leading `_` = with print supports: leave those out before rendering, or the sheet is unreadable.
- An STL that imports with 0 faces and no error: compare the header's triangle count (bytes 80-83) with (file size - 84) / 50. Where they differ write
  the real count into the header of the COPY; Blender then loads it. Check the face count of every part before judging a kit.
- Pull one kit at a time and delete it after its render: `ryza` is nearly full and other sessions' runs swing its free space by 10 GB and more.
- `kits.py` + `sheet.py`: give `sheet.py` an output name ending in `.png` and keep the json beside it as `<name>.png.json`, else saving fails.

Short, stocky figures on a human rig (`dow4-votann/art/`, public, own README; Hearthkyn pilot): choose the scale so that the kit's LEG is as long as the
rig's, not its height; feet and stride then fit without stretching, `hipx` sets the hips wider, the mapping `height` brings it to size in the game.
`left_hand` in `kits.py` keeps the second fist on a two-handed gun in every clip (its place on the gun is taken from the sculpt, two-bone reach, lets go
softly where out of reach); `on_floor` lifts thick bodies that sink in borrowed die clips. A rig's bone can carry a blank at the end of its name
(`'bip01 head '` in `storm_trooper`): the head then stays behind in clips while the rest pose looks right. Seat parts from peg spacing and socket
centres read off `grid.py` pictures of the single parts: the first try fitted. Lobby values: check every pack.json right before the first commit, a
value noted in a plan can be taken by another session by then.

## Scrubbing maker identity from a model archive

To remove a maker's name and credits from a sculpt archive (retiring a kit, or before it goes public), sweep every file by type — the name hides in a different place per format:

- Rename the archive file itself; the maker's name is often only in the filename. Inside a kit zip the credit is usually a logo baked into a promo/cover image (`cover.png`, `Previews/*`), not text: view it, then `zip -d <zip> <entry>` to drop it. Entry names and STL headers are usually generic ("Exported from Blender", "CHITUBOX_Engine_export").
- .blend: `zstd -dc` to decompress, then grep; also open in Blender and list `bpy.data.texts` plus image/action/object/material/collection names.
- .glb: check the JSON chunk (`asset.copyright`, `extras`, node/mesh/image names) AND the binary chunk for embedded PNG `tEXt`/`iTXt`.
- .png: walk chunks for `tEXt`/`iTXt`/`zTXt`/`eXIf`. .paint/.tyrm: gunzip and scan.

Ignore binary noise: mesh/animation floats, BC-compressed textures and chitubox projects throw random byte runs that match a short maker name case-insensitively. Only printable-context text and real datablock/entry names count — a raw `grep -i <name>` over a blend or tyrm reports false hits; bound the match to printable characters (`[ -~]{0,30}<name>[ -~]{0,30}`).

To leave a clean keepable model, re-export a GLB from the blend through `tools/blender.sh` (animations + embedded textures) and verify the new file's JSON and binary chunks; the already-exported GLB is usually clean even when the source zip is branded. Scrubbing branding is not deletion: keep the kit and fitting scripts the owner has set aside.

## Inspecting a model file (GLB / .tyrm)

`scripts/model_inspect.py <file.glb|file.tyrm> [...]` prints, without a viewer or numpy: GLB mesh vert/tri counts, material texture wiring (base/normal/metalRough/occlusion/emissive -> image names), animation names and skin joint counts; TYRM joints/textures/verts/tris and clip names/fps/frames/loop; plus a credit scan bounded to printable context. Give it a GLB and the released `.tyrm` together to check the GLB covers every clip and texture the game model uses (it reports missing clips, extras, and whether tri counts match). A complete game material wires baseColor, normal and metallicRoughness+occlusion (the shared ORM); emissive is optional. The TYRM byte layout it parses is documented in `dow4-factions/tools/glb2tyrm.py`.

1. Run `/usr/bin/python3 scripts/model_inspect.py <supplied.glb> <archived.glb> <live.tyrm>` on the files available. Measure before decimating: an archived GLB with game-scale triangle counts and wired normal/ORM maps may already be the finished bake. Keep its UVs and maps rather than decimating it again and losing silhouette. Inspect the live override separately; it may be built from a different source. Triangle counts can rule out a match, but equal counts do not prove it.
2. Compare a supplied GLB to the credited archive. If `sha256sum` differs, parse the GLB 2.0 chunks and compare parsed JSON and the BIN chunk separately. In Python, read the JSON chunk length with `struct.unpack_from('<I', data, 12)[0]`, decode `data[20:20+n]` with `json.loads`, and compare all chunks after `20+n` byte-for-byte for self-contained GLBs. If removing only `asset.generator` makes the JSON match and all remaining chunks match, the exporter label changed but the embedded geometry, textures, skin and animation did not. Confirm the maker and rig source against the archived pack’s credits; filenames and raw binary text hits do not establish attribution.
3. Treat approval of a sculpt as approval of geometry and appearance, not of an embedded rig or clips. If the rig is out of scope, rebind the mesh to an allowed skeleton, generate new skin weights and export only approved actions. Inspect the output before it reaches the packer.

- A connected-shell count over a baked GLB's shared vertex indices fragments into thousands of tiny "shells" at every UV-atlas seam: that is one skinned mesh / one draw call, not thousands of parts. Judge completeness by material wiring + clip coverage, not shell count.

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
- A kit model needs cards of its own too, or the unit bar and lobby keep showing the pack's model: `out/override/cards/<model>.png` (square) and
  `out/override/cards/cut/<model>.png` (source of the tall card and the unit panel). `~/.cache/dow4-build/legions/yawcards2.py` + `leadcrop.py`:
  for winged leaders the cut picture is a close crop of the upper body with faded edges, else the wings push the body out of the tall card.
- Decimated parts are cached in `low/`: a new paint job is one 5 min bake.
- The owner keeps a kit model as an override beside the pack's model (`out/override/models`, and on mars), and asked for Angron as a separate public zip:
  `DoW4WorldEaters-Angron-optional.zip` on the world-eaters v0.4.0 release holds only `models/override/angron.*` and a README with credit and removal offer.
  Other kits go public only as far as their terms allow (table above). A new release of that pack needs the optional zip uploaded again.
- From local override to the pack's own model: `~/.cache/dow4-build/magnus_public.py` is the pattern. `"source": "stl_<model>"` with the override's
  height, speed and clip names in BOTH `mapping.json` and `sources.json`; drop the model's row from `art.tsv`; GLB to `out/glb/stl_<model>.glb`; move the
  old `.tyrm`, `.paint`, cards and portrait out of `out/`; new cards and portrait in; `pack_models.py <repo> <model>`; `pack_check.py`. Credit, link,
  changes and licence go in the pack README, `CREDITS.md` and the release notes, and the old "stand-in" sentences come out. Then test WITHOUT
  `OVERRIDE=1`: with it the game still loads the local copy and proves nothing about the download.

- All parts lie in place except the right wing and its `Arm1`, which the maker re-saved centred; `seats.json` holds their shifts. `seat.py` finds
  such a shift by FFT voting of facing surfaces: check it on a part that is already in place (it must answer zero) before trusting it.
- Every part is one fused shell: weapon, fist and arm together, leg armour with the leg. `zones()` in `paint.py` cuts axe and sword by coordinates.
- He is in a lunge with the left hoof on the (separate) rubble base: without the base that hoof hangs in the air until the legs are unbent.
- `paint.py -- before|after|low <res> <samples> <views>` renders pack model, sculpt and a 34k game-weight bake on one stage.
- Decimate from the original STL, not from a vertex-clustered light mesh: those have non-manifold edges and stop at 1.2 million triangles unseen
  (print the count). Join the low parts BEFORE `smart_project`: across separate objects the UVs overlap and parts bake over each other.

## Vehicles from print kits (hovering tanks, jetbike)

Worked example: `~/workspace/dow4-custodes/art/vehicles/` (`vehicle.py` builder, `vkits.py` one table per kit: placement, paint zones, bones, clips).
`build.sh <model>` on `mars`, about 1 min a model. Seen in the game; the Coronus only in photos, not in a fight.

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

Wheeled vehicles and hover trikes: `~/workspace/dow4-votann/art/vehicles/` (copy of the Custodes set, extended; `full.sh <model>` = bake, check, install).
Not seen in the game yet.

- Before turning anything, compare face normals of a loose part and its seat (`flats.py`): one maker files every part in the pose of the hull, so a
  shift alone seats it. `loops.py` gives the middle and size of every rim and recess; pad in recess, stub in hub then fit to about 0.1 mm.
- Judge seats in `over.py` (coloured cuts through all placed parts) and `view.py` (close-ups from any side) before any bake.
- A folder marked untested may hold the whole assembled hull (Hekaton `Whole.stl`): it saves seating the cut sections.
- `slice` cuts a wheel off its axle and closes the cut; `copies` reuses one baked wheel for all (turned 180 degrees for the other side, never mirrored).
- Wheels are children of root, so they stay on the ground while the hull moves; `round.py` finds the axle, whole turns close the loop. Different radii:
  take whole turns for both (9 in front, 8 behind). `moveSpeed` = tyre circumference x turns / clip seconds.
- Broken STL header: a count of 0 or a little below the real one needs the same repair; the extra triangles are loose crumbs, drop them by shell.
- `thin.py` first (300-400 thousand faces a part): every later step runs in seconds instead of minutes.

## Walkers with rigid armour (dreadnoughts)

Worked example with its own README: `~/workspace/dow4-custodes/art/dreads/` (Achillus, Telemon; both filmed in battle).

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
- Before calling a one-file kit fused, count its closed shells: arms, coat, legs and pack often only touch. `dow4-votann/art/split_iron.py` writes one STL per
  piece, so arms move freely and nothing has to be cut by distance.
- Ball-and-socket kits: fit both sphere centres (`dow4-votann/art/pegs.py`) and put socket on ball; look at zones and weights with `tint.py` before the first fit.
- Sleeves that touch the coat share faces after decimation: `fit_heroes.py` carries each vertex's sculpted place through the thinning and takes weights from
  there. Bare arms get their weights by distance along the skin from the wrist, else the armpit tears.
- A borrowed death that ends badly can be replaced by one of another rig: `borrow()` (turns per bone), `settle()` (rests on pack and pads), `lie()` (weapons may
  dip into the ground) in `kits_heroes.py`. `sculpted()` keeps the maker's arm pose in idles, `level()` brings a heavy gun down in a pistol clip.
- Kit in one piece (Sisters, Trajann): role `fused`; arms are cut out by distance to the arm bones, the head by height. Close the surface
  (voxel remesh) BEFORE cutting a part away, never after: cut first and the remesh throws the open shell out.
- Touching parts (plume on axe, blade on pad) grow threads between two bones: drop the faces that bridge far-apart bones.
- The GLB exporter writes only actions on NLA tracks. Loop names must contain idle/move/run/walk.
- Pink base models = `.teamcolour` files without `badge_name`/`banner_name`.
- Judge a sheet of rest, idle, run, strike, death per model before the game; then `UnitFilm`.
- Films: `UnitFilm=<unit id>=<model>` needs the MODEL name (`custodian_guard`), not the unit stem; `unit_film.sh` passes the stem, which only
  works where both are equal (heroes). "no such unit, left out" and 0 frames is that fault.
- Squad leaders cheaply: copy the trooper's `kits.py` entry, swap head/arm/weapon parts of the same maker's kits, plume and crest in white. Add the
  model to `pack/sources.json` too, else `pack_cards.sh` makes no card for it. Mapping keys `spm_<unit>sgt*` and `mod_spm_<unit>sgt*`.
- `UnitFilm` of a squad takes the TROOPER's model name; with the leader's name it says "not drawn, left out" though he stands there.
- `aim_check.py` "looks +180 degrees" on a turret = it fires out of its back: `"front": 180` in `aim`. Prove it with `SpawnStructures` +
  `StructPositions` beside a `UnitFilm` fight and look for the barrels, not only at the log.
- Set `moveSpeed` for EVERY walking model: without it 3 m/s is assumed and an infantry run made for 6 m/s whirls at double speed.
  `dow4-custodes/art/footspeed.py` measures all move clips of a pack at once (real foot bones, not `marker_foot`).
- A `moveSpeed`/`runSpeed` that was measured right can still race: divide the unit's real speed (`speed a -> b` lines in factions.log) by it and count steps a second.
  Above ~1.3x or ~3.5 steps the walk looks like scurrying; a small walker on a fast donor needs more height or a longer stride, not another number.
- Size infantry by the helmet WITHOUT plume, spear or wings against the donor's (stock Intercessor 2.44 m, Terminator 2.56, Redemptor 6.8, Invictor 7.2): `height` is the
  whole box and hides that a figure is only marine-sized.
- `mirror=True` in `kits.py` puts sword and shield into the other hands. The model's own clips look right, but `SyncMoves` copies the donor limb by limb, so in paired
  moves the shield cuts and the sword blocks. Check which hand holds what against the donor before the first film.
- Walkers get `clip length / action duration` as attack speed, never below 0.6x: a donor action of 3 to 4 s turns one 1.7 s blow into slow motion. Look at the longest
  `close combat ... STRIKE` durations in the log, not only at the usual one.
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
   (`tools/pack_cards.sh <pack> <model>`; it draws the cards of ALL models again, slightly different: put the others back). An old `.paint` follows the old texture layout and would smear the army colours; none at all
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
- Ball-jointed kits: never seat by contact or by eye. `~/.cache/dow4-build/stl/balls.py` fits spheres to the balls of the limbs and the sockets of
  the body; every pair must give the same shift (Swarmlord: six pairs within 0.14 mm). The contact fit had put his torso 14 mm too low, so
  that the head floated over an empty chest bowl, and it shipped in 0.3.1 and 0.4.0. An empty round socket in the finished model = a wrong seat.
- `pivots.json` holds the ball centres: `fit.py` turns neck, shoulders and torso about them. `HIPS` in `fit.py` = tail pieces that hold the hips too
  (first share on the pelvis), else the waist opens in the clips. `rename_clip.py` renames `fb_charge_forward` to `run_charge_forward` after a build.
- Check a finished walker with `cull.py` (back faces culled as in the game, five views per clip) and look at the FRONT close up; the side
  and game views hid the fault. `drift2.py` lists how far each limb's joint leaves the body part it sits in, per clip: over about 7 % of the height shows.
  Old One Eye's front arms leave the shell by 31-36 % in `move_all_1` (collarbones swing on the rig, the shell does not): open.
- David Martin's Swarmlord and Old One Eye kits lie flat for printing, every part apart: use the VOD kits.
- A new model needs entries in a snapshot's `mapping.json` (`models` and the three `units` key forms), not an override: an
  override only replaces a model name that exists.
