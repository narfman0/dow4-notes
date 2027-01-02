<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/lighting-effects.md. Edit the source, then run tools/sync.py. -->

# Own lights, camera and effects at runtime (proved in the sandbox)

Working code: `~/workspace/dow4-summoning/demo` (README there). Read `lighting.md` first for presets and the sun.

## What works

- **Preset swap in a running battle**: static `LightingScenarioHandler.LoadLighting(SceneLighting)`. Find the new sun afterwards: the active
  directional light whose name ends in the preset (`..._Sun_Dusk`); it can take a tick or two to appear, so retry until found.
- **Moving sun**: set `transform.rotation`, `intensity`, `colorTemperature` on that light every frame. Clear `cookie` (cloud shadows).
- **Own camera**: `Camera` + `HDAdditionalCameraData` into a RenderTexture, own global `Volume` on layer 29, priority 5000, volume mask
  1 | 1<<29. Switch each wanted effect on in the custom frame settings. The game camera gets `fullscreenPassthrough` meanwhile.
- Works on the shipped pipeline asset: volumetric fog, `LocalVolumetricFog`, bloom, `LensFlareComponentSRP` with own `LensFlareDataSRP`,
  `ScreenSpaceLensFlare`, SSR, contact shadows, shadowed point and spot lights, ACES, motion blur.
- **Glow material**: copy `Flash_LensFlare_Base_Mat` (HDR, additive; texture `Texture2D_8FEEBB68`, `_Color`, `_Emission_Intensity`).
  Intensity 0 is not dark: scale `_Color` too. Flames: copy `Fire_Torch_EAMV`, drive `_AnimationFrame`.
- Donor materials exist only once a battle is loaded. Wait for terrain under the site and an active directional light before building.

## Shooting a mission's cutscenes: the order that works

The owner wants long, deep cutscenes with elaborate lighting and structures. The game's own timeline keeps the lines, subtitles and
skipping; our film engine (`dow4-campaign/film/`, hosted by its plugin, reloads its DLL in a running game) follows the timeline's clock.
Words for writing films (`say`, `shot`, `face`, `over`, `key`): `dow4-campaign/story/stage.py`; full guide: `docs/last-dawn.md` there.

1. **Pick the ground first.** Map scenery is not made of ordinary scene objects and cannot be hidden, so a set needs open, level ground
   (`MapGeo.clearance`, then measured heights) or goes 60 m below the map. Look at the place once from above before placing cameras.
2. **Write shots against the spoken lines**, so that a changed line moves its shots with it.
3. **Draft without the game**: `tools/filmdraft.sh <spec> <film> <columns> <second>...` renders the same buildings, figures, lights and cameras
   in Blender. It settles composition and blocking while the sandbox is busy. It lacks map, haze and exposure: never judge brightness by it.
   It must use the blender.org build of the campaign-shots project, not the system package.
4. **Tune live**: `tools/boxlive.sh <spec> <run>` keeps the game open on the sets, `tools/filmlook.sh <spec> <film> <columns> <second>...` rebuilds,
   reloads and photographs in seconds. `quit` ends it.
5. **Sweep every shot**: `tools/filmsweep.sh <spec> <run> "0.45 1.2 2.0"` takes the middle of each shot at several exposures, unattended, in
   32:9 at high quality. Choose the exposure per shot from the sheet, change the story file, then sweep again with one step to confirm.
6. **Look at doubtful frames at full size.** On a contact sheet a blocked face reads as a dark figure.

Rules for the shots:

- Check start, middle and end of each close-up: idle clips swing weapons, and a hammer that clears the face in one frame covers it in the
  next. Film a figure from the side away from the weapon, and record that side beside the helper so the next shot does not repeat it.
- Power armour is 1.7 m wide and some figures wear big collars: an over-the-shoulder camera needs about 2.5 m back and 1.8 m to the side.
- Turn off the fog-of-war and unit-outline passes before tuning any light (`lighting.md`), or all exposures have to be redone.
- Underground sets need the reflection multiplier near 0.15, or dark stone mirrors a sky that is not there.
- Judge brightness at high quality only. Low quality drops the volumetric haze, so figures stand on black; it needs its own check for
  legibility, not its own exposure.
- Recolour a figure by repainting the grey parts of its texture. A material tint colours gold, cloth and badges too.

## What each effect is worth (one switched off at a time, 1080p)

- Volumetric fog carries the look (34-98% of pixels change). Lamp brightness must be tuned with it on: near lamps white out fast.
- Sun shadows matter through the fog: they cut it into god rays (20-37% of pixels in daylight). Lamp shadows are subtle.
- Bloom and flares are small, broad changes. SSR shows only on smooth stone at a grazing angle (2% of pixels at best).
- In a before/after reel switch fog on BEFORE shadows, or the shadow step looks like nothing.

## Pitfalls

- `Resources.UnloadUnusedAssets` deletes any runtime texture without `HideFlags.DontUnloadUnusedAsset`, also ones made right after it.
- Read frames with `GetWritableImageData(0)`, not `GetRawTextureData()`: the latter makes 6 MB of garbage per 1080p frame.
  The game was killed for lack of memory on the 32 GB `ryza` box during a long recording: film in segments that meet on camera cuts.
- Record with `Time.captureDeltaTime` and count frames; adding up float seconds gives one frame too many.
- `boxrun.sh` in dow4-mods main stops waiting after 15 minutes while the game runs on, and copies half-written logs that look like a crash.
  The one in `dow4-mods-campaign` waits as long as `maxSeconds` allows and prints `STILL RUNNING` otherwise. Before calling a run crashed,
  check whether the game process is still alive.
- AutoPlay reads only `cmd/*.txt`: a `quit` file without .txt is ignored.
- A character against a bright gate needs a dimmer gate and its own key light, and nobody between it and the lens.
