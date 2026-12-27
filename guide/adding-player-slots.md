<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Adding player slots (8-player Labyrinth works)

- `make_pack.py labyrinth-8p` builds `HiveCity_Manufactorum_Custom_Labyrinth_8P`:
  slots 7 (team 1) and 8 (team 2) in the two unused pockets. A self-run
  showed all 8 slots get HQ, turrets, units and an AI that builds.
- Per new slot (`add_slot` in make_pack.py): scenario slot entry (copy of an
  existing one; new id, camera, colour, team, script-group ids) appended in
  id order; plan gets two `BattleSlotScriptGroups`, hero + fortification
  `InstantActions`, a `BaseSpawn` trigger, a `BattleSlotBaseTemplates` entry,
  all with fresh `SUID`s from `NextSUID`; template gets a copied `plot_hqs`
  plot (translated, legal results included) and `StartingStructures` on
  unowned `plot_fortifications`. Teams 7 and 8 added to `TeamConfigs` and
  every slot's `AvailableTeams`.
- `BattleSlotId` and `TeamId` have no named maximum; the simulation took 8
  slots unpatched, and the game reports team 1 = slots 1,2,3,7 and team 2 =
  4,5,6,8 with 7 an ally of 1. Untested: multiplayer,
  Domination/Dropzone modes, a match played to the end.
- Slots beyond the lobby's 6 rows still join when the map is started from
  the skirmish menu (user-verified with 8). Measured through the lobby
  model (`GameSetupService.CurrentSetup`): an 8-slot scenario gives
  `MaxPlayers` 8, `VisibleSlots` 8, 8 `SetupSlots`, slots 7/8 = AI Skirmish
  Medium from the pack's defaults, "ready to start" true, and
  `GameSetupSlot.ChangeAIDifficulty` on a hidden slot reaches the battle
  setup. The lobby screen drew only 6 rows (user-confirmed) because
  `PartyLobbyViewModel.RefreshPlayerSlots` builds exactly 6 outside The
  Last Stand (rows below `VisibleSlots` are player rows, the rest blanks,
  and it trims the list to 6 first). CustomMaps postfixes it and appends
  `CreateSlot(Il2CppType.Of<PlayerSlotViewModel>())` to `_playerSlots` up to
  `VisibleSlots`; the game then binds rows 7/8 itself (letters G/H, colour,
  team, faction, AI label) in a scrolling list. User-verified with the
  mouse: rows 7/8 dropdowns work, row 8 needs a scroll.
- Lobby internals (ISIL, current build): `RefreshPlayerSlots` only sets
  `IsTLS` (via SetProperty), n = TLS ? VisibleSlots : 6, trims
  `_playerSlots` from the end to n, then for i < n wants type i >=
  VisibleSlots ? EmptyPlayerSlotViewModel : (TLS ? TLSPlayerSlotViewModel :
  PlayerSlotViewModel), Adds missing rows and RemoveAt+Insert(CreateSlot)
  rows of the wrong type. Nothing else, so a skip-original prefix can redo
  it for 8 rows. `OnUpdate`: when the mouse is off the panel and
  `IsChangingPlayerColor()` is false the hover timer resets; IsHover
  falling to false calls `HideAllContextMenus` and minimizes the panel.
  `IsChangingPlayerColor` has that single caller. PR #1 (OverclockedTurtle,
  reviewed) hooks exactly these: prefix on RefreshPlayerSlots (8 player + 2
  blank rows, no rebuild) and postfix on IsChangingPlayerColor (true while
  any row menu/dropdown is open, >6 rows), config `[Lobby]`
  FixLobbyRows/FixLobbyMenus, tests in `tests/LobbyRows.Tests` (net8.0;
  on a .NET 9-only box use `DOTNET_ROLL_FORWARD=Major dotnet test`).
- `ConvexPolygons` in the battlefield are the blocked areas; keep HQs ~15+
  units from them and off resource points.
- Pass extra request fields to autorun.sh as a JSON object in `EXTRA`
  (`"mode": "lobby"` goes through the real menus: `IISViewModel.Interact()`
  on the title screen (state id `IIS`; an unattended launch sits there, and
  skipping it leaves the party lobby uninitialised), then
  `IUiStateMachine.NavigateToState("ScenarioSelection")`, then
  `"ScenarioSetup"` with a `ScenarioSetupViewModelPayload(scenario,
  battlefield)`, which makes the game build the lobby itself; it saves
  `shots/lobby.png`, logs every lobby slot, the battle setup and the screen
  rows, and starts with `GameSetupService.RequestGameStart`;
  `"start": false` quits after the lobby check (a ~2 min run);
  `"difficulty": {"8": 0}` sets AI levels per slot;`views`: `[[x, y, "name", yaw]]` camera positions to screenshot,
  `viewsAt`). AutoPlay also writes `teams:` lines to autoplay.log 15 s in:
  team membership and ally/enemy as the game's `BattleParticipantSystem`
  reports it.
- Trust `spawns.tsv` and the `teams:` lines, not camera views: the camera
  rig height is not the floor height, so a spot lands anywhere from centre
  to off-screen, the rig will not go south of z ~ -220 on Labyrinth, and
  early-game shots are fog-dark. Map coordinates are NOT Unity world x/z as they stand: world x = map x,
  world z = -map y (a building spawned at map 98,-296 has its transform at x 98, z +296). Anything that mixes a
  camera/transform direction with map positions must flip z: AutoPlay's and the showcase tour's "aim 26 short"
  offset had the wrong sign in y, which is why camera views landed on fogged ground.
- Harmony cannot patch IL2CPP constructors here ("Failed to init IL2CPP
  patch backend"); capture an instance by prefixing a cheap instance method
  (`BattleParticipantSystem.DoesBattleSlotHaveValidOperator`).
  Runs over ~4 min of play exceed the foreground limit: start autorun.sh
  with `background=true` and sleep-poll its log. If the call is cut off
  anyway the game still finishes and quits by itself: check
  `autoplay/status.json` on the host, then rsync `autoplay/` by hand. If a launch ever sits in
  the menu (bad request), kill `DawnOfWar4.exe` on 9900x; never leave it up.
- No xdotool/ydotool and the user is not in the `input` group, so skip
  mouse/keyboard injection. Launch, 5x speed, simulations without the game: `references/test-speed.md`. Sync kills: `references/sync-kills.md`.
- Finer lobby control (untested):
  `LoadingManager.StartSingleplayerScenario(id, BattleSetup, ...)` where
  each `BattleSetup.Slot` has `BattleSlotId`, `ChosenFaction`, `ChosenTeam`,
  `AIType` (None/Skirmish/...), `AIDifficulty` (VeryEasy..VeryHard).
  `Shutdown` and `WaitForMainMenu` are debug commands too.
- Orders: native command classes in `KingArt.BattleLib.Control.Commands`
  (Move, AttackMove, Attack, StartProduction, SpawnStructure, UseAbility,
  CaptureConquerable, Select...). Prior art: Nexus mod 29 "MCP - Offline AI
  Bridge" (open source, Windows, pinned to an older build).
- Seeing the game: `UnityEngine.ScreenCaptureModule` is in the interop set;
  `spectacle` is installed on the host. Match result: the `player_match_outcome` line in Player.log with the LATEST
  `MissionGameTime` (one written at ~0.06 s always says `loss`).
- The game's HTTP debug endpoint (`WebDebugCommandService`, `-debugport`,
  binds all interfaces) is never constructed in the shipped build; prefer a
  file-based command queue in our own plugin.
