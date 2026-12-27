<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Faction packs plugin (dow4-factions)

`~/workspace/dow4-factions` (public, plugin id `narfman0.dow4.factions`, DLL `DoW4Factions`) is the
Tyranid plugin generalised: any number of packs, each a lobby faction value (8-30; 7 is Tyranids) on a
donor faction. It installs beside `DoW4Tyranids` (a match mixing a Tyranid slot with pack slots is
untested; both plugins hook the same methods). Pack repos are siblings `~/workspace/dow4-<race>/pack/`
(`pack.json`, `units.json`, `names.json` with `names`/`prefixes`/`words`, `mapping.json`, `voices.json`,
`sources.json`); art goes to `<repo>/out/{glb,models,cards,audio}`, git-ignored. Working a race end to
end (worker coordination, the art build and review loop, what the tables must hold):
`references/faction-packs.md`. `tools/new_pack.py` starts one; `tools/testrun.sh <scenario>
<secs> <out> key=value...` installs plugin + every sibling pack (`PACKS=` overrides), runs AutoPlay,
fetches `factions/factions.log`, removes itself. Test keys: `Slots=1:eld` (donor-faction slot plays the
pack, no lobby), `LobbySlots=1:eld`, `HiveSkip=<kinds>`, `HiveTrace`, `Census`, `DumpFaction=SpaceMarine`.

- DoW4 ModKit 0.5.0 is not a base for this: `references/faction-packs.md` "DoW4 ModKit". Re-check Nexus (mod 12)
  for a newer version before repeating that to the user.
- Run a baseline WITHOUT any faction plugin before bisecting plugin toggles (`release_test.sh <run> none
  <request>`): the "usual" installed plugins can hold the same fault. Test lobby starts on a stock map too
  (`HiveCity_Manufactorum_HiveCity_01_Skirmish_6P_01`), not only on
  `HiveCity_Manufactorum_Custom_OrkTest_6P`: who sits in slot 1 decides which code runs, and a load crash
  shipped because only OrkTest was tried. A load crash is fixed when the same start reaches
  `phase Running`; a cause found by reading code is a guess until then.
- A lobby slot switched to a faction value the game does not know reaches `BattleSetup.Slot` with empty
  `ModelVariantScheme`/`SubFactionOverride` (stock slots: `bloodravens`, `badmoons`, `szarekandynasty`,
  AdMech empty). Never call `FactionExtensions.GetFactionDefaultSubfaction` from the `SetupBattle`
  prefix to fill it: the game died on that call. Take the value from the pack.
- Proven in game (lobby starts, Patch 2): packs on SpaceMarine, Ork and AdeptusMechanicus donors, six
  packs in one match, two packs sharing a donor. A SpaceMarine-donor slot with an empty subfaction
  crashes natively ~16 s after `SetupBattle` when its first units spawn; Ork and AdMech slots run with
  it empty. Necron donor untested. Short runs never showed AI unit production for pack OR stock
  Space Marine slots: use a longer run before judging it.
- Repos are PUBLIC on GitHub since 2026-12-24 (user's call; history scanned first: no art, binaries,
  secrets or local paths; a `git ls-remote` right after the flip reports "repository is disabled" for
  ~20 s, then works): `narfman0/dow4-factions` plus one per pack (`dow4-eldar`,
  `dow4-dark-eldar`, `dow4-tau`, `dow4-sisters`, `dow4-inquisition`, `dow4-daemons`, `dow4-chaos`).
  `NOBUILD=1 tools/package.sh` packs the tested DLL + every sibling pack's JSON (refuses anything but
  dll/json/md); `tools/pack_readme.py <repo>` regenerates a pack README; `tools/pack_models.py <repo>`
  builds `out/models` from GLBs the user converted. v0.1.0 is a pre-release (names and commanders only).
- Pack extras proven in game: units.json `stats` (multipliers by donor id prefix, all three donors),
  names.json `words` (one pass, longest first), pack.json `hud` (hue-shift of the donor HUD; only the
  Ork HUD's sprite prefixes `ORK_`/`OKR_`/`WAAAGH` and band 10-70 are known; the HUD is read for the
  LOCAL slot only, so list SpaceMarine/AdMech sprite names with a Census run whose slot 1 rides that
  donor). A mapping.json naming unbuilt models is skipped quietly.
- Pack AIs on Ork and AdMech donors produce units within 7 min on OrkTest; SpaceMarine-donor packs and
  the stock SpaceMarine AI both sit on two squads there. Likely cause (shipped AI phase data, bundle
  `e240065b...`, unconfirmed in game): the SM AI wants only 2/2/3 units in its first three phases (others
  4-7) and advancing a phase needs income (~req 570 / power 30). Tested (run38, OrkTest with its
  Labyrinth income cut removed): every other AI doubled its units in 7 min, the SM slot still made 2 and
  built no listening post, so power income alone does not explain it. On VeryHard (run43) the same SM
  slot expands, upgrades and makes 7 units in 7 min: the stall is Medium's behaviour. VeryHard vs VeryEasy
  (lobby `difficulty` per slot + `untilFinished`) ended OrkTest in 9.6 min of play. Per-pack AI build orders = copy the donor's phase data per AI player with ids
  remapped (ModKit `AiProfiles.cs`). Our id translation does not cover AI research/upgrade/stratagem
  buys. AI-vs-AI matches end sooner with one team VeryHard and the other VeryEasy (Medium makes one
  attack at a time, no base attacks in the first two phases).
- A pack AI that buys one building over and over (49 barracks, 5 squads) does not see what it owns: the
  AI's books hold twin ids and its buying agents read them with donor ids. After ANY AI match count
  `Trying to spawn Structure` per id for the pack's slot; counting units alone hid this from the first
  pack runs on. Cause, fix and the check: `references/faction-packs.md` "Judging a pack's AI".
- Art build: the user starts it himself in a tmux window on `ai`
  (`STEPS="models sheet cards" tools/pack_all.sh ~/workspace/dow4-<race>`; per pack `pack_convert.sh`,
  `pack_audio.py`, `pack_cards.sh <repo>`, reading `pack/sources.json` + `voices.json`). The agent and its
  workers do not start conversions, renders or audio decodes of the source art: they prepare and
  dry-check the tables (`DRY=1`), watch the build, review its logs, cards and sheets, fix tables and
  tools, and hand back the exact rebuild command. Built art never enters a repo or release.
  He does not want to assemble steps: hand him ONE paste-able command for everything pending (all repos
  after one `tools/pack_all.sh`, independent parts chained with `;` so a failed copy does not stop the
  builds), dry-checked first, and say what in it has never been run. Give it from the frozen tools
  worktree `~/workspace/dow4-factions-build`, so merging engine work into main cannot kill his run; move
  that worktree to main (`git -C ~/workspace/dow4-factions-build checkout --detach main`) only when no
  build is running.
  While a command is waiting on him, print it again in full in EVERY status and report until he has run
  it ("the command from my earlier message" makes him ask for it), and look for its logs
  (`out/build-*.log`, `out/rebake-*.log`) before saying whether it has run. He asks "Status?" often
  during long runs: answer with what finished, what is running and how long it has left, and what is
  waiting on him.
  A 28-model race converts in ~12 min. Soulstorm (Steam app 9450, owned)
  installs on 9900x without a dialog via `steam +app_install 9450` sent to the running client (session
  env from the steam process); Steam suspends the download while a game runs. UA's speech folders for Eldar,
  Dark Eldar, Tau and Sisters hold only `.rat` files: the lines are in base Soulstorm's two speech archives
  on 9900x (`W40k/Locale/English/W40kData-Sound-Speech.sga`: chaos_marines, eldar, orks, space_marines;
  `DXP2/Locale/English/DXP2Data-Sound-Speech.sga`: dark_eldar, sisters, tau and more), paths inside are
  `sound/speech/races/<race>/<set>/<event>/*.fda`; unpacked with `tools/sga_tool.py <blender_dow sga.py>
  extract <archive> <dir> sound/speech/races` the folder is a `SPEECH_ROOTS=` root. Inquisition, Daemons
  and Chaos speech is in UA itself.
- units.json combat keys (engine batch 3; math in `docs/game-mechanics.md`; one `stats` line per twin,
  Census `combat` lines read back from the live damage model). Proven in game (showcase b3): the
  units.json combat keys `armor`/`invuln`/`melee`/`tag`/`concealed`/`aoc` and the AI `rating` scaling reach
  the simulation; weapon `Damage`/`AreaBlastDamage` scale. Batch 4 (unrun): links read back, unit `cost`/`time` on build options.
- Faction packs, user's standing rules: package or publish nothing until he asks; when he does, follow
  `references/faction-packs.md` "README pictures and releases" to the end, publishing included (one zip per
  faction repo plus the seven-pack zip; packs are code and tables only, Tyranids ship models and voices).
  Every completed step is reported with a screenshot from the game; he wants subagents
  coordinated per faction with `9900x` and the `ai` sandbox treated as shared, queued resources (only the
  coordinator launches the game and allocates the two machines as it judges best). Plan: `dow4-factions/docs/faction-plan.md`. Once he approves a plan he expects it
  executed to completion without a question per step; decisions he left open take the recommended
  option, stated in the report.
- Anything visual needs `tools/showcase.sh <pack id> <out dir>`: in a plain lobby run AutoPlay's camera
  is not on the base (every screenshot is empty ground) and `lobby.png` is dimmed by an "Unsaved
  Changes" dialog. In plain runs judge model loading from the `loaded model` and census lines only.
- `mapping.json` `height` is metres in the game. Survey/automap heights are source-model units with
  banners included (infantry reads 4.3, twice too tall): leave `height` out so the donor fit applies,
  or set it by class (infantry ~2, walkers 5-5.5, tanks ~3). Census `size` of a skinned donor is padded
  (an Infiltrator reads 3.29 high), so tune `fit` from photos; donor HQ is 27x16x34.
- Mapping keys match donor MODEL ids (`Models[...]` in a `DumpFaction` dump), not unit stems: the
  Infernus squad's puppet is `spm_intercessor_pyreblaster`, so a key `infernus` matches nothing. Hero
  twins are `unit_<id>_<hero name>` and do not contain the donor stem: voice rules need those ids too,
  and a hero `card` must equal a model name.
- Count running builds or runs in a command of their own: `ps | grep -c '[p]ack_convert.sh'` also counts
  the calling shell when the same command line mentions the script anywhere else.
- Text keys (from `DumpFaction` unit data and Census runs): units/buildings/upgrades/research use
  `<id>_name`; abilities use `tooltip_abi_<word>_<ability>_title` (`ToolTipLocaKeyName`, twins get the
  pack word) and `tooltip_abi_com_*` for shared orders; the plugin matches names.json prefixes against
  both forms. Stratagem key form still unknown: AI-only runs never ask for it (needs a hover or a
  stratagem data dump).
- Space Marine HUD (`InGameHud`): sprites `SM_HUD_*`/`SPM_*` carry no tint (colour is in the pixels,
  stone grey with gold trim); colour comes from tints on `Generic_*` sprites, hue 43 sat 0.56 (gold
  frames) and hue 356 sat 0.80 (red build tiles and buttons). Measured (Census
  `hud sprite ...; pixels:` lines): the `SM_HUD_*` sprites' coloured pixels sit at hue 20-50, saturation
  0.3-0.45, and 25-95 % of each sprite is grey. Block for that donor: sprites `SM_HUD_`,`SPM_`, band 25-65
  with `minSat` 0.12, plus `wash` for the grey; frames and minimap border then took the pack's hue in a match.
- The terminal guard blocks long inline heredocs ("command parser limit"): edit with patch/write_file
  and keep shell commands short.
- Plugin and tool work goes in a worktree on its own branch (`git worktree add -b <name>
  ../dow4-factions-<name> main`); the coordinator merges it to main only when no art build or game run is
  using the main checkout. Edit a worktree, never the checkout a run or art build is using. What the
  plugin and tools offer (showcase, overrides, effect hiding, sizing, incremental convert, part lists,
  table and model checks): `references/faction-packs.md` "Plugin and tool features".
- Which faction needs art work, better models or new sculpts: `references/faction-packs.md` "Raising model
  quality" (measure, existing mods, owned games, then sculpt). Remodelling pack buildings in Blender, their triangle
  budget and LODs: `references/building-remakes.md` (before/after shots in the asset viewer first; nothing goes into a
  pack before the owner accepts it). Colour presets of the new factions and the game's Army Painter: `references/army-painter.md`.
- Plan and report a feature the player uses (colours, a faction, an option) from the player's side: what he clicks, sees
  and finds remembered. Say before building whether the game's own screen for it will work with our factions; a config
  file entry alone is not the finished feature, and a game screen left out is reported as a gap.
- Art and showcase facts: blender_dow makes the `<mesh>_shadow` objects from each mesh's
  shadow volume (they are not meshes of the `.whm`), while some real parts are named `non_shadow` /
  `generator_no_shadow`. A model's size box is every vertex in its GLB, so a banner pole exported by the default
  look (`vis_flag`) halves the model: give `show` lists. The game only makes puppets for what its camera sees and
  parks pooled ones far away, so showcase entries off screen read "never drawn"; the game camera moves with
  `ServiceLocator.GetService<KingArt.RTSCamera.Public.ICameraManager>().LerpToPosition(new Vector2D(x, y), 0f,
  null, true, false)`. Its 2D position is world x,z, so a plugin "map" position (spawn coordinates, y = -world z)
  must go in as `(x, -y)`: sent unturned, every place in slot 1's half of OrkTest lay past the far edge, the
  screen's middle stuck at map y +220 whatever was asked and screenshots showed fogged ground (showcase tour and
  Follow logs; fixed in `SpawnTest.Look`, seen working: it then lands within ~25 m of the place asked). Building overlays only ever get idle: attack states
  come from a unit's `VisualPuppetController`. `mod_<word>_*` UnitData are one-model test squads (`vet_debug`)
  and never get `stats`.
- Python for the art tools is `/usr/bin/python3` (numpy, Pillow; the Hermes shell's own `python3` has
  neither). Never point a long job at something under scratch that the system provides: scratch is
  pruned while the job runs.
- Soulstorm's speech is unpacked on `ai` at `~/soulstorm-speech` (`SPEECH_ROOTS=~/soulstorm-speech`).
  `pack_audio.py` runs clean there (838 Dark Eldar, 692 Eldar, 840 Tau clips, 0 failed); no pack voice
  has been heard in the game yet.
- Game tests while tables or art are changing: install from a snapshot through `PACKS=`, not from the
  live repos (scratch `packs-art/dow4-<race>` = copy of `pack/` plus a symlink to the repo's `out`;
  `packs-noart/dow4-<race>` = `pack/` only, for runs that must not pick up half-built art).
- vgmstream build that works: `cmake -S . -B build -DUSE_MPEG=OFF -DUSE_VORBIS=OFF -DUSE_FFMPEG=OFF
  -DUSE_G7221=OFF -DUSE_G719=OFF -DUSE_ATRAC9=OFF -DUSE_CELT=OFF -DUSE_SPEEX=OFF -DBUILD_V123=OFF
  -DBUILD_AUDACIOUS=OFF`, then `cmake --build build --target vgmstream_cli` -> `build/cli/vgmstream-cli` (seconds);
  `tools/vgmstream_setup.sh` in dow4-factions does it. No optional codec is ever needed for `.fda`.
- `.fda` that vgmstream answers with "failed opening": check the first chunk (`xxd -l 40`). Relic's own files
  are `Relic Chunky` + `DATAFBIF` (FileBurnInfo) + `FOLDFDA `; community-encoded ones (the whole Daemons mod, a
  few UA files) start with `FOLDFDA ` directly, and vgmstream's `fda.c` skips the first chunk unseen. Fix =
  a temp copy with an empty `DATAFBIF` chunk inserted at byte 24 (`pack_audio.py` does this); same codec.
- blender_dow's `CH_FOLDANIM` keys a clip's cameras without a None check: a clip borrowed by `--xref` that
  moves the lender's camera (`sync_kill_*` + `killcam_1`) kills the conversion of a model without that
  camera. `ua_convert.py` wraps the reader with a stand-in; `tools/whm_info.py` lists cameras per model and clip.
  Test such converter fixes without game files: Blender `--factory-startup`, a copy of the addon folder on
  `sys.path` as a bare package (stub `PIL`), a made-up chunk fed to `WhmLoader.CH_FOLDANIM`.
- Showcase run facts (read `Player.log` before blaming the camera): a `SimulationException` on the simulation
  thread disposes the battle and afterwards NOTHING of any slot is in the scene (`local slot -100`, 0 overlays).
  Cause seen: `Game.SpawnStructure(..., FinishedStructure, ...)` of a structure with no finished phase
  (`bdg_adm_katadelivery_s1`, a construction site that drops a unit): `has no valid SpatialModel`, then the
  skirmish AI throws in `StructureSystem.GetIdentifier`. Check `StructureSimPhases` for a
  `FinishedStructurePhaseSimulationData` before spawning. In lobby runs the skirmish AI plays slot 1 too and
  walks spawned units off within seconds (puppets were still drawn 180 m from the base, so "only what the
  camera sees" is not strict). A code path that returns early when no overlay exists must not also be the one
  that drives the camera on.
- Before any game launch check BOTH `ps` on `ai` for `testrun.sh|showcase.sh|autorun.sh` and 9900x for
  `[D]awnOfWar4.exe`: another session may have a run going, and a second launch would wreck both.
- Art review by workers (stage 3): the image tool loads one file at most 3 times, so a tall contact sheet
  cannot be reviewed row by row; point reviewers at `out/portraits/<model>.png` (512 px, same render as the
  card) and the showcase photos. Review lessons: a raised weapon, wings or an icon pole inside the shown
  parts still inflates the size box, so set `height` = wanted scale x the shown box height; a model's own
  finished-look animation (`idle`, `vis_*`) hides placement markers, landing anchors and under-ground spire
  pieces that a default export keeps, so write `show` lists from what that animation shows; a renamed or
  dropped model leaves its old files in `out/` (stale sheet rows): put the `rm` in the owner's command.
- `pack_convert.sh` stamps hold the team-colour path; it is now canonical (`realpath`), and old stamps
  spelled through `<checkout>/../` are normalised on read, so a rebuild from any tools checkout only
  converts what is stale.
- Owner's direction: after the open faults, every new faction gets a resource of its own, and Tyranids and
  the seven packs are brought to parity both ways (`dow4-factions/docs/parity-plan.md`). He approved the
  Tyranids becoming a pack of dow4-factions (dow4-tyranids branch `pack`; merge after a match of the pack;
  standalone plugin and download untouched until he says). Resource names and rules are first guesses:
  present them as changeable. State and limits: `references/faction-packs.md` ("Pack files", "Repos").
- A parity or "does X have Y" question: verdict first, a side-by-side table, then what nobody has seen on
  screen yet, and the next step with its cost.
- Owner's request for the END of the faction work (not before): one paste (skill `paste`) summarising
  everything, with a link to the repo of every custom faction (dow4-eldar, -dark-eldar, -tau, -sisters,
  -inquisition, -daemons, -chaos, plus dow4-tyranids and the shared dow4-factions).
- Black parts after a build: `tools/glb_black.py <pack repo>` lists the models, `tools/pack_rebake.sh <pack
  repo>...` (owner runs it; `DRY=1` to list) converts only those again. `CONVERTER_VERSION` is deliberately
  not raised for bake fixes, so nothing else reconverts.
- Queuing game runs on a contested host, a showcase that returns no photos, judging a pack's AI and
  recovering a dead worker's branch: `references/faction-packs.md` ("Test runs", "Showcase with no
  photos", "Judging a pack's AI", "Coordinating workers"). Check a tool-made verdict against the raw log
  before reporting it (this run's log? the last outcome line? which mechanism was active?). Ready-made in this skill's `scripts/`:
  `showcase_queue.sh <prefix> <pack id>...`, `match_queue.sh <prefix> <pack id>...` (queued runs that yield
  to other sessions and print the lines to compare between batches), `photo_pages.py <run dir>...`
  (12 labelled photos per page: a pack's showcase is 3-4 images to review), and for README pictures
  `basepics.sh`, `retakes.sh` (uses `retake.py`) and `holdcam.sh`.
