<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/transports.md. Edit the source, then run tools/sync.py. -->

# Transports (units that carry units)

State, faction table, to-do list: `dow4-factions/docs/transports-plan.md`. Read it before proposing one. Code `plugin/Transports.cs`, tables
`"transport": {"squads": N}` and `"boards": false` in `units.json`, test `tools/transport_test.sh`. Works on the Guard Chimera (seen in the game).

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
- A commander with the squad: `DetachUnit` first, store both, `AttachUnit` again some ticks after they are out (in the same tick
  `DeploySoundModule` logs "Could not get sub entities").
- Unload button = clone of `abi_nec_tristalker_weapon_mode_toggle` with its effects left out, given like any pack ability. Do not switch an ability
  off while it cools down: its clock stands still and the button stays red. An icon key that is in no atlas shows a white square: list the
  sprite names of the atlas first (UnityPy, `SpriteAtlas.m_PackedSpriteNamesToIndex`).
- A slot without a reserve counts as "reserve full", so each boarding would bring that voice line: `ShoutTriggerListener.UnitPlacedInReserved`.
- Computer players must not board: nothing gets their squads out again. `Lobby.People` = slots a person plays, the same on every client.
- Slots with a real reserve (SpaceMarine, Necron, and packs on them) list every reservist in the reserve bar and in the AI's `DeployPlanner`:
  filter marked passengers out of `ReserveActor.GetDeployableReservists` and `ReserveSystem.FillDeployableReservists` (not built yet).
- Do not set `EntranceStructureEntityId` to a building for passengers: `HandleStructureRemovedMessage` kills every reservist whose entrance is gone.
- Prove new orders with the replay: `STEPS=H tools/determinism.sh` with own `ORDERS`, `NEED`, `DONE`. A Mechanicus pack on slot 1 needs
  `MAP=HiveCity_Manufactorum_Custom_AdmTest_6P DONORS="AdeptusMechanicus Ork SpaceMarine"`. It skips git worktrees: give a folder with a copy of the
  pack as `PACKS_FROM`. Staging verbs that write to the simulation (`fell`, `hurt`, `attach`) are not in a recording; spawn enemies (`foes`) instead.
- Order scripts: `spawn` takes a bare unit id, never `id#2`; the start squads count too, so `id` alone means the one at the base.
- Reading the code: `dow4-decomp/read.py` has battle code only. For UI types read the ISIL and name call targets from
  `~/.cache/dow4-dump/addrmap/addr.tsv` (VA, type, method); `dow4-factions/tools/isil.py` expects an older `il2dump/out/dump.cs` that is not there.
