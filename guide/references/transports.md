<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/transports.md. Edit the source, then run tools/sync.py. -->

# Transports (units that carry units)

A building of the pack's own that takes squads for good, the avatar's tower: `references/altars.md`.

State, faction table, to-do list: `dow4-factions/docs/transports-plan.md`. Read it before proposing one; its section "Rules, decided by the owner" settles room, unloading, damage, prices and the Rhino, so do not ask those again. Code `plugin/Transports.cs`, tables
`"transport": {"squads": N}` and `"boards": false` in `units.json`, test `tools/transport_test.sh`. All transports come out together in 0.7.0 (0.6.0 has none).
On `main` every hull carries, the stock Repulsor Executioner and Gunwagon too (`plugin/StockTransports.cs`, `[General] StockTransports`), since 2026-12-31 also the bought ones: Rhino
(five Chaos packs, Sisters), Devilfish (Tau). Computer players buy, load and unload them (each bought hull has its own list in `pack/ai.json`, named by the pack's id such as `unit_csm_rhino`). Rerun all hulls: `WHAT=hulls OTHERS="<repo> ..." tools/transport_test.sh <repo> <out>` (two Space Marine packs, one Ork, one Mechanicus per match). A release
built before 0.7.0 must leave the entries out (as dow4-guard `8e67fb9` did for 0.6.0). `transport_test.sh` runs with dow4-guard as it is. Saves with squads aboard load (Guard, Inquisition, 2026-12-31).

- The stock game has no carrying unit. `Battle.ReserveSystem.AddUnit(..., isUsingSlot: false, deployTypeId: <own mark>)` takes a squad off
  the field with its entity kept, `SpawnReservist` puts it back anywhere. It is off the field only at the END of the tick (`FinalizeTick`), and
  `SpawnReservist` returns silently before that: check the model's `ReadyToDeploy`.
- The record of a squad let out stays in the reserve until `Plan` of the NEXT tick, with `ReadyToDeploy` already false: anything that reads
  passengers from the reserve must skip records that are not ready, else a squad just let out counts as aboard again (wounded twice, hull "full").
- Code that looks only every n-th tick hides faults from runs whose events miss that tick: hit it on purpose. Order verbs `phase r m` and
  `fell unit r`; `WHAT=tick4 tools/transport_test.sh`. A replay verdict SAME does not show such a fault, both sides have it: read the log lines too.
- Pass `DeploymentType.Thunderhawk`: the kind the game shows and plays nothing for on the way out.
- Boarding order = `Game.Move(.., target entity, ..)`, a `MoveCommand` with a target, not `EnterStructureCommand` (buildings only). Tell it from an
  ability that walks its user to the same target (repair!) by `OrderSystem.GetType(active order) == Move`; the behaviour's
  `_moveTargetEntityId` alone would make a repairer climb in.
- A hull that drives off when a squad is sent to it: the game clears the goal of every walking unit, idle friends on it get a move order (`UnitBehaviour.DoMove` -> `UnitSystem.ResolvePathTargetCluster` ->
  `AddOverlappingClusterUnits`). It spares only the attack target, not the move target. Collisions are not the cause: infantry yields to vehicles.
  Solved for hulls somebody is to board by `HoldStill`/`HoldTheOthers` (`[Test] HullsHold`, test `WHAT=hold tools/transport_test.sh`). The game spares ONE unit per call; more come off its list in a postfix that must
  also recompute the answer (false when nothing new is left), else the caller loops for ever. In such a test give the order to board first and the disturbing `move` 8 ticks later: with both on one tick the hull leaves rightly. Any list of "who is on his way" that a hook reads must be cleaned for units that leave the field too (dead, reserve): `Look()` asks living units only, so a killed squad held its hull for the whole battle (`Forget`; test `WHAT=holdgone`, stock Orks, squads of ten). A falling squad stays in `SimRead.Units` WITH its move order for some ticks: check `Lives(e)` before following it. First check that the order to board survived the click
  (`is on its way to` followed by `does not go to` 4 ticks later = replaced by the game's own walk).
- Answer a right click of ours when the button comes UP, not when it goes down: the game gives its own move order on release, and that replaces an order given on the press ("needs a second click").
- Places over the bar (`plugin/Seats.cs`, `[General] TransportSeats`, on since 0.9.0) go into the bar's `Attachments` row; `UnitCountText` is never drawn over a unit. Three-minute check of click, figures and
  one jump for any Ork- or Space-Marine-rules pack: `WHAT=seats PICTURE="1920x1080 low" tools/jump_click_test.sh <pack repo> <out>`.
- Scripted `rightclick`/`board` orders skip the button's release, so they hide click faults: prove clicks with the order verb `mouse`. "Works 10 of 10 times" from scripted orders does not refute a
  player's report about a click; look in the owner's own log for several `right click on #n: order to board` on one hull within seconds.
- A commander with the squad: `DetachUnit` first, store both, `AttachUnit` again some ticks after they are out (in the same tick
  `DeploySoundModule` logs "Could not get sub entities").
- Unload button = clone of `abi_nec_tristalker_weapon_mode_toggle` with its effects left out, given like any pack ability. Do not switch an ability
  off while it cools down: its clock stands still and the button stays red. An icon key that is in no atlas shows a white square: list the
  sprite names of the atlas first (UnityPy, `SpriteAtlas.m_PackedSpriteNamesToIndex`).
- A slot without a reserve counts as "reserve full", so each boarding would bring that voice line: `ShoutTriggerListener.UnitPlacedInReserved`.
- Computer players (from Medium up) load, drive and let out by `plugin/TransportsAi.cs` (`[Test] AiTransports=false` = tanks only). `Lobby.People` = slots a person plays, the same on every client.
  To keep units from the game's own plan take them out of `SkirmishAIPlanner.FindAvailableUnits`' list in a postfix; `Blackboard.IsBuilderUnit` is true for EVERY Ork on foot, and
  `TryGetBuilderUnitIdentifier` has no answer in later phases: test for Gretchin/Datasmith by id plus an active `Construct` order.
  Test: `WHAT=drive [STAGE=1] [LEVELS=..] [PLUS=orders] [LOADAT=tick] tools/transport_test.sh`, read with `tools/transport_orders.py trips <run>`. Always play one match WITHOUT `STAGE` too: staged hulls with squads
  beside them made trips while in a plain Medium match none happened (it buys a squad a minute and sends it off at once; cure: a new hull waits).
- Slots with a real reserve: the reserve bar reads the view's own list; keep passengers off it in `ReserveSystemActor.HandleReservistDeployableMessage`
  (once on it they never leave). The AI's list (`FillDeployableReservists`) takes only records with `IsUsingSlot`, so passengers need no filter there.
- Unit bar: `InGameHudViewModel.RemoveFromUnitBarAndResize` takes a reservist's card away; skip it for passengers and set `IsUnavailable` on the card (grey).
  A loaded game makes no card for them: `AddToUnitUnGroups` + `SetGridCellSize`. An attached commander has no card of his own.
- A squad that boards stays selected and its rings stay on the ground: `SelectionManager.Deselect` and `UpdateVisualization(e, Disabled)`, for the commander too.
- Entrance of a passenger is -2, not -1: records with the same entrance share one preparation clock in `AddUnit`.
- `DeployPlanner.Plan` is inlined in `SkirmishAIPlanner.Plan`: a hook on it installs and never fires; `ChooseDeployAction` does.
- `WasDirty` of the reserve actor holds for one tick: at 5x speed the reserve bar can miss a change. That is the game, not the plugin.
- `WHAT=reserve|ai tools/transport_test.sh ../dow4-inquisition <out>` makes the carriers in a copy of that pack (no entry needed); `WHAT=save|tick4` and the
  plain run take dow4-guard. Compare a rerun with an older one by its events without ticks and entity numbers: both differ between runs.
- Do not set `EntranceStructureEntityId` to a building for passengers: `HandleStructureRemovedMessage` kills every reservist whose entrance is gone.
- A building that sets squads down by teleport: `units.json` `"teleporters"` (`plugin/Teleporter.cs`), test `tools/teleporter_test.sh`. Without
  `DoesNotUseSlot` a full reserve keeps a squad out silently. Commanders lack `EntererData`: they cannot enter the stock relay either, an attached one stays outside.
- Positions belong to ONE map: slot 1's base is at (-185,181) on Labyrinth, (153,-350) on OrkTest. The other map's numbers put a building into an enemy base,
  where it dies and every later order is given up. Turrets of the own base give the sight a deployment needs.
- Prove new orders with the replay: `STEPS=H tools/determinism.sh` with own `ORDERS`, `NEED`, `DONE`. A Mechanicus pack on slot 1 needs
  `MAP=HiveCity_Manufactorum_Custom_AdmTest_6P DONORS="AdeptusMechanicus Ork SpaceMarine"`. It skips git worktrees: give a folder with a copy of the
  pack as `PACKS_FROM`. Staging verbs that write to the simulation (`fell`, `hurt`, `attach`) are not in a recording; spawn enemies (`foes`) instead: three `unit_ork_gorkanaut_megashoota_default` for slot 4 beside a Gretchin squad kill it within 100 ticks. Commit before the build, so that the `start:` line names the commit.
- Order scripts: `spawn` takes a bare unit id, never `id#2`; the start squads count too, so `id` alone means the one at the base.
- Reading the code: `dow4-decomp/read.py` has battle code only. For UI types read the ISIL and name call targets from
  `~/.cache/dow4-dump/addrmap/addr.tsv` (VA, type, method); `dow4-factions/tools/isil.py` expects an older `il2dump/out/dump.cs` that is not there.
- The game tags nearly every unit that is no tank or walker as infantry (Daemon Prince, juggernaut and squig riders, Screamers), primarchs as `Hero`: each cavalry, beast or giant
  needs its own `"boards": false`. The log says it per unit id: `transport, tick n: <id> is <tag>: boards | never carried | room for N`.
- An upgrade can make another unit of a hull (Falcon -> Fire Prism): the entity stays, its unit id does not. Look the id up again, let everybody out when the new one has no room.
- Changing a STOCK unit for one battle: write into `UpgradeSlotsData.SimulationData.UpgradeSlots` (a new array) and undo it before the next `SetupBattle`. The slot then exists but stays
  `Free` until its upgrade is on the slot's `UpgradesWhitelist` of the scenario too (that object outlives the battle: take the entry out again).
- `BattleSlotConfigs` has an indexer of its own that wants a slot's number: declare it as `Il2CppSystem.Collections.Generic.List<BattleSlotConfig>`, `var` throws out of range.
- Prove "nothing is left behind" with `STEPS=B`, `REC=` and `REP=` of `tools/determinism.sh` (switch off in both, put in and taken out once in the replay). In step H the orders wait for the last
  line of `GRANT`; `STOCK1=1` lets slot 1 play the stock faction.
- The order verb `fell` kills with an explosion that takes a vehicle beside it along. A pack's README has a section "Transports" to keep in step with `units.json`.
- A new hull to buy = `extra` (donor tank, big gun `silent`, `drop` `["*"]`) + `offers` + `transport`; whole test in one run: `tools/hull_test.sh` (`SAVE=1 FILM=0`: saved and loaded with squads aboard on the way), film: `tools/sale_film.py`. `like` in an offer copies
  the build conditions too (Ironstrider = network level 5): take a unit without one when the hull has to come early.
- The panel's weapon entry comes from the donor's upgrade; `"equipment": "upg_<pack>_<x>"` gives the hull its own. Any upgrade the plugin makes needs its entry in `Whitelists.One`, or its slot is empty.
- `[Test] UnitFilm` films nothing unless `SpawnUnits` names something too: without it the test clock never starts, and no line says so.
- UA's `chaos_rhino_codex` clips leave the tracks beside the hull in game: `--borrow chaos_vindicator=idle_1,death_1,death_2`. A portrait in the rest pose hides it, so render clips as well.
- `pack_cards.sh` rewrites every card: put the other cards back from the main checkout and compare with `diff -rq`.
- Models that wait for the owner's yes stay out of a main checkout's `out/`: `package_pack.py` ships every model there. Show them through a temporary `~/workspace/dow4-<name>/` with only
  those models and `publish_viewer.sh <name>`.
- Passengers lose less than 40 % beside a unit whose aura lowers damage (Celestian Squad: 36 %): the loss is ordinary damage. Keep such squads away when a test checks the number.
- New art that waited on a branch: before it goes in, take over the main checkout's `out/` and make its `.paint` afresh when `pack_paint.py` changed meanwhile (Thousand Sons, Emperor's Children: `TC_ROOT=~/.cache/dow4-build/hulls_tc`).
- Before a game run after a rebase look at `git status` of every pack worktree: a conflict in one file leaves half-merged tables, and the run starts all the same.
