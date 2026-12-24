<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Our plugins

- Source lives in `~/workspace/dow4-mods/` on `ai` (one folder per plugin),
  public repo `narfman0/dow4-custom-maps` (main, push direct). `.gitignore`
  keeps `dumps/`, `packs/`, `diag/`, `ref/`, `build/`, `dist/` out: before
  every push check `git ls-files` for game data. `tools/build.sh [plugins]`
  builds into `build/<Plugin>/` (needs `DOTNET=<scratch>/dotnet9/dotnet`,
  `DOTNET_ROOT`, refs in `ref/`); `tools/package.sh` makes
  `dist/DoW4CustomMaps-<version>.zip` (plugin + `recipes/` only, version
  from the csproj). Plugin id `narfman0.dow4.custommaps` (config file
  `BepInEx/config/narfman0.dow4.custommaps.cfg`). Rebuilding gives a
  different DLL hash each commit (source revision/PDB id), so a release zip
  is assembled by hand around the exact DLL that was tested on 9900x
  (compare sha256), then `gh release create vX.Y.Z <zip> --prerelease`.
  v0.2.0 (Labyrinth only), v0.4.0 (eight maps, tag at `affec4f`, DLL
  sha256 `851a7292...`) and v0.4.1 (lobby fixes from PR #1 + Patch 2
  fingerprints, tag at `25460ad`, DLL `f51cb267...`) are out as GitHub
  pre-releases; publishing is the user's call each time and Nexus uploads
  are his (mod 101, his login).
  Release pass: one lobby run per map (`tools/batchrun.sh <dir>
  lobby:<id>:<dir>/<name>:150 ...`, ~5.5 min each, `STOP_AFTER=1159` for
  daytime runs since the default 0615 skips everything after 06:15) and
  `tools/runcheck.py <run> <id>` from the repo root. Scope it to the change:
  the user called all eight maps "extra" for a lobby-only change; all maps
  are justified when recipes or the game build changed. He uses 9900x while
  runs go, so a battle that ends early may be him closing the window: ask
  before debugging. Move `plugins/DoW4MapEditor` aside for the pass (it is
  not in the release) and put it back after.
  Version lives in two places: `<Version>` in CustomMaps.csproj and the
  `BepInPlugin(...)` attribute in Plugin.cs (BepInEx logs the latter);
  package.sh now refuses when they differ. Bump both before testing,
  since a rebuild changes the DLL hash.
- Game Patch 2 = build 27447005 (`2026_12_delivery_patch2`, 2026-12-17).
  Its only change to our source maps: scenario
  `DominionIncomeOverrides.DominionMaxIncomeModifier` on Scarred Land,
  Labyrinth, Badzones and Cold Haven sources (recipes copy it). Dump at
  `dumps/build-27447005/` (basetemplates/blueprints/raw copied from
  27288060, see its NOTE.txt); tools default to it. Re-dump after an
  update: move `BepInEx/dumps/ScenarioDump` aside, one launch (a lobby
  autorun with `"start": false` is enough), rsync it back; the in-game
  `fingerprint of the game's map data is X` lines in custommaps.log match
  buildcheck's numbers on the new dump.
  `ScenarioDump` writes every scenario, battlefield and skirmish battle plan
  to JSON under `BepInEx/dumps/ScenarioDump` on first launch, then idles
  (delete its `DONE` file to re-dump after a game update).
-  `CustomMaps` builds maps in the game from recipes:
  `BepInEx/plugins/DoW4CustomMaps/recipes/*.json` (repo `recipes/`, test
  ones in `recipes-dev/`). A recipe is our own numbers only (source id,
  `baseTemplate`, `remapSlots`, `addSlots`, `teams`, `resources`, `expect`
  fingerprints; format documented on `Recipe` in `CustomMaps/MapBuilder.cs`),
  so it is publishable. At startup the plugin serializes the game's own
  source scenario/battlefield/plan with the game's serializer, edits the
  JSON with System.Text.Json.Nodes (`MapBuilder`, no game types) and
  deserializes the result; the base template is built the first time the
  game lists the BaseTemplates folder, from
  `FileUtil.ReadAllText(<same folder>\<baseTemplate>.json)`. A recipe that
  does not fit (missing plot, slot, source map) skips the map with a
  LogError; a fingerprint mismatch only warns. Verified: in-game output is
  identical to the Python packs and plays.
  `tools/make_pack.py [recipe.json ...]` (no args = all of `recipes/` and
  `recipes-dev/`) is the reference implementation and reads the same recipe
  files into `packs/`;
  `dotnet run --project tools/buildcheck -c Release -- <repo root>` builds
  every recipe from the dump with the same `MapBuilder.cs`, diffs against
  `packs/<id>/` (key order and values) and prints the `expect` fingerprints.
  Change Python and C# together and rerun it before any game launch.
  Config `General/Diagnostics = true`
  (`BepInEx/config/local.dow4.custommaps.cfg`) writes built maps to
  `BepInEx/dumps/CustomMaps/built/`. Packs still load from
  `maps/<scenario id>/` (scenario, battlefield, battleplan, meta, optional
  `config/` overlay) and win over a recipe with the same id; they hold game
  data, so local testing only. The plugin injects into
  `KingArt.Serialization.ConfigService` (the tables the skirmish menu reads:
  `_available*` lists and `_loaded*` dictionaries) after
  `InitAvailableScenarios`, and answers `BattleSerializationUtil.Load*` for
  its ids. Its own log: `BepInEx/dumps/CustomMaps/custommaps.log`.
- Keep scenario ids in the `<Biome>_<MasterScene>_<name>` form.
- Build on `ai`: rsync the game's `BepInEx/core` and `BepInEx/interop` into
  a ref folder, then `dotnet build -c Release -p:RefDir=<ref folder>` with a
  .NET 9 SDK (targets net6.0). Copy the DLL to
  `BepInEx/plugins/<Name>/` on `9900x`.
- Plugin pattern that works: `BasePlugin`, Harmony postfix on
  `KingArt.GameCore.Internal.ApplicationUpdater.ApplicationUpdateBehaviour.Update`
  for a per-frame tick. An injected MonoBehaviour crashed coreclr for us once; ModKit injects two and
  plain injected classes work (see Native faction route), so recheck before ruling injection out.
  Serialize game objects with the game's own `Newtonsoft.Json.JsonConvert`
  and `BattleSerializationUtil.SerializerSettings`.
- Check for a running game with `ps ... | grep '[D]awnOfWar4.exe'`;
  `pgrep -f` over ssh matches its own command line.
- A multi-GB Steam download right after an update is usually Proton's
  shader pre-cache (`shadercache/2272360/transcoded_video.foz`), not the game.
  `logs/content_log.txt` says which.
