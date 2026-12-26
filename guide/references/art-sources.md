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
- Render checks: `~/.cache/campaign-shots/blender-5.3.1-linux-x64/blender` under `env -i` (system Blender: no numpy).
- Any owned game installs without a dialog: `steam +app_install <appid>` to a running, online Steam (over ssh: with
  the session env copied from the steam process); done when `appmanifest_<appid>.acf` reads `StateFlags` 4. On `ai`
  first wait until no sandbox match or match queue of another session runs, since Steam there must be restarted
  from isolated to online and that kills their matches; close Steam again afterwards. Launch no game for it.
