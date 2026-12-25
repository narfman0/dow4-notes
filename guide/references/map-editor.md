<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/map-editor.md. Edit the source, then run tools/sync.py. -->

# The in-game Scripting Editor and our map editor plugin

Read before opening the developers' editor in a battle or changing `~/workspace/dow4-map-editor`.

## The developers' Scripting Editor

ImGui; `KingArt.ScriptingEditor`, ~750 classes, native cimgui/cimnodes/cimguizmo and its style/icon
assets all shipped. Alive in the retail build: `UIManager.Init` creates it on object `---UI---`.

- In a running battle `ScriptingEditor.Instance.Open(ScriptingEditorTarget.Default)` opens it (verified by
  screenshot: menus BattlePlan/View/Documentation/Wizards/Tools/Modes; Hierarchy with Battlefield, Players,
  Units/Structures, Game Modes, Outcomes, Events, Scripted Behaviours, AI, Base Blueprints, Base Templates;
  Inspector; log). AutoPlay request `"editor": 30` does this and saves `shots/editor_*.png`.
- Code present but untested by hand: `BattlefieldZoneEditorMode` (pick a variant per zone),
  `BaseTemplateEditorMode` (plots), `BaseBlueprintEditorMode`, playable-area widgets,
  `ScriptingEditor.GenerateMinimap` (`MiniMapBaker`), `BattleEditor.UpdateBattlefieldConfig/
  UpdateNavigationMesh`, undo/redo, save system.
- Never open it without the plugin's guards: `Open` itself (not quit) strips deprecated whitelist entries
  from the live configs and calls `SaveChanges` twice (`Wrote battle plan config to
  \\config\BattlePlans\<id>.json`, same for the scenario). Under Proton nothing reached disk (config.dat
  untouched), but it leaves `imgui.ini` beside the exe.
- From the ISIL: every editor save goes through `FileUtil.WriteAllText` on `\\config\...` paths (only
  `GenerateMinimap` bypasses it: `File.WriteAllBytes` to `<dataPath>/ScenarioImages/<id>.png`); opening
  disposes the battle; the game's own input handler `ToggleScriptingEditor(true, false)` opens only when
  `Game.State == LocalPlaying` and on close shows a Save Changes modal if unsaved; `Close` reloads from files
  without cache (`LoadScenarioConfig(id, true, false)`, `LoadBattlefieldConfigAtPath`,
  `LoadBattlePlanConfig`) and restarts the match; scenario/battlefield/plan all load as `.json` via
  `ReadAllText`.

## Our plugin (`DoW4MapEditor.dll`, id `narfman0.dow4.mapeditor`)

Own mod and repo: `~/workspace/dow4-map-editor`, public `narfman0/dow4-map-editor` (main, push direct; `ref`
is a symlink to `../dow4-mods/ref`; `tools/build.sh`, `tools/editorcheck` tests the logic outside the game,
`DLL=<tested dll> tools/package.sh`). v0.1.0 is a GitHub pre-release (DLL sha256 `c8ba4239...`, the one tested
on 9900x). The custom-maps repo keeps `tools/editor_import.py` and AutoPlay's editor test; `autorun.sh
WITH_EDITOR=1` takes the DLL from the sibling checkout (`DOW4_MAPEDITOR_DLL` overrides). Nexus upload forms sit
behind Cloudflare's bot check: hand the user the zip and page text instead.

- Ctrl+Shift+E (config `Hotkey`) calls the game's toggle. Not F9: that is the game's quick load (F5 quick
  save) and the game acts on the key too, which loaded the user's campaign save under the editor. Delete
  `BepInEx/config/narfman0.dow4.mapeditor.cfg` when the default changes (BepInEx keeps the old value).
- A prefix on `ScriptingEditor.Open` arms guards (prefixes on FileUtil
  WriteAllText/WriteAllBytes/WriteAllLines/Delete/CreateDirectory + GenerateMinimap) and refuses to open if
  any hook is missing. Writes are kept in `BepInEx/mapeditor/sessions/<stamp>/{opened,saved}/config/...`
  (opened = automatic writes at open, saved = later saves; plus a battlefield snapshot) and served back on
  reads for that run. Own log `BepInEx/mapeditor/mapeditor.log`.
- `tools/editor_import.py <id> --name X [--host 9900x]` makes `packs/<new id>/` from a session.
- Test: `WITH_EDITOR=1 DOW4_HOST=9900x EXTRA='{"editor": 30, "editorSave": true, "editorClose": true}'
  tools/autorun.sh <id> 150 diag/runNN 0` (or a `tools/batchrun.sh` `editor:` step).
- Verified in the game (vanilla Frost Complex): all hooks install; open writes plan + scenario; `SaveAll`
  writes plan, scenario, battlefield and `BattlePlans/<id>/<id>_preferences.json` (identical to opened/ when
  nothing was edited; vs the dump only `Data.NextSUID` differs); the toggle closes it, the files are read back
  from the kept copies, `-- Editor Disposed --` then `-- Local Game Started --` (UI state `ScriptingEditor` ->
  `InGame`); only `imgui.ini` is left in the game folder; `editor_import.py` works on that session.
- On a CustomMaps id (Cold Haven 8P): `ServiceGame.SetupEditor` loads through `IConfigService.TryGet*(id, out,
  useCache: false)`, i.e. from files, so the plugin makes the missing files from
  `BattleSerializationUtil.Load*` (which CustomMaps answers) and puts Priority.First prefixes on those three
  loaders so a saved edit wins over CustomMaps' copy (verified with AutoPlay `"editorEdit"`). Open and save
  work; the toggle then returns false because `ValidateConfigs` fails (`Color value is not valid ... Color
  Palette` for recipe colours, `Blueprint value [bp_...] is not a valid Identifier`) and shows an Errors modal:
  not fixed.
- The user opened the editor by hand and says it responds; mouse/keyboard inside it needs him, and a hand edit
  saved and played is untested.
