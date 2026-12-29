<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/multiplayer-slots.md. Edit the source, then run tools/sync.py. -->

# Multiplayer: network, desync test, lobby rows and slots beyond 6

Read this before any multiplayer work, before touching the lobby's row list or trying more than 6 players over the network. How a map gets its extra slots is in
SKILL.md, "Adding player slots".

## Lobby internals (from the ISIL)

- `PartyLobbyViewModel.RefreshPlayerSlots` only sets `IsTLS` (via SetProperty), n = TLS ? VisibleSlots : 6, trims `_playerSlots` from
  the end to n, then for i < n wants type i >= VisibleSlots ? EmptyPlayerSlotViewModel : (TLS ? TLSPlayerSlotViewModel :
  PlayerSlotViewModel), Adds missing rows and RemoveAt+Insert(CreateSlot) rows of the wrong type. Nothing else, so a skip-original
  prefix can redo it for 8 rows.
- `OnUpdate`: when the mouse is off the panel and `IsChangingPlayerColor()` is false the hover timer resets; IsHover falling to false
  calls `HideAllContextMenus` and minimizes the panel. `IsChangingPlayerColor` has that single caller.
- dow4-custom-maps PR #1 (OverclockedTurtle, reviewed) hooks exactly these: prefix on RefreshPlayerSlots (8 player + 2 blank rows, no
  rebuild) and postfix on IsChangingPlayerColor (true while any row menu/dropdown is open, >6 rows), config `[Lobby]`
  FixLobbyRows/FixLobbyMenus, tests in `tests/LobbyRows.Tests` (net8.0; on a .NET 9-only box use `DOTNET_ROLL_FORWARD=Major dotnet test`).

### Commander column

`PlayerSlotViewModel.RefreshFactionHeroes(bool ignoreFactionChanged)` has two paths:

- Full: the faction changed, the flag is set, or the list is empty. It looks the faction up in the game's table of heroes, builds a new list and
  calls `FactionHeroSetting.UpdateValues(list, selected, locked)`. A pack's value is not in the table: empty list, `SelectedEntry` null, no icon,
  locked (it locks at one entry or fewer).
- Short: same faction and the list has entries. It finds the entry whose `Text` equals `ChosenHeroIdentifiers[0]`, sets the row's `Icon` and
  `Locked`, and calls `UpdateSelectedEntry`.

A blank column has three separate causes; all three need their own cure:

1. Nothing selected, list locked. A postfix that fills the list calls `RefreshFactionHeroes(false)` once more (guard it: only when it has just
   added entries) and lets the short path select and unlock. The chosen id must be at index 0; `Contains` is not enough. Seen in the sandbox:
   without it `SelectedEntry` is empty and `Locked` true after a pick, with it both are right. This alone still shows an EMPTY FRAME.
2. The closed box's picture is switched off. The game draws the closed list before the entry has a sprite and then deactivates the picture's
   GameObject; for its own pictures it draws again when the load ends, a hook on `DropdownImageBinding.AsyncLoadImage` that only sets
   `OptionData.image` does not. Seen: `ClosedStateIcon` holds the right sprite, `enabled` true, alpha 1, but is inactive; for Orks it is active.
   Cure: when the entry is the shown one, put the sprite on `captionImage`, `OpenStateCaptionImage` and `DisabledStateCaptionImage` AND
   `gameObject.SetActive(true)`; setting `sprite` and `enabled` is not enough.
3. The collapsed row (mouse off the panel) is another picture, `MinimizedHero/.../Item Icon`, an ImageBinding on the row's own
   `PlayerSlotViewModel.Icon`. After a commander pick that value stays on the old one, so set it together with `FactionHeroSetting.Icon`.

Code: `plugin/Lobby.cs`, `plugin/Cards.cs`; `[Test] CommanderRefresh=false` and `ShowPicked=false` bring the old behaviour back. Cures 2 and 3 were
built from the dump of a faulty run: look for their result (sandbox run `cmdr3-new`, the owner's own check) before calling them proven.

To pick like a player, set `SingleSelectDropdown.value` on the row's list (`[Test] LobbyClicks=row:pack,row:number,...`, a number = that commander).
Also pick a second commander and a stock faction. The view model's values (`SelectedEntry`, `Icon`, `Locked`) prove only the selection, never the
picture: log `activeInHierarchy`, `enabled`, sprite name and alpha of the row's `*StateIcon` and `Item Icon` images beside a stock row's, and look at the
screenshot. Pictures dimmed by a dialog are readable after cropping the column and multiplying the pixels by about 6. Set `Minimized = false` on the
row to see the open view, since without a mouse the sandbox shows the collapsed one. An AutoPlay request with `"start": false` closes the game about
10-15 s after the rows appear, so all picks must fit in that time.

## Network (read in the Patch 2 dump, nothing sent online by us)

- Start: the lobby service hands every client `GameStartParameters` (ServerId, ServerPort, TransferToken, GameSeed); each client simulates, the
  server relays commands in ticks and compares checksums. A mismatch reaches `Game.OnAsyncErrorReceived(asyncTick, endTick)`; players see
  "Connection Error 32: synchronization issue".
- Lobby data: `LobbyClient.SetUserProperty(key, value)` / `SetSessionProperty`; values come back as strings into the user's `Properties`.
  The faction goes as a plain number. Unknown whether the server takes a key of our own.
- `LobbyReturnCode` has version and checksum mismatch. The game's checksum covers scenario, battle plan and config files, not plugin data, so a
  mod needs its own comparison. `LobbyType` Multiplayer + `LobbyVisibility` Private is the only place for a modded match.
- A lobby is PUBLIC when created: `LobbyClient.CreateLobby` never sets `CreateLobbyRequest.Visibility` and Public is 0. Do not
  hook `LobbyConnection.CreateLobby` to change that (crash, see "Going online"): fill in an own request with Private, read the server's value back,
  and leave at once if it is not private: strangers could otherwise join a modded lobby.
- Checksums per tick: `Battle.TryGetChecksum`, `TryGetDetailedChecksumForTick` (per system). Single player computes them only with
  `ForceComputeChecksumAlwaysActive`. The game sums only 4 of its 51 systems (spatial, entity, outcome, resource) plus the random generator; the
  switches are `AsyncHuntingConfiguration.Checksum_*`. Turn all on to hunt a desync, since the shipped four can report it long after it began.
- A replay stores the donor faction, not the pack, and recomputes the AI, so it tests our AI hooks too.
- `Game.UnloadBattle` and `Game.LeaveBattle` share one body: a hook on one fires for both.
- Other mods (Nexus pages, not run by us): 118 XV Rebalance compares versions in the lobby and plays unmodified when anyone differs; 53 Balance
  shows a hash to compare by eye; 54 Observer needs the same version everywhere. No faction mod claims a tested match (126 Chaos Rises:
  "experimental and not tested"). github infinity-xhrh/DawnOfWar4-Assets adds units in private lobbies, reports frequent desyncs, cause open;
  it logs per-tick checksums (`plugins/HuaCoop`; no licence, read only).

## Desync test on one PC

Prove this before any lobby work: a pack battle that does not replay the same alone cannot stay in sync between two PCs.

`dow4-factions/tools/determinism.sh <absolute out dir>` (`STEPS=`, `DRY=1`; its header lists the steps)
records a match, replays it in a fresh launch and compares every system per tick (`tools/checksum_compare.py`). Run `tools/build.sh` first after
a merge or pull: `build/` is not in git, and the script refuses a plugin build without the checksum recorder. Start it with
`systemd-run --user` plus one background waiter; each launch takes 3-4 min and its own turn in the sandbox.

1. Run the control without packs first (step A): if it diverges, the method is at fault and the pack results mean nothing.
2. Then packs (B), and only then load order, extra packs and a second battle in one launch.
3. On a difference compare column by column, not only the verdict. Same random generator, navigation, orders and entities all the way
   means the battle played the same and only internal numbers differ; a changed random state means it really went another way.

4. Change ONE thing per step. A step that adds a pack and changes the order together cannot say which one did it and costs another run.
5. Before the test code goes to main, merge main in a SEPARATE worktree (the queue's own worktree must not change), build, self-test, and run step B
   once with that merged build: the branch's results belong to an older plugin.

Seen: stock and three packs (Ork, AdeptusMechanicus, SpaceMarine donors) replay identically in a fresh process, and so do the same three packs
prepared in another order (the tables' order differs, no checksum does). With one more pack loaded as well, the sums differ from tick 0,
resources included, although the battle plays the same: so the SET of loaded packs matters, not their order. Twins stay registered until the
game closes, so an earlier match with another pack is enough to differ. The mechanism is not found. With all packs always loaded in one fixed order the sums are the same again,
also as the second battle of a launch (step F). Details and limits: `dow4-factions/docs/multiplayer.md`; read them before designing the lobby gate.

Step H covers a human player's orders: `[Test] HumanPlayer` gives slot 1 a human operator, `PlayerOrders="tick verb arguments|..."` sends orders through
`KingArt.GameLib.Game` (`plugin/PlayerOrders.cs` lists the verbs), `OrderLog` writes `debug/orders.tsv` (each command and what became of it).

- AutoPlay's lobby start leaves `BattleSetup.OperatorsConfig` empty, so the game puts a computer on slot 1 too, although the lobby says "local player".
  Check `# operators 1 human` in `checksums.tsv`, never the lobby log.
- An order sent is not an order carried out: the game refuses one silently or with a warning in `Player.log` ("Conditions failed"). Judge by `orders.tsv`.
- To write a script for another pack, run it once with `16 list`: ids, prices, abilities and point positions of the slot go to `factions.log`.
- `tools/replay_commands.py <mp_replay.json>` reads the command stream itself; it says what was really recorded.
- Do not `export STEPS` in a shell that later runs `tools/selftest.py`: `pack_rebake.sh` reads the same name and the self-test fails.

Not covered by it, say so when reporting: two different PCs, a person's mouse input (scripted orders start behind it), the `isMultiplayer` path.

- A replay of a custom map stops with "Battlefield Config ... was not found!": `LoadServerReplay` asks past the cache. Force `useCache` in a
  prefix on `ConfigService.TryGetBattlefieldConfig`.
- Check the replayed tick count against the recording: "same" only holds for the ticks compared.
- Never start a battle by code right after the title screen: the menu begins to load `AP_Highland_master` seconds later, and
  `UnloadScenesTask` kills the game when it meets a scene that is still loading (`UnloadSceneAsync` returns null). Wait until that scene is in
  `SceneManager`'s list AND loaded; "nothing is loading" alone is true too early. Sign: Player.log ends at `[MusicManager] ... 'Init' -> 'Loading'`.

## Nexus mod 80 ("Dow4Scout"): slots 7 and 8 at runtime on 3v3 maps

Zip in 9900x `~/Downloads`, read with ilspycmd 9.1; it bundles its own BepInEx, so never unpack it over ours. It works in the lobby, not
the map:

- F5 calls `ScenarioConfig.AddBattleSlotConfig` for 7/8 on the live scenario, sets `GameSetupConfig.MaxPlayers/VisibleSlots = 8`,
  `RefreshSetupSlots()`, `AssignAIUser`; in battle the host calls `Game.SpawnStructure` for an HQ at slot 1's camera start +(200,200) /
  slot 4's -(200,200) and 4 resource points at fixed offsets.
- No base template, starter units, hero or turrets for 7/8, and those offsets fall outside Labyrinth's playable area. It refuses unless
  slots 1-6 are exactly 6 playable on 2 teams.
- Worth borrowing are its multiplayer pieces: `SwitchMultiplayerScenarioAsync`, hidden-slot `SetUserReadyAsync`,
  `RequestGameStartAsync`, moving a joined player into a hidden slot, and its own status panel.
- Its changelog reports runtime-added slot configs vanish over the network. Scheme Picker (open source) shows lobby rows can be modified.

## Going online with something of ours

- The owner handles the online lobby probe himself: do not run or schedule it unless he asks again. An earlier yes does not carry over once he has
  taken a run back. Offline replay runs need no permission.
- Before asking him for an online run, say what the account does step by step, what friends or strangers can see, what may stay behind on the
  server, and which of his machines must be free. He decides on that, not on the code.
- "Hold until X or <time>": say how you will recognise X, prepare everything offline meanwhile, and when he cancels, stop the waiter by its
  exact PID and check that no timer or job is left to start it.

- Lobbies are created PUBLIC: the client never sets `CreateLobbyRequest.Visibility` (Public = 0). Anything of ours that goes online
  reads `LobbyClient.Settings.Visibility` (server's value) first. The one-launch online probe: `dow4-factions/plugin/LobbyProbe.cs`,
  `tools/lobby_probe.sh`, `docs/multiplayer.md`.
- Never Harmony-patch a method that takes an 8-byte il2cpp struct BY VALUE whose interop type is a class (`CancellationToken`):
  Il2CppInterop's trampoline (`EmitConvertArgumentToManaged`) boxes from the value as if it were an address, and an empty one reads
  address 0. Read from code, not run. Make the call yourself through interop instead.
