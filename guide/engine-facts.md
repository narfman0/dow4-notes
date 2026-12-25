<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Engine facts

- Unity 6000.3.x, IL2CPP (metadata v39), Unity Entities (DOTS) for maps.
- `Config/config.dat` and `Lang/*.lang` are encrypted zips with hashed entry
  names. Dump data at runtime through the game instead of decrypting.
- `biomes/<Biome>/{Addressables,ContentArchives,EntityScenes}`: the game
  registers every folder under `biomes/` at startup.
- A map is a scenario id `<Biome>_<MasterScene>_<name>` (for example
  `Highlands_PrismSite_mp_6p_01`). Each master scene is a large world built
  from chunk subscenes plus connector subscenes with variants (Closed,
  Blocked, Cover, Garrison, NavBlocker). A skirmish map is a carved-out
  playable area of a master scene, not its own terrain.
- A scenario is three JSON-serialized configs in `KingArt.BattleLib.Config`:
  `ScenarioConfig` (id, modes, game mode, `ShowInMenu`, slot list, teams),
  `BattlefieldConfig` (scene list, zone scenes, `PlayableArea` and
  `WorldBorder` polygons, obstacles, covers, garrisons) and `BattlePlanConfig`
  (scripting, bases). `BattleSerializationUtil` has static Load*/Save* for
  each and caches them in static dictionaries, which is the injection point
  for custom scenarios.
- `BattleSlotId` is an open int enum (Neutral = 0, players 1..N, no named
  maximum). The only hard 6 is `PartyLobbyViewModel.SLOTS_COUNT` (lobby UI).
- `ScenarioShowMenu` = No / Development / Always / Demo / PostLaunch, so some
  shipped scenarios are hidden from the menu. `GameMode` = Default / Dropzone
  / Domination / TheLastStand.
- Leftover dev commands (reachable through `IDebugCommandsService`):
  `Start_Scenario`, `Get_Relevant_Scenarios`, `DumpScenarioConfig`,
  `Start_Dev_Sandbox`, `KAOS.Lobby.*`.
- The developers' in-game Scripting Editor (ImGui; `KingArt.ScriptingEditor`,
  ~750 classes, native cimgui/cimnodes/cimguizmo and its style/icon assets
  all shipped) is alive in the retail build: `UIManager.Init` creates it on
  object `---UI---`. In a running battle
  `ScriptingEditor.Instance.Open(ScriptingEditorTarget.Default)` opens it
  (verified by screenshot: menus BattlePlan/View/Documentation/Wizards/
  Tools/Modes; Hierarchy with Battlefield, Players, Units/Structures, Game
  Modes, Outcomes, Events, Scripted Behaviours, AI, Base Blueprints, Base
  Templates; Inspector; log). AutoPlay request `"editor": 30` does this and
  saves `shots/editor_*.png`. Code present but untested by hand:
  `BattlefieldZoneEditorMode` (pick a variant per zone), `BaseTemplateEditorMode`
  (plots), `BaseBlueprintEditorMode`, playable-area widgets,
  `ScriptingEditor.GenerateMinimap` (`MiniMapBaker`), `BattleEditor.
  UpdateBattlefieldConfig/UpdateNavigationMesh`, undo/redo, save system.
  Pitfall: `Open` itself (not quit) strips deprecated whitelist entries from
  the live configs and calls `SaveChanges` twice (`Wrote battle plan config
  to \\config\BattlePlans\<id>.json`, same for the scenario); under Proton
  nothing reached disk (config.dat untouched) but it leaves `imgui.ini`
  beside the exe. Never open it without the MapEditor plugin's guards.
  Facts from the ISIL: every editor save goes through
  `FileUtil.WriteAllText` on `\\config\...` paths (only `GenerateMinimap`
  bypasses it: `File.WriteAllBytes` to `<dataPath>/ScenarioImages/<id>.png`);
  opening disposes the battle; the game's own input handler
  `ToggleScriptingEditor(true, false)` opens only when `Game.State ==
  LocalPlaying` and on close shows a Save Changes modal if unsaved; `Close`
  reloads from files without cache (`LoadScenarioConfig(id, true, false)`,
  `LoadBattlefieldConfigAtPath`, `LoadBattlePlanConfig`) and restarts the
  match; scenario/battlefield/plan all load as `.json` via `ReadAllText`.
- The map editor plugin (`DoW4MapEditor.dll`, id `narfman0.dow4.mapeditor`)
  is its own mod and repo: `~/workspace/dow4-map-editor`, public
  `narfman0/dow4-map-editor` (main, push direct; `ref` is a symlink to
  `../dow4-mods/ref`; `tools/build.sh`, `tools/editorcheck`,
  `DLL=<tested dll> tools/package.sh`). v0.1.0 is out as a GitHub
  pre-release (DLL sha256 `c8ba4239...`, the one tested on 9900x). The
  custom-maps repo keeps `tools/editor_import.py` and AutoPlay's editor
  test; `autorun.sh WITH_EDITOR=1` takes the DLL from the sibling checkout
  (`DOW4_MAPEDITOR_DLL` overrides). The user opened the editor by hand and
  says it responds; a hand edit saved and played is still untested. Nexus
  upload forms sit behind Cloudflare's bot check in the automation
  browser: hand the user the zip and page text instead. What it does:
  F9 was the first hotkey, now Ctrl+Shift+E (config `Hotkey`) calls the game's toggle;
  a prefix on `ScriptingEditor.Open` arms guards (prefixes on FileUtil
  WriteAllText/WriteAllBytes/WriteAllLines/Delete/CreateDirectory +
  GenerateMinimap) and refuses to open if any hook is missing; writes are
  kept in `BepInEx/mapeditor/sessions/<stamp>/{opened,saved}/config/...`
  (opened = automatic writes at open, saved = later saves; plus a
  battlefield snapshot) and served back on reads for that run. Own log
  `BepInEx/mapeditor/mapeditor.log`. `tools/editor_import.py <id> --name X
  [--host 9900x]` makes `packs/<new id>/` from a session (tested on fake
  sessions built from the dump). `tools/editorcheck` tests the plugin's
  logic outside the game. Verified in the game (run28, vanilla Frost
  Complex): all hooks install; open writes plan+scenario (kept in opened/),
  `SaveAll` writes plan, scenario, battlefield and a
  `BattlePlans/<id>/<id>_preferences.json` (kept in saved/, identical to
  opened/ when nothing was edited; vs the dump only `Data.NextSUID`
  differs); the toggle closes it, the three files are read back from the
  kept copies, `-- Editor Disposed --` then `-- Local Game Started --`
  (UI state `ScriptingEditor` -> `InGame`); only `imgui.ini` is left in the
  game folder. `editor_import.py` works on that real session. Hotkey
  default is Ctrl+Shift+E: F9 is the game's quick load (F5 quick save) and
  the game acts on the key too (a real F9 press loaded the user's
  QuickSave0 campaign save under the editor). Delete
  `BepInEx/config/narfman0.dow4.mapeditor.cfg` when the default changes
  (BepInEx keeps the old value). Test command:
  `WITH_EDITOR=1 DOW4_HOST=9900x EXTRA='{"editor": 30, "editorSave": true,
  "editorClose": true}' tools/autorun.sh <id> 150 diag/runNN 0` (or a
  `tools/batchrun.sh` `editor:` step). On a CustomMaps id (run36, Cold
  Haven 8P): `ServiceGame.SetupEditor` loads through
  `IConfigService.TryGet*(id, out, useCache: false)`, i.e. from files, so
  the plugin makes the missing scenario/battlefield/plan files from
  `BattleSerializationUtil.Load*` (which CustomMaps answers) and puts
  Priority.First prefixes on those three loaders so a saved edit wins over
  CustomMaps' copy (verified with AutoPlay `"editorEdit"`). Open and save
  work; the toggle then returns false because `ValidateConfigs` fails
  (`Color value is not valid ... Color Palette` for recipe colours,
  `Blueprint value [bp_...] is not a valid Identifier`) and shows an
  Errors modal: not fixed. Mouse/keyboard inside it still needs the user.
- AutoPlay `"tickStats": true` times `KingArt.BattleLib.Battle.ComputeTick` (simulation thread) and
  writes `autoplay/ticks.tsv` every 30 s (median/p95/max ms, ticks over the 62.5 ms budget);
  `tools/ticks.py <run dir>` or runcheck.py prints it. Measured: Labyrinth 8P (8 AIs, 3 min) median
  8 ms, p95 9.5 ms; OrkTest 6 slots over 7 min rises to ~11 ms median: far under budget.
- AutoPlay `"untilFinished": true` quits 25 s after
  `GameResultService.HandleGameFinished` (logged `finished: <result>,
  <type>, teams [...]`); `tools/batchrun.sh <log dir> match:<id>:<run
  dir>:<max s> lobby:... editor:... draft:<recipe json>:...` queues runs
  (WAIT_UNTIL/STOP_AFTER=HHMM, kills a stuck game, keeps the screen awake
  with kde-inhibit). Steam can also stall at `LaunchApp waiting for user
  response to ProcessingShaderCache` (Vulkan shader dialog, needs a click;
  seen after a driver/Proton change): autorun then reports "game never
  started"; check `~/.local/share/Steam/logs/console_log.txt`. The same
  stall happens when the monitor sleeps: `kscreen-doctor --dpms on` over ssh
  only works with the steam process's env (WAYLAND_DISPLAY etc., see
  `dow4-tyranids/tools/testrun.sh`); bare it core-dumps. Never edit a shell
  script while a background run of it is going (bash reads it lazily and
  dies mid-run with a syntax error, leaving the plugin installed). 9900x can vanish (it is suspended overnight): check
  it answers before planning a night of runs; no WoL is set up. With the
  monitor blanked (DPMS off) Steam stalls at `LaunchApp waiting for user
  response to ShowInterstitials` and launches the moment the screen wakes:
  `kscreen-doctor --dpms on` first (batchrun does), and never leave
  `autoplay/request.json` behind after a failed launch. A 30-minute
  all-AI Labyrinth 8P match (run30) had no winner and no crash; Medium AI
  4v4 needs longer than that to finish.
- Every map is a window onto a master world (19 real ones, ~1000x1000 to
  1700x1700; maps use 350-1000 square windows). A world has 35-54 zones and
  up to ~100 connectors, each with developer-made variants (Arena, Pathway,
  Blocked, Bridge, Ramp, Fortification, Skirmish_6P ...);  `ZoneScenes` in
  the battlefield picks one per piece. Maps on the same world share most
  `ConvexPolygons` (203 of 254 on Slums), so blocking is per piece. New
  layouts from these pieces are config work.
- Third-party: Cartographia Imperialis (DofD, Nexus 111, browser editor +
  UnityPy extractor, Windows .bat) and its Map Loader (Nexus 103,
  `BepInEx/DoW4MapLoader/maps/*.dow4map`, in-memory) claim terrain sculpt/
  paint, placed objects with collision/cover, lighting, all game modes incl.
  Last Stand, and `slot_add` up to 12 players (credits our repo). Zips sit in
  9900x `~/Downloads` (0.88.0-source, loader 0.56.0); not installed or
  tested alongside CustomMaps.
