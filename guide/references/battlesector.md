<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/battlesector.md. Edit the source, then run tools/sync.py. -->

# Battlesector models as local overrides

User's decision: UA models stay the default he distributes; scripts that make better local stand-ins from the player's
own Battlesector go in the repo, the art never. Touch only the base game (Tyranids, Blood Angels) and DLC he owns
(Khorne daemons, Tau, Sisters): every faction's files ship whether bought or not.

## Use

- Game: `~/.local/share/Steam/steamapps/common/Warhammer 40000 Battlesector` on `ryza`. Python with UnityPy:
  `~/.cache/unitypy-venv/bin/python`.
- The tools and the plugin's map support are on `main` of `~/workspace/dow4-factions` (pushed).
- `tools/pack_battlesector.py <pack repo> <game folder> [model...] [--dry]` -> `<repo>/out/override/models`.
  Pairings, scale, lift, moveSpeed, weapons and clips: `tools/battlesector.json`, keyed by pack id; its `_none` lines
  name the units that game has no match for.
- `tools/battlesector2glb.py list|show|convert <game> ... --faction tau|khornechaos|adeptasororitas|tyranid`; `show`
  prints meshes, weapon slots, weapon names and clips.

## Adding a faction

1. List every unit prefab with its meshes, triangles and clips. Store texts and bundle names miss units.
2. Render all prefabs in their idle pose on one sheet with our own portraits, and pair by looking: names mislead (our
   Tau `shasui` is their Cadre Fireblade, our `juggernaut` their Bloodcrusher).
3. Fill `battlesector.json`, then `--dry` until no clip, slot or weapon is reported missing.
4. Build, set `scale` from the idle height beside our model, `lift` for hovering units, and `moveSpeed` from the
   planted foot's speed in the move clip at that scale. Rebuild after every table change.
5. Render idle, move, melee and fire of every unit and look at all of them.
6. `git ls-files` must show no `.glb`, `.tyrm`, `.bundle` or picture before a commit.

Report to the user: a picture of ours beside theirs, how many of each pack's units are replaced, which stay on UA
models, and what has not been seen in the game.

State: 11 Tyranid models seen in the game; 16 Tau, 17 Sisters and 6 Khorne daemon models checked in Blender only. No
Tzeentch, Nurgle or Slaanesh daemon exists there, so those (Horrors first) need own sculpts, which can be distributed.

- For players: `better_models.py` in the tyranids, tau, sisters, daemons and chaos repos calls
  `dow4-factions/tools/better_models.py`: finds both games in the Steam libraries,
  offers `steam://install/1295500`, asks about ownership and licence, makes its own venv, installs into
  `packs/<id>/models/override`, `--check`, `--remove`. DLC ownership is not on disk anywhere: it has to be asked.
  Eldar, Dark Eldar and Inquisition have no script: that game has nothing for them. Test it with `--dow4 <fake folder>`,
  never against the real install.

Black Legion (owned): `--faction blacklegion`, 17 variants converted and rendered whole. Weapons are part of those meshes: do not
list `weapons` (`attach` finds nothing to hang), look at a render instead. `battlesector.json` has one `faction`/`dlc` per pack, so
adding it to `csm` beside the Khorne prince needs both per model first. Unit by unit: `dow4-factions/docs/chaos-legions-plan.md`.

## Layout and traps

- Hand weapons are NOT in the unit prefab: they are `/Weapons/<Name>.prefab`, hung with no offset on the joint of the
  unit's `weaponSlots` script entry. Render every unit: bare hands are the only sign that one is missing.
- Resolve a script's object references in the file the SCRIPT lives in (`c.assetsfile`), not the prefab's: with
  several bundles loaded the path id is otherwise looked up in the wrong file.
- Put Python that opens a bundle in a script file: the terminal guard refuses a command naming a file over 1 MiB.
- Shared parts sit in other bundles (Rhino hull in `bloodangels`, tank pictures in `imperiumshared`). An error
  `File cab-... not found` names the missing file: search the bundles' `env.cabs` for it and add that bundle in `load`.
- Bind-pose height is not standing height. Set `scale` from the idle pose and the body, not from a box that includes a
  raised gun or pole on our own model.
- Some move clips really travel (Soul Grinder 5 m): `in_place` removes it. Many run clips step at 8-19 m/s; the plugin
  slows a clip to 0.6x at most, so the fast ones (hounds, bloodletters, commander) will slide a little.
- `_S` is metal (sRGB) in RGB and smoothness in alpha; `_N` is DXT5nm.
- Judge in Blender: idle, move, melee, fire of each unit beside our own portrait.
