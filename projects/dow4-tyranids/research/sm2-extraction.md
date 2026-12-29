<!-- Copy of ~/workspace/dow4-tyranids/private/sm2-extraction.md. Edit the source, then run tools/sync.py. -->

# Space Marine 2 -> Blender/GLB: extracting the Tyranids (feasibility brief)

Research only (2026-12-22). Nothing was installed or downloaded. Facts below come from the cited pages.
Items marked "unverified" need the game files to confirm.

## Update 2026-12-27: works on Linux, no Windows machine, clips included

Tested with the sample files of the Mod Tools; the game's own files were not available. Tool: `~/workspace/dow4-sm2` (local, not
published). This replaces the effort estimate and the tool choice below.

- Saber's own converter in `ModEditor/tools/bin/ModelConverter` (not the copy in `ModelConverter/`) reads cooked `.tpl` and runs with
  .NET 8 on Linux, about 6 s a model. It ends with "press any key" and a crash when there is no console; its output is complete.
  IndexV2, LibSaber and a Windows VM are not needed.
- `Saber.Format.FioSaveLoad.dll` beside it holds the whole clip reader (`SaberAnimation`): inline and streamed clips, root motion,
  events. No decoder of our own is needed. Round trip on the Hormagaunt rig: 0.03 mm, 0.05 degrees.
- At the game's camera size LOD2 of the Hormagaunt (9,405 triangles) cannot be told from LOD0 (34,578) in a grey render. LOD0 is for
  cutscenes. Its 57 bones are no more than the 60 of the model in use.
- Characters are kits with alternatives (four Hormagaunt heads): exporting every part gives all heads at once. Choose parts per unit.
- `ModEditor/paks/client/editor/editor_prefabs.pak` lists about 13,600 model names of the game without the game. Of use here:

| For | Names |
|---|---|
| Tyranid units | `cc_warrior_melee`, `cc_warrior_ranged` (clip set `tyranid_warrior`), `boid_gargoyle` |
| Tyranid buildings, ground | `cc_sporocyst_crashed`, `tyr_tyrannocyte_01`, `tyr_corruption_*` (capillaries, clots, tentacles, walls, "pimples"). Other `tyr_*` names are Imperial scenery of the Hive Tyrant level |
| Chaos | `cc_rubric_marine`, `cc_rubric_constructor`, `cc_scarab_terminator`, `cc_ch_constructor_*` (the traitor player classes) |
| Guard, Marines | `cc_cadian_shock_trooper`(`_female`), `am_lemanruss_01`, `am_chimera_01`, `am_baneblade_01`, `am_hydra_01`, `am_manticore_01`, `am_valkyrie_01`, `imp_rhino_01`, `imp_predator_01`, `imp_thunderhawk_01` |

- Coverage of the Tyranid pack: 13 of 15 units. Genestealer and Broodlord are not in SM2 and stay with Battlesector; Zoanthrope, Lictor,
  Ravener and Rippers are in SM2 and missing in Battlesector. Gargoyle and Ripper have few clips.
- Open: any real file of the game, a converted model inside DoW4, frame time of marine rigs (107-238 bones).

### Same day, with the game's files

- Works on the real game (build 27227744). 358 of 361 clips with "warrior" in the name read. Quaternions are used as stored.
- The tool is public: `tools/sm2.py`, `pack_sm2.py`, `sm2.json` in dow4-factions; `better_models.py` takes each model from the first
  installed game that has it (Space Marine 2, Battlesector, Dawn of War III).
- The skin's joint list leaves out bones in between (a Warrior's `CLAVICLE_legs_*`, `HIP_*`): keep every ancestor or the legs sink
  a metre. Bones without weights can go (Warrior: 189 in the clips, 103 used).
- Which parts belong together: `ssl/inst_constructor/inst_constructor_templates.sso` (`T_Warrior_Ranged_Assault`); the template of a
  creature is named in its `npc_*_client.cls` or `librarium_character_*.cls`.
- In DoW4: 12 Warrior squads seen running, standing, shooting. Posing 7.8 microseconds per model and frame against 4.1 for Battlesector's.
- More Tyranids there than listed: `cc_neurothrope`, `cc_winged_tyranid_prime`, `cc_hierophant`, `cc_swarm_hormagaunt`.

### All units (2026-12-27, evening)

- Done: 13 Tyranids, 8 Chaos (Marine, Havoc, Berzerker, Raptor, Terminator, Helbrute as Dreadnought, lesser Sorcerer, Cultist), Lord of Change.
- `cc_ch_constructor_soldier` holds the parts of all six player classes of plain Chaos Marines (ch_soldier/raider/tank/support/sniper/berserk
  _..._01/02); Saber's converter needs 95 s for it, so a run converts it once (`Model.once`).
- The rigs hold the skeleton twice. Weapon bones (GUN_R, GUN_L, GUN_L_StaffHolder) hang on the twin that never moves: attach them to the skinned
  one. first/second/melee_weapon_pivot are holsters. Cultists carry the rifle on Gun_pose (below GUN_ANIM, not below the hand).
- A held thing is hidden by dropping its bone 500 m (Lord of Change's staff in the daemonhost clips).
- Clips of kind `AnimationOptimized`: Saber's own unpacking has a loop that never runs, `sm2anim` does it itself. 89 of 23,225 clips are a newer version.
- `<texture>_cc`: r = plates, g = second colour, b = trim.
- Rippers (`crawlinger_ripper`): no skeleton; `..._01_data` is 321 vertices x 201 frames, 8 bit, absolute places, frame 0 = the stored model.
  Frames: 0-13 leap, 14-34 bite, 35-76 crawl, 108-138 raised idle, 170-200 low idle.
- Not used: Tzaangors, Chaos Spawn, Heldrake, Vortex Beast, exalted Sorcerer, Neurothrope, winged Prime, Rubric Marines: no unit of ours fits them yet.

## Verdict (2026-12-22, partly replaced by the update above)

**Feasible with effort. Not blocked.**

- **Meshes, skeleton, skin weights and textures: feasible now.** Community tools already export SM2 `.tpl`
  models as rigged, skinned meshes. The best-known GUI (IndexV2) is Windows-only and was last fixed for
  patch 10.2. Its parser library (LibSaber) is plain .NET 8 and still read patch-15 data in December 2026,
  so a headless Linux exporter is possible.
- **Animations: feasible with effort.** No public tool exports SM2 character animation. Saber says
  ModelConverter "will not support" real character animations. The `.sani` clip format is documented, and an
  MIT Python decoder exists for the common case (inline Q16 clips). We would have to finish the streamed-clip
  case and the root-motion chunk, then bake the clips onto the extracted skeleton.
- **Licence: private use only, and even that breaks the EULA's extraction clause.** Never publish or
  redistribute (details in the last section).

Rough effort: about 2-4 days for a rigged Hormagaunt or Warrior with textures in Blender. About 1-3 weeks
for a decoder that covers every clip plus a full Tyranid roster with clips mapped to a DoW4 move set.

## Tools that exist today

| Need | Tool | State | Platform |
|---|---|---|---|
| Archive unpacking | `.pak` files are **plain ZIP** (stored or deflated). Python `zipfile`, 7-Zip and WinRAR all read them ([ordo-errata how-it-works](https://github.com/unfo/ordo-errata/blob/main/docs/how-it-works.md), [texmipper readme](https://github.com/vash2pid/texmipper)) | works | any |
| Models `.tpl` + `.tpl_data` -> FBX/glTF/COLLADA | **IndexV2** by Wildenhaus ([repo](https://github.com/Wildenhaus/IndexV2), [releases](https://github.com/Wildenhaus/IndexV2/releases)). SM2 support since v0.4.0 (2024-09), bulk export, glTF2 export added in 2024-10. Latest is v0.4.0.2-Hotfix2 (2025-09-24, "Update 10.2 support") | Patches V7 and 10.x broke it before ([ResHax thread p.2](https://reshax.com/topic/1057-space-marine-2-tpl-models/page/2/)). Unmaintained ("I don't have the time or desire"). It may be broken again on patch 15/16 | Windows WPF app, needs .NET 8 desktop runtime |
| Same, as a library | **LibSaber** ([repo](https://github.com/Wildenhaus/LibSaber), master `1311ab28`, 2025-09-24). Has SM2 `tplSKIN`, `tplLOD_DEF`, tpl-baked anim structures. Target is `net8.0` (not Windows-only) | used by Iron Hands Forge on patch-15 data (Dec 2026) | .NET 8, should build on Linux |
| Headless SM2 -> GLB extractor (reference code) | **Iron Hands Forge** `tools/extractor` ([Program.cs](https://github.com/MrProhaMaster/iron-hands-forge/blob/main/tools/extractor/Program.cs), DirectGlbWriter.cs, MIT). Pins IndexV2 `28a0ce0f` + LibSaber `1311ab28`. Exports skinned GLB with 4 or 8 influences and validates bind matrices and weight sums ([local-preparation.md](https://github.com/MrProhaMaster/iron-hands-forge/blob/main/docs/local-preparation.md)) | works for Space Marine constructors and weapons. Tyranids untested, but it uses the same format | Windows prep script (PowerShell + .NET 8 SDK + Python/NumPy). The code itself is portable |
| Forks with SM2 fixes | [Fyrene/IndexV2](https://github.com/Fyrene/IndexV2) (2026-06: "Preserve SM2 animation helper nodes as FBX bones", hierarchical bone export), [Baegovda/IndexV2 "Suckdex"](https://github.com/Baegovda/IndexV2) (2026-10, UI only), [ThomasWhaley/IndexV2SM2Compatible](https://github.com/ThomasWhaley/IndexV2SM2Compatible) (2025-09) | unknown on the current patch | Windows |
| Textures `.pct.resource` + `_N.pct_mip` | Header (YAML-ish: `format`, `sx`, `sy`, `mipMaps`) sits in `resources.pak`. Mips sit in `default_pct_*.pak`. Formats: 52 = BC7, 36 = BC5, 37 = BC4, 0 = RGBA8 ([ordo-errata](https://github.com/unfo/ordo-errata/blob/main/docs/how-it-works.md), [universal-modder models note](https://github.com/rehan-remade/universal-modder/blob/main/knowledge/games/warhammer-40-000-space-marine-2/sm2-models-tpl-format-modelconverter-and-textures.md)). Decode with Pillow `bcn` or `texture2ddecoder`. IndexV2 exports PNG/DDS/TGA. [texmipper](https://github.com/vash2pid/texmipper) does pct_mip <-> tga (mainly for modding; normal maps not supported) | works | texmipper: Windows 10 + .NET 8 desktop. A Python decode runs anywhere |
| Animations `.sani` (+ `.sani_data` sidecar) | **Iron Hands Forge** [`tools/sani_decoder.py`](https://github.com/MrProhaMaster/iron-hands-forge/blob/main/tools/sani_decoder.py) (MIT, Python + NumPy). Decodes ETNA/SANI v3 Q16 inline clips to per-bone TRS. Raises NotImplementedError on streamed chunks 246/247. Format write-up (chunks 241 meta, 242/243 regular/additive, 244 trajectory = root motion, 245 events, 246/247 streamed; stereographic quaternions; 11/11/10 packed positions) is in the [universal-modder enemies note](https://github.com/rehan-remade/universal-modder/blob/main/knowledge/games/warhammer-40-000-space-marine-2/sm2-new-enemies-npc-classes-and-morpheme-animation.md). That author parsed all ~44,900 retail clips with their own reader (not published) and used Saber's `FioSaveLoad` library from the Mod Tools as the oracle | partial (inline only) | Python, any |
| Official Saber toolset | **Modding Toolset** ([Nexus 280](https://www.nexusmods.com/warhammer40000spacemarine2/mods/280), by SaberInteractive, v15.2, 2026-10-19; also Steam tool app 3856330; [docs](https://spacemarine2-modding.prismray.io/)). Contains Mod Editor (`IntegrationStudio.exe`), ModelConverter (USF <-> glTF), UsfExporter, TextureConverter, the `ToolsSource` C# source, SampleUsf and PremadeTemplates. **The samples include `cc_hormagaunt.usf`**, which converts to a rigged glTF ([Hormagaunt example](https://spacemarine2-modding.prismray.io/guides/model_converter/examples_for_beginners/example_4_hormagaunt/)) | The official FAQ says no TPL -> glTF tool is planned ("use IndexV2 ... LODs, CDT and Skeleton are there"). It says tpl-baked animations work and real character animations "will not be supported" ([FAQ](https://spacemarine2-modding.prismray.io/guides/model_converter/faq_and_troubleshooting/)). A community note says the newer `ModEditor/tools/bin/ModelConverter` does convert tpl -> glTF (v14), with quirks (universal-modder models note) | Windows (.exe, .NET 8, SharpGLTF). On Linux it might run under `dotnet` or Wine (untested) |
| Blender helpers | [narascode/SM2Mat](https://github.com/narascode/SM2Mat) (Blender 5.1 add-on that builds SM2 materials on Index FBX exports), [GameOverloads/Space-Marine-2-Shader-Resources](https://github.com/GameOverloads/Space-Marine-2-Shader-Resources) | cosmetic | any |
| Noesis / Hex2Obj / XeNTaX | No SM2 Noesis plugin was found. The ResHax thread used Hex2Obj by hand until Index appeared ([ResHax tpl thread](https://reshax.com/topic/1057-space-marine-2-tpl-models/), [pct thread](https://reshax.com/topic/1058-space-marine-2-pct_mip-pctresource-textures/)). QCViewer (Quake Champions/WWZ) does not read SM2 | none | n/a |
| Nexus "extract/export" tools | GraphQL over all 388 SM2 mods (game id 6771) found no extractor. Tools there are packing and modding aids: PakCacher (mod 65), Mod Loader (386), Furnace map add-on for Blender (399), the Saber toolset (280) | n/a | n/a |

Older routes, now obsolete: ChemGuy1611's [SM2-Modding](https://github.com/ChemGuy1611/SM2-Modding) (hex-editing paks with ImHex; "obsolete after game version 7.0").
[BOTProT800/Space-Marine-2-Modding](https://github.com/BOTProT800/Space-Marine-2-Modding) is a wiki for the official Mod Tools and covers no extraction.

**dow4-armoury (Uriel1339):** [README](https://github.com/Uriel1339/dow4-armoury/blob/main/README.md),
[package/CREDITS.txt](https://github.com/Uriel1339/dow4-armoury/blob/main/package/CREDITS.txt),
[release.json](https://github.com/Uriel1339/dow4-armoury/blob/main/release.json) and the Nexus 121 description
only say "meshes and maps converted from Space Marine 2's files". They do not name the tool chain. Their parts
are rigid helmets (`LOD0..5.glb` + `materials/normal/ao/curvature.png`), not rigs or clips, so they prove
static mesh and texture conversion only.

## File layout (where Tyranid data lives)

Paths are under `client_pc/root/paks/client/` (sources: universal-modder foundations note, ordo-errata, IHF extractor).

- `default/default_tpl*.pak`: models. Per model: `<name>.tpl` (object tree, GeomManager), `.tpl_data` (vertex
  and index streams), `.lods_base`, `.geom_dbg`, `.cdt`, `.tpl_markup` (locators, physics, render params).
- `resources.pak` (~87 MB): every `.resource` manifest. `<name>.tpl.resource` links tpl data, `.td` materials
  and `.pct`. `.pct.resource` holds texture headers. `.sani.resource` and `<set>.mr.resource` (JSON clip list
  per Morpheme network) tie clips to creatures.
- `default/default_pct_*.pak` (32 paks, ~50 GB): texture mips `pct/<tex>_N.pct_mip`. `_1`, or the lowest N,
  is the largest mip.
- `default/default_animation.pak`: `.sani` + `.sani_data` clips and `morpheme/<set>/<set>.nmb` networks.
- `default/default_other.pak`: text SSL data (`ssl/**/*.sso`, `.cls`). The archetypes are in
  `ssl/spawn_system/archetypes/archetypes_library.sso` (group `NPC_TYRANIDS`), and the classes name each
  creature's tpl and Morpheme set.
- Which `default_tpl_N` / `default_pct_N` pak holds which Tyranid is **unknown until we list the paks'
  central directories**. Steam has no partial install, but DepotDownloader `-filelist` can fetch single paks
  (see Install below).

## Tyranid roster in SM2

From the [Fandom Tyranids page](https://spacemarine2.fandom.com/wiki/Tyranids), plus the variants named in the [missions note](https://github.com/rehan-remade/universal-modder/blob/main/knowledge/games/warhammer-40-000-space-marine-2/sm2-missions-scenarios-faction-swaps-and-esd-spawning.md).

| Unit | In SM2 | Animated in combat (has a network + clips) | Notes |
|---|---|---|---|
| Termagant | yes (Minoris) | yes | ranged gaunt |
| Hormagaunt | yes (Minoris), plus a "Hormagaunt Sergeant" variant | yes | official sample `cc_hormagaunt.usf` in the Mod Tools |
| Tyranid Warrior | yes (Majoris). Assault, whip, ranged (venom cannon / deathspitter) variants | yes | network has 3 sets, ~1200 nodes, **195 channels** (= bone count) per the enemies note. Good donor rig |
| Ravener | yes (Extremis) | yes | |
| Lictor | yes (Extremis) | yes | has interplay/execution sequences |
| Zoanthrope | yes (Extremis) | yes | hovering |
| Neurothrope | yes (Terminus) | yes | boss variant of the Zoanthrope |
| Biovore | yes (Extremis) | yes | |
| Spore Mine | yes (Minoris) | simple | floating mine |
| Carnifex | yes (Terminus) | yes | |
| Hive Tyrant | yes (Terminus) | yes | the community boss mod reused its moves |
| Hierophant Bio-Titan | yes (Terminus, `TyrHierophant`, ~45 m) | yes (long-range set) | one 2048 texture set on PC |
| Trygon | yes (scripted encounters) | scripted | |
| Gargoyle | campaign only | **only perch / die / fly-by clips**. Real flight is a cosmetic boid flock | the porting note says the gargoyle fly-by clips share the Warrior host's rig ("same rig"). Unverified |
| Ripper | campaign only | probably minimal | |
| Genestealer, Harpy | **not in SM2's roster** (not on the wiki list) | n/a | need other sources (UA prototype, or new art) |

**Do gaunt types share a skeleton? Unverified.** No source states it. Facts that help: every clip in an
animation set has the same channel list as that rig's bone order. Bone *names* are what the clips bind to.
NPC clips run at 30 fps. Most bones' translations are stored as "fixed" bind offsets, with only ~25 animated
(pelvis, spine, tail, hands, feet), which makes retargeting easier (enemies note). Step 4 below checks it in
one pass by diffing the skin joint lists and the `.sani` channel lists of the Termagant and the Hormagaunt.

## What extraction gives, and known breakage

- **Rigged skinned meshes with weights: yes.** Index exports skeleton + weights + LODs + CDT (official FAQ).
  The Index author fixed bone weights in 2024-09 ([ResHax](https://reshax.com/topic/1057-space-marine-2-tpl-models/)).
  IHF exports 4-8 influences per vertex with bind-matrix checks.
- **Known issues:**
  - In Index's FBX, "it loses a lot of important info" (materials, metadata).
  - The early build left the base head unparented, and normal maps come out OpenGL-style (Z rebuilt).
  - SM2 uses DirectX normals. Tyranid spec maps are R metal 0 / G roughness / B AO. Diffuse alpha is a
    subsurface mask. On Tyranid sets `_em` is AO, not emissive (enemies + models notes).
  - The Saber tpl -> glTF route puts skinned meshes on anonymous root nodes and leaves unnamed `Obj<id>`
    nodes without matrices (models note).
  - Index breaks on big patches (V7 Apr 2025, 10.x Sep 2025). The game is now at patch 15/16, past Index's
    last fix. LibSaber master still worked for IHF in Dec 2026.
- **Animations: not from any off-the-shelf tool.**
  - Inline Q16 clips decode with IHF's script, which IHF used for walk/run on a 282-bone Primaris rig.
  - Streamed clips (246/247, all frames in the `.sani_data` sidecar), the trajectory/root-motion chunk 244
    and the v1 cinematic compression ids are not covered by public code. We write that ourselves, following
    the enemies note's byte layout.
  - Additive layers are deltas from frame 0.
- **Windows-only parts:**
  - Index GUI (WPF), Saber Mod Tools (`.exe`), texmipper and the IHF prep script. Under Wine/Proton, WPF is
    unreliable. Plan on a **Windows VM** if we want the GUI or the official ModelConverter.
  - Linux-native route: Python `zipfile` for paks, Python BC7 decode for textures, the Python `.sani`
    decoder, and a small .NET 8 console on LibSaber + IndexV2's SM2 MeshBuilder (as IHF does). Assimp needs
    the linux-x64 native package, or reuse IHF's DirectGlbWriter. Plausible but not tested.

## Install size

- Steam store minimum: **75 GB** ([appdetails 2183900](https://store.steampowered.com/api/appdetails?appids=2183900)).
- Current base depot 2183901: **100.6 GB on disk, 80.3 GB download** ([api.steamcmd.net/v1/info/2183900](https://api.steamcmd.net/v1/info/2183900)).
  ordo-errata measured ~93 GB at patch 15.1 (client_pc ~84 GB, server_pc ~9 GB).
- **Skip the 4K Texture Pack** DLC 3202690 (133 GB). The base 2K textures are enough for RTS-scale units.
- Saber Mod Tools (app 3856330): 2.9 GB on disk, 0.72 GB download, Windows. Download them **without
  installing the game** to get the `cc_hormagaunt` sample.
- Minimal set for Tyranids: `resources.pak` (~87 MB), `default_other.pak` (~0.5 GB), every `default_tpl*.pak`,
  `default_animation.pak` and the `default_pct_*.pak` files that hold Tyranid mips (up to ~50 GB if we cannot
  narrow them). Use [DepotDownloader](https://github.com/SteamRE/DepotDownloader) with `-filelist` regexes, as
  ordo-errata does ([depot-filelist.txt](https://github.com/unfo/ordo-errata/blob/main/tools/depot-filelist.txt),
  [maintenance.md](https://github.com/unfo/ordo-errata/blob/main/docs/maintenance.md)). It needs the user's own
  Steam login, typed by him. Run `-manifest-only` first to see the pak sizes. On 9900x a plain full install
  (~100 GB) may simply be easier.

## Licence / IP

- **Focus Entertainment EULA** ([Steam EULA 2183900](https://store.steampowered.com/eula/2183900_eula_0)):
  - Art. 1: licence for "personal and non-commercial use".
  - Art. 3: you may not "reverse engineer ... attempt to extract ... modify, adapt, merge, convert ... or
    create derivative works ... without the prior written consent of Focus Entertainment".
  - Art. 11 (UGC): "You agree not to use the UGCs outside the Multimedia Program in which they were
    generated ... In general, you are prohibited from extracting any component of the Multimedia Program
    from the latter."
- **Saber modding Legal Notice** ([docs](https://spacemarine2-modding.prismray.io/getting_started/legal_notice/)):
  mods must follow the EULA, contain only Warhammer 40,000 content, must not be charged for, and must not
  contain AI or AI-assisted material. Saber's toolset permits modding SM2 itself, not taking assets into
  another game.
- Games Workshop owns the Tyranid IP. KING Art/Deep Silver hold the DoW4 licence, which is a different licence.
- **Position:**
  - Using SM2 assets in DoW4 is outside every permission given. Even private use technically breaches the
    EULA's extraction clause; the practical risk for a private build is low.
  - **Never redistribute**: not on Nexus, GitHub or to friends. Keep everything in `src/` and `out/`
    (git-ignored, as this repo's README requires).
  - dow4-armoury shipping SM2 helmets on Nexus is a precedent of risk, not a permission.
  - Not legal advice.

## Step list (when we do it)

1. **Pilot without the game.** The user installs Steam tool app 3856330 (Mod Tools, 0.7 GB).
   - Take `SampleUsf/cc_hormagaunt.usf` (or `PremadeTemplates`) and run `ModelConverter.exe <abs path>.usf`
     (try `dotnet ModelConverter.dll` on Linux, else a Windows VM).
   - Import the glTF into Blender. Check `ROOT` (bones), `skinned_geometry`, weights, LODs and the bone count.
   - Write down which other Tyranid samples ship.
2. **Get the data.** Either install SM2 on 9900x (~100 GB, base only, no 4K pack, never launch it, so EAC
   and mods do not matter), or use DepotDownloader `-manifest-only`, then `-filelist` for `resources.pak`,
   `default_other.pak`, `default_tpl*.pak`, `default_animation.pak` and later the needed `default_pct_*.pak`.
   Treat the install as read-only.
3. **Inventory** (Python `zipfile`, Linux):
   - List every pak's entries into `src/sm2/index.jsonl`.
   - Grep the Tyranid archetypes and classes in `default_other.pak` to map unit -> tpl name -> Morpheme set.
   - Read each set's `.mr.resource` in `resources.pak` to get its clip list.
   - Record which pak holds each tpl, sani and pct mip, then fetch only the needed pct paks.
4. **Skeleton check.**
   - Dump the skin joint names and parents of each Tyranid tpl, and the channel list of one `.sani` per set.
   - Group the units by identical rigs (Termagant vs Hormagaunt; Warrior vs Gargoyle; Zoanthrope vs
     Neurothrope).
   - Decide how many rigs DoW4 needs.
5. **Meshes -> GLB.**
   - Build a .NET 8 console on Linux: LibSaber `1311ab28` + the IndexV2 SM2 profile, modelled on IHF's
     `tools/extractor` (MIT).
   - Output: skinned GLB per unit, LOD0..n, one shared skin.
   - Validate: weights sum to 1, bind-matrix products, finite data.
   - Fallback: IndexV2 v0.4.0.2-Hotfix2 or the Fyrene fork in a Windows VM -> FBX -> Blender -> GLB.
6. **Textures.**
   - Read each `.td` / `.pct.resource`. Take the largest `_N.pct_mip`. Decode BC7/BC5/BC4 to PNG.
   - Rebuild normal Z. Keep DirectX green, or flip it to match DoW4's HDRP convention (DXT5nm for Unity
     packing, as in our dow4-assets notes).
   - Split spec into metal/rough/AO. Treat diffuse alpha as the SSS mask.
7. **Animations.**
   - Extend IHF `sani_decoder.py`: streamed 246/247 from `.sani_data`, trajectory 244 (root motion), and
     events 245 (strike timings are useful for DoW4 attack windows).
   - Bake per-unit glTF animations onto the step-5 skeleton (channel order = bone order; stereographic
     quaternions; 30 fps).
   - Validate a walk cycle visually in Blender and our asset viewer.
8. **DoW4 side.**
   - Pick an LOD for RTS scale, convert axes and scale (SM2 metres vs DoW4 units), and strip or convert root
     motion.
   - Map SM2 moves to the DoW4 clip roles (idle, move, attack melee/ranged, hit, death).
   - Then feed the existing model-injection path (see the other notes). Gargoyle flight, Genestealers and
     Harpies need new or borrowed art.
9. **Hygiene.** Everything game-derived stays in `src/` and `out/`. Note the SM2 build id with every extract.
   Re-extract after SM2 patches, because Patch 15 changed many assets.
