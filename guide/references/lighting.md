<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/lighting.md. Edit the source, then run tools/sync.py. -->

# Lighting: time-of-day presets, sun angle, local lights

Read from the Patch 2 code (interop + Cpp2IL ISIL) and the build-27447005 dump. The live preset swap, sun control and all effects under
"Own lights, camera and effects" ran in the sandbox (`~/workspace/dow4-summoning`, a filmed demo); the rest is from reading.

## How it works

- HDRP. One preset prefab per time of day and master world: `KingArt.Lights.Public.SceneLighting` = Dawn 0, Morning 1, Noon 2,
  Afternoon 3, Dusk 4, Night 5. The prefab holds the sun, a sky volume (`volume_sky`: `HDRISky` or physically based sky, clouds) and a
  `LightingScenarioEnvironment` (volume profile, static sky, bounces).
- Indirect light is baked per preset: `LightingScenarioHandler.RuntimeLoadLighting` destroys the old preset object, instantiates the new
  one, sets the sky, then `ProbeReferenceVolume.SetActiveBakingSet` + `ProbeVolumeBakingSet.SetActiveScenario(<enum name>)`. So a new
  preset of our own has no baked bounce light; recolouring an existing one keeps the old bake.
- Local lights and effects follow the preset: `DowLight.timeOfDaySettings` (colour, intensity offset per time), `SpawnLightAuthoring` /
  `SpawnEnvironmentVFXAuthoring` (`isOn` per time), `LightingScenarioActionsController` (tags Light, Snow, NoLight, AlwaysOn per time).
- Sun direction is separate: `LightRotation` turns the sun and the sky volume. Its `Update` applies the static nullable `ToSetRotation`
  when it holds a value, then clears it.
- Rain look = `WetnessVolumeComponent` (volume) + wetness passes; atmosphere sound picks by preset (`AtmoEnvironmentMap`).
- Only config and presentation code refers to `SceneLighting`: no sign that night changes sight or combat.

## Where a mission sets it

- `battlefield.json`: `SceneLightingAsInt` (0-5), `AvailableLighting` (names), `MiniMapLightingAsInt`.
- `scenario.json`: `LightRotation` in degrees (-1 occurs in test scenes; meaning not checked).
- `ILoadingManager.StartSingleplayerScenario(..., lightingOverride)` wins over both files.
- The 80 shipped campaign missions use Afternoon 51, Night 17, Dusk 12; most maps list all six as available. Morning has a
  sun of its own on `HiveCity_Slums` and `DesertWasteland_DesertIndustries`; a world without a preset borrows another's (Dusk on Slums loads
  `Highlands_SwampLands_Sun_Dusk`). Dawn and Noon are not checked.

## Changing it during a battle

- No scripting action or timeline track for lighting exists (all action types listed from KingArt.BattleLib.Public).
- The game does swap it live in photo mode: `PhotomodeManager.ApplyChosenLighting` (through `ILoadingManager`) and `ApplyLightRotation`.
  Same entry points for a plugin, all static: `LightingScenarioHandler.LoadLighting(SceneLighting)` (hard cut: hide it behind
  `FadeCamera` or a cutscene), `LightRotation.ApplyRotation(degrees)` every frame (smooth sun movement), `LightRotation.Rotation`.
- From a mission script: `dow4-campaign/plugin/Stage.cs` polls the mission's bool global variables and plays a "cue" (preset, sun) when
  one is set. Another plugin joins in by adding an `Action<string, bool>` (cue name; true = catching up after a load) to the list in
  `AppDomain.CurrentDomain.GetData("dow4.cue.listeners")`. Seen running 2026-12-27.
- Fog of war is a full-screen pass (`CustomPassVolume` `FogOfWarVolume`, before post) that darkens unexplored ground by about 1.7 stops, own
  sets and lamps included; `Outline...Volume` passes draw units behind walls as flat dark or red shapes. Disable their `customPasses` during a
  film and restore them after. Tuning light with the fog on gives numbers that are far too bright once the place is explored.
- Morning is dim on `HiveCity_Slums`: exposure compensation +0.6 reads as morning.
- The owner plays in 32:9 (7680x2160): `fov` is vertical, so check every shot at `2560x720` as well as 16:9.
