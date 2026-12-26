<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/campaigns.md. Edit the source, then run tools/sync.py. -->

# Own scripted missions and campaigns

How to build a story campaign for Dawn of War IV out of own missions on the game's maps: objectives, triggers, waves, dialogs, moving
cutscenes, and an entry of its own on the campaign screen. Game build 27447005 (Patch 2), worked out 2026-12-25/26 with a three-mission
test campaign. This page is public: write what you learn here, but keep a campaign's own story, missions and test runs in its
project repo.

**How far it is proven:** everything below ran in our sandbox unless marked. No mission has been played by hand or on a full install yet.

## The idea

No new terrain and no Unity project. Take a shipped mission as the **canvas**: its map, starting bases and resource points stay, its
scripting, objectives, dialogs and timelines go, own ones take their place. The result is loaded under an own scenario id
(`<Biome>_<MasterScene>_<name>`) the way Custom Maps loads maps, see `scenario-data.md`. A second small plugin puts the missions in
order on the campaign screen.

The shipped missions are the scripting manual. Dump them from your own game (scenario, battlefield, battle plan, dialogs, timelines) and
look up how they do a thing. The game knows about 160 action and 45 trigger types; typical missions use 40-80 triggers and 8-20 dialogs.
A dump, and any mission built on a canvas, holds game data: do not publish it. To share a mission, share your own part and let a
plugin build the rest from the player's own files, as the map recipes do (not done for missions yet).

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
- Check spawn points and move targets against the battlefield's `ConvexPolygons` (blocked ground). By eye we put several on walls.
- Look at every camera shot: several of ours first showed empty ground.
- Voices are Addressables keyed by the lower-case `DialogKey`. A missing clip logs an error and the line shows as text. Own clips: not
  tried.
- Speakers are the game's portraits: `speaker_marshal`, `speaker_magos`, `speaker_ork`, `speaker_chaplain`, `speaker_chronomancer` ...
  `speaker_voices` shows a blue waveform instead of a face. The dumped dialogs list about 70.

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
- Balance: three ordinary squads a minute as a stand-in for a modest player, and one run with nobody defending. The skirmish AI on the
  player's side is no use: it builds Datasmiths and little else.
- A mission that does not end: log the member count of every script group (`Battle.BattlePlanSystem.GetAllScriptGroups()`) before touching
  the script. We changed an end condition several times while the boss was simply winning.
- A test copy without all biomes hangs at 100 % on the way back to the main menu: the Army Painter preload
  (`ArmyPainterSceneManager.PreloadArmyPainterScene`) wants a scene from another biome. Skip it there.

## Prior art

Nexus 46 Artificial Conquest (Dark Crusade-style conquest map, generated skirmishes) and 83 (its co-op fix). A keyword search of the
114 mods on 2026-12-25 found no hand-written story campaign: check again before publishing.

## Our tools

| Where | What |
|---|---|
| `~/workspace/dow4-campaign` (local git, no remote) | mission specs, `tools/build_mission.py` (compiler; spec format in its docstring), `plugin/` (campaign screen), `tools/package.sh` |
| `~/workspace/dow4-mods-campaign` (worktree, branch `campaign` of dow4-mods, not merged or pushed) | CustomMaps (a pack's own `texts`, dialog folders), AutoPlay (`"campaign"`, `groups:` log lines), ScenarioDump (campaign plans, dialogs, timelines) |
| `dow4-mods/dumps/build-27447005/` | the dump: all 233 battle plans, `dialogs/<plan>/`, `timelines/<plan>/` |

- Always test in fast mode (the owner's wish): `tools/boxtest.sh <spec> <run> play|win|lose|scenes|ai|none [seconds] [shot interval]`; only
  `scenes` runs at `SPEED=1`. `tools/boxcampaign.sh campaigns/<name>.json <run> win` runs a whole campaign.
- The sandbox is shared and a wait can take an hour: several runs go in one `tools/batch.sh "boxtest.sh ..." "..."`. The scripts queue through
  dow4-factions `tools/box_wait.sh` and put the sandbox's plugins back afterwards.
- On `ai` only DesertWasteland and HiveCity maps exist: pick canvases there. `dow4-mods/tools/draw_map.py <id> out.png` shows the ground.
- Work in a dow4-mods worktree: `boxrun.sh` installs AutoPlay from its own checkout, so a changed main build lands in other sessions' runs.
- Never edit a script in place while it runs (bash reads on from the old offset): write a new file and `mv` it.
- A `pgrep -f` busy check matches your own shell when the command line holds the pattern: anchor it (`^bash [^ ]*tools/boxrun\.sh`).
- "never started" right after a launch: read Steam's `console_log.txt`. Steam's launch option on `ai` must name an existing
  `steam-wrap.sh` (now `~/workspace/dow4-mods/tools/steam-wrap.sh`).
