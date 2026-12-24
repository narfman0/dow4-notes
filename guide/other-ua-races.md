<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Other UA races (survey done; shared pack plugin started)

More races go into the shared pack plugin `~/workspace/dow4-factions` plus one pack repo per race
(`dow4-eldar` first), not into the Tyranid plugin. Read `references/faction-packs.md` first: the
user's race order, pack format, test keys, what is and is not proven, and the ModKit review.

Read `~/workspace/dow4-tyranids/notes/ua-races.md` first: the eight UA races DoW4 lacks (Chaos
Marines, Daemons, Eldar, Dark Eldar, Tau, Sisters, Guard, Inquisition Daemonhunters), measured,
with a donor proposal and the plugin work a second race needs (the plugin is written for the one
Tyranid/Ork pair; no other donor faction has run a battle yet). Data in `out/ua-survey/`: `<race>.json`
roster (squads, where built, costs, hit points, armour, weapons, model file), `report.md`/
`report.json`, `automap/<race>.json` draft clip tables, `xrefs.json`, sample sheets.

Bringing a race's art over, in order:

1. Roster: `tools/ua_roster.py src/ua/install <scratch>/ua/survey out/ua-survey`. It parses the
   attrib `.rgd` files (keys are Jenkins lookup2 hashes; names come from the `["key"]` strings in
   the `.lua` files beside the `.rgd`). Vanilla races keep part of their attrib and models in the
   Soulstorm SGAs: extract `attrib/` and list the Whm archives with `tools/sga_tool.py` first, and
   extract the needed `.whm`+`.whe` (and `team_colours/`) before converting.
2. Probe: `tools/ua_probe.py` loads many models in one Blender (bones, clips, errors, ~6 s each);
   `tools/ua_survey_report.py out/ua-survey` joins it with the roster and says which models fail
   to load and which get idle/move/melee/fire/die by name. About 2 % fail in blender_dow (two
   parse-error kinds); use the sibling model. Tanks, skimmers and aircraft need no move clip.
3. Pick ~15 units / ~10 buildings (the donor's shape, not UA's 35-56 squads), then convert each:
   `tools/convert_whm.sh <whm> <out.glb> <teamcolour> --bake all [--vis a,b] [--xref "$(python3
   tools/xref_spec.py out/ua-survey <art/ebps/... .whm>)"]` (loader root scratch `ua/dowroot2` =
   dowroot + Chaos_Daemons).
4. Render `tools/render_sheet.py -- OUT.png 300 <glbs>` and LOOK before calling a conversion good:
   `UA_CONVERT_OK` and the JSON report said success while half a sample set had black parts and
   two models had lost their hulls.

Rules for step 3:

- `--bake all` always, outside the already-made Tyranid set: the default per-material bake also
  bakes into the active image node of every other material on a shared mesh, which can be its own
  diffuse; that texture is wiped and the material comes out black with a false alpha flag. Still
  unexplained with `--bake all`: Wraithlord body, patches of the Hammerhead hull.
- `--xref` whenever `xrefs.json` lists the model: about a third of non-Tyranid unit models keep
  their animations in another model (`.whe` XREF) and otherwise convert with only `vis_*` clips.
  It works by feeding the lender's FOLDANIM chunks to the borrower's own `WhmLoader`
  (`CH_FOLDANIM`): keys are absolute bone transforms matched by bone name. A borrowed clip lists
  the lender's meshes, so it must never choose the default visible meshes.
- `--vis` by hand per unit: UA packs every wargear option into one model (up to 170 meshes, 311
  clips) and the automatic default look then exports everything at once.
- Every clip is exported and sampled per bone: 10-16 min for the largest models.
- Parallel Blender runs need one `BLENDER_USER_RESOURCES` copy each (scratch `ua/bres_w0..5`): a
  factory reset reinstalls blender_dow's Pillow wheel in place and a second process then dies with
  "cannot import name 'Image' from 'PIL'". In a one-process batch, reset once, then remove
  datablocks by hand between models instead of another factory reset.
- Voices (`sound/speech/races/<race>` in the Locale speech SGAs, UA and Chaos_Daemons), unit
  icons (`art/ui/ingame/<race>_icons`) and 8 team colour schemes per race exist for all eight.

Other sessions work in `dow4-tyranids` at the same time (uncommitted `plugin/` edits, new files
appearing mid-task): check `git status`/`git log` before and after, keep changes to tools additive
with defaults unchanged (prove it: reconvert one Tyranid model and compare the GLB bytes), stay
out of `plugin/`, and commit with explicit paths only. New untracked files may get swept into the
other session's commit; say so rather than recommitting.

Nexus mod 13's file is "DoW4 UA FactionPacks" (UA Guard via ModKit): check it for new UA races
before building one.
