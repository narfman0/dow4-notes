<!-- Copy of ~/workspace/dow4-tyranids/notes/ua-tyranids.md. Edit the source, then run tools/sync.py. -->

# Ultimate Apocalypse Tyranids -> GLB (prototype art)

Private, local only. Raw files live in `src/ua/` and GLBs in `out/ua/` (both git-ignored);
never commit or publish them. Done on host `ai`, 2026-12-22.

## Result

- UA does ship a Tyranid race, but its art is **not in UA itself**: UA 1.89.x lists
  *Tyranid Mod 0.5b3* as a separate required install ("Tyranids 0.5b3 (Will open browser
  during install)"). That mod is two modules, `Tyranids` (attrib/AI/scar) and `Tyranids_Art`
  (models/textures as **loose files, no SGA**). UA's own module `UltimateApocalypse_THB`
  overrides the Tyranid ebps and adds a few models of its own (genestealer/broodlord in
  `races/ua_tyranids`, swarmlord, lictor alpha, hierophant, tyrant guard, gargoyle, carnifex_uber
  in `races/tyranids`, nests), also loose files.
- Mod files alone are enough for the Tyranid models: every `.whm/.whe/.rsh/.wtp` used is in
  `Tyranids_Art` or `UltimateApocalypse_THB`. Base Soulstorm data (`W40k/`, `DXP2/` SGAs) is
  only needed for small shared things (default badge texture, the `Master` marker); the archive
  we used happens to include them (portable install), so lookups resolve like in the game.
- 35 models converted to GLB (core six + 23 more roster/building models + 6 alternates from UA's
  DoW2-style set), all with skeleton, bone animations as glTF animations and baked textures
  embedded; plus `_allparts` variants and `.json` sidecars. Contact sheets: `out/ua/sheet.png`
  (core six), `out/ua/sheet_all.png` (all 35). One model failed (THB gargoyle, see problems).

## Download

Official pages (ModDB, Cloudflare-walled for our headless browser and for curl, so the files
were **not** fetched from there; facts below are from ModDB pages via the Wayback Machine):

| what | page | file | size | MD5 |
|---|---|---|---|---|
| UA 1.89.55a (latest full, Dec 20 2024, needs Soulstorm + Tyranids 0.5b3) | https://www.moddb.com/mods/ultimate-apocalypse-mod/downloads/ultimate-apocalypse-18955a (start id 282407) | `UA_Main_18955a.exe` | 3,087,315,521 B (2.88 GB) | bb5ac9ac9f1f490f1be0afce9060f9cd |
| UA 1.89.55a hotfix 1/2 | `.../downloads/ua-18955a-hotfix-1-de-only`, `...-hotfix-2-de-only` | Definitive Edition only | | |
| UA launcher v0.45 (DE installer, Dec 13 2026) | `.../downloads/ua-launcher-linux-v045` | `ua_launcher_linux_v0.4x.7z` (~100 MB) | | |
| Tyranid Mod v0.5b3 (Dec 23 2020) | https://www.moddb.com/mods/tyranid-mod/downloads/tyranid-mod-v05b3 (start id 205757) | `Tyranid_Mod_v0.5b3.exe` | 98,207,484 B (93.66 MB) | 0e9a3145c1c04c5ce62d08b166faa55d |

What was actually downloaded (archive.org mirror of a full portable install, user-uploaded,
not an official upload): https://archive.org/details/dow-soulstorm-ultimate-apocalypse-mod-1.89.53.7z
-> `src/ua/UA_1.89.53_portable.7z`, 7,911,364,526 B, MD5 0ccb7415e279a6b24c35960759ef765e
(matches archive.org's listed MD5). Contents: Soulstorm (`W40k`, `DXP2`, `Engine`), UA **1.89.53**
(`UltimateApocalypse_THB`, `UltimateApocalypse.module` ModVersion 1.89.53), Tyranid Mod 0.5
(`Tyranids` + `Tyranids_Art` split = the 0.5b3 layout), Chaos Daemons, Objective Points, FreeUI.
Extracted: 23.5 GB in `src/ua/extracted/`, symlink `src/ua/install`. If the official files
are wanted for provenance, download the two `.exe`s above by hand in a real browser and compare
`Tyranids_Art/` (only the Tyranid art matters here).

Other mirrors seen on archive.org: UA 1.73.8 / 1.72.7 7z, `ultimateapocalypse` item with
`UA_Main.exe` (2.39 GB). Not used.

## Tools and exact commands

- Python: `tools/segdl.py` (24 parallel HTTP range requests; archive.org gave ~0.5 MB/s per
  connection, ~15-30 MB/s with 24).
- SGA: DoW1 Soulstorm archives are `_ARCHIVE` **v2.0**. amorgun/blender_dow's `sga.py`
  (stdlib only) reads v2 and v5; `tools/sga_tool.py` wraps it (list/extract, tested on
  `W40kData-Whm-High.sga`, `DXP2Data*.sga`). Not needed for the Tyranids (loose files). The
  other candidates (ModernMAK Relic-Game-Tool, MAK-Relic-Tool/SGA, ailrk/sgaunpack = v10 only,
  rgd-suite = VS Code extension) were not needed.
- Converter: amorgun/blender_dow **v0.16.0-alpha14** (release zip, bundles Pillow wheels; needs
  Blender >= 5.1) in Blender **5.3.1** (`~/.cache/campaign-shots/blender-5.3.1-linux-x64`),
  installed into a throwaway user dir `BLENDER_USER_RESOURCES=~/.hermes/cache/scratch/ua/bres`.

```bash
cd ~/workspace/dow4-tyranids
# 1. download + verify + extract
python3 tools/segdl.py "https://archive.org/download/dow-soulstorm-ultimate-apocalypse-mod-1.89.53.7z/Dow%20-%20Soulstorm%20Ultimate%20Apocalypse%20mod%201.89.53.7z" \
  src/ua/UA_1.89.53_portable.7z 7911364526 24
md5sum src/ua/UA_1.89.53_portable.7z        # 0ccb7415e279a6b24c35960759ef765e
7z x -y -osrc/ua/extracted src/ua/UA_1.89.53_portable.7z
ln -sfn "extracted/Dow - Soulstorm Ultimate Apocalypse mod 1.89.53" src/ua/install

# 2. blender_dow into a scratch Blender user dir
S=~/.hermes/cache/scratch/ua; B=~/.cache/campaign-shots/blender-5.3.1-linux-x64/blender
mkdir -p $S/bres && cd $S
curl -sLO https://github.com/amorgun/blender_dow/releases/download/v0.16alpha14/blender_dow-0.16.0-alpha14.zip
env -i HOME=$HOME PATH=/usr/bin:/bin BLENDER_USER_RESOURCES=$S/bres $B -b \
  --command extension install-file -r user_default -e $S/blender_dow-0.16.0-alpha14.zip

# 3. a "DoW folder" for blender_dow's module lookup (symlinks + .module files)
I=~/workspace/dow4-tyranids/src/ua/install; R=$S/dowroot; mkdir -p $R; cd $R
for d in Tyranids Tyranids_Art UltimateApocalypse_THB DXP2 W40k Engine objective_points_SS FreeUI; do ln -sfn "$I/$d" $d; done
cp "$I"/{Tyranids,Tyranids_Art,DXP2,W40k,FreeUI,objective_points_SS}.module .
printf '[global]\r\nUIName = UA THB (art lookup)\r\nDescription = local layout for blender_dow\r\nModFolder = UltimateApocalypse_THB\r\nDataFolder.1 = Data\r\nRequiredMod.1 = Tyranids_Art\r\nRequiredMod.2 = Tyranids\r\nRequiredMod.3 = DXP2\r\nRequiredMod.4 = W40k\r\n' > UltimateApocalypse_THB.module

# 4. convert (each unit: systemd-run --scope MemoryMax=12G, env -i, Blender -b --python tools/ua_convert.py)
cd ~/workspace/dow4-tyranids
tools/convert_all.sh core      # termagant hormagaunt genestealer tyranid_warrior carnifex hive_tyrant
tools/convert_all.sh extra     # rest of the roster
tools/convert_all.sh buildings # the 17 bld_* structures (see "Buildings" below)
tools/convert_all.sh alt       # UA's unused DoW2-style race_tyranid set
tools/convert_one.sh Tyranids_Art art/ebps/races/tyranids/troops/lictor.whm lictor Leviathan --vis vis_x,vis_y

# 5. verify + contact sheet (run python from a scratch subdir, never the scratch root)
cd $S/run && python3 ~/workspace/dow4-tyranids/tools/glb_check.py ~/workspace/dow4-tyranids/out/ua/*.glb
O=~/workspace/dow4-tyranids/out/ua
systemd-run --user --scope -q -p MemoryMax=12G env -i HOME=$HOME PATH=/usr/bin:/bin BLENDER_USER_RESOURCES=$S/bres \
  $B -b --python ~/workspace/dow4-tyranids/tools/render_sheet.py -- $O/sheet.png 360 \
  $O/termagant.glb $O/hormagaunt.glb $O/genestealer.glb $O/tyranid_warrior.glb $O/carnifex.glb $O/hive_tyrant.glb
python3 ~/workspace/dow4-tyranids/tools/report_table.py $O     # tables below
```

What `tools/ua_convert.py` does per model:
1. `WhmLoader(<dowroot>/<mod>, load_wtp=True).load()`, then applies the `Leviathan` team colour
   (`Tyranids/Data/art/team_colours/tyranids_race/*.teamcolour`; Behemoth, Kraken, ... also there).
2. Cycles DIFFUSE/COLOR bake of every material (team-colour layers + diffuse composited exactly
   as blender_dow's node graph) into one image at the diffuse resolution (max 1024), diffuse
   alpha copied when it is used as opacity, then a plain Principled + image material so the
   glTF exporter embeds it.
3. glTF export: GLB, skins, `export_animation_mode=ACTIONS` (one glTF animation per DoW
   animation, 30 fps, force-sampled), Y-up.
4. Default look: DoW toggles weapon/wargear meshes with `vis_*` animations chosen by `.whe`
   motions/conditions. `<unit>.glb` shows the meshes visible in the idle animation plus one
   loadout (auto: the `.whe` clause whose weapon equals the default weapon, else first `vis_*`;
   override with `--vis`), `<unit>_allparts.glb` keeps every mesh. Per-animation mesh visibility
   and the parsed `.whe` (motions -> animations, clauses, conditions, events) are in `<unit>.json`.
   The automatic choice takes ONE `vis_*`, which is wrong for a model whose body, head and claws have one each: the
   Broodlord went without head, horn and upper claws until 2026-12-30. Right are the `vis` motions of the `.whe` that no
   condition asks for (`vis_body`, `vis_head`, `vis_claws`). Checked for every other model of the pack that day: what they
   leave out is other weapons, random crests, later tiers and damage stages, and the dirt mound of the Ravener; no body part.
   The horn has a see-through skirt that is drawn black (one picture per model, no blending), so the surface step leaves
   those 12 triangles out: `"surface": {"trim": 0.5}` in `pack/sources.json`.
   The Tyranid Warrior's hood keeps his head in the dark, so the surface step makes the head lighter: `"surface": {"lighten": "head:1.9:18"}`.
   **Colour shares** (`pack_paint.py`): this repository's models come from its own converter (`tools/convert_all.sh`), which reads the pictures of the
   Tyranid Mod. Until 2026-12-30 `pack_paint.py` measured them through dow4-factions' converter instead whenever the generated, git-ignored `pack/art.tsv`
   lay there; that one finds Ultimate Apocalypse's repainted pictures first (Warrior, Carnifex, their weapons), and the shares did not fit: green ribs in
   Moloch, without an error. It now goes by how the model was made (no `out/glb/<model>.job` = `convert_all.sh`), so `pack/art.tsv` can stay, and
   refuses a model whose shares do not give its own picture back. All shipped shares of this pack were checked: none was made with the fault.

## Tyranid roster (UA 1.89.53)

UA ebps (`UltimateApocalypse_THB/data/attrib/ebps/races/tyranids/**.rgd`, falling back to the Tyranid Mod's own `Tyranids/Data/attrib/...`) -> model file it loads (game lookup order: THB first, then Tyranids_Art). Paths relative to `src/ua/install/`. "(TM05 only)" = entity only in the Tyranid Mod attrib, not overridden by UA.

| entities (ebps) | model file | GLB in out/ua |
|---|---|---|
| tyranids_biovores | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/biovore.whm` | biovore |
| tyranids_broodlord | `UltimateApocalypse_THB/data/art/ebps/races/ua_tyranids/troops/broodlord.whm` | broodlord |
| tyranids_broodlord_commander | `UltimateApocalypse_THB/data/art/ebps/races/ua_tyranids/troops/broodlord_strain.whm` | - |
| tyranids_broodlord_leader (TM05 only) | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/broodlord.whm` | - |
| tyranids_carnifex | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/carnifex.whm` | carnifex |
| tyranids_carnifex_khazi | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/carnifex_khazi.whm` | carnifex_khazi |
| tyranids_carnifex_skiller | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/carnifex_skiller.whm` | carnifex_skiller |
| tyranids_carnifex_tervigon, tyranids_carnifex_uber | `UltimateApocalypse_THB/data/art/ebps/races/tyranids/troops/carnifex_uber.whm` | carnifex_uber_tervigon |
| tyranids_gargoyle | `UltimateApocalypse_THB/data/art/ebps/races/tyranids/troops/gargoyle.whm` | FAILED (blender_dow), see gargoyle_tm05 |
| tyranids_gaunt_won, tyranids_hive_guard (TM05 only), tyranids_spinegaunt, tyranids_spinegaunt_max | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/spinegaunt.whm` | spinegaunt |
| tyranids_genestealer, tyranids_genestealer_max | `UltimateApocalypse_THB/data/art/ebps/races/ua_tyranids/troops/genestealer.whm` | genestealer |
| tyranids_genestealer_retinue_squad | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/genestealer.whm` | genestealer_tm05 |
| tyranids_hierophant, tyranids_hierophant_max | `UltimateApocalypse_THB/data/art/ebps/races/tyranids/troops/tyranids_hierophant.whm` | hierophant |
| tyranids_hive_tyrant, tyranids_hive_tyrant_hg_dxp3 (TM05 only) | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/hivetyrant.whm` | hive_tyrant |
| tyranids_hormagaunt, tyranids_hormagaunt_max | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/hormagaunt.whm` | hormagaunt |
| tyranids_lictor | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/lictor.whm` | lictor |
| tyranids_lictor_alpha | `UltimateApocalypse_THB/data/art/ebps/races/tyranids/troops/lictor_alpha.whm` | lictor_alpha |
| tyranids_mines, tyranids_spore_cluster, tyranids_spore_cluster_max, tyranids_spore_cluster_orbit (TM05 only), tyranids_spore_cluster_spam | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/sporemines.whm` | spore_mines |
| tyranids_neuranthrope, tyranids_zoanthropes | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/zoanthrope.whm` | zoanthrope |
| tyranids_ravener | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/ravener.whm` | ravener |
| tyranids_ripperswarm, tyranids_ripperswarm_global | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/ripper.whm` | ripper_swarm |
| tyranids_swarmlord | `UltimateApocalypse_THB/data/art/ebps/races/tyranids/troops/swarmlord.whm` | swarmlord |
| tyranids_termagant, tyranids_termagant_max | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/termagaunt.whm` | termagant |
| tyranids_trygon | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/trygon.whm` | trygon |
| tyranids_tyrant_guard | `UltimateApocalypse_THB/data/art/ebps/races/tyranids/troops/tyrant_guard.whm` | tyrant_guard |
| tyranids_warrior, tyranids_warrior_max | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/warrior.whm` | tyranid_warrior |
| tyranids_warrior_hvy, tyranids_warrior_hvy_bs | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/warriorlead.whm` | tyranid_warrior_heavy |
| tyranids_adv_magma_vent | `Tyranids_Art/Data/art/ebps/races/tyranids/Structures/magmavent.whm` | - |
| tyranids_biomorph_hive | `Tyranids_Art/Data/art/ebps/races/tyranids/Structures/stealerhive.whm` | - |
| tyranids_biotitan_hive | `UltimateApocalypse_THB/data/art/ebps/races/race_tyranid/structures/tyranid_base.whm` | - |
| tyranids_capillary_tower | `Tyranids_Art/Data/art/ebps/races/tyranids/Structures/capillarytower.whm` | - |
| tyranids_capillary_vein | `UltimateApocalypse_THB/data/art/ebps/races/race_tyranid/structures/capillary_tower.whm` | - |
| tyranids_carnifex_hive | `Tyranids_Art/Data/art/ebps/races/tyranids/Structures/heavyhive.whm` | - |
| tyranids_digest_pool | `Tyranids_Art/Data/art/ebps/races/tyranids/Structures/reclamationpool.whm` | - |
| tyranids_gaunt_hive | `Tyranids_Art/Data/art/ebps/races/tyranids/Structures/troophive.whm` | bld_troophive |
| tyranids_hq | `Tyranids_Art/Data/art/ebps/races/tyranids/Structures/hq.whm` | bld_hq |
| tyranids_relic_hive | `Tyranids_Art/Data/art/ebps/races/tyranids/Structures/relichive.whm` | - |
| tyranids_spore_chimney | `Tyranids_Art/Data/art/ebps/races/tyranids/Structures/sporechimney.whm` | - |
| tyranids_starting_res (TM05 only), tyranids_woth, tyranids_woth_backup (TM05 only) | `Tyranids_Art/Data/art/ebps/races/tyranids/Structures/drop_building.whm` | - |
| tyranids_turret | `UltimateApocalypse_THB/data/art/ebps/races/tyranids/structures/Hive_nest.whm` | - |
| tyranids_turret_bioacid | `UltimateApocalypse_THB/data/art/ebps/races/tyranids/structures/Improved_Nest.whm` | - |
| tyranids_warrior_hive | `Tyranids_Art/Data/art/ebps/races/tyranids/Structures/warriorhive.whm` | - |
| tyranids_xeno_hive | `Tyranids_Art/Data/art/ebps/races/tyranids/Structures/elitehive.whm` | - |

Other Tyranid model files present but not referenced by UA ebps:
- Tyranid Mod (`Tyranids_Art/Data/art/ebps/races/tyranids/`): `troops/rangedgaunt.whm` (the Tyranid Mod's own termagant; UA swaps in `termagaunt.whm`; GLB `rangedgaunt`), `troops/gargoyle.whm` (GLB `gargoyle_tm05`), `troops/carnifex_uber.whm`/`carnifex_uber_old.whm`, `hormagaunt1.whm`, `frontend*.whm`, `tyranids_screen.whm`, `trygon_almostnew/backup.whm`, `rangedgaunt_backup.whm`, `woth.whm`, `hivetyrant_warrior.whm`, `Structures/hq_backup.whm`; projectiles `barbed_strangler`, `spore_bioacid`, `spore_poison`, `tyranids_bioplasma`; textures in `texture_share/` (`<unit>.rsh` diffuse/spec + `<unit>_default.wtp` team-colour layers + `_0/_1.rtx`).
- UA THB `races/race_tyranid/` (a second, DoW2-styled set, only `structures/tyranid_base` and `structures/capillary_tower` are used): troops `Biovore, builder, carnifex_skiller, Carnifex, genestealer, genestealer_ymgarl, hierophant, hive_tyrant_alpha, Hormagaunt, lictor_alpha, ravener_alpha, spinegaunt, spore_mine, swarmlord, termagaunt, Tyran_guard, tyranofex, warrior_alpha, warrior_brood, zoanthrope`. Its `texture_share` has only 46 files (carnifex, hive tyrant, some weapons, buildings): most infantry textures are missing, so those convert untextured. Converted as `alt_*` for the core six.
- UA THB `races/tyranids/`: `hive_fleet.whm`, structures `Hive_nest(_big)`, `Improved_Nest`, projectile `tyranid_bio_plasma`; `races/ua_tyranids/troops/broodlord_strain.whm`.
- Base Soulstorm SGAs (`W40k`, `DXP2`) contain no Tyranid files (checked with `tools/sga_tool.py list`).

## Converted GLBs

Counts below come from the sidecar `.json` (loader side) and `tools/glb_check.py` (the GLB itself, all saved to `out/ua/glb_check.jsonl`). "bones" = DoW skeleton bones; every bone is a glTF joint. "anims (glb)" can be lower than the .whm count: actions that only toggle mesh visibility (`vis_*`, no bone keys) are dropped by the glTF exporter (their data is in the .json). Triangles: default-loadout / all meshes. Every GLB has a matching `<name>.json`; `<name>_allparts.glb` exists when some meshes are hidden by default. Textures: 1 baked PNG per DoW material, embedded.

**Core six (status: converted, textured, all bone animations present, verified by re-import + render in `out/ua/sheet.png`):**

| GLB | source .whm | bones | glTF joints | tris shown / all | anims (whm) | anims (glb) | textured mats | size | default loadout (vis anims) |
|---|---|---|---|---|---|---|---|---|---|
| termagant | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/termagaunt.whm` | 71 | 71 | 1593 / 1968 | 44 | 44 | 1/1 | 8.7 MB | vis_fleshborer |
| hormagaunt | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/hormagaunt.whm` | 60 | 60 | 2125 / 2125 | 51 | 51 | 1/1 | 10.7 MB | vis_adrenalgland |
| genestealer | `UltimateApocalypse_THB/data/art/ebps/races/ua_tyranids/troops/genestealer.whm` | 66 | 66 | 3112 / 4608 | 32 | 32 | 2/2 | 6.4 MB | vis_base,vis_w_claws |
| tyranid_warrior | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/warrior.whm` | 149 | 149 | 4229 / 8932 | 80 | 80 | 2/2 | 32.9 MB | vis_scythingtalons,vis_devourer |
| carnifex | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/carnifex.whm` | 129 | 129 | 5674 / 13775 | 24 | 24 | 2/2 | 11.1 MB | vis_stfr,vis_vc |
| hive_tyrant | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/hivetyrant.whm` | 201 | 201 | 3924 / 8858 | 49 | 49 | 2/2 | 21.1 MB | vis_bw,vis_stl |

**Everything else converted** (rendered in `out/ua/sheet_all.png`, 35 rows):

| GLB | source .whm | bones | glTF joints | tris shown / all | anims (whm) | anims (glb) | textured mats | size | default loadout (vis anims) |
|---|---|---|---|---|---|---|---|---|---|
| biovore | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/biovore.whm` | 52 | 52 | 2395 / 2395 | 33 | 33 | 1/1 | 6.8 MB | - |
| broodlord | `UltimateApocalypse_THB/data/art/ebps/races/ua_tyranids/troops/broodlord.whm` | 66 | 66 | 4334 / 6789 | 30 | 30 | 5/5 | 6.2 MB | vis_base,vis_head1,vis_w_claws |
| carnifex_khazi | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/carnifex_khazi.whm` | 129 | 129 | 5001 / 13775 | 24 | 24 | 2/2 | 11.0 MB | vis_bs |
| carnifex_skiller | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/carnifex_skiller.whm` | 129 | 129 | 5001 / 13775 | 24 | 24 | 2/2 | 11.0 MB | vis_bs |
| carnifex_uber_tervigon | `UltimateApocalypse_THB/data/art/ebps/races/tyranids/troops/carnifex_uber.whm` | 106 | 106 | 8432 / 10717 | 70 | 65 | 6/6 | 27.0 MB | vis_barbed_strangler |
| gargoyle_tm05 | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/gargoyle.whm` | 50 | 50 | 1314 / 1314 | 12 | 12 | 1/1 | 1.5 MB | - |
| genestealer_tm05 | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/genestealer.whm` | 145 | 145 | 4456 / 6416 | 56 | 55 | 1/1 | 22.2 MB | vis_rendingclaws |
| hierophant | `UltimateApocalypse_THB/data/art/ebps/races/tyranids/troops/tyranids_hierophant.whm` | 119 | 119 | 8420 / 8420 | 26 | 26 | 6/6 | 8.7 MB | vis_eyes |
| lictor | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/lictor.whm` | 76 | 76 | 5252 / 5252 | 32 | 32 | 1/1 | 8.7 MB | - |
| lictor_alpha | `UltimateApocalypse_THB/data/art/ebps/races/tyranids/troops/lictor_alpha.whm` | 81 | 81 | 4771 / 4771 | 34 | 34 | 4/4 | 9.1 MB | - |
| old_one_eye | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/OldOneEye.whm` | 129 | 129 | 4904 / 13872 | 25 | 24 | 2/2 | 10.1 MB | vis_bs |
| rangedgaunt | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/rangedgaunt.whm` | 70 | 71 | 1351 / 3117 | 54 | 53 | 1/1 | 11.6 MB | vis_vis_adreanalsac |
| ravener | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/ravener.whm` | 59 | 59 | 3630 / 3682 | 51 | 51 | 1/1 | 10.6 MB | - |
| ripper_swarm | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/ripper.whm` | 146 | 146 | 4686 / 4686 | 26 | 26 | 2/2 | 12.5 MB | - |
| spinegaunt | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/spinegaunt.whm` | 63 | 63 | 1970 / 1970 | 51 | 51 | 1/1 | 10.5 MB | vis_adreanalsac |
| spore_mines | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/sporemines.whm` | 19 | 19 | 1246 / 1246 | 4 | 4 | 1/1 | 0.7 MB | - |
| swarmlord | `UltimateApocalypse_THB/data/art/ebps/races/tyranids/troops/swarmlord.whm` | 88 | 88 | 6736 / 6736 | 17 | 17 | 3/3 | 7.4 MB | - |
| trygon | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/trygon.whm` | 73 | 73 | 6055 / 6055 | 33 | 33 | 2/2 | 10.1 MB | - |
| tyranid_warrior_heavy | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/warriorlead.whm` | 147 | 147 | 3505 / 8929 | 74 | 74 | 2/2 | 27.4 MB | vis_barbedstrangler |
| tyrant_guard | `UltimateApocalypse_THB/data/art/ebps/races/tyranids/troops/tyrant_guard.whm` | 55 | 55 | 4036 / 4036 | 23 | 23 | 1/1 | 5.9 MB | - |
| zoanthrope | `Tyranids_Art/Data/art/ebps/races/tyranids/troops/zoanthrope.whm` | 53 | 53 | 4012 / 4012 | 17 | 18 | 1/1 | 3.2 MB | - |
| bld_hq | `Tyranids_Art/Data/art/ebps/races/tyranids/Structures/hq.whm` | 94 | 94 | 1618 / 4008 | 9 | 6 | 1/1 | 25.8 MB | vis_vis_1 |
| bld_troophive | `Tyranids_Art/Data/art/ebps/races/tyranids/Structures/troophive.whm` | 36 | 36 | 5048 / 5048 | 8 | 8 | 1/1 | 1.2 MB | - |
| alt_carnifex | `UltimateApocalypse_THB/data/art/ebps/races/race_tyranid/troops/Carnifex.whm` | 106 | 106 | 8432 / 10717 | 70 | 65 | 6/6 | 27.0 MB | vis_barbed_strangler |
| alt_genestealer | `UltimateApocalypse_THB/data/art/ebps/races/race_tyranid/troops/genestealer.whm` | 61 | 61 | 2522 / 3916 | 27 | 24 | 0/0 | 4.6 MB | vis_body |
| alt_hive_tyrant | `UltimateApocalypse_THB/data/art/ebps/races/race_tyranid/troops/hive_tyrant_alpha.whm` | 125 | 125 | 11196 / 11196 | 49 | 40 | 8/8 | 21.5 MB | vis_adrenal_glands |
| alt_hormagaunt | `UltimateApocalypse_THB/data/art/ebps/races/race_tyranid/troops/Hormagaunt.whm` | 51 | 51 | 2512 / 2512 | 42 | 40 | 0/0 | 7.3 MB | vis_adrenal_glands,vis_normal |
| alt_termagant | `UltimateApocalypse_THB/data/art/ebps/races/race_tyranid/troops/termagaunt.whm` | 56 | 56 | 2659 / 2659 | 53 | 53 | 1/1 | 9.8 MB | - |
| alt_tyranid_warrior | `UltimateApocalypse_THB/data/art/ebps/races/race_tyranid/troops/warrior_brood.whm` | 93 | 93 | 2853 / 6726 | 105 | 99 | 0/0 | 26.1 MB | vis_adrenal_glands,vis_body |

Animation names of the core six (frames at 30 fps), the `.whe` motion -> animation table, and the default mesh set (other units: see `out/ua/<name>.json`, keys `animations`, `whe_data`, `meshes`):

- **carnifex** (24): capture_all_1 (61f), die_normal_all_1 (49f), idle_aim_horz_all (201f), idle_aim_vert_all (37f), idle_all_1 (201f), idle_all_2 (201f), idle_all_3 (201f), idle_firing_bs (76f), idle_firing_dv (51f), idle_firing_vc (76f), melee_attack_ccst_1 (41f), melee_attack_dvdv_1 (71f), melee_attack_dvfr_2 (61f), melee_attack_stfr_1 (51f), melee_attack_stfr_2 (41f), move_all_1 (88f), vis_bs (201f), vis_cc (201f), vis_ds (201f), vis_dvbk (201f), vis_dvfr (201f), vis_stbk (201f), vis_stfr (201f), vis_vc (201f)
  - .whe motions (34): die_normal_all_1->die_normal_all_1, vis_ccst->vis_cc+vis_stbk, idle_all_2->idle_all_2, idle_all_1->idle_all_1, vis_stst->vis_stfr+vis_stbk, vis_stvc->vis_stfr+vis_vc, vis_stbs->vis_stfr+vis_bs, vis_dvdv->vis_dvbk+vis_dvfr, vis_dvds->vis_dvfr+vis_ds, idle_all_3->idle_all_3, idle_all->idle_all_1+idle_all_2+idle_all_3, die_normal_all->die_normal_all_1, move_all_1->move_all_1, move_all->move_all_1, melee_attack_stst_1->melee_attack_stfr_1, melee_attack_stst_2->melee_attack_stfr_2, melee_attack_stst->?, melee_attack_stbs->?, melee_attack_dv_2->melee_attack_dvfr_2, melee_attack_dvdv->?, melee_attack_dvds->?, melee_attack_stvc->?, melee_attack_ccst_1->melee_attack_ccst_1, melee_attack_ccst->melee_attack_ccst_1, capture_all_1->capture_all_1, idle_aim_horz_all->idle_aim_horz_all, idle_aim_vert_all->idle_aim_vert_all, idle_firing_dvds->idle_firing_dv, idle_firing_dvdv->idle_firing_dv, idle_firing_stbs->idle_firing_bs, idle_firing_stvc->idle_firing_vc, turn_right->move_all_1, turn_left->move_all_1, bioplasma->idle_all_3
  - meshes shown by default: model_legr, model_venomr, model_scythingtalonsfront, model_neck, model_tongue, model_venoml, model_tail, model_head, model_body, model_legl, model_carapace; hidden (in _allparts only): model_devourerfront, model_barbedstranglerr, model_scythingtalonsback, model_devourerback, model_deathspitter, model_barbedstrangerl, model_crushingclaws
- **genestealer** (32): fb_damage_01 (41f), fb_damage_02 (41f), fb_damage_03 (41f), fb_damage_04 (41f), fb_death_01 (43f), fb_death_02 (43f), fb_get_up (31f), fb_idle_stand_01 (49f), fb_idle_stand_02 (103f), fb_idle_stand_03 (121f), fb_melee_01 (25f), fb_melee_02 (25f), fb_melee_03 (25f), fb_melee_04 (25f), fb_meleedamage_01 (81f), fb_meleedamage_02 (81f), fb_pivot_l (19f), fb_pivot_r (19f), fb_run (25f), fb_special_attack (73f), fb_sprint (25f), fb_syncdeath_01 (151f), fb_syncdeath_02 (151f), fb_syncdeath_03 (23f), fb_synckill_01 (151f), fb_synckill_02 (139f), fb_thrown_fly_far (19f), fb_thrown_slide_far (19f), vis_base (101f), vis_w_claws (101f), vis_w_claws_rending (101f), vis_w_talons_scything (101f)
  - .whe motions (34): die_1->fb_death_01, die_2->fb_death_02, die_random_group->?, melee_1->fb_melee_01, melee_2->fb_melee_02, melee_3->fb_melee_03, melee_4->fb_melee_04, melee_random_group->?, idle_1->fb_idle_stand_01, idle_2->fb_idle_stand_02, idle_3->fb_idle_stand_03, idle_random_group->?, thrown_getup->fb_get_up, special_attack_1->fb_special_attack, turn_left->fb_pivot_l, turn_right->fb_pivot_r, move->fb_run, melee_move->fb_sprint, thrown_death->fb_thrown_slide_far, thrown->fb_thrown_fly_far, synckill_1->fb_synckill_01, synckill_2->fb_synckill_02, syncdeath_1->fb_syncdeath_01, syncdeath_2->fb_syncdeath_02, syncdeath_3->fb_syncdeath_03, vis_body->vis_base, vis_scything_talons->vis_w_talons_scything, vis_rending_claws->vis_w_claws_rending, thrown_2->fb_thrown_fly_far, melee_dam1->fb_meleedamage_01, melee_dam2->fb_meleedamage_02, melee_damage_random_group->?, flag_motion->fb_special_attack, vis_claws->vis_w_claws
  - meshes shown by default: body, claws, head; hidden (in _allparts only): talons_scything, claws_rending
- **hive_tyrant** (49): aim_horizontal_move (37f), aim_vertical (37f), blank (41f), die (66f), die_flying (11f), fire_bot (37f), fire_top (37f), idle_1 (481f), idle_2 (121f), idle_2_old (81f), idle_3_old (241f), jump_godown (11f), jump_goup (2f), jump_setup (12f), jumping (20f), melee_1 (32f), melee_2 (31f), melee_3 (31f), melee_block (61f), melee_block_old (61f), melee_dmg1 (31f), melee_dmg2 (31f), melee_dmg2_old (61f), melee_idle (61f), melee_special (61f), melee_tracking (61f), meleeold1 (61f), meleeold2 (61f), meleeold3 (61f), move (32f), move_ranged (32f), thrown (16f), thrown_die (16f), thrown_getup (16f), vis_adrenal (2f), vis_bs (2f), vis_bw (2f), vis_dvh (2f), vis_dvl (2f), vis_extcaparace (2f), vis_invisible (61f), vis_sackbw (2f), vis_sackst (2f), vis_spikeslegs (2f), vis_spikestail (2f), vis_sth (2f), vis_stl (2f), vis_vc (2f), vis_wings (2f)
  - .whe motions (67): move_land->move+move, idle1->idle_1, jump_flying->jumping, charge->move+move, die->die, vis_bw->vis_bw, vis_stl->vis_stl, vis_wings->vis_wings, vis_adrenal->vis_adrenal, idle2->idle_2, idle_shared->?, vis_sth->vis_sth, vis_dvh->vis_dvh, vis_dvl->vis_dvl, vis_bs->vis_bs, vis_vc->vis_vc, vis_spikes->vis_spikestail+vis_spikeslegs, vis_carap1->vis_extcaparace, vis_carap2->vis_extcaparace, melee_attack->?, melee_attack1->melee_1, melee_attack2->melee_2, melee_attack3->melee_3, zfx_bs->vis_invisible, zfx_dvh->vis_invisible, zfx_dvl->vis_invisible, zfx_vc->vis_invisible, melee_idle->melee_idle, idle_aim_horizontal_top->melee_tracking, idle_aim_horizontal_bot->melee_tracking, aim_vertical_top->aim_vertical, aim_vertical_bot->aim_vertical, jump_goup->jump_goup, jump_setup->jump_setup, jump_godown->jump_godown, jump_breakdown->idle_1, jump_death->die_flying, melee_block->melee_block, melee_dmg1->melee_dmg1, melee_dmg2->melee_dmg2, melee_all->melee_dmg1+melee_dmg2, firing_top->fire_top, firing_bot->fire_bot, move_aim_horizontal_bot->aim_horizontal_move, move_aim_horizontal_top->aim_horizontal_move, synckill_4->?, move_ranged->move_ranged+move, special_attack_1->melee_3, melee_tracking->melee_tracking, thrown->thrown, thrown_getup->thrown_getup, thrown_die->thrown_die, melee_attack1_sth->melee_1, melee_attack1_stl->melee_1, melee_attack1_bw->melee_1, melee_attack2_bw->melee_2, melee_attack2_sth->melee_2, melee_attack2_stl->melee_2, melee_attack_bw->?, melee_attack_sth->?, melee_attack_stl->?, special_attack_1_bw->melee_special, special_attack_1_st->melee_special, firing_bot_bs->fire_bot, melee_all_bw->melee_dmg1+melee_dmg2, melee_all_sth->melee_dmg1+melee_dmg2, melee_all_stl->melee_dmg1+melee_dmg2
  - meshes shown by default: stll, stlr, baselegs, basebody, basehead, bwsword, bwwhip; hidden (in _allparts only): adrenal, dvhr, dvhl, spikes_baselegs_legs, vcspike, spikes_baselegs_tail, venomsack_bwsword, venomsack_str, dvlr, wings, bsbelt, bsgun, extcarapace1, venomsack_stl, venomsack_bwwhip, dvll, vcbelt, extcarapace2, sthr, sthl, vcgun
- **hormagaunt** (51): captureflag1 (91f), captureflag2 (91f), die_normal_1 (18f), die_normal_2 (47f), die_normal_3 (23f), die_thrown_1 (11f), idle_1 (91f), idle_2 (81f), idle_3 (101f), idle_4 (81f), idle_5 (81f), idle_6 (81f), idle_7 (101f), idle_cover_1 (101f), idle_underfire_1 (101f), idle_underfire_2 (101f), idle_underfire_3 (101f), idle_underfire_4 (101f), leap_1 (31f), melee_attack_1 (51f), melee_attack_2 (51f), melee_attack_3 (51f), melee_attack_4 (51f), melee_charge_1 (21f), melee_damage_1 (61f), melee_damage_2 (61f), melee_damage_3 (21f), melee_damage_4 (18f), melee_idle_1 (41f), melee_move_1 (21f), move_1 (19f), move_2 (19f), move_beroc_1 (61f), move_beroc_2 (56f), move_cover_1 (25f), syncdeath_1 (169f), syncdeath_2 (181f), syncdeath_3 (91f), syncdeath_4 (116f), synckill_1_1 (179f), synckill_1_2 (179f), synckill_2 (161f), synckill_3_1 (91f), synckill_3_2 (91f), thrown_death_flying_1 (31f), thrown_death_landing_1 (51f), thrown_getup_1 (83f), thrown_long_1 (19f), thrown_short_1 (11f), thrown_short_2 (21f), vis_adrenalgland (2f)
  - .whe motions (60): idle1->idle_1, idle2->idle_2, idle3->idle_3, idle4->idle_4, idle5->idle_5, idle6->idle_6, idle7->idle_7, idle->?, melee1->melee_attack_1, melee2->melee_attack_2, melee3->melee_attack_3, melee4->melee_attack_4, melee->?, die1->die_normal_1, die2->die_normal_2, die3->die_normal_3, die_thrown->die_thrown_1, idle_underfire1->idle_underfire_1, idle_underfire2->idle_underfire_2, idle_underfire3->idle_underfire_3, idle_underfire4->idle_underfire_4, idle_underfire->?, melee_damage1->melee_damage_1, melee_damage2->melee_damage_2, melee_damage->?, move1->move_1, move2->move_2, move->?, move_cover1->move_cover_1, syncdeath1->syncdeath_1, syncdeath4->syncdeath_4, synckill1_1->synckill_1_1, synckill2->synckill_2, synckill3_1->synckill_3_1, thrown_death_flying->thrown_death_flying_1, thrown_death_die->thrown_death_landing_1, thrown_getup->thrown_getup_1, thrown_long->thrown_long_1, thrown_short1->thrown_short_1, thrown_short2->thrown_short_2, die->?, thrown_short->?, idle_undercover->?, move_underfire1->move_cover_1, leap->leap_1, syncdeath2->syncdeath_2, syncdeath3->syncdeath_3, captureflag1->captureflag1, captureflag2->captureflag2, captureflag->captureflag1+captureflag2, melee_move->melee_charge_1, melee_idle->melee_idle_1, synckill1_2->synckill_1_2, synckill1->?, synckill3_2->synckill_3_2, synckill3->?, melee_damage3->melee_damage_3, melee_damage4->melee_damage_4, idle_cover1->idle_cover_1, adrenal_gland->vis_adrenalgland
  - meshes shown by default: head, body, adrenalgland, teeth, tongue; hidden (in _allparts only): -
- **termagant** (44): capture_flag_plant1 (61f), capture_strategic_point_1 (41f), die1 (21f), die2 (31f), die3 (31f), die4 (41f), idle1 (91f), idle2 (91f), idle3 (91f), idle4 (91f), idle5 (121f), idle6 (121f), idle_fire_devourer (17f), idle_fire_fleshborer (17f), idle_track_devourer (3f), idle_track_fleshborer (3f), idle_undercover1 (61f), melee1 (61f), melee2 (61f), melee3 (61f), melee_charge1 (18f), melee_damage1 (61f), melee_damage2 (61f), move1 (18f), move2 (96f), move3 (18f), move_aim_devourer (31f), move_aim_fleshborer (31f), move_fire1 (18f), move_undercover1 (18f), syncdeath1 (181f), syncdeath2 (181f), syncdeath3 (111f), syncdeath4 (121f), synckill1 (181f), synckill2 (151f), synckill3 (91f), thrown1 (21f), thrown_death_flying (31f), thrown_getup (17f), thrown_getup1 (41f), thrown_landing1 (17f), vis_devourer (3f), vis_fleshborer (3f)
  - .whe motions (53): idle1->idle1, move1->move1, vis_fleshborer->vis_fleshborer, vis_devourer->vis_devourer, movecover1->move_undercover1, move2->move2, move->move1+move2+move3, melee1->melee1, idlecover1->idle_undercover1, runtrack->move_fire1, runaim_f->move_aim_fleshborer, runaim_d->move_aim_devourer, idleunderfire->idle_undercover1, idle_fire_fleshborder->idle_fire_fleshborer, idle_fire_devourer->idle_fire_devourer, idle_track_devourer->idle_track_devourer, idle_track_fleshborder->idle_track_fleshborer, runtrack_d->move_aim_devourer, runtrack_f->move_aim_fleshborer, die1->die1, die2->die2, die3->die3, die4->die4, die->die1+die2+die3+die4, melee2->melee2, melee3->melee3, move3->move3, melee->melee1+melee2+melee3, idle2->idle2, idle3->idle3, idle4->idle4, idle5->idle5, thrown_progress->thrown1, thrownlanding->thrown_landing1, throwngetup->thrown_getup1, idle->idle1+idle2+idle3+idle4+idle5+idle6, idle6->idle6, syncdeath1->syncdeath1, syncdeath2->syncdeath2, syncdeath3->syncdeath3, capture_strategic_point->capture_strategic_point_1, runfire_d->move_fire1, runfire_f->move_fire1, syncdeath4->syncdeath4, synckill1->synckill1, melee_charge1->melee_charge1, synckill2->synckill2, synckill3->synckill3, melee_damage1->melee_damage1, melee_damage2->melee_damage2, melee_damage->melee_damage1+melee_damage2, throwndeathflying->thrown_death_flying, flag_motion->capture_flag_plant1
  - meshes shown by default: fleshborer, head, body; hidden (in _allparts only): devourer
- **tyranid_warrior** (80): capture_all_1 (101f), die_normal_all_1 (111f), die_normal_all_2 (38f), die_normal_all_3 (51f), die_normal_all_4 (28f), die_normal_all_5 (51f), idle_aim_horz_all (37f), idle_aim_vert_all (37f), idle_all_1 (151f), idle_all_2 (201f), idle_all_3 (61f), idle_all_4 (101f), idle_all_5 (161f), idle_all_pose (2f), idle_cover_all_1 (101f), idle_firing_bs (61f), idle_firing_ds (31f), idle_firing_dv (41f), idle_firing_vc (17f), idle_tracking_all (81f), idle_underfire_1 (51f), idle_underfire_2 (51f), idle_underfire_3 (61f), idle_vc_1 (201f), melee_attack_bs_ds_dv_rc_vc_1 (31f), melee_attack_bs_ds_dv_rc_vc_2 (31f), melee_attack_bs_ds_dv_vc_1 (31f), melee_attack_ds_1 (31f), melee_attack_rc_1 (31f), melee_attack_rc_2 (31f), melee_attack_rc_3 (31f), melee_attack_st_1 (17f), melee_attack_st_2 (17f), melee_attack_st_3 (41f), melee_attack_st_4 (31f), melee_attack_st_5 (41f), melee_attack_st_6 (41f), melee_attack_st_7 (61f), melee_damage_all_1 (21f), melee_damage_all_2 (21f), melee_damage_all_3 (21f), melee_damage_all_4 (31f), melee_damage_all_5 (23f), melee_idle_all_1 (31f), melee_move_all_1 (31f), move_aim_horz_bs_vc (37f), move_aim_horz_ds_dv (37f), move_aim_vert_all (37f), move_all_1 (31f), move_cover_all_1 (31f), move_firing_bs (37f), move_firing_ds (31f), move_firing_dv (41f), move_firing_move (31f), move_firing_vc (17f), move_tracking_bs (37f), move_tracking_ds (51f), move_tracking_dv (41f), move_tracking_vc (46f), syncdeath_01 (181f), syncdeath_03 (116f), syncdeath_04 (151f), synckill_4_ds_1 (141f), synckill_4_dv_1 (141f), synckill_4_rc_1 (141f), synckill_4_rc_2 (141f), synckill_4_st_1 (141f), synckill_4_vc_1 (141f), thrown (61f), thrown_death (111f), thrown_getup (191f), vis_barbedstrangler (101f), vis_crest_1 (101f), vis_crest_2 (101f), vis_crest_3 (101f), vis_deathspitter (101f), vis_devourer (101f), vis_rendingclaws (101f), vis_scythingtalons (101f), vis_venomcannon (101f)
  - .whe motions (103): vis_venomcannon->vis_venomcannon, vis_crest_1->vis_crest_1, idle_all_1->idle_all_1, idle_all->idle_all_1+idle_all_2+idle_all_3+idle_all_4+idle_all_5, vis_crest_2->vis_crest_2, vis_crest_3->vis_crest_3, vis_barbedstrangler->vis_barbedstrangler, vis_deathspitter->vis_deathspitter, vis_devourer->vis_devourer, vis_rendingclaws->vis_rendingclaws, vis_scythingtalons->vis_scythingtalons, die_normal_all_1->die_normal_all_1, die_normal_all->die_normal_all_1+die_normal_all_2+die_normal_all_3+die_normal_all_4+die_normal_all_5, idle_cover_all->idle_cover_all_1, idle_cover_all_1->idle_cover_all_1, move_all_1->move_all_1, move_all->move_all_1, move_cover_all->move_cover_all_1, move_cover_all_1->move_cover_all_1, melee_attack_ds->melee_attack_ds_1+melee_attack_bs_ds_dv_rc_vc_1+melee_attack_bs_ds_dv_vc_1+melee_attack_bs_ds_dv_rc_vc_2, melee_attack_ds_1->melee_attack_ds_1, melee_attack_rc->melee_attack_rc_1+melee_attack_rc_2+melee_attack_rc_3+melee_attack_bs_ds_dv_rc_vc_1+melee_attack_bs_ds_dv_rc_vc_2, melee_attack_rc_1->melee_attack_rc_1, melee_attack_rc_2->melee_attack_rc_2, melee_attack_st_1->melee_attack_st_1, melee_attack_st->melee_attack_st_3+melee_attack_st_4+melee_attack_st_5+melee_attack_st_6+melee_attack_st_7, melee_attack_st_2->melee_attack_st_2, melee_attack_st_3->melee_attack_st_3, melee_attack_st_4->melee_attack_st_4, melee_attack_st_5->melee_attack_st_5, melee_attack_st_6->melee_attack_st_6, melee_attack_st_7->melee_attack_st_7, melee_attack_rc_3->melee_attack_rc_3, idle_vc_1->idle_vc_1, idle_vc->idle_vc_1+idle_all_1+idle_all_2+idle_all_3+idle_all_4+idle_all_5, melee_damage_all->melee_damage_all_1+melee_damage_all_2+melee_damage_all_3+melee_damage_all_4+melee_damage_all_5, melee_damage_all_1->melee_damage_all_1, melee_damage_all_2->melee_damage_all_2, melee_idle_all->melee_idle_all_1, melee_idle_all_1->melee_idle_all_1, melee_move_all->melee_move_all_1, melee_move_all_1->melee_move_all_1, synckill_4_st_1->synckill_4_st_1, synckill_4_st->synckill_4_st_1, synckill_4_vc->synckill_4_vc_1, synckill_4_vc_1->synckill_4_vc_1, melee_attack_bs_ds_dv_rc_vc_1->melee_attack_bs_ds_dv_rc_vc_1, melee_attack_bs_ds_dv_vc_1->melee_attack_bs_ds_dv_vc_1, melee_attack_dv->melee_attack_bs_ds_dv_rc_vc_1+melee_attack_bs_ds_dv_vc_1+melee_attack_bs_ds_dv_rc_vc_2, melee_attack_vc->melee_attack_bs_ds_dv_rc_vc_1+melee_attack_bs_ds_dv_vc_1+melee_attack_bs_ds_dv_rc_vc_2, melee_attack_bs->melee_attack_bs_ds_dv_rc_vc_1+melee_attack_bs_ds_dv_vc_1+melee_attack_bs_ds_dv_rc_vc_2, die_normal_all_2->die_normal_all_2, idle_underfire->idle_underfire_1+idle_underfire_2+idle_underfire_3+idle_all_1, idle_underfire_1->idle_underfire_1, idle_underfire_2->idle_underfire_2, idle_underfire_3->idle_underfire_3, idle_all_2->idle_all_2, synckill_4_dv_1->synckill_4_dv_1, synckill_4_ds_1->synckill_4_ds_1, synckill_4_ds->synckill_4_ds_1, synckill_4_dv->synckill_4_dv_1, idle_all_3->idle_all_3, idle_all_4->idle_all_4, idle_all_5->idle_all_5, synckill_4_rc->synckill_4_rc_1, synckill_4_rc_1->synckill_4_rc_1, capture_all->capture_all_1, capture_all_1->capture_all_1, die_normal_all_3->die_normal_all_3, melee_damage_all_3->melee_damage_all_3, melee_damage_all_4->melee_damage_all_4, melee_attack_bs_ds_dv_rc_vc_2->melee_attack_bs_ds_dv_rc_vc_2, flagplant_1->idle_all_1, flagplant_2->idle_all_1, die_normal_all_4->die_normal_all_4, die_normal_all_5->die_normal_all_5, melee_damage_all_5->melee_damage_all_5, idle_aim_horz_all->idle_aim_horz_all, idle_aim_vert_all->idle_aim_vert_all, idle_firing_ds->idle_firing_ds, idle_firing_dv->idle_firing_dv, idle_firing_bs->idle_firing_bs, idle_firing_vc->idle_firing_vc, idle_tracking_all->idle_tracking_all, move_firing_ds->move_firing_ds, move_firing_bs->move_firing_bs, move_firing_dv->move_firing_dv, move_firing_vc->move_firing_vc, move_firing_move->move_firing_move, move_aim_horz_bs_vc->move_aim_horz_bs_vc, move_aim_vert_all->move_aim_vert_all, move_tracking_ds->move_tracking_ds, move_tracking_dv->move_tracking_dv, move_tracking_bs->move_tracking_bs, move_tracking_vc->move_tracking_vc, move_aim_horz_ds_dv->move_aim_horz_ds_dv, thrown->thrown, thrown_death->thrown_death, thrown_getup->thrown_getup, syncdeath_4->syncdeath_04, bioplasma->idle_all_5, syncdeath_3->syncdeath_03, syncdeath_1->syncdeath_01
  - meshes shown by default: legs, devourer, scythingtalons, tail, torso, tongue, head, teeth, scythingtalonsupper; hidden (in _allparts only): crest3, crest2, crest1, rendingclaws, barbedstrangler, venomcannon, deathspitter


## Buildings (bld_*)

`tools/convert_all.sh buildings` -> `out/ua/bld_*.glb/.json`; `make_models.py bld_...` -> `out/tyrm/bld_*.tyrm`
(one looping idle clip, or none = bind pose). Contact sheet: `render_sheet.py -- OUT 360 --buildings
<glbs>` (3/4 views: bind pose, idle mid-clip, build clip at 45 %) -> `out/ua/sheet_buildings.png`.
`glb2tyrm.py --clips ""` now means "no clips" (omitting `--clips` still means all); GLBs without a
skin or with unskinned primitives are handled (rigid bind to the nearest joint ancestor / a `root`
joint). Unit .tyrm outputs were verified byte-identical (decompressed) after that change.

| model | source | tris | footprint X x Z (m) | height (m, ymin..ymax) | idle clip | build clip | notes |
|---|---|---|---|---|---|---|---|
| bld_hq | TA `Structures/hq.whm` | 1618 | 10.0 x 7.07 | 12.42 (-3.35..9.07) | idle (541f) | build (841f), drop | tier-1 look `vis_vis_1`; tiers 2/3 (`upgrade_t2/t3` + `vis_vis_2/3`) in `_allparts` |
| bld_troophive | TA `troophive.whm` | 5048 | 6.86 x 7.41 | 4.96 | idle_1 | build, build_placement | |
| bld_capillarytower | TA `capillarytower.whm` | 638 | 9.9 x 12.76 | 21.65 (-1.67..19.98) | idle1 (452f) | build (1801f) | |
| bld_elitehive | TA `elitehive.whm` | 4007 | 8.14 x 8.91 | 9.97 | idle_1 | build, build_placement | |
| bld_heavyhive | TA `heavyhive.whm` | 4033 | 8.1 x 10.1 | 8.46 | idle | build, build1-3, drop | |
| bld_magmavent | TA `magmavent.whm` | 190 | 6.2 x 5.91 | 13.48 | idle_1 | build (1771f), drop | |
| bld_reclamationpool | TA `reclamationpool.whm` | 2480 | 8.93 x 8.08 | 5.44 | idle | build, placement | |
| bld_relichive | TA `relichive.whm` | 2040 | 10.74 x 9.37 | 8.26 | idle_1 | build, build_placement | |
| bld_sporechimney | TA `sporechimney.whm` | 2274 | 7.99 x 8.38 | 7.4 | idle_1 | build_1_main/claws, build_2 | `vis_stage_3` = all 3 towers + claws (stage 1/2 = growth) |
| bld_stealerhive | TA `stealerhive.whm` | 5549 | 8.16 x 7.13 | 4.42 | - | - | no animations at all; static |
| bld_warriorhive | TA `warriorhive.whm` | 3691 | 7.81 x 7.68 | 5.33 | idle1 | build, grow, underground, drop | |
| bld_drop | TA `drop_building.whm` | 296 | 0.09 x 0.13 | 0.08 | - | - | NOT a building: invisible 0.1 m marker 45 m up (motion `invisible!`) |
| bld_tyranid_base | THB `race_tyranid/structures/tyranid_base.whm` | 5651 | 14.7 x 14.7 | 12.77 | idle_01 (healthy) | birth | idle_02/03 = damage states; transition_from1to2/2to3 = addons |
| bld_capillary_vein | THB `race_tyranid/structures/capillary_tower.whm` | 1040 | 7.8 x 6.58 | 14.42 | idle1 | terraform | `vis_normal` healthy; light/heavy/wreck damage meshes in `_allparts` |
| bld_hive_nest | THB `tyranids/structures/Hive_nest.whm` | 955 | 7.57 x 7.75 | 3.36 | idle | build | grey/red: no `.wtp` team-colour file, baked diffuse only |
| bld_hive_nest_big | THB `Hive_nest_big.whm` | 955 | 7.57 x 7.75 | 3.36 | idle | build | same .whm bytes as Hive_nest (size differs only in ebps) |
| bld_improved_nest | THB `Improved_Nest.whm` | 955 | 15.13 x 15.49 | 6.71 | idle | build | 2x nest, purple/green texture |

Heights include parts sunk below the origin in bind pose (ymin < 0); `height` in mapping.json is the
full bind-pose bounds height (the plugin scales by `BMax.y - BMin.y`, so these give scale 1, DoW1
units unscaled). Not yet compared against the Ork structures they will cover.

## Problems / caveats

- **Official ModDB files not downloaded.** moddb.com serves a Cloudflare "verify you are human"
  page to curl and to the headless browser (`navigator.webdriver` true); I did not try to get past
  it. Used the archive.org mirror (portable install, UA **1.89.53**, not the latest 1.89.55a).
  The Tyranid art comes from Tyranid Mod 0.5b3 (unchanged since 2020) plus UA THB files;
  1.89.55a may have touched the THB ones (ua_tyranids genestealer/broodlord, swarmlord, ...).
  To verify: fetch the two official `.exe`s by hand and diff `Tyranids_Art/` and THB `art/ebps/races/{tyranids,ua_tyranids}`.
- archive.org's per-file view of the 7z returned 0 bytes, and the Tyranid files sit at the end
  of a 4.3 GB solid block, so the whole 7.9 GB archive had to be fetched (24 range connections, ~13 min).
- **THB `races/tyranids/troops/gargoyle.whm` does not load** in blender_dow (strict: mesh `body`
  reserved field 204; non-strict: garbage string length -> `struct.error`). Converted the Tyranid
  Mod's `gargoyle.whm` instead (`gargoyle_tm05`). Relic-Game-Tool was not tried on it.
- **Mesh visibility is not representable in glTF** here (Blender 5.3's exporter has no
  KHR_node_visibility). DoW picks weapons/wargear by `vis_*` animations driven by `.whe`
  motions/conditions; `<unit>.glb` bakes in one loadout, `_allparts.glb` has every mesh, and
  the per-animation visibility table is in the `.json`. Loadouts chosen: termagant fleshborer (auto,
  from the .whe default-weapon clause), genestealer `vis_base,vis_w_claws`, warrior
  `vis_scythingtalons,vis_devourer`, carnifex `vis_stfr,vis_vc` (talons + venom cannon), hive tyrant
  `vis_bw,vis_stl` (bonesword/lash whip + lower talons). Others: auto (first `vis_*`), so e.g.
  `tyranid_warrior_heavy`/`rangedgaunt`/`bld_hq` may show an odd loadout; rerun with `--vis`.
  The `force_invisible` flag blender_dow reads is "this animation does not drive this mesh", not
  "hidden": in DoW2-style rigs (`alt_*`) idle flags every mesh, hence the 25 % fallback in ua_convert.py.
- Team colour is **baked** (Leviathan scheme, Cycles DIFFUSE colour pass), so the GLBs have no
  separate team-colour masks, specular or self-illumination maps. The masks are in the `.wtp`
  files (`texture_share/<unit>_default.wtp`) if DoW4 army-painter-style tinting is wanted later.
- The UA `race_tyranid` (DoW2-styled) set ships without most infantry textures:
  `alt_genestealer`, `alt_hormagaunt`, `alt_tyranid_warrior` (and the body of `alt_termagant`)
  are untextured; `alt_carnifex` and `alt_hive_tyrant` are textured. `alt_carnifex` is the same
  model as THB `carnifex_uber` (`carnifex_uber_tervigon`).
- Minor: `zoanthrope.glb` has an extra animation `move_1-Skeleton.001` (an action with two
  skeleton slots split by the exporter); `rangedgaunt` loses `idle_aim_1` (no bone keys);
  `hive_tyrant_allparts` has 202 joints vs 201. Every animation is force-sampled per frame
  for every bone, so files are 5-33 MB (`export_optimize_animation_size` would shrink them).
- Contact sheet columns are camera yaw 0 deg / 90 deg / 45 deg in Blender space, not "model front"; the
  third column is a mid-frame of a melee/move action, which proves skinning + animation survive
  the GLB round trip. Units are DoW units (~1 m), Y-up glTF, no rescale.
- Hermes `web_search` was not used (broken here). Other agents committed an earlier
  `tools/segdl.py` / `tools/ua_convert.py` in `faed628`; my later edits and the other new tools
  are uncommitted in the working tree (no assets in git; `src/` and `out/` are ignored).
- Disk: `src/ua` 30 GB (7.9 GB 7z + 23.5 GB extracted; the 7z can be deleted), `out/ua` 0.7 GB.

