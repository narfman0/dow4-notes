<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/altars.md. Edit the source, then run tools/sync.py. -->

# A building of the pack's own that takes squads (avatars step 4)

Code `plugin/Altars.cs`, key `"altars"` in `units.json`, test `tools/altar_test.sh` with `WHAT=all|near|bell|save|load|both|enemy`. Five packs have one on `main`, each with its avatar
(Death Guard, World Eaters, Thousand Sons, Emperor's Children, Chaos Space Marines): copy numbers and keys from the pack nearest to the new one and compare field by field. Without the `altars` key the
plugin code does nothing. `tools/avatar_pack.py` only copies a pack for the tests. Result and what is unproven: `docs/avatars-plan.md` "Result of step 4" and "step 7".

**The next avatar (own model, own building), in this order:** recipes in `art/leaders/<name>`; `tools/avatar_art.py <pack repo> <avatar> <building>`; looks in `mapping.json` (`stages`, `cast`,
`quiet`; `plugin/Stages.cs`), `sources.json`, `voices.json`; then `altars`, `extra`, `drop` with `loadout`, abilities (`take` the donor's button and `abi_com_retreat`), names, and a picture in
`icons.json` for each new ability, else the donor's shows; owner's yes; `WHAT=both` once (a person and a computer player in one match, a site destroyed half built, narrow passages).

- Unit panel: a description line longer than about 22 characters runs into the figure's picture; a building's text has room for about 120 characters, the rest needs scrolling.
- `tools/pack_cards.sh <repo> <model>` writes EVERY card again from the portraits it finds and spoils cards made another way (Mortarion's). Keep a copy of `out/cards`, compare afterwards;
  the asset server's `_files/<race>/cards` has the last published ones. `avatar_art.py` puts the others back itself.
- A creature's way is decided by the donor's circle (Dreadnought 3.2 m), not by its model. Skirmish maps have no passage under 14 m but for one dead end (reckoned from `ConvexPolygons`).
- Look at a building destroyed during construction too: it has its own path (`Stages.NeverStood`); the donor's fire balls showed only there. Half the price comes back.

- A pack CAN have a building its donor lacks: copy a donor `StructureData` and its `ConstructionOptionData` a second time under a new id, run the normal
  rewrite, then turn the first twin's id into the new one inside the copies. The build menu, plots and delivery then work by themselves. Unknown
  construction options default to Visible for every slot: hide them in the whitelist.
- Build menu conditions (`HasStructureConditionData`, `HasUnitAmountConditionData`) only grey the entry. `StartConstruction` is carried out all the same:
  check again when the site appears and remove it. `RemoveStructureAction` itself pays back `ConstructionSiteRemovedRefundPercentage` (0.5) of a site and all of an
  earlier phase: add only the rest, with `StructureSystem.RefundConstructionCost(id, 1 - share)`. Compare the balance before and after in the log, not only the message.
- Read a construction option's conditions with `GetGlobalConditionsModel`; `GetConditionsModel` takes the same id and silently returns another one's.
- Time to build sits in `StructurePhases._list[i]` (`ConstructionSitePhaseData._simulationData.MaxConstructionPoints`), which `Register` copies.
  `SimulationData.StructureSimPhases` is still empty before `Register`: a change there does nothing and logs nothing.
- A meter without own save data: hold a production's `_ProductionProgress` at whole points every tick. The game then saves it, draws the bar over the
  building, spawns the unit and drops it with the building. Its cards show a countdown: `InProductionUnitsViewModel` and `QueueUnitCardViewModel`
  `Update` postfix sets `Timer`. Block `CancelProductionCommandExecutor`, else a click throws the meter away.
- Squads walking to a building: the game ends the order where the path ends (4.3 to 4.5 m from the outline here), and `UnitBehaviour.Plan` then sets the order of the squad's stance.
  So idle = `Stationary`, `Defensive` or `Aggressive`; only testing for `Stationary` drops squads that have arrived. A squad already standing at the path's end finishes the order in
  the tick it gets it: no look at the state afterwards shows it, hook `MoveCommandExecutor.Execute`. `Transports.Follow` still has the old rule (tests only `Stationary`, every 4 ticks).
- `TryGetMaxMemberCount` counts an attached commander, `GetAliveMemberEntityIds` does not: use `GetMaxMemberCount(id, MainOnly)`.
- `determinism.sh` with the same `SEED` and orders as an old recording plays the same battle up to the first difference: the way to show a fix on the very case that failed.
- A run that ends with an exit code other than 0 has something to say even when its verdict is SAME: read which scripted orders were not carried out.
- Prices of one unit differ per building (upgraded barracks sell the starter squad for less): say which one counts.
- Seen by all: `BeaconSystem.SpawnBeacon` per other slot, `ShowOnMiniMapAction` with duration 0 (stays until `HideOnMiniMapAction`); both are saved.
  `DowScreenMessageManager.ShowScreenMessage` for the line in the middle.
- Test traps: Space Marine buildings need no builder (`CanConstructByItself`); the picture is black for some seconds after a load (`wait 700` first);
  the test order `fell` writes health directly, which a replay lacks: it always diverges there, so keep it out of determinism runs (`raze` is a command);
  `determinism.sh` with a Space Marine pack as the player: `MAP=HiveCity_Manufactorum_HiveCity_01_Skirmish_6P_01
  DONORS="SpaceMarine AdeptusMechanicus SpaceMarine"`, slot 1's building place at -132.8 184.2.

## Computer players and the avatar's own rules (steps 5 and 6)

Code `plugin/AltarAi.cs`, `plugin/Giants.cs`; test `tools/avatar_rules.sh rules|ai`. Result: `docs/avatars-plan.md` "Result of steps 5 and 6".

- A building the donor lacks is never bought by the skirmish AI even when it is an option, wanted and worth the most: `ProductionBuildingAgent.NarrowDownOptions` keeps only what
  the phase lists. Its postfix has to let the option through. `_bestOptionPosition` then still holds the LAST purchase: a log of it reads like a refused building place. Look at
  the result of `ExecuteBestPurchase` and the option's id (-1 = none) first.
- Saving for something dear: lift the agent's `UtilityValue` in a `Plan` postfix, one saver at a time (primarch before altar), and let the least army shrink while saving, or each new phase breaks it off.
- To see it in a match: `LEVELS="4 2 3" tools/avatar_rules.sh ai` (400/60 every 30 s) fields both giants without staging; more money ends the match before the pit is upgraded; `PIT=1` sets it down.
- A walker's blows are led by the Combat Director, its melee weapon stays `Idle`: "does he strike" = the weapon is not `Disabled` and `HasTargets()`, asked in a `CombatSystem.FinalizeTick`
  postfix. In the next tick's actions the targets are cleared.
- An order with a button of its own (retreat) hangs in the command grid (`UIEntityData.GridElementsNew`), not in the ability list.
- Damage to buildings: measure with `tools/avatar_rules.sh buildings` (health once a second from `track`, which takes buildings too), him alone and far from the base, and troops of his price on a
  second headquarters as the yardstick. Space Marine headquarters 15,000 health and about armour 10, production building 1500 and armour 5. One reading beside other fighting units proves nothing.
- An approved rule ("more on buildings") is checked against the numbers again after every balance change: tuning `sweep` for troops had turned it round unnoticed.
- The weapon in the WARGEAR row is a slot of its own that `"drop": ["*"]` keeps; `"loadout"` in the list takes it off.
- `CombatAreaOfEffect` with `AffiliationType.All` hurts friends too. Duration 0 damages once.
- Which side a building shows: on High Stratum the game's camera looks at 315, so there it already sees a building placed square from a corner. `"front": "camera"` for a face, `"corner"` for one that shows most from the corner between its
  front and right side, `"camera-round"` for a round one; never a `yaw` of 45 on top. Check it on a still of the game's camera (`order_*.png`), not on the film: the film camera's `HEAD` 340 stands on the other side.
  Film the building with `WHAT=altar BHEAD=140 BPITCH=30 RING="worldeaters thousandsons" tools/avatar_film.sh`, so that the owner sees its front.
- Army colours of an avatar: draw the masks on the body before the bake. `paint: mean share` under about 0.1 for the first colour means that all schemes look alike in the match, though the log says recoloured.
- A meter is read from 105 m at 45 degrees: a level that only rises hardly shows. Make the empty state look empty (a puddle on a dark floor) and let separate things start one after another (pipes, lights).
- Look at the FIRST pictures in which a half-filled building comes into view (camera elsewhere while it fills, also after loading a save), not only at a contact sheet: `Stages.Follow` asks for its state only once it is drawn,
  so it can stand empty for about 0.4 s and then jump. A sheet that goes from empty ground straight to the burning building hides this. Check `Stages.cs` for whether that is repaired before writing "fits at first sight".
- At rest nothing may stick out that a clip hides: the game can draw one frame of the rest pose when the site turns into the building. Keep such parts small and low in the model itself.
- An effect of the donor building that stays visible although its renderers are hidden (the white puff beside the altars) is drawn by ONE shared graph for the whole map, which got the place when the building appeared:
  hiding or moving it later does nothing. Take its entry off `ModelInstanceVfxController._effectConfigs` right after `InitializeStructureConfigs`, before anything starts (`DonorEffects.FilterBuilding`; buildings with
  `stages` have it since 05c0d31). The log's `donor effects: <bdg id> '<name>' type .. target ..` lines list every entry.
- The camera's heading depends on the map: 315 on High Stratum (a square building shows a corner), 0 on Labyrinth of Steel (it shows a side). Look at a building on both.
- Run `tools/film_frames.py` on a fall before showing it: one white frame is the donor wreck's light and does not show on a sheet of stills.
- A run on `mars` that hangs in `Starting`: `journalctl -k | grep -i xid` there. An `Xid` at the time of the last log line is the graphics driver, not the model: run again.
