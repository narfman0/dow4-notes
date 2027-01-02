<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/dow3.md. Edit the source, then run tools/sync.py. -->

# Local model overrides from Dawn of War III

Players run `better_models.py` in dow4-eldar; it calls `dow4-factions/tools/better_models.py`, whose `SOURCES` list picks the
first game whose table (`battlesector.json`, `dow3.json`) knows the pack. The `sm2` branch edits the same script: merge by hand.

- `tools/dow3_files.py` reads archives, meshes, pictures, Havok; `dow3_glb.py list|show|convert` one unit; `pack_dow3.py <repo>
  <game>` everything in `dow3.json`, `--dry` checks names. Output: `<repo>/out/dow3/*.glb`, `<repo>/out/override/models/`.
- Python with numpy and UnityPy: `~/.cache/unitypy-venv/bin/python`. Whole Eldar set: under a minute.
- Not in that game: Storm Guardian, Swooping Hawk, Fire Dragon, Warlock, Avatar, jetbike, War Walkers, Wave Serpents.
  Buildings convert too (7 bases, listening post, gun platform) but are not in the table.

## Format traps

- Weights and normals are stored blue first (channel order 2,1,0). Wrong weights look fine at rest and tear in motion:
  always render a run and an attack, never only the idle pose.
- Vertices without a joint element are rigid: all on the first bone of the mesh's table.
- Keep only the lowest LOD number and parts without a number; drop `wrk_` (wreck) and `dmg_` (damage) parts.
- Bone names differ in case between `.rgm` and `.rhka`. Left-handed space: mirror X.
- Clips with blend hint not 0 only add to another clip; never use them as body clips.
- Death clips throw the body up to 7 m and let go of the weapon: `settle()` keeps both in place.
- Normal map: x in alpha, y in green, glow in red. `_ptn` r/g/b are the player colour zones (`tint`); paint that is in the colour
  picture itself needs `swap` (hue range to colour).

## Blender reference shots

1. Reuse `<pack>/out/dow3/<model>.glb` for a quick look; do not rerun the game or reconvert the pack just for a comparison. Check `tools/dow3.json` for the unit's orientation, selected meshes and idle action.
2. Run `tools/blender_away.py -b --python-exit-code 7 --python <script> -- <glb> <out_dir>`. Follow `tools/render_portraits.py` for glTF import, Workbench base-color texture selection and action setup. Freeze one frame of the idle action in its armature object slot. Orbit orthographic cameras front, back and both sides, with a three-quarter view if useful. Frame from evaluated mesh vertices projected into each camera plane so crest, boots and props fit. Render transparent PNGs.
3. Crop by alpha with Pillow and composite onto a common neutral background. Use one scale across turnaround shots; when comparing to a provider preview, match visible height, align feet and label the different source, pose and lighting. Open the final sheet and check every angle before sending. This verifies the local render, not Tripo output, animation or gameplay.

## Looks in DoW4

- Blender renders come out darker than the game: bone `e8dcc0` blew out to white there, `c4b89c` was chosen instead; the
  Scorpion needed gain 0.75. Judge colours on game photos.
- `aim_check.py --override` reports 18 degrees for the Falcon turret: a false alarm, its one gun sits beside the turret's centre.
- Showcase run: snapshot repo with `out/models/override`, then `boxmatch.sh eld <run> Showcase=eld ShowcaseOnly=units`. Some
  photos are hidden by scenery; swap those units' places with `UnitPositions=x;y|...` (order = the "spawned" lines in factions.log).
- For a source-choice question, check the existing `docs/better_models.jpg` before scheduling a new run. Check visible models against `tools/dow3.json`, not the number of crops: say which entries are obscured or missing and label which side is current. To make or refresh the README comparison, use two runs with the same `UnitPositions`, one without `override/`, then crop side by side (`~/.cache/dow4-build/dow3shots/pairs.py`). Use game screenshots for that sheet, not Blender renders. Match photos by `_<model>_Idle.png`, or `wraithlord` also finds `wraithlord_dcannon`.
- Judge colours on the full photo of every unit, not a few crops: "fixed" was once reported while the Falcon was still white.
