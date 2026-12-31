<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/art-sources.md. Edit the source, then run tools/sync.py. -->

# Art from other games

- Where the games are: Space Marine 2 and Battlesector on `9900x` ONLY; Dawn of War III installed NOWHERE (removed at the owner's word, he owns it:
  install it again, 31 GB, before converting or redoing an Eldar model); the SM2 Mod Tools on `ai` only. "Installed on `ai`" further down is out of
  date for all three games: read the first two from `9900x` (copy the few files needed, or run the converter there). Converted models in each pack's `out/override` are unaffected.
- Never delete `steamapps/common/DawnOfWar4` on `ai`: it is a link to the test sandbox's game (`~/dow4-test/game`). Proton Experimental and
  SteamLinuxRuntime_4 there run the sandbox too.

- Video proof of units in the game: `references/unit-film.md`.

- New units through an upgrade of an existing one: `references/unit-upgrades.md`.

- 3D-print STLs (own collection): `references/stl-models.md`. For units neither Battlesector nor SM2 has.

- Space Marine 2: first candidate for a local-override converter (art policy: SKILL.md, "Factions and units"), never a
  shipped art source. Installed on 9900x (94 GB, app 2183900; skip the 133 GB 4K DLC). Its EULA forbids extracting
  assets: extracted files are for private use and never published. NOTES about it are public (user's decision): only
  Saber's own material (models, textures, clips, sample files, renders of them) stays out of every repo. Converter
  code is public in dow4-factions (approved). Nexus game id 6771.
  - Brief (tools, formats, steps, licence): `~/workspace/dow4-tyranids/private/sm2-extraction.md`. Triangle counts per
    LOD against DoW4: `sm2-poly-counts.md` beside it. That folder is git-ignored; `sync.py` publishes it in dow4-notes
    as `projects/dow4-tyranids/research/`. New SM2 findings go there.
  - Converter: `tools/{sm2,pack_sm2}.py`, `tools/sm2anim/`, `tools/sm2.json` in dow4-factions (public, on `main`; worktree for more
    units `~/workspace/dow4-factions-sm2`, branch `sm2`). User's decision: one shared converter, only the thin `better_models.py`
    per faction. The game is installed on `ai` too (101 GB, no 4K pack; `~/workspace/dow4-sm2/install.sh` did it, taking turns
    with the sandbox). Add a unit: `sm2.py index <game>`, find its template in `inst_constructor_templates.sso` for the parts,
    `sm2.py show|clips`, row in `sm2.json`, render every clip, then sandbox runs: `Showcase=<id> ShowcaseOnly=units`, and a fight
    with `SpawnUnits=` plus `SpawnSlot=` (Chaos plays slot 3; the default slot 1 gives the squads to somebody else).
    For Chaos and Lord of Change, weapons go on `GUN_R`/`GUN_L`/`Gun_pose`, never on the
    `*_weapon_pivot` holsters; the rigs hold the skeleton twice and weapon bones hang on the still twin; player armour is grey
    without `tint`; keep the pack's own colours (black and gold for Chaos). A flat cyan patch in a photo is the camera's backdrop.
    Runs on Linux with Saber's own
    readers from the Mod Tools: `.tpl` via `ModEditor/tools/bin/ModelConverter`, clips via `Saber.Format.FioSaveLoad.dll`. Do not go
    back to IndexV2/LibSaber or a Windows VM. `sm2.py selftest` needs no game files. Do not use
    `fetch.sh` (QR login, does not work for the owner).
  - Always choose parts (`--show`): characters are kits and the default exports every alternative head at once. LOD2 for gaunts and
    heroes, LOD3 for line marines, LOD0 only for cutscenes: more is not visible at the game camera.
  - For asset names without the game, read `editor_prefabs.pak` in the Mod Tools.
  - MSBuild `-p:` breaks on the comma in the Mod Tools folder name: pass the path as an environment variable.
  - Mod Tools (app 3856330, 2.7 GB, on `ai`): rigged Hormagaunt, Titus, marine kit and bolt rifle in
    `ModelConverter/PremadeTemplates`; `dow4-notes/tools/sm2_counts.py` counts them. Render an assembled kit before
    trusting its count (the first marine had no thighs).
  - Chaos side: Thousand Sons (Rubric Marines, Scarab Terminators, sorcerers, Tzaangors), cultists, Chaos Spawn,
    Heldrake, loose Chaos weapons (`wpn_chainaxe_01_chaos`, bolt pistols); nothing named for Khorne or World Eaters. Plain Chaos
    Marines exist too: the player classes in `cc_ch_constructor_soldier` (its converter run takes 95 s).
- Before offering another game as an art source: check that the user owns it, read the EULA in its install
  folder (`pdftotext`), quote the clause that applies and let him choose between private use and own sculpts
  BEFORE copying or exporting files. Private use lowers the risk; it does not make it allowed.
- Warhammer 40,000: Battlesector (owned with the Khorne, Tau and Sisters DLC; installed on `ai`): local overrides
  for the Tau, Sisters and Daemon packs. Scripts may be in the repo, its art never (EULA 3.4; he was told).
  Usage, file layout and traps: `references/battlesector.md`.
- Dawn of War 2 / 3. Same rule as Battlesector: scripts may be in the repo, the art never. DoW3 (app 285190) is owned and
  installed on `ai` (31 GB). He read the licence position and approved: scripts only. 13 Eldar units are done, merged and
  pushed: `references/dow3.md` has usage, formats and traps. DoW2 (15620) and Retribution (56400) have playtime; ask about Chaos Rising (20570).
  - DoW3 licence: not in the game folder. Retail text = `store.steampowered.com/eula/285190_eula_1` (`_eula_0` is the beta's):
    6(e) forbids modifying, copying and derivative works; the modding terms cover mods for DoW3 only.
  - The install is the native Linux build: `share/data/dow3/archives/*.sga` in lower case; Windows has `DoW3/archives/Art*.sga`.
    A script for players has to find both. List names with `~/.cache/dow4-build/dow3_index.py <sga>...`.
  - Layout: `art/armies/eldar/{troops,vehicles,structures}/<kind>/{archetypes,armour,weapons_*}/<name>/`. Meshes `.rgm` in
    `arthigh`; textures `.rgt` (`_dif _nrm _spc _ptn`) and clips `.rhka` (one per archetype) in `arteldar`. Body, weapon and skeleton
    are separate files to put together.
  - It has Banshee, Scorpion, Dark Reaper, Ranger, Dire Avenger, Warp Spider, Shadow Spectre, Wraithguard/-blade/-lord/-seer/-knight,
    Falcon, Fire Prism turret, Vyper, Macha, Kyre, Jain Zar, Ronahn, Bonesinger, 7 base buildings, gun platform; plus a Bloodletter and a
    daemon boss. NOT there: Guardians, Swooping Hawks, Fire Dragons, Warlock, Avatar, jetbike, War Walker, Wave Serpent.
  - DoW3: `infinity-xhrh/DawnOfWar4-Assets` `assets/KillaKans/source/` reads `DoW3/archives/Art*.sga` (`extract.py`,
    `textures.py`), RGM meshes and BC1/3/7 textures (`relic.py`) and Havok 2014.2 clips (`hk.py`, `motion.py`). Offsets,
    file numbers and the 32-bone count are hard-coded for one unit, and it has NO licence: use it as a format reference, write own code.
  - DoW2: use Retribution (56400, 6 GB, installed on `ai`); it carries the Tyranids. Own reader and converter on dow4-factions main, no Blender or
    Wine: `tools/dow2_files.py` (SGA v5, `.model`, Havok 4.5.1 clips), `dow2_glb.py list|show|convert`, `pack_dow2.py`, table `dow2.json`.
    Licence: `store.steampowered.com/eula/15620_eula_0`, Modding Terms 2: mods for that game only. For the shared installer, see Retribution-only packs below.
    Voices: `tools/pack_dow2_voices.py` + `dow2_voices.json` -> `out/override/audio`, in the game `audio/override` (index.json, voices.json, WAV; needs a
    plugin that reads the override index; confirm the selected voice sets in the log). DoW2 sorts its calls by size (tsm/tme/tbi), the `.bsc` lists in
    `gamespeechcontainers.sga` say which sound serves which event, `tvg` is the spoken announcer (text = line number in `dow2.ucs`). FSB4 = mono IMA ADPCM,
    36-byte blocks of 64 samples; ffmpeg cannot read it. Nobody can listen here: check speech with Speaches (the speech server at home) against the `.ucs` text
    (short distorted lines fail there although they are right). A spoken advisor needs `advisorExact`, else the plugin guesses a line that says something else.
  - For Eldar use the DoW3 route. Neither DoW2 nor DoW3 has a Dark Eldar or Sisters army.
- Also in his Steam library, not looked at yet: Rogue Trader (Unity; candidate for Eldar and Dark Eldar, which neither SM2 nor
  Battlesector covers), Darktide, Space Marine 1. Check the EULA and the install before promising.
- Comparing models: a Battlesector GLB falls apart in its bind pose; render it in an idle clip.
- Render checks: `~/.cache/campaign-shots/blender-5.3.1-linux-x64/blender` under `env -i` (system Blender: no numpy).
- Any owned game installs without a dialog: `steam +app_install <appid>` to a running, online Steam (over ssh: with
  the session env copied from the steam process); done when `appmanifest_<appid>.acf` reads `StateFlags` 4. On `ai`
  first wait until no sandbox match or match queue of another session runs, since Steam there must be restarted
  from isolated to online and that kills their matches; close Steam again afterwards. Launch no game for it.

## Measuring converted geometry and LODs

- Compare the same mapped keys in the public ZIP, the previous private override and `out/override/models`. Count TYRM indices across all submeshes / 3 (gzip layout at `tools/glb2tyrm.py`), not vertices. Check the submesh counts too: atlas conversion may reduce material batches even when triangles stay unchanged. Count every squad member from `unit … models N -> M` in the log. Do not infer frame time from a catalogue total or a fast-forward match.
- For Retribution, enumerate `IMOD` records for each healthy mesh group in `tools/dow2_files.py:read_meshes`. Their numeric levels can skip LOD1. For a far estimate sum the lowest-detail available mesh **per part**, keeping a full-detail weapon if necessary. Verify the sum of highest-detail parts against each built TYRM. Distinguish source levels from the converter’s minimum-ID selection and the plugin’s animation pose cadence (`Overlay.cs`), which does not reduce geometry.

## Retribution-only packs

- Tyranids moved into 0.7.0 (#68); swarm performance (#81) is separate. Test upgrades with the privately backed-up 0.6.0 ZIP, not GitHub: the old art-bearing downloads were retired. 0.3.0 was code and tables only. Do not restore old release art or use the old `hud.jpg` or `base.jpg` for galleries; use the pack's `docs/swarm.jpg` and `docs/battle.jpg` from the locally converted game. Keep the handwritten README. Check mixed comparison sheets (`swap-bodies` included Tyranids), other branches and generated page collages as well as per-faction folders. Compare screenshots by Git blob ID, not filename, because valid replacements can reuse paths. Retiring release downloads and replacing current files do not purge historical Git objects or tags.

1. **Identify the build.** Check `pack/pack.json` for `localArt: retribution` and use the matching `dow4-factions` tools and DLL. An older pack with all three private overrides installed is still an overlay, not a migration. From that shared checkout set `T` to the absolute pack repo, `G` to the owned Retribution directory, `P=~/.cache/unitypy-venv/bin/python`.
2. **Audit before converting.** Run `"$P" tools/pack_dow2.py "$T" "$G" --dry` and `"$P" tools/pack_dow2_voices.py "$T" "$G" --check`. Compare distinct `mapping.json` unit **values** with model keys, not the number of spawn IDs. For `tyr`, keep `trygon` → Ravener Alpha (epic armour), `biovore` → Barbed Strangler Carnifex, `norn` → Tyrant Guard, `broodlord` → scything-claw Genestealer. Check mesh and rig provenance separately: the former Norn was a Kaitech sculpt on the UA Swarmlord rig. For unsupported units use `dropUnits` on the production options and remove AI, labels, icons, mapping and voice references; deleting only the mesh can expose the donor. Preserve shared abilities such as Hormagaunt jump.
3. **Build locally.** `DOW4_FACTIONS="$PWD" "$P" "$T/better_models.py" --build-only`. To isolate stages, run `tools/pack_dow2.py "$T" "$G"`, `tools/pack_dow2_voices.py "$T" "$G"`, then `tools/dow2_cards.py "$T"` with the same Python. Keep `out/dow2/*.glb` through card generation; do not use `--drop-glb` first. Match `--maxtex` for byte comparisons (direct converter defaults to 1024, installer to 2048).
4. **Check all outputs.** Under `out/override`, require a model/paint/JSON triplet for each key (see `army-painter.md`), card and cut-out per key plus lobby heads and faction image, and `audio/{index.json,voices.json}` with every referenced WAV. Measure muzzle joints on the converted rig and write them into local JSON because Mapping clears base muzzles. If idle stretches the neck or separates claws, compare Havok track parents with the `.model` skeleton before editing geometry: `talons_crushing` skips neck and clavicles; invert the skipped static links on affected tracks. A rest-pose card does not prove the moving rig. Run `DOW2_GAME="$G" DOW2_REPO="$T" "$P" tools/test_dow2_paint.py`, `"$P" tools/test_dow2_cards.py "$T"` and `"$P" tools/test_retribution.py "$T"`.
5. **Prove removal on upgrade.** Inspect the candidate ZIP for stray assets even with stale `out/` present. Create a disposable game root with `fixture=$(mktemp -d "$TMPDIR/tyr-upgrade.XXXXXXXX")` and stop if creation fails. Extract the actual prior release there, inventory old art paths and CRCs, overlay the new tables, then run `DOW4_FACTIONS="$PWD" "$P" "$T/better_models.py" --yes --force --dow4 "${fixture:?}"` against that root only. Compare originals to `BepInEx/DoW4-art-backups/tyr-*` by relative path and CRC. Check the entire active tree, including base folders, overrides, HUD, unused cards and `audio/sfx`, for old content: ZIP extraction never removes omitted files.
6. **Prove runtime behaviour.** Set `PACKS="$T" OVERRIDE=1` on each `tools/box_away.sh tyr "$run"` invocation: auto-discovery skips linked worktrees. Use separate fresh directories for `Showcase=tyr` and the normal AI match. Check distinct rendered models against the manifest, not photo count. On the completed match run `TYR_MATCH="$run" "$P" tools/test_retribution.py "$T"`; without that variable the runtime case is skipped. Confirm both production removals and no corresponding spawns. Separate still-decoding requests from missing exact advisor events in `match.md` and `factions/factions.log`; leave donor-only Waaagh calls silent rather than guessing speech. Retest audio changes with the newly built DLL, not a prior report. Review motion and combat separately (`unit-film.md`).
