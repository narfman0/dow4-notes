<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Faction packs plugin (dow4-factions)

`~/workspace/dow4-factions` (public, plugin id `narfman0.dow4.factions`, DLL `DoW4Factions`) is the
Tyranid plugin generalised: any number of packs, each a lobby faction value (8-30) on a
donor faction. Pack repos are siblings `~/workspace/dow4-<race>/pack/`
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
  `tools/package_pack.py` makes the release zips; `tools/pack_readme.py <repo>` regenerates a pack README; `tools/pack_models.py <repo>`
  builds `out/models` from GLBs the user converted.
- Pack extras proven in game: units.json `stats` (multipliers by donor id prefix, all three donors),
  names.json `words` (one pass, longest first), pack.json `hud` (hue-shift of the donor HUD; only the
  Ork HUD's sprite prefixes `ORK_`/`OKR_`/`WAAAGH` and band 10-70 are known; the HUD is read for the
  LOCAL slot only, so list SpaceMarine/AdMech sprite names with a Census run whose slot 1 rides that
  donor). A mapping.json naming unbuilt models is skipped quietly.
- Pack AIs on Ork and AdMech donors produce units within 7 min on OrkTest; SpaceMarine-donor packs and
  the stock SpaceMarine AI both sit on two squads there. The stall is Medium's behaviour, not a pack fault:
  on VeryHard the same slot expands, upgrades and makes 7 units in 7 min, while more income alone did not cure it. VeryHard vs VeryEasy
  (lobby `difficulty` per slot + `untilFinished`) ended OrkTest in 9.6 min of play. Per-pack AI build orders = copy the donor's phase data per AI player with ids
  remapped (ModKit `AiProfiles.cs`). Our id translation does not cover AI research/upgrade/stratagem
  buys. AI-vs-AI matches end sooner with one team VeryHard and the other VeryEasy (Medium makes one
  attack at a time, no base attacks in the first two phases).
- A pack AI that buys one building over and over (49 barracks, 5 squads) does not see what it owns: the
  AI's books hold twin ids and its buying agents read them with donor ids. After ANY AI match count
  `Trying to spawn Structure` per id for the pack's slot; counting units alone hid this from the first
  pack runs on. Cause, fix and the check: `references/faction-packs.md` "Judging a pack's AI".
- Units the game ships but no skirmish faction fields (campaign Cadians, Sentinels, Rogal Dorn), units beyond the donor's roster and extra
  build options need no art: `references/faction-packs.md` "Stock units of another faction".
- Art build: by default the user starts it himself in a tmux window on `ai`; the agent and its workers prepare and dry-check the tables
  (`DRY=1`), watch the build, review logs, cards and sheets, and fix tables and tools. When he tells you to start it, run it yourself in the
  background and carry on through review, showcase and matches, that pack's rebuilds included. Built art never enters a repo. Command and
  review loop: `references/faction-packs.md` "Art build and review loop".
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
  Dark Eldar, Tau, Sisters and most of Guard lack the lines: they are in base Soulstorm's speech archives, unpacked on `ai`
  (`SPEECH_ROOTS=~/soulstorm-speech`; to redo: `tools/sga_tool.py <blender_dow sga.py> extract <archive> <dir> sound/speech/races` on
  `W40kData-Sound-Speech.sga` and `DXP2Data-Sound-Speech.sga` from 9900x). Inquisition, Daemons
  and Chaos speech is in UA itself.
- units.json combat keys (engine batch 3; math in `docs/game-mechanics.md`; one `stats` line per twin,
  Census `combat` lines read back from the live damage model). Proven in game (showcase b3): the
  units.json combat keys `armor`/`invuln`/`melee`/`tag`/`concealed`/`aoc` and the AI `rating` scaling reach
  the simulation; weapon `Damage`/`AreaBlastDamage` scale. `cost`/`time` proven too.
- Faction packs, user's standing rules: package or publish nothing until he asks; when he does, follow
  `references/faction-packs.md` "README pictures and releases" to the end, publishing included (one zip per
  faction repo plus the plugin alone, art and voices included). Nexus pages, Discord posts: `references/nexus.md`.
  Every completed step is reported with a screenshot from the game. For a faction that means its commander, a unit and a building together in
  its own colours, one picture per faction (`scripts/groupshots.sh`, `references/unit-film.md` "Group picture"). He wants subagents
  coordinated per faction; the `ai` sandbox is shared and queued, and only the coordinator launches the game. Plan: `dow4-factions/docs/faction-plan.md`. Once he approves a plan he expects it
  executed to completion without a question per step; decisions he left open take the recommended
  option, stated in the report. "Keep going until it is fixed and merged" means just that: work off the whole open list, wait out the
  sandbox queue, merge and push. Do not stop at a list of remaining work you could do yourself. Asked "did you fix these?", say per item
  whether it is fixed, fixed but not seen in the game, or open.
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
- Work on `main`, no feature branches (the user's rule: they slow things down and conflict). `git pull --rebase` first,
  small commits, self-test, pull again, push at once. Unfinished features go in switched off by default, not onto a branch.
  Commit only your own files: other sessions share the checkout. When it holds another session's uncommitted `plugin/` edits, work in
  `git worktree add --detach ../dow4-factions-<topic> origin/main`: a build in the shared checkout would test their half-done code too.
  The build needs a .NET SDK outside scratch: `DOW4_SCRATCH=~/.cache/dow4-dump tools/build.sh`. Game runs and art builds use a frozen DETACHED checkout
  (`~/workspace/dow4-factions-build`), so that work on main cannot change a run; if one is running from the main checkout, wait to edit
  the files it uses. Where two sessions built the same thing keep the
  better-tested one and drop the other. Useful scratch scripts go into `tools/`, because scratch is pruned daily. What the
  plugin and tools offer (showcase, overrides, effect hiding, sizing, incremental convert, part lists,
  table and model checks): `references/faction-packs.md` "Plugin and tool features".
- Faction art, better models, new sculpts: `references/faction-packs.md` "Raising model
  quality" (measure, existing mods, owned games, then sculpt). Remodelling pack buildings in Blender, their triangle
  budget and LODs: `references/building-remakes.md` (before/after shots in the asset viewer first; nothing goes into a
  pack before the owner accepts it). Colour presets of the new factions and the game's Army Painter: `references/army-painter.md`.
- Plan and report a feature the player uses (colours, a faction, an option) from the player's side: what he clicks, sees
  and finds remembered. Say before building whether the game's own screen for it will work with our factions; a config
  file entry alone is not the finished feature, and a game screen left out is reported as a gap.
- Plan with the factions he names, not invented replacements: he rejects a plan that swaps them. Use shipped models, colours and own
  numbers, characters and texts; no rulebook text, no sculpted copies of official miniatures. Say that limit up front in one line.
- Plan the smallest thing he can play first: one faction against itself in other colours, one map, a few linked fights.
- He reports something that looks wrong in his game: read HIS log first, read-only over ssh, also while he plays (`9900x`, game folder,
  `BepInEx/plugins/DoW4Factions/debug/factions.log`): it names the plugin version, pack and counters of that very match.
  Install nothing and start nothing there meanwhile. Then find the cause in the game's code, and prove the fix on `ai` with one run of the
  old behaviour and one of the new (a `[Test]` switch) and a counter for the fault itself; screenshots miss a fault that lasts a second.
- Lobby and menu features: test them through the control the player clicks. `LobbySlots=` switches the faction in code from inside the row's own
  refresh, which refreshes the row again and hides faults that a pick from the list shows. A good `lobby.png` from such a run does not prove the click.
  A log line that the right thing is selected does not prove it is drawn: look at the picture (crop and brighten a dimmed one) before
  calling a visual fault fixed.
- He often tests a fix himself before the sandbox run is through. Stage the DLL and an install script in his home on `9900x`, outside the game
  folder (refuses while the game runs, keeps the old DLL, compares the copy); install at his word. Say what has not been run yet, what to click and what
  he should see. Asked for fixes "now", send the newest build that compiles. Push once his check or the sandbox picture confirms it; after his own "works" cancel your queued run of the same thing.
- He may call the skirmish setup screen "the multiplayer screen": settle which one he means first (`Player.log` has
  `Entering state: ScenarioSetup` for skirmish).
- Test what a player downloads: run a feature once from the release zip itself, not only from the working folders.
- New or changed units: show the owner a video from a running match (walk, fight, upgrade, the game's own panel) and wait for his yes
  BEFORE merging, unless he has already ordered the merge; stills hide missing strikes, a donor picture and sliding feet. Name every
  fault the film shows.
- Other sessions push in the same repos: `git fetch` before saying that something is held back or unpushed.
- "Is version X out?": check tags, GitHub releases and the zips' build time; a zip in `dist/` is not a release, and one built before a
  merge lacks it. Compare zip entries with the working files by CRC. A release another session owns is that session's to publish.
- Before calling work finished, check that every model or feature he accepted is in the final zip: a pilot built in its own snapshot is
  easily left behind. A new model is finished only when its card, cut-out and lobby picture show it too; he expects the better local
  model AND its cards on his own machines without asking.
- Art and showcase facts: a model's size box is every vertex in its GLB, so a banner pole exported by the default
  look (`vis_flag`) halves the model: give `show` lists. The game only makes puppets for what its camera sees and
  parks pooled ones far away, so showcase entries off screen read "never drawn"; the game camera moves with
  `ServiceLocator.GetService<KingArt.RTSCamera.Public.ICameraManager>().LerpToPosition(new Vector2D(x, y), 0f,
  null, true, false)`. Its 2D position is world x,z, so a plugin "map" position (spawn coordinates, y = -world z)
  must go in as `(x, -y)`: sent unturned, every place in slot 1's half of OrkTest lay past the far edge, the
  screen's middle stuck at map y +220 whatever was asked and screenshots showed fogged ground (showcase tour and
  Follow logs; fixed in `SpawnTest.Look`, seen working: it then lands within ~25 m of the place asked).
- Python for the art tools is `/usr/bin/python3` (numpy, Pillow; the Hermes shell's own `python3` has
  neither). Never point a long job at something under scratch that the system provides: scratch is
  pruned while the job runs.
- Game tests while tables or art are changing: install from a snapshot through `PACKS=`, not from the
  live repos (scratch `packs-art/dow4-<race>` = copy of `pack/` plus a symlink to the repo's `out`;
  `packs-noart/dow4-<race>` = `pack/` only, for runs that must not pick up half-built art).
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
  the seven packs are brought to parity both ways (`dow4-factions/docs/parity-plan.md`). Resource names and rules are first guesses:
  present them as changeable. State and limits: `references/faction-packs.md` ("Pack files", "Repos").
- A parity or "does X have Y" question: verdict first, a side-by-side table, then what nobody has seen on
  screen yet, and the next step with its cost. A pack against the others: `references/faction-packs.md` "Parity check"
  (`scripts/pack_parity.py`); run it BEFORE a pack's first release, since it finds faults that belong in that zip.
- Report a finished pack with where it stands: committed locally, pushed or released, screenshots on GitHub or not. Factions and units
  keep their official names in public; only source model FILES get plain names.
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
