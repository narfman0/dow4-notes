<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Native faction route (probed Patch 2)

The standalone Tyranid plugin is DROPPED (the user does not want to maintain two): Tyranids are the pack `tyr` of
dow4-factions, built, tested and packaged there. Where notes here name dow4-tyranids `plugin/`, `data/` or its test
scripts, that code is at tag `v0.2.0`. An old `plugins/DoW4Tyranids` clashes with the pack. Cleaning old plugins off his machine: with no game running, move the plugin
folders and their `BepInEx/config/*.cfg` to a dated folder in his home (undoable), then tell him what is left.
A wrapper that calls `autorun.sh` directly
must wake the screen first (the `kde-inhibit` + `kscreen-doctor --dpms on` line in `testrun.sh`), or
Steam sits at `ShowInterstitials` and the run ends with "game never started".

Read `~/workspace/dow4-factions/docs/native-faction.md` first (findings, ModKit's hook map); the order
of work is in `~/workspace/dow4-tyranids/notes/roadmap.md` (Direction). Probe plugin: `spikes/native` in
dow4-factions; `spikes/native/run.sh <out dir> <secs> key=value...` installs
it, runs Labyrinth, fetches `spike.log`, removes only itself (never use `testrun.sh` for probes: it deletes
the user's installed Tyranids plugin).

- No recompile: GameAssembly is native. Own code goes in by class injection: `ClassInjector.
  RegisterTypeInIl2Cpp<T>()`, T deriving from a game class with `(IntPtr)` ctor plus a ctor calling
  `base(ClassInjector.DerivedConstructorPointer<T>())` + `DerivedConstructorBody(this)`; C# `override`s
  become the vtable. Verified: own `AbstractFactionResourceBroker` subclass returned from a
  `ResourceSystem.CreateFactionBroker` postfix gets `Plan`/`HandleMessages`/`FinalizeTick` every tick
  (16/s, on the `SimulationThreadRunner` thread, not the main thread). Save/load of it untested.
- A `ResourceType` value above 7 stores fine but the simulation then stops silently (no log line): keep
  faction resources in an existing slot (Waaagh 3, Dominion 5, CommandPoints 6) with an own broker.
- ECS components must be unmanaged structs: `World.AddComponentType` refuses an injected class even after
  `TypeIdAssigner.Register` accepts it (717 stock ids). Faction tags must be shipped `Tag.*` structs.
- ModKit 0.5.0 keeps faction values >= 6 through single-player battles (donor for lookups; flag
  `1 << (value+1)`); its hook list is in the notes. It gives such factions `DefaultResourceBroker`.
- The game registers every `catalog_*.bin` under `Addressables/<dir>/` and `biomes/<dir>/Addressables/`
  and loads all assets labelled `Data` (`LoadDataTask`), so an own catalog folder should load natively
  (untested). Bundle ids read `{AddressablesPaths.GameDataPath}\Addressables\<dir>\<hash>.bundle`.
- Stub assemblies for a Unity authoring project: patched Cpp2IL `--use-processor attributeinjector
  --output-as dummydll` (18 s, serialization attributes kept). Editor 6000.3.23f1 for Linux is a direct
  tarball (`download.unity3d.com/download_unity/09d2ecc7fb28/LinuxEditorInstaller/`); needs the user's
  Unity login for the licence.
- ilspycmd: `dotnet tool install ilspycmd --version 9.1.0.7988 --tool-path <scratch>/ilspy`, run with
  `DOTNET_ROLL_FORWARD=Major` on the .NET 9-only scratch SDK (newer ilspycmd fails to install there).
- HUD object per faction: `UiHudUtil.GetCurrentHUDGameObjectId()` (`InGameHud`, `_ADM`, `_NEC`, `_ORK`).
