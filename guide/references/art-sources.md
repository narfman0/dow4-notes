<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/art-sources.md. Edit the source, then run tools/sync.py. -->

# Art from other games

- Where the games are: Space Marine 2 and Battlesector on `mars` ONLY; the SM2 Mod Tools on `ryza` only. Use existing converted outputs before looking for an install. For DoW III comparisons, check the pack's `out/dow3` and saved comparison sheets first (`references/dow3.md`); only a fresh extraction needs a source install.
- Never delete `steamapps/common/DawnOfWar4` on `ryza`: it is a link to the test sandbox's game (`~/dow4-test/game`). Proton Experimental and
  SteamLinuxRuntime_4 there run the sandbox too.

- Video proof of units in the game: `references/unit-film.md`.

- New units through an upgrade of an existing one: `references/unit-upgrades.md`.

- 3D-print STLs (own collection): `references/stl-models.md`. For units neither Battlesector nor SM2 has.

- Space Marine 2: first candidate for a local-override converter (art policy: SKILL.md, "Factions and units"), never a
  shipped art source. Installed on mars (94 GB, app 2183900; skip the 133 GB 4K DLC). Its EULA forbids extracting
  assets: extracted files are for private use and never published. NOTES about it are public (user's decision): only
  Saber's own material (models, textures, clips, sample files, renders of them) stays out of every repo. Converter
  code is public in dow4-factions (approved). Nexus game id 6771.
  - Brief (tools, formats, steps, licence): `~/workspace/dow4-tyranids/private/sm2-extraction.md`. Triangle counts per
    LOD against DoW4: `sm2-poly-counts.md` beside it. That folder is git-ignored; `sync.py` publishes it in dow4-notes
    as `projects/dow4-tyranids/research/`. New SM2 findings go there.
  - Converter: `tools/{sm2,pack_sm2}.py`, `tools/sm2anim/`, `tools/sm2.json` in dow4-factions (public, on `main`; worktree for more
    units `~/workspace/dow4-factions-sm2`, branch `sm2`). User's decision: one shared converter, only the thin `better_models.py`
    per faction. Add a unit: `sm2.py index <game>`, find its template in `inst_constructor_templates.sso` for the parts,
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
  - Mod Tools (app 3856330, 2.7 GB, on `ryza`): rigged Hormagaunt, Titus, marine kit and bolt rifle in
    `ModelConverter/PremadeTemplates`; `dow4-notes/tools/sm2_counts.py` counts them. Render an assembled kit before
    trusting its count (the first marine had no thighs).
  - Chaos side: Thousand Sons (Rubric Marines, Scarab Terminators, sorcerers, Tzaangors), cultists, Chaos Spawn,
    Heldrake, loose Chaos weapons (`wpn_chainaxe_01_chaos`, bolt pistols); nothing named for Khorne or World Eaters. Plain Chaos
    Marines exist too: the player classes in `cc_ch_constructor_soldier` (its converter run takes 95 s).
- Before offering another game as an art source: check that the user owns it, read the EULA in its install
  folder (`pdftotext`), quote the clause that applies and let him choose between private use and own sculpts
  BEFORE copying or exporting files. Private use lowers the risk; it does not make it allowed.
- Warhammer 40,000: Battlesector (owned with the Khorne, Tau and Sisters DLC): local overrides
  for the Tau, Sisters and Daemon packs. Scripts may be in the repo, its art never (EULA 3.4; he was told).
  Usage, file layout and traps: `references/battlesector.md`.
- Dawn of War II / III. Same rule as Battlesector: scripts may be in the repo, the art never. DoW III (app 285190, ~31 GB) is owned; the owner approved scripts only. See `references/dow3.md` for the private Eldar overrides. The owned DoW II Anniversary Edition (15620) includes the base game and Chaos Rising in one Linux install (`mars`, `steamapps/common/Dawn of War 2`, ~7.3 GiB). Chaos Rising (20570) shares those Linux depots. Retribution (56400) is a separate install on `ryza`.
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
  - DoW2: use Retribution (56400, 6 GB, installed on `ryza`); it carries the Tyranids. Own reader and converter on dow4-factions main, no Blender or
    Wine: `tools/dow2_files.py` (SGA v5, `.model`, Havok 4.5.1 clips), `dow2_glb.py list|show|convert`, `pack_dow2.py`, table `dow2.json`.
    Licence: `store.steampowered.com/eula/15620_eula_0`, Modding Terms 2: mods for that game only. For the shared installer, see Retribution-only packs below.
  - For the base game and Chaos Rising audit, use the same SGA v5 reader on `share/data/chaosrising/gameassets/archives`, but do not use the Retribution filename allowlist. Resolve Anniversary's `[data:common]` entries in `dow2.module` case-insensitively; lower `archive.N` wins. Hash the original `GameArt`/`GameDefault` layers separately from the effective expansion/patch stack (includes `_DELTA` and `200`–`240` archives), then compare uncompressed `.model` payloads with Retribution by path and by hash. Distinguish troop/vehicle paths from structures and loose wargear. A differing payload is an audit candidate, not proof of visible differences; compare assembled models and referenced clips/textures before publishing variants.
    Voices: `tools/pack_dow2_voices.py` + `dow2_voices.json` -> `out/override/audio`, in the game `audio/override` (index.json, voices.json, WAV; needs a
    plugin that reads the override index; confirm the selected voice sets in the log). DoW2 sorts its calls by size (tsm/tme/tbi), the `.bsc` lists in
    `gamespeechcontainers.sga` say which sound serves which event, `tvg` is the spoken announcer (text = line number in `dow2.ucs`). FSB4 = mono IMA ADPCM,
    36-byte blocks of 64 samples; ffmpeg cannot read it. Nobody can listen here: check speech with Speaches (the speech server at home) against the `.ucs` text
    (short distorted lines fail there although they are right). A spoken advisor needs `advisorExact`, else the plugin guesses a line that says something else.
  - For Eldar, prefer DoW III for direct matches, not for every slot. Flag Dire Avenger as a Guardian stand-in, Macha as the named Farseer, and the winged Autarch as a silhouette change. For gaps, check Retribution's actual assets from `dow4-factions`: `~/.cache/unitypy-venv/bin/python tools/dow2_glb.py list "$G" race_eldar` (`G` is the Retribution install). Check `troops/guardian`, `troops/warlock` and `troops/avatar` as candidates; use `set -o pipefail` if narrowing the listing through a pipe, so a failed reader does not look like zero matches. A path proves availability, not an assembled model, rig fit or visual upgrade. Compare candidates per slot before recommending any swap. Neither DoW II nor DoW III has a Dark Eldar or Sisters army.
- Also in his Steam library, not looked at yet: Rogue Trader (Unity; candidate for Eldar and Dark Eldar, which neither SM2 nor
  Battlesector covers), Darktide, Space Marine 1. Check the EULA and the install before promising.
- Comparing models: a Battlesector GLB falls apart in its bind pose; render it in an idle clip.
- Render checks: `~/.cache/campaign-shots/blender-5.3.1-linux-x64/blender` under `env -i` (system Blender: no numpy).
- Any owned game installs without a dialog: `steam +app_install <appid>` to a running, online Steam (over ssh: with
  the session env copied from the steam process); done when `appmanifest_<appid>.acf` reads `StateFlags` 4. On `ryza`
  first wait until no sandbox match or match queue of another session runs, since Steam there must be restarted
  from isolated to online and that kills their matches; close Steam again afterwards. Launch no game for it.

## Art inside other people's Nexus mods

- Chaos Rises (mod 126, zorelmo, read at 1.2): overlaps `dow4-chaos`; has Tzeentch daemons (Horrors, Screamers, Mutalith, Lord of Change). Its page says the art
  is taken from older mods, games and online creators, credits Joazzz for the Chaos Marine models and Relic, and states no licence or permission in the description.
  Joazzz is not named in the UA credits files, so do not assume the UA permission covers that work. Trace each model to its maker; the uploader can only
  clear his own work.
- The Nexus "Permissions and credits" block is in neither the GraphQL nor the v3 API, and a clean browser hits Cloudflare: ask the owner to open it on the page.

## Measuring converted geometry and LODs

- Compare the same mapped keys in the public ZIP, the previous private override and `out/override/models`. Count TYRM indices across all submeshes / 3 (gzip layout at `tools/glb2tyrm.py`), not vertices. Check the submesh counts too: atlas conversion may reduce material batches even when triangles stay unchanged. Count every squad member from `unit … models N -> M` in the log. Do not infer frame time from a catalogue total or a fast-forward match.
- For Retribution, enumerate `IMOD` records for each healthy mesh group in `tools/dow2_files.py:read_meshes`. Their numeric levels can skip LOD1. For a far estimate sum the lowest-detail available mesh **per part**, keeping a full-detail weapon if necessary. Verify the sum of highest-detail parts against each built TYRM. Distinguish source levels from the converter’s minimum-ID selection and the plugin’s animation pose cadence (`Overlay.cs`), which does not reduce geometry.

- "Is this the good LOD?": level 0 is the most detailed in Retribution, and its best meshes are small (gaunts 2,300-2,700 triangles, stock Ork boys 13,000-14,500). Compare picture sizes too, per part: a `.tyrm` atlas can look large while one part sits in a tile smaller than its source, and normal/mask maps have their own limit (`--maxmap`). Since 2027-01-01 `pack_dow2.py` alone and the installer both use 2048 for colour and maps, and `lay_out` in `dow2_glb.py` gives no picture less than its source.
- Before/after of a conversion in the game: a pack copy with `<model>_today` and `<model>_new` on one donor (`extra` units in `units.json`), ONE idle clip each, spawned one after the other on the same spot (`spawn`, `film`, `move` away); then pick the two frames most alike. Side by side, or in random idle poses, light and pose differ more than the pictures do. Scripts: `~/.cache/dow4-build/tyrclose/{pair.py,run2.sh,sheet.py,measure.py}`. Compare `.tyrm` unzipped: the gzip header holds the time.
- Textures the plugin makes with `new Texture2D(w, h, format, mipChain, linear)` ignore the game's `globalTextureMipmapLimit`, so the player's texture setting does not blur them. His resolved graphics settings stand in `Player.log` under `=== Graphics Settings ===`.

## Rights check before a release

Do this when the scope is set, not at the freeze: an open answer here can stop a release whose work is all done. List every model that is new since the last release and is neither our own shape nor already cleared, and settle per source:

- **Generated models (Tripo):** settled, all private, do not ask (`references/tripo-avatars.md`).
- **Somebody's sculpt or kit:** the maker's terms, quoted, and whether permission is on record. Without it the owner decides, knowing the terms; ask once, write his words on the task, then do not raise it again.
- **Texts:** credit the maker. Never write or suggest "with permission" in notes, README or CREDITS unless the permission itself is on record; the owner's decision to ship is not one. Check the built zip's texts for it.
- A yes to the zip covers the zip only: mesh, textures and source file stay out of repositories and the public viewer unless he says so too.

## Packing the Retribution art into a zip

Tyranid ZIPs use the verified Retribution build. The Norn Emissary (`norn_emissary`, Kaitech's sculpt) goes into the public zip on the owner's decision, with credit to Kaitech and no word of permission (none is on record). `package_pack.py` leaves him out (art, button, AI lists, README/CREDITS text in `<!-- with norn_emissary: ... -->`) while his `sculpt` block in `tools/dow2.json` lacks `"ship": true`, so check that the key is set and that all marked texts appear in the built zip. For any other sculpt set that key only with the owner's word on the maker's terms; until then no public zip, repo, viewer or picture of it. Details: dow4-factions `docs/passes/tyr.md`. Keep the withdrawn-file denylist and `localArt: retribution`. Do not ship the supplied GLB as-is, its old rig or clips, the source STL, or any withdrawn file. Check the sculpt’s terms and credit Kaitech in `CREDITS.md`, the README and release notes if included.

- The art is in `out/override/{models,cards,audio,hud}` of the checkout that ran `better_models.py`; convert again after the last change to tables or converter. `package_pack.py` takes it only from there and puts it under `<kind>/override/`. Never take `localArt` out of `pack.json` to get art into a zip: that once packed the withdrawn art under new tables, went public and was reported as a success.
- Before uploading ANY art zip, or saying what is in it, prove the content: sha256 of every model, card and sound against the art that was meant (all match) and against the withdrawn files (`tools/tyr_retired_art.txt` in dow4-factions, first 16 digits; none match), then look at some cards beside the intended ones. File count and size prove nothing; a size almost equal to the old zip is a warning. `gargoyle_tm05` in a zip means old art.
- `icons/` (own drawings) and `hud/` (recoloured Dawn of War IV sprites) may be identical to the old zip; do not count them as old mod art.
- Compare the DLL with the released one: a build of `main` still calls itself the last version, and the copy with the highest version runs for all packs (`references/zip-layout.md`).
- Afterwards make README, the pack's `CREDITS.md` and the release notes say what is really in the zip.

## Retribution-only packs

- Tyranids moved into 0.7.0 (#68); swarm performance (#81) is separate. Test upgrades with the privately backed-up 0.6.0 ZIP, not GitHub: the old art-bearing downloads were retired. 0.3.0 was code and tables only. Do not restore old release art or use the old `hud.jpg` or `base.jpg` for galleries; use the pack's `docs/swarm.jpg` and `docs/battle.jpg` from the locally converted game. Keep the handwritten README. Check mixed comparison sheets (`swap-bodies` included Tyranids), other branches and generated page collages as well as per-faction folders. Compare screenshots by Git blob ID, not filename, because valid replacements can reuse paths. Retiring release downloads and replacing current files do not purge historical Git objects or tags.

1. **Identify the build.** Check `pack/pack.json` for `localArt: retribution` and use the matching `dow4-factions` tools and DLL. An older pack with all three private overrides installed is still an overlay, not a migration. From that shared checkout set `T` to the absolute pack repo, `G` to the owned Retribution directory, `P=~/.cache/unitypy-venv/bin/python`.
2. **Audit before converting.** Run `"$P" tools/pack_dow2.py "$T" "$G" --dry` and `"$P" tools/pack_dow2_voices.py "$T" "$G" --check`. Compare distinct `mapping.json` unit **values** with model keys, not the number of spawn IDs. For `tyr`, keep `trygon` → Ravener Alpha (epic armour), `biovore` → Barbed Strangler Carnifex, `norn` → Tyrant Guard, `broodlord` → scything-claw Genestealer. Check mesh and rig provenance separately: the former Norn was a Kaitech sculpt on the UA Swarmlord rig. For unsupported units use `dropUnits` on the production options and remove AI, labels, icons, mapping and voice references; deleting only the mesh can expose the donor. Preserve shared abilities such as Hormagaunt jump.
3. **Build locally.** `DOW4_FACTIONS="$PWD" "$P" "$T/better_models.py" --build-only`. To isolate stages, run `tools/pack_dow2.py "$T" "$G"`, `tools/pack_dow2_voices.py "$T" "$G"`, then `tools/dow2_cards.py "$T"` with the same Python. Keep `out/dow2/*.glb` through card generation; do not use `--drop-glb` first. Match `--maxtex` and `--maxmap` for byte comparisons (both default to 2048, as in the installer).
4. **Check all outputs.** Under `out/override`, require a model/paint/JSON triplet for each key (see `army-painter.md`), card and cut-out per key plus lobby heads and faction image, and `audio/{index.json,voices.json}` with every referenced WAV. Require the HUD pictures too (`hud/`: meter word, emblems): they are made from the installed Dawn of War IV, not from Retribution, so a converter that covers only models, cards and audio loses them silently and the donor's meter word returns. Measure muzzle joints on the converted rig and write them into local JSON because Mapping clears base muzzles. If idle stretches the neck or separates claws, compare Havok track parents with the `.model` skeleton before editing geometry: `talons_crushing` skips neck and clavicles; invert the skipped static links on affected tracks. A rest-pose card does not prove the moving rig. Run `DOW2_GAME="$G" DOW2_REPO="$T" "$P" tools/test_dow2_paint.py`, `"$P" tools/test_dow2_cards.py "$T"` and `"$P" tools/test_retribution.py "$T"`.
5. **Prove removal on upgrade.** Inspect the candidate ZIP for stray assets even with stale `out/` present. Create a disposable game root with `fixture=$(mktemp -d "$TMPDIR/tyr-upgrade.XXXXXXXX")` and stop if creation fails. Extract the actual prior release there, inventory old art paths and CRCs, overlay the new tables, then run `DOW4_FACTIONS="$PWD" "$P" "$T/better_models.py" --yes --force --dow4 "${fixture:?}"` against that root only. Compare originals to `BepInEx/DoW4-art-backups/tyr-*` by relative path and CRC. Check the entire active tree, including base folders, overrides, HUD, unused cards and `audio/sfx`, for old content: ZIP extraction never removes omitted files. Then go the other way: list every KIND of file the prior release had (models, cards, audio, HUD, paint, icons) and name for each its replacement or the decision to drop it. A test that only asserts the old folder is gone passes on a lost feature, so assert the replacement beside it.
6. **Prove runtime behaviour.** Set `PACKS="$T" OVERRIDE=1` on each `tools/box_away.sh tyr "$run"` invocation: auto-discovery skips linked worktrees. Use separate fresh directories for `Showcase=tyr` and the normal AI match. Check distinct rendered models against the manifest, not photo count. On the completed match run `TYR_MATCH="$run" "$P" tools/test_retribution.py "$T"`; without that variable the runtime case is skipped. Confirm both production removals and no corresponding spawns. Separate still-decoding requests from missing exact advisor events in `match.md` and `factions/factions.log`; leave donor-only Waaagh calls silent rather than guessing speech. Retest audio changes with the newly built DLL, not a prior report. Review motion and combat separately (`unit-film.md`).
### More variety out of Retribution

- It holds no Tyranid species the pack does not use, and no flyer. A new unit is another build of a creature that is there: `dow2_glb.py list "$G" race_tyranid/troops_wargear` for armour and weapons,
  `show` for the clip sets of the skeleton, `convert` a few builds and render them side by side. The clearest unused step is a unit that today is only another unit's upgrade (Tyrant Guard).
- Buildings: meshes lie in `race_tyranid/structures` and `world_objects/tyranid`. Give each building its own, render the candidates on one sheet, then judge in a showcase from the game, next to the
  buildings already there: two vein pieces that looked different as cards were the same thing in the game. A mesh with grey or missing colour names a picture that does not exist: see the list of texture names in `dow2_glb.py`.
- After a changed `scale` in `dow2.json` raise `moveSpeed` by the same factor, convert, and carry `height`, `moveSpeed` and `idle` from the new `out/override/models/<model>.json` into `mapping.json`.

### Auditing an installed copy ("is only Retribution art used here?")

Answer for the copy he plays, not for main or the zip. An `override` folder on top does not make a pack clean: the loose files below it still show wherever an override is missing.

1. Copy the installed plugin and pack to scratch, read-only. List every mapped model without an override, and every loose file in `models`, `cards` and `audio`.
2. Follow the other references too: cards named in the tables (a stratagem can use a building's card), HUD badges, voices, and models inside `override` that came from another game.
3. Hash everything against the withdrawn files (`tools/tyr_retired_art.txt`; the 0.6.0 zip in `~/.local/share/dow4-archive/tyr-pre07-*` while it exists). Hits in `icons/` and `hud/` are own drawings and recoloured Dawn of War IV frames only after a look at each: old-mod badges sat among them.
4. Clean the scratch copy: remove the old files, point the leftover references at Retribution models, hash again. Keep it on the tables of his plugin version; an older plugin ignores
   newer keys such as `dropUnits`, so a retired unit still on sale needs a Retribution model and a fitting name, not just a deleted file.
5. Test it in the sandbox with his exact DLL (`RELEASE_ZIP=`), swap it in only when no game runs, and until then say that his copy is NOT clean yet.
6. "Remove the old files" also raises backups, Trash, Downloads, archives and `out/`: list them with size, name the one an upgrade test still needs, and delete them only at his word.
   Make the list complete BEFORE asking, or he has to say yes twice: search `mars` and `ryza` by file name (`DoW4Tyranids*.zip`, a retired model's name) through `~/.cache/dow4-build`, every
   `~/workspace/dow4-*/dist`, sibling worktrees, dated old-plugin folders and Trash.
7. Before deleting an archive: does anything link into it (`find -type l -lname`), does it hold own scripts that no repo has (`git hash-object` + `git cat-file -e`; keep those), and does it hold
   something that is not old-mod art, such as a print sculpt he may want back? Name each such item to him. In install backups replace only the affected pack with the clean copy, so that undo still works.

## Taking a unit or building out of a release

`package_pack.py` packs the WHOLE of `out/{models,cards,audio,hud}` for every pack but the Tyranids, whatever the tables name. So a revert of the tables still ships the art:

1. Revert the table commits in one commit and compare `pack/` and README with the commit before the feature (`git diff --stat <before>` is empty).
2. List the feature's files in the main checkout's `out/`: `models`, `cards`, `cards/cut`, `audio/speech/<voice>`, its entry in `audio/index.json`, and `glb`, `portraits`, stamps.
3. Copy them to `~/.local/share/dow4-archive/<topic>/out` and compare checksums. Worktrees of art tasks hold LINKS into the main checkout's `out/` (`avatar_art.py` makes them): point those at the
   copy first, then remove the originals, then `find <worktree>/out -xtype l` has to be empty.
4. Tell running art tasks to put nothing into the main checkout's `out/` until the release is published, and give the release task the file names that must not be in the zip.
