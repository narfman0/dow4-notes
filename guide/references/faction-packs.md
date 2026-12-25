<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/faction-packs.md. Edit the source, then run tools/sync.py. -->

# Faction packs: more races through one shared plugin

For adding the Ultimate Apocalypse races DoW4 lacks, after Tyranids. Read with
`~/workspace/dow4-tyranids/notes/ua-races.md` (survey, donor proposals) and
`~/workspace/dow4-factions/docs/native-faction.md`.

## User's plan

- Mirror the Tyranid work for every remaining race. Order: Eldar first, Imperial Guard skipped
  (a ModKit Guard pack exists on Nexus), Chaos last (he expects official Chaos soonest).
- Third-party art, icons and voices stay out of git and out of anything published.
- Split of work told to the user: the agent writes the plugin, pack data and converter tooling;
  running the art conversion is handed to him as one batch command per race on his own copy.
  Do not silently change that arrangement; ask if it should change.

## Repos

- `~/workspace/dow4-factions`: shared plugin (`DoW4Factions.dll`, id `narfman0.dow4.factions`,
  config `narfman0.dow4.factions.cfg`), started as a copy of the Tyranid plugin at its public
  release with the Tyranid-only parts removed (resource, HUD, voices, tint). It is built to sit
  beside the installed Tyranid plugin, not replace it. `tools/build.sh`, `tools/testrun.sh`.
- `~/workspace/dow4-<race>` (first: `dow4-eldar`): one pack per race. `pack/` holds the
  publishable JSON, `out/models` and `out/cards` the private art.
- Check `git status`/`git log` in both before relying on any of this: they were new and
  uncommitted when this was written.

## Pack format (`pack/`)

- `pack.json`: `id` (2-8 lower-case chars, becomes the infix `_<id>_`), `name`, `value` (lobby
  faction value, 8-30; 7 is the Tyranid plugin), `donor` (`SpaceMarine`, `Ork`, `Necron`,
  `AdeptusMechanicus`), `heroes` [{`id` `unit_<id>_x`, `donor` stock hero unit id, `name`,
  `blurb`, `card`}]. `//` comments allowed.
- `units.json`: `units` [{`id`, `donor`, optional `squad`/`hp`/`speed`/`damage`/`cost`/`time`
  multipliers, `card`}], optional `buildings` {`hp`,`cost`,`time`}.
- `mapping.json`: same shape as the Tyranid `data/mapping.json` (donor model -> own model, clips).
- `names.json`: `names` {text key: text}, optional `words` [[from, to]] to reword donor texts.
- `models/*.tyrm`, `cards/<model>.png` (`faction.png` = lobby icon).

## How the plugin generalises the Tyranid one

- Every pack is its own lobby entry; `Game.SetupBattle` turns the value into the donor faction
  and assigns the slot to the pack (`Packs.ForSlot`). `FactionExtensions` helpers are patched
  only while the lobby is open, as in the Tyranid plugin.
- Twins are made per pack the first time it is used: donor infix -> pack infix (or the
  `units.json` id). One translation function serves all packs: an id asked in donor terms or in
  any pack's terms becomes the asking slot's id, and falls back to the donor id for other slots.
- Selection of donor data is by `SimulationData.Faction == donor` for units, structures,
  construction options and upgrades, and by infix for research, stratagems and abilities.

## Test runs

`tools/testrun.sh <scenario id> <seconds> <out dir> key=value...` installs the DLL and packs,
runs AutoPlay, fetches `debug/` into `<out>/factions/`, removes only its own plugin.

- env `PACKS="<pack repo> ..."` (default every `../dow4-*/pack/pack.json`), `EXTRA` (AutoPlay
  fields, e.g. `{"mode": "lobby"}`), `WAIT` (seconds to wait for a busy host), `KEEP=1`.
- keys: `LobbySlots=1:eld,4:eld` (pick the pack in the lobby list), `Slots=3:eld` (a slot already
  playing the donor faction plays the pack, no lobby value), `HiveTrace=true`,
  `HiveSkip=unit,structure,construction,upgrade,research,stratagem,ability` (kinds that get no
  twins), `DumpFaction=SpaceMarine` (writes `debug/dump_<faction>.txt`, the donor's ids: read it
  before mapping a pack), `Census=true` (twin table `debug/twins_<id>.tsv`, text/image keys).
- To rule the user's installed Tyranid plugin in or out, move `plugins/DoW4Tyranids` to
  `BepInEx/DoW4Tyranids.aside` for the run and move it back in a shell `trap ... EXIT`; never
  delete it.

## State of evidence

- Seen working: pack loading, two slots picking value 8 through the real lobby with the pack's
  commanders, Space Marine twins registering (115 units, 24 structures, 9 construction options,
  118 upgrades, 49 research, 8 stratagems, 80 abilities; no shared sub-objects; ~0.4 s).
- Not yet seen: a battle that starts with a pack on any donor other than Ork. The first test
  series died during load, and so did the same start without the plugin, so it proved nothing
  about the twins. Get a passing baseline first (see the crash rule in SKILL.md).
- `tools/ua_convert.py` in this repo has extra options `--show a,b` / `--hide a,b` (explicit
  mesh lists instead of the `vis_*` heuristics), `--clips a,b` (export only these clips) and
  `--allparts 0`: written, never run.

## DoW4 ModKit 0.5.0 (Nexus 12), read from source

Source and the UA Guard pack are unpacked in scratch `modkit/` (zips in 9900x `~/Downloads`).

- It is a config loader: JSON packs of ops (`addFaction`, `cloneUnit`, `cloneStructure`,
  `setRecruits`, `setResearch`, `addConstructionOption`, `aiProfile` with an id remap, `setText`,
  `setUnitMesh`, `setUnitVisual`, `setStructureVisual`, starting units/structures).
- Build lock: faction and clone ops check `GameBuild.IsCurrentAudited`, true only for
  `6938.118397` and `6968.118629` (from `version.txt`). `Compat/AllowUnknownBuild` bypasses only a
  pack's own `gameBuilds` list, and one part compares a native function address per build. On a
  later game build expect its faction packs not to apply; check Nexus for a newer ModKit before
  concluding either way.
- Models: infantry are meshes bound to a stock avatar by bone path hashes and play stock clips;
  vehicles are hull/turret/barrel meshes on a stock vehicle. No own skeleton or own clips, so it
  cannot carry non-humanoid or DoW1-animated models. Its infantry skinning is the better route
  for humanoids later.
- `addFaction` takes values 6-9 only (four factions) and gives them no faction resource.
- Use it as a hook map and a pack-format reference, not as the runtime for this work.
