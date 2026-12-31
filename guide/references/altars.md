<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/altars.md. Edit the source, then run tools/sync.py. -->

# A building of the pack's own that takes squads (avatars step 4)

Code `plugin/Altars.cs`, key `"altars"` in `units.json` (README table), test `tools/altar_test.sh` with `WHAT=all|bell|save|load|enemy`, test pack
`tools/avatar_pack.py --belfry`. Result and what is unproven: `docs/avatars-plan.md` "Result of step 4".

- A pack CAN have a building its donor lacks: copy a donor `StructureData` and its `ConstructionOptionData` a second time under a new id, run the normal
  rewrite, then turn the first twin's id into the new one inside the copies. The build menu, plots and delivery then work by themselves. Unknown
  construction options default to Visible for every slot: hide them in the whitelist.
- Build menu conditions (`HasStructureConditionData`, `HasUnitAmountConditionData`) only grey the entry. `StartConstruction` is carried out all the same:
  check again when the site appears, remove it, give the price back.
- Read a construction option's conditions with `GetGlobalConditionsModel`; `GetConditionsModel` takes the same id and silently returns another one's.
- Time to build sits in `StructurePhases._list[i]` (`ConstructionSitePhaseData._simulationData.MaxConstructionPoints`), which `Register` copies.
  `SimulationData.StructureSimPhases` is still empty before `Register`: a change there does nothing and logs nothing.
- A meter without own save data: hold a production's `_ProductionProgress` at whole points every tick. The game then saves it, draws the bar over the
  building, spawns the unit and drops it with the building. Its cards show a countdown: `InProductionUnitsViewModel` and `QueueUnitCardViewModel`
  `Update` postfix sets `Timer`. Block `CancelProductionCommandExecutor`, else a click throws the meter away.
- Prices of one unit differ per building (upgraded barracks sell the starter squad for less): say which one counts.
- Seen by all: `BeaconSystem.SpawnBeacon` per other slot, `ShowOnMiniMapAction` with duration 0 (stays until `HideOnMiniMapAction`); both are saved.
  `DowScreenMessageManager.ShowScreenMessage` for the line in the middle.
- Test traps: Space Marine buildings need no builder (`CanConstructByItself`); the picture is black for some seconds after a load (`wait 700` first);
  the test order `fell` writes health directly, which a replay lacks: it always diverges there, so keep it out of determinism runs (`raze` is a command);
  `determinism.sh` with a Space Marine pack as the player: `MAP=HiveCity_Manufactorum_HiveCity_01_Skirmish_6P_01
  DONORS="SpaceMarine AdeptusMechanicus SpaceMarine"`, slot 1's building place at -132.8 184.2.
