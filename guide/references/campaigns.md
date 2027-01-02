<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/campaigns.md. Edit the source, then run tools/sync.py. -->

# Own scripted missions and campaigns

How to build a story campaign for Dawn of War IV out of own missions on the game's maps: objectives, triggers, waves, dialogs, moving
cutscenes, and an entry of its own on the campaign screen. Game build 27447005 (Patch 2), worked out 2026-12-25/26 with a three-mission
test campaign. This page is public: write what you learn here, but keep a campaign's own story, missions and test runs in its
project repo.

**How far it is proven:** everything below ran in our sandbox unless marked, won by scripted test armies. No mission has been played by hand
or on a full install yet: say so when reporting, a scripted win says nothing about difficulty.

Order of work: story draft with open questions to the owner, then ground and scripting, then films (`lighting-effects.md`, "Shooting a
mission's cutscenes"), then a scripted win of each mission and each ending, then the whole campaign in one run, then the zip. Do not offer a
zip for installing before the last two checks have passed on the same build.

## The idea

No new terrain and no Unity project. Take a shipped mission as the **canvas**: its map, starting bases and resource points stay, its
scripting, objectives, dialogs and timelines go, own ones take their place. The result is loaded under an own scenario id
(`<Biome>_<MasterScene>_<name>`) the way Custom Maps loads maps, see `scenario-data.md`. A second small plugin puts the missions in
order on the campaign screen.

The shipped missions are the scripting manual. Dump them from your own game (scenario, battlefield, battle plan, dialogs, timelines) and
look up how they do a thing. The game knows about 160 action and 45 trigger types; typical missions use 40-80 triggers and 8-20 dialogs.
A dump, and any mission built on a canvas, holds game data: do not publish it. To share a mission, share your own part and let a
plugin build the rest from the player's own files: "A release that holds nothing of the game" below.

## Where the parts of a mission live

| Part | Where |
|---|---|
| Units, triggers, groups, variables | battle plan `Data`: `InstantActions`, `Triggers`, `ScriptGroups`, `GlobalVariables` (`WaveSequences` and `Behaviours` exist, not used by us yet) |
| Objectives, win and lose rules | **not** in the plan: scenario `TeamConfigs[n].Outcomes` |
| Dialog lines | `\\config\BattlePlans\<id>\Dialog\<name>.json` |
| Cutscenes and talk (timelines) | `\\config\BattlePlans\<id>\<name>.json` |
| Texts | localization keys; hook `LocalizationTextManager.LocalizeString` and `HasKey` |

The config paths are virtual: answer `FileUtil.GetFiles`, `Exists`, `ReadAllText` and also `FileUtil.DirectoryExists(string directory)`.
The game asks the last one before it looks for dialogs and timelines, and Harmony needs exactly that parameter name.

## Examples

`KA.X` stands for `KingArt.BattleLib.BattlePlan.X, KingArt.BattleLib.Public`. Shortened to the fields that matter; copy the full shape
from a dumped mission. Every `SUID` must be unique in the mission: start far above the canvas's `NextSUID` and raise that value.

An enemy squad that spawns 15 s after the intro and attacks, and a trigger for its death:

```json
{"$type": "KA.TimelineFinishedScriptingTriggerConfig", "SUID": 1000002, "Enabled": true, "OneShot": true, "TimelineSUID": 1000013,
 "Actions": [{"$type": "KA.ActionSequenceScriptingActionConfig", "SUID": 1000069, "Enabled": true, "Steps": [{"Delay": 15, "Actions": [
   {"$type": "KA.SpawnUnitScriptingActionConfig", "SUID": 1000063, "BattleSlotId": 2, "ScriptGroupSUIDs": [1000064],
    "UnitIdentifier": "unit_ork_shootaboy_shoota_default",
    "SpawnPosition": {"$type": "KA.WorldScriptingPosition", "Position": {"X": 266.0, "Y": -145.0}}},
   {"$type": "KA.AttackMoveToScriptingActionConfig", "SUID": 1000067, "ScriptGroupSUID": 1000064,
    "Position": {"$type": "KA.WorldScriptingPosition", "Position": {"X": 352.0, "Y": -68.0}}},
   {"$type": "KA.ActivateTriggerScriptingActionConfig", "SUID": 1000068, "TriggerSUID": 1000003}]}]}]}

{"$type": "KA.EntityRemovedScriptingTriggerConfig", "SUID": 1000003, "Enabled": false, "OneShot": true,
 "Condition": {"$type": "KA.ScriptGroupEmptyScriptingConditionConfig", "SUID": 1000070, "Enabled": true,
               "ScriptGroupSUID": 1000064, "GroupMustExist": true},
 "Actions": [{"$type": "KA.ActivateOutcomeScriptingActionConfig", "SUID": 1000074, "OutcomeSUID": 1000011}]}
```

The group goes in `ScriptGroups` with the SUIDs of the spawn actions: `{"SUID": 1000064, "Identifier": "scouts", "Members": [1000063]}`.

An objective: `CustomScriptingOutcomeConfig` with `Name`, `Enabled` (false = appears later), `Visible`, `Level` (0 primary, 1 secondary),
`Result` (0 = its team wins the match, 3 = just an objective), `Trigger: 2`, a `Condition`, and optionally a `MiniMapMarker`. Its HUD text
is the key `<Name>_Title`. A convenient condition is a `Compare` of a bool global variable with true, so that any trigger can fulfil it. The
player's defeat is a win outcome of team 2.

A dialog file, and the segment of a timeline that plays one line of it:

```json
{"Identifier": "bs_hello", "DialogLines": [{"Id": "<guid>", "SpeakerKey": "speaker_marshal", "DialogKey": "dialog_<my id>_0",
                                           "Directions": "", "SpeakerPosition": 0}]}

{"DisplayName": "DialogLine0", "TimeStart": 0, "TimeDuration": 5, "IsExecuted": false,
 "Action": {"$type": "KA.PlayDialogLineScriptingActionConfig", "SUID": 1000033, "GUID": "<guid>", "DialogConfigIdentifier": "bs_hello"}}
```

A timeline is `MasterTracks` (`ScriptingEditorTimeline{Logic,Camera,Audio,Dialog,Environment}MasterTrackConfig`) > `Tracks` > `Segments`.
The dialog master track has one `...PlayTrackConfig` per speaker, with `ActorName` = the speaker key. Triggers start a timeline with
`StartTimelineScriptingActionConfig` and its SUID.

A moving camera shot is two segments on the `...CameraPositionTrackConfig`, starting together:

1. `SetCameraTransform` with `CameraTargetValues` (`Position`, `Rotation` and `Tilt` in degrees, `Zoom`): the cut to the first frame.
2. `FollowCameraPath` with two `LerpTargets` of the same shape (first and last frame), `ControlPoints` `"0"` and `"1"`, and `Duration`.

Turn the fog off for the scene (`ToggleFogOfWar` on the environment track) and give the camera back at the end
(`ResetCameraToBattleslot`). `Zoom` 0.4-1.0 and `Tilt` -10 to -22 gave good pictures.

## Rules learned the hard way

- `$type` must be the **first** key of every object, or the whole scenario is refused ("Could not create an instance of type
  Abstract...", then `Scenario Config ... was not found`).
- Timeline file names must start with `ig_` (cutscene that takes over the screen, `TimelineType` 0) or `bs_` (talk during play, 1). Others
  are skipped without a word.
- The camera stays at the map origin until something moves it: `ResetCameraToBattleslot` at second 0.
- `Delay`s in the steps of an `ActionSequence` add up.
- Create a "group is dead" trigger disabled and switch it on in the event that spawns the group.
- `GroupMustExist` wants a past member that counted as dead. A C'tan taken out by `RemoveEntities` did not count (its group read as if it
  had never had members); other units removed by the same action did. With `GroupMustExist: false` it works, but it is then also true
  before the group has spawned: arm it well after.
- Heroes (`*uniq*`): when one fell, his group's member count went to 0. Whether `GroupMustExist` then holds is untested. The shipped
  missions ask `ScriptGroupContainsDownedHero` instead, which we have not seen fire.
- The game's own groups of all units / all structures of a player are `AllUnitsScriptGroupId` / `AllStructuresScriptGroupId` of the battle
  slot. The numbers differ per map (2/3 on one, 1886/1887 on another).
- Switch the defeat condition off before a closing cutscene, or the player can lose a won mission while it plays.
- Check spawn points and move targets against the battlefield's `ConvexPolygons` (blocked ground). By eye we put several on walls. The
  compiler does it; `"nudge": 30` in the spec moves a blocked place to free ground within 30 m and lists what it moved.
- Look at every camera shot: several of ours first showed empty ground.
- Voices are Addressables keyed by the lower-case `DialogKey`. A missing clip logs an error and the line shows as text. Own
  voices and mixes are played by our plugin instead of through these keys: `cutscene-audio.md`.
- Speakers are the game's portraits: `speaker_marshal`, `speaker_magos`, `speaker_ork`, `speaker_chaplain`, `speaker_chronomancer` ...
  `speaker_voices` shows a blue waveform instead of a face. The dumped dialogs list about 70.
- A portrait brings its character's NAME along: our Vael was tagged "Astoran" and Ossian "Ezrael" until a screenshot was read closely. Answer
  the `speaker_...` text key with your own name, only while your mission runs, or the game's campaigns are renamed too
  (`"speakers"` in our spec, `plugin/Stage.cs`). Read the name tags in a test picture of every mission.

## Counters, campaign flags, long cutscenes

- Adding to an int variable: `SetOrAdjustGlobalVariable` reads the amount from `Value` (`ExplicitIntSValue`). `AdjustmentValue` is a
  leftover the game ignores: with the amount only there nothing happens and nothing is logged.
- `SetCampaignFlagScriptingActionConfig` lives in namespace `KingArt.BattleLib.Public.BattlePlan.Actions.Instant.InstantActions`, unlike its
  neighbours. One wrong `$type` anywhere refuses the scenario (`Scenario Config ... was not found`): compare every `$type` with the code
  dump before a launch.
- `GetAllGlobalVariables` lists the STARTING values; the running ones come from `TryGetGlobalVarialbe(name)` (sic). AutoPlay (branch
  `campaign`) logs them as `variables:` lines: look there before guessing why a branch was not taken.
- AutoPlay takes a cutscene over 25 s for the end of the match. `"endingGrace": 200` for missions with long films, or the run is
  reported as finished during the intro.
- An event started by `call` must not also be switched off: `on` does not fire it.

## Faction packs, falling squads, bombardment (seen running 2026-12-27)

- Pack on a mission slot: the plugin that brings the mission sets `AppDomain` data `dow4.mission.packs` (scenario id ->
  `"2:dae,4:csm"`); DoW4 Factions reads it in its `SetupBattle` prefix. The slot's `ChosenFaction` must be the
  pack's donor. Scripts keep naming donor ids; the spawn hooks turn them into the pack's.
- A slot's `ChosenFaction` does not tell what it fields: `c04m12_WaaaghNoMore` slot 4 says SpaceMarine but starts with an Ork base. List the
  `InstantActions` of a slot before planning on it, and swap or remove what belongs to another faction.
- A squad that falls: spawn the new units at `ScriptGroupScriptingPosition` (`Method` 0 = average) of the old group on the new slot, then
  `RemoveEntities` with `RemovalType` 1 (Remove; 0 is FatalDamage). `SwitchEntityBattleSlot` changes the owner and keeps the unit.
- `SpawnExplosion` ids and numbers seen in shipped missions, `CameraShake`, `FadeCamera`, `ModifyPlayableArea`, `ExecuteStratagem`:
  `BLASTS` and `actions` in `dow4-campaign/tools/build_mission.py`.

## Growing and shrinking the map during a match

- `ModifyPlayableArea` (script action, polygon of `{X, Y}`) does both. Shipped mission `c00m01_OrkHunt` declares the FULL area in the
  battlefield, shrinks it with a timed trigger at 0 s, and expands it later (`P1_Expand_Playable_Area`): copy that order, so every chunk is loaded.
- Code read: the action sends `PlayableAreaModifiedMessage`; only `NavigationSystem` subscribes (async navmesh resize, saved in savegames).
  The building placement rule asks `GetPlayableArea`. Nothing found that removes units left outside: script that.
- Seen running: `ld_m5` shrinks four times and plays to a win. Untested: expansion in our own maps, any of it in skirmish (AI, base plots,
  resource points outside the area), camera and minimap limits after a change, multiplayer.

## An entry on the campaign screen

The game's campaigns are `CampaignConfigData` assets (five shipped). A plugin can add one without touching a file:

1. Prefix `CampaignManager.RestoreLatestCampaignState`: the game's campaigns are loaded by then and none is restored yet.
2. `Instantiate` the config `campaign_tutorial`, give it an own `Identifier`, `name` and `Order`, and replace its lists (`Dialogs`, `Movies`,
   `Decisions`, `FlagConditions`, `CampaignProgressTexts`, `CampaignWidgets`, `Entries`, `CampaignEndConditions`) with new ones.
3. One `CampaignEntry` per mission: `ScenarioIdentifier`, `RegionId` (world map), `AutoStart`, `CompletionPercentage`, `UnlockConditions`.
   "The mission before is finished" is a `CampaignScenarioEntryUnlockedCondition`, despite its name; the last one also goes in
   `CampaignEndConditions`.
4. Add it to `_campaignConfigs`.
5. Answer the text keys: the identifier alone, and with `_title`, `_faction_title`, `_description`.

Order, unlocking, the result screen, Continue and autosaves are then the game's. After the last mission it rolls its own credits.

**Not tested:** a click on the entry's Start Campaign button (our test opens the screen, then calls `InitializeNewCampaign`),
difficulties other than Normal, loading a campaign autosave (files are written), and what a save does once the plugin is removed.

## Testing a mission nobody plays

- Game speed 5 and a fast start (`test-speed.md`): one mission takes 3-8 minutes from launch to result. Cutscenes at normal speed.
- A trigger that ends the mission proves only the plumbing. Add a scripted army that has to fulfil the real objectives.
- A win does not prove a story branch. Run once per choice or ending with the flags set (`FLAGS=gift1,gift2 tools/boxtest.sh ...`) and read in
  the `variables:` lines and `film.log` which branch played: a counter that never counted still gave a win, with the wrong film.
- When a script feature silently does nothing, build a ten-event test mission for that feature alone and compare the action field by field
  with one from a shipped mission. One short run separates condition, timing and encoding.
- Balance: three ordinary squads a minute as a stand-in for a modest player, and one run with nobody defending. The skirmish AI on the
  player's side is no use: it builds Datasmiths and little else.
- A mission that does not end: log the member count of every script group (`Battle.BattlePlanSystem.GetAllScriptGroups()`) before touching
  the script. We changed an end condition several times while the boss was simply winning.
- A test copy without all biomes hangs at 100 % on the way back to the main menu: the Army Painter preload
  (`ArmyPainterSceneManager.PreloadArmyPainterScene`) wants a scene from another biome. Skip it there.

## A release that holds nothing of the game (seen running 2026-12-27)

`tools/release.sh campaigns/<name>.json <version>` in dow4-campaign writes `dist/<Name>-<version>.zip` and refuses any file of a kind or place
it does not know. `tools/package.sh` stays the full zip for the owner's machines. What replaces what:

| Full version | Release |
|---|---|
| compiled mission (a game mission with edits) | `patch.json`, only our changes; CustomMaps (`MissionPatch.cs`) applies them to the player's own copy at startup |
| converted models in films | the game's own figures, table `film/assets/standins.json`, code `film/Stand.cs` |
| sound mix with game recordings and music | `tools/film_sound.py --own`: our voices and generated effects, `keepMusic` leaves the game's music on |
| faction packs with models, cards, audio | their tracked `pack/*.json` only: they look like the donor faction |

- A patch names list entries by position, so it is only applied when the canvas has the fingerprint it was made for; after a game update the
  mission is missing until there is a new zip. `tools/clean_mission.sh` makes a patch and compares the result with the full mission offline.
- Search the patches for nodes that also occur in the dump before calling a zip clean. Only empty timeline scaffolding may match.
- `CLEAN=1` in front of `boxtest.sh`, `boxcampaign.sh`, `filmsweep.sh` and `filmlook.sh` tests the release's parts, `ZIP=<file>` in front of
  `boxcampaign.sh` installs the zip itself. Without CLEAN `filmlook.sh` silently puts the full models back.

The game's own figures in a film:

- `PuppetFactory.Instance.GetPuppet(descriptor, -1, slot)`, then `WithAnimator(true, true, false, false, false)`, then `UpdateLOD` until it returns
  true (before that nothing is drawn), then `Animator.PlayLooping(clip, ...)`. `IModelFactory.Preload` crashes the game when called from a plugin.
- Infantry are `ModelData` (`spm_bladeguardsgt_boltpistol`). Heroes are `VehicleData`, most with the prefix `vehicle_`
  (`vehicle_spm_chflibruniq_base`), and have no animation set: load the idle by its Addressables key, which is the path without the package:
  `spm_chflibruniq/spm_chflibruniq_base/motion/default_idle.anim`.
- Look at a model before casting it: the game's Chaplain rides a motorbike, which close-ups hid until he was laid on an altar.
- `_ColorTint` on `DoW/Models` darkens nothing, neither in the material nor in the property block. A whole other material does work.
- Bodies are pooled: put materials, scale, rotation and animator back before `ReturnInstance`, or a unit in the next battle is a statue.
  When a mission is left, the game may have destroyed the body with the map already: check for that first, there is nothing to return then.

Before a campaign zip goes public:

1. Run the whole campaign with the zip's plugins, films and sound (`ZIP=<zip> ... boxcampaign.sh <campaign> <run> win`), and once with
   `none`, which also takes the zip's own missions. `win` uses test copies that end by themselves: say so in the notes. Look for
   exceptions in `film.log`; a won campaign can still have them.
2. Every bundled library brings its licence text (NVorbis is MIT: `docs/licenses/`).
3. After repackaging, compare the zip file by file with the tested one: only text files may differ. `release.sh` packs whatever is in the
   `build/` folders, and other sessions rebuild the factions plugin.
4. Read the repo README for sentences the release makes untrue, publish as a pre-release, download it again and compare the hash.

## Persistent rosters: the game's Crusade layer (code read only, nothing run)

Before building an own strategic map, roster or experience system, look at `Dow4.Crusades.Code` (diffable-cs dump,
`Assets/Code/Crusades/`). Field names there:

- `StrikeForce`: `_unitSlots`, `_skillTrees`, `ExperiencePoints`, `Level`, action points, `HeroIdentifier`, `_unlockedUnitUpgrades`.
- `StrikeForceUnit`: `_unitIdentifier`, `Level`, `CurrentXp`, `HitPoints`, `RecoveryCountdown`, `_upgradeSlots`. No own name per unit.
- `CrusadesArea`: neighbours, `OwnerId`, `MissionId`, `Biomes`, battle outcomes, income. `CrusadesPlayerConfig`: `Faction` (the closed enum),
  `HeroIdentifier`, `StrikeForces`. Also quests, rewards, auto-battle, rival "hate".
- `CrusadesManager.Override(BattlePlanConfig, BattleSetup)` prepares the battle; saves are `CrusadeWorldMapSave` / `CrusadeBattleSave`.
- Scenarios carrying the `Crusade` type in `scenarios.tsv` are all 2-player maps. Untested: a custom config, a pack faction, an own map.

Script actions for carried-over units: `SpawnUnit` has `VeterancyLevel` (we only ever sent 0) and `ModelCount` (1 works, -1 = full squad);
shipped missions also use `GrantUpgrade`, `SetScriptGroupHealthPercent`, `SetEntityMaxHealth` and the trigger `CrateCollected`.
The hive worlds with content are Slums, Manufactorum and HighStratum; `TheMadmansLabyrinth` is an empty stub.

## Small fights with single fighters (dow4-necromunda, seen running 2026-12-27)

- `SpawnUnit` with `ModelCount` 1 works for guardsmen, veterans and the commander: ten a side fight and die one by one, 3 clean runs.
- One unit per fighter: in the `Game.SetupBattle` prefix copy the unit, its models and its weapons under an own id per fighter, then put
  those ids in the plan's `SpawnUnit` actions. Name = the text key ending in `_name` that holds the id (not yet seen on screen).
- Raise health through that copy (`_maxHealth` and `OVERRIDE_KEY_Health`), not with `SetEntityMaxHealth`: 400 there changed nothing. Set hit
  points per fighter type, not one multiplier: a guardsman has 45, veteran and commander 700, so x4 leaves three men deciding the fight.
- Weapon damage needs own weapon copies, else every fighter with that gun changes. Skip guns that belong to a pair.
- Who fell: `StatisticSystem.OnEntityRemoved` postfix; `Identifier` reads `Some(md_<id>)`, so search for the id inside it. It names the
  attacker's slot only, not the fighter who made the kill.
- Write the result when `NavigateToResult` fires. Give it a turn number: applying one result twice is otherwise only refused by luck.
- The slot `Color` only tints ground rings and markers; Imperial Guard bodies stay tan. To colour uniforms, recolour `_BaseColorMap` on copies
  of the materials and look at every body again a few times a second: the game swaps meshes with the camera distance, so painting once
  at spawn colours a version nobody sees while the log says it worked. Judge it from a close crop of a screenshot.
- The sandbox keeps the last faction test's plugin AND its `[Test]` keys (`SpawnUnits`, `EnemyUnits`, `LobbySlots`). They spawn into any
  mission run without a `stage.json`; one such run died with an index error in `RunAndGunSystem.GetGroupPath` (link not proven). Set both
  aside first, as `dow4-necromunda/tools/gangtest.sh` does, and count units in `spawns.tsv` that are not yours.
- Point `CameraStartPosition` of slot 1 at the action, or the pictures show the canvas's old headquarters.
- Keep the campaign rules out of the game (`test-speed.md`, "Without graphics") and compile the same source file into the plugin, so screen,
  simulation and command line cannot disagree. Run a few hundred campaigns before building screens: winning that pays money AND leaves the
  stronger crew let one side take everything in 96-99 % of them.

- Weapon squads are registered as `unit_imp_guardsman_<gun>-max` / `-mild`, not under the plain name the catalog strings show. The squad mixes
  three kinds of model: keep only the one named after the gun, or a one-man unit may come out as a rifleman.
- `EntityRemovedMessage.AttackerWeaponIdentifierOnDeath` names the weapon: with an own weapon copy per fighter it tells who made the kill.
- A grenade launcher has damage 0; the numbers are on `WeaponSharedData.Projectile`. Copy and scale that before the weapon's `Register`.
- The launcher man's body can be replaced mid-fight (`RemovalType` Replace) by the stock model, which drops the copy's name: match its death by
  `TopEntityId`. What triggers it, and whether the health is lost, is not known.
- `clearSlots` leaves the canvas's `BattleSlotBaseBlueprints`: 14 armed Ork banners shot at the crew. Empty that list and count `bdg_` in `spawns.tsv`.
- One mission serves any roster: at `SetupBattle` give the spawn actions today's fighter ids and take out the spare ones. The plan object is
  reused by the next fight, so put the spare ones back at their old index first.
- Start a fight from an own menu screen with the debug command `Start_Scenario`; leave the result screen with `_returnToMenuButton`. Seen twice in a row.

### Pausing with orders

- Do not use the game's own pause (`ITimeScaleManager.Pause(PauseFeature)`) for this: while it lasts `Game.Select` answers -1 and nothing
  enters the command queue. Set `Time.timeScale = 0` without telling the game, and set it again when the in-game menu closes. Seen: nobody
  moves, all commands wait and all are taken on resume.
- Seen: units obey `Game.Move` given during such a pause once time runs. A scripted `AttackMoveTo` on their group overrides every order again and
  again, so give the player's group none. Test move targets against blocked ground.
- To see how far an order got, read the game's own books, no hooks: `Battle.BattleParticipantSystem.TryGetOperatorForSelection(id, out op)`
  gives `op.Selection.LastProcessedRequestId` and `MainSelection`; `LocalCommandHandler._commandBuffer._commands.Count` is what still waits.
  A build with trace hooks on two command executors died silently while loading, without them it loaded (likely cause, not proven).
- `SpatialService.TryGetPosition2D` gives world x,z; commands take map x,y: turn the sign of y before comparing.
- Services throw "SystemActors are not ready yet" for a moment after setup: ask again later instead of switching the feature off.

### Own screens in the menu (seen running)

- An own `ScreenSpaceOverlay` canvas (`Image`, `TextMeshProUGUI`, `CanvasScaler` at 1920 x 1080, `GraphicRaycaster` so the menu below gets no
  clicks) needs no asset and no injected class. Buttons = own rectangles checked against the mouse in the per-frame tick.
- Open it only when the state is `IIS` or `MainMenu`, `IApplicationStateHandler.CurrentState` is `MainMenu` and
  `IApplicationSequenceService.IsDone`: logos and loading also count as menu states, and an earlier test photographed those.
- Test without a battle: AutoPlay request with `"scenario":"","mode":""`, a file of button names the plugin presses, a screenshot after each
  (`dow4-necromunda/tools/screentest.sh`, about 70 s). Compare the pictures' checksums: equal files mean the screen was not there. Then read
  the saved file. Presses from code do not prove mouse clicks: say so.

## Prior art

Nexus 46 Artificial Conquest (Dark Crusade-style conquest map, generated skirmishes) and 83 (its co-op fix). A keyword search of the
114 mods on 2026-12-25 found no hand-written story campaign: check again before publishing.

## Our tools

| Where | What |
|---|---|
| `~/workspace/dow4-campaign` (public `narfman0/dow4-campaign`) | mission specs, `tools/build_mission.py` (compiler; spec format in its docstring), `plugin/` (campaign screen), `tools/package.sh` |
| `~/workspace/dow4-mods-campaign` (worktree, branch `campaign` of dow4-mods, pushed to `main` of `dow4-custom-maps`; the checkout `dow4-mods` needs a `git pull` afterwards, not while its scripts run) | CustomMaps (a pack's own `texts`, dialog folders), AutoPlay (`"campaign"`, `groups:` log lines), ScenarioDump (campaign plans, dialogs, timelines) |
| `~/workspace/dow4-necromunda` (public `narfman0/dow4-necromunda`) | gang campaign: `core/` rules, `plugin/`, `tools/gangtest.sh <fight> <run>` (`CAMPAIGN=<file>` links fights, `ROSTER=`, `PAUSETEST=1`), `tools/screentest.sh`, plan in `docs/plan.md` |
| `dow4-mods/dumps/build-27447005/` | the dump: all 233 battle plans, `dialogs/<plan>/`, `timelines/<plan>/` |

- Always test in fast mode (the owner's wish): `tools/boxtest.sh <spec> <run> play|win|lose|scenes|ai|none [seconds] [shot interval]`; only
  `scenes` runs at `SPEED=1`. `tools/boxcampaign.sh campaigns/<name>.json <run> win` runs a whole campaign.
- The sandbox is shared and a wait can take an hour or more: several runs go in one `tools/batch.sh "boxtest.sh ..." "..."`, most important run
  first. `box_wait.sh` is a race, not a queue: whoever looks first when it frees up gets it. So never have two own batches waiting at once,
  the second can overtake the first for hours; start the next one behind it (`while kill -0 <pid>; do sleep 5; done; exec tools/batch.sh ...`).
- The run scripts put the sandbox's plugins back afterwards; other sessions rely on that.
- A waiting run compiles its mission only when it starts, so fixes committed meanwhile are in it. Missions with long films or a busy machine
  need `MAX=1700` (real seconds) in front of `boxtest.sh`; the default 900 cuts them off before the ending.
- On `ryza` only DesertWasteland and HiveCity maps exist: pick canvases there. `dow4-mods/tools/draw_map.py <id> out.png` shows the ground.
- A fresh worktree of dow4-campaign has no `build/`: run `tools/build.sh` before queueing a test, or the run waits its turn in the sandbox
  and then dies on the missing `DoW4Campaign.dll`.
- Work in a dow4-mods worktree: `boxrun.sh` installs AutoPlay from its own checkout, so a changed main build lands in other sessions' runs.
- Never edit a script in place while it runs (bash reads on from the old offset): write a new file and `mv` it.
- A `pgrep -f` busy check matches your own shell when the command line holds the pattern: anchor it (`^bash [^ ]*tools/boxrun\.sh`).
- "never started" right after a launch: read Steam's `console_log.txt`. Steam's launch option on `ryza` must name an existing
  `steam-wrap.sh` (now `~/workspace/dow4-mods/tools/steam-wrap.sh`).
