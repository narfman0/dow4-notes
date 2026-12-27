<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/art-sources.md. Edit the source, then run tools/sync.py. -->

# Art from other games

- Space Marine 2: first candidate for a local-override converter (art policy: SKILL.md, "Factions and units"), never a
  shipped art source. Installed on 9900x (94 GB, app 2183900; skip the 133 GB 4K DLC). Its EULA forbids extracting
  assets: extracted files are for private use and never published. NOTES about it are public (user's decision): only
  Saber's own material (models, textures, clips, sample files, renders of them) stays out of every repo. Converter
  code: ask before publishing. Nexus game id 6771.
  - Brief (tools, formats, steps, licence): `~/workspace/dow4-tyranids/private/sm2-extraction.md`. Triangle counts per
    LOD against DoW4: `sm2-poly-counts.md` beside it. That folder is git-ignored; `sync.py` publishes it in dow4-notes
    as `projects/dow4-tyranids/research/`. New SM2 findings go there.
  - Converter: `~/workspace/dow4-sm2` (local git, no remote; README = usage and what is unproven). Runs on Linux with Saber's own
    readers from the Mod Tools: `.tpl` via `ModEditor/tools/bin/ModelConverter`, clips via `Saber.Format.FioSaveLoad.dll`. Do not go
    back to IndexV2/LibSaber or a Windows VM. `sm2.py selftest` needs no game files. `fetch.sh` gets single paks from Steam with
    the owner's QR login while `9900x` is down; the full install does not fit on `ai`.
  - Always choose parts (`--show`): characters are kits and the default exports every alternative head at once. LOD2 for gaunts and
    heroes, LOD3 for line marines, LOD0 only for cutscenes: more is not visible at the game camera.
  - SM2 fills what Battlesector lacks for Tyranids (Zoanthrope, Lictor, Ravener, Rippers); Genestealer and Broodlord exist only in
    Battlesector. Asset names without the game: `editor_prefabs.pak` in the Mod Tools.
  - MSBuild `-p:` breaks on the comma in the Mod Tools folder name: pass the path as an environment variable.
  - Mod Tools (app 3856330, 2.7 GB, on `ai`): rigged Hormagaunt, Titus, marine kit and bolt rifle in
    `ModelConverter/PremadeTemplates`; `dow4-notes/tools/sm2_counts.py` counts them. Render an assembled kit before
    trusting its count (the first marine had no thighs).
  - Chaos side: Thousand Sons (Rubric Marines, Scarab Terminators, sorcerers, Tzaangors), cultists, Chaos Spawn,
    Heldrake, loose Chaos weapons (`wpn_chainaxe_01_chaos`, bolt pistols); nothing named for Khorne or World Eaters.
- Before offering another game as an art source: check that the user owns it, read the EULA in its install
  folder (`pdftotext`), quote the clause that applies and let him choose between private use and own sculpts
  BEFORE copying or exporting files. Private use lowers the risk; it does not make it allowed.
- Warhammer 40,000: Battlesector (owned with the Khorne, Tau and Sisters DLC; installed on `ai`): local overrides
  for the Tyranid, Tau, Sisters and Daemon packs. Scripts may be in the repo, its art never (EULA 3.4; he was told).
  Usage, file layout and traps: `references/battlesector.md`.
- Dawn of War 2 / 3. Same rule as Battlesector: scripts may be in the repo, the art never. DoW3 (app 285190) is owned and
  installed on `ai` (31 GB); only the archives' file lists were read, nothing extracted or converted until he has answered on
  the licence. DoW2 (15620) and Retribution (56400) have playtime; ask about Chaos Rising (20570).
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
  - DoW2: Blender add-on `atmalto/dow2-blender` (no licence file) imports `.model` and `.hkx`/`.hkanim`. Clips go through a
    bundled Windows `havok_io_cli.exe`, so Linux needs Wine for it (untested).
  - Use: Eldar first (Battlesector has none), then what `battlesector.json` lists under `_none` for Tyranids. Neither game has a
    Dark Eldar or Sisters army.
- Also in his Steam library, not looked at yet: Rogue Trader (Unity; candidate for Eldar and Dark Eldar, which neither SM2 nor
  Battlesector covers), Darktide, Dawn of War II + Retribution, Space Marine 1. Check the EULA and the install before promising.
- Comparing models: a Battlesector GLB falls apart in its bind pose; render it in an idle clip.
- Render checks: `~/.cache/campaign-shots/blender-5.3.1-linux-x64/blender` under `env -i` (system Blender: no numpy).
- Any owned game installs without a dialog: `steam +app_install <appid>` to a running, online Steam (over ssh: with
  the session env copied from the steam process); done when `appmanifest_<appid>.acf` reads `StateFlags` 4. On `ai`
  first wait until no sandbox match or match queue of another session runs, since Steam there must be restarted
  from isolated to online and that kills their matches; close Steam again afterwards. Launch no game for it.
