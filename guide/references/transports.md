<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/transports.md. Edit the source, then run tools/sync.py. -->

# Transports (units that carry units)

Plan, faction table and open questions: `dow4-factions/docs/transports-plan.md` (branch `transports` until merged). Read it before proposing one.

- The stock game has no carrying unit. Use `Battle.ReserveSystem`: `AddUnit(..., isUsingSlot: false, deployTypeId: <own mark>)` takes a squad off
  the field with its entity kept, `SpawnReservist` puts it back anywhere; saved with the game. Read in code, not yet run by us.
- `EnterStructureOrder` takes structures only. For vehicles issue `BehaviourSystem.OrderMoveTo(unit, targetEntityId, pathGroup)` and board on arrival.
- Slots with a real reserve (SpaceMarine, Necron, and packs on them) list every reservist in the reserve bar and in the AI's `DeployPlanner`:
  filter marked passengers out of `ReserveActor.GetDeployableReservists` and `ReserveSystem.FillDeployableReservists`. ModKit dodges this by refusing
  to board, so its approach does not carry over to SpaceMarine donors.
- Do not set `EntranceStructureEntityId` to a building for passengers: `HandleStructureRemovedMessage` kills every reservist whose entrance is gone.
- Send orders through a command (`EnterStructureCommand`), never straight from the UI, or multiplayer lockstep breaks.
- Reading the code: `dow4-decomp/read.py` has battle code only. For UI types read the ISIL and name call targets from
  `~/.cache/dow4-dump/addrmap/addr.tsv` (VA, type, method); `dow4-factions/tools/isil.py` expects an older `il2dump/out/dump.cs` that is not there.
