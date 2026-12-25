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
- The developers' in-game Scripting Editor (ImGui, `KingArt.ScriptingEditor`) is alive in the retail build,
  and our map editor plugin (`~/workspace/dow4-map-editor`, public, id `narfman0.dow4.mapeditor`,
  Ctrl+Shift+E) opens it with its writes redirected. Never open it without that plugin's guards: opening
  alone rewrites the live configs. Details, test command, known faults: `references/map-editor.md`.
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
