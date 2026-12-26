<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Scenario data (dumped)

- Full JSON dump of game build 27288060 (Patch 1) is at
  `~/workspace/dow4-mods/dumps/build-27288060/` on `ai`: `scenarios/`,
  `battlefields/`, `battleplans/` (skirmish only; build-27447005 has all), `scenarios.tsv` index.
  Read these before asking the game anything. Game data, do not publish.
- Every scenario id has three files with the same id:
  - scenario: `BattleSlotsConfig.BattleSlotConfigs.items` holds slot -1
    (destructibles), 0 (neutral) and players 1..N, each with
    `CameraStartPosition`, `AvailableTeams`, `ChosenTeam`, faction flags,
    `TemplateIdentifier: SkirmishBattleslot`; plus `TeamConfigs`,
    `ShowInMenu`, `ScenarioType`, `AvailableGameModes`.
  - battlefield: `Scenes` (master + chunks), `ZoneScenes` (connector pieces
    chosen: Bridge, Ramp, Destroyed, Blocked), rectangular `PlayableArea`,
    obstacles, covers, `ConvexPolygons`.
  - battle plan `Data`: `InstantActions` (per player two
    `SpawnStructureByTag` starter fortifications and one `SpawnChosenHero`;
    neutral `SpawnStructure` entries are the resource points),
    `BattleSlotBaseTemplates`, `BattleSlotScriptGroups`, `Triggers`
    (`BaseSpawn_PlayerNN`), `ResourceConfig`,    `BuffConfig.GlobalBuffs`
    (`buff_6p_collection` only on the Labyrinth source: an income CUT, req -50 % / power -67 % per
    slot; a `buff_4p_collection` -33/-50 exists unused), `GameModesData`.
- Four 6-player scenarios exist: `DesertWasteland_BarrenFrontline_BarrenFrontline_Skirmish_6p`,
  `Highlands_PrismSite_mp_6p_01` (+ `_domination`),
  `HiveCity_Manufactorum_HiveCity_01_Skirmish_6P_01` (= "Labyrinth of Steel",
  629 x 619). NorthernFortress 6p has thumbnails only, no data.
- Wiki map names differ from ids; match them by playable-area size
  (`dawnofwar4.wikitactics.com/maps` lists name, size, req, power; read it
  with the browser tool). Known: Scarred Land =
  `DesertWasteland_BarrenFrontline_BarrenFrontline_Skirmish_6p`; Shallow
  Crossing = `Highlands_PrismSite_mp_6p_01` (Bitter Reach = its
  `_domination` twin); Wrecked Sprawl = `HiveCity_Slums_mp_4p_01` (FFA,
  1064x816); Badzones = `HiveCity_Slums_Skirmish_4P_01`; Dark Ravine =
  NecronRuins_mp_4p; Shattered Edifice = PrismSite_mp_4p; Ruin's Promise =
  DeepDesert_mp_4P; Cold Haven = FrozenTombs_mp_4p; Frost Complex =
  RuinedForest_mp_4p; Factory Assault = Scrapyard_4P; Machine District =
  Manufactorum Skirmish_4P.
- Expansion survey (`tools/survey.py`: no args = per-player room table,
  `<id>` = mirrored pairs of base sites; pictures in `diag/survey/`). Room
  per player after +2, vs Labyrinth 8P's 24.6k walkable: Scarred Land 41k
  (3 clean pairs, 50 free fort plots, best 8P candidate), Shallow Crossing
  31k (one clean pair (8,179)/(390,160), left-right mirror), Wrecked Sprawl
  73k at 6 / 54k at 8 (4 FFA -> 8 needs 4 sites; symmetry is loose),
  Badzones 54k at 6 (asymmetric, pairs lopsided). Small 2v2 maps (Factory
  Assault, Machine District) have no or one pair. Five annihilation maps
  sit hidden (`ShowInMenu` 0, no base template): Scrapyard_4P_FFA_01,
  Manufactorum Skirmish_4P_FFA_01, DesertIndustries 2P AlongTheDam,
  Manufactorum 2P_01_reduced9, NorthernFortress_2P_02; unhiding needs a
  recipe option and is untested.
- Scarred Land 8P is built (`recipes/DesertWasteland_BarrenFrontline_Custom_ScarredLand_8P.json`,
  HQ 7 at (166,150) between HQs 2/3, HQ 8 at (-157,-168) between 5/6;
  self-run verified: 8 HQs, 18 req / 11 power, AI builds at 7 and 8).
  Lessons for the next map: open mid-map ground is covered in
  `plot_buildings` (and `plot_connectors`), so every viable HQ spot sits on
  one: put it in recipe `removePlots` (ids are unique per kind, not across
  kinds). Existing HQs keep >= 45 from building plots, >= 25 from
  connectors, >= 75 from resource points, clearance ~20. Some maps have no
  `Triggers`; starting units are then `SpawnUnitByTag` instant actions
  (handled). The "heavy" fortification plot only holds AdMech/Ork
  structures, so Space Marine and Necron slots start with 2 turrets on
  every map. Necron AI logs 68 `ConstructionOption ... gaussexterminator`
  errors per Necron slot, original slots included. Resource points on that
  map sit >= 88 apart, >= 25 from plots.
- Economy (code-checked, DoW-study + our Cpp2IL): income tax is per slot, only when the slot's
  `PayResourceTaxes` is set (all shipped skirmish slots; the hidden FFA/annihilation maps have taxes
  and upkeep off), in brackets on point income per minute: req 0-300 free, -10 % to 500, -33 % to 800,
  -66 % above; power free to 90, then -10/-30/-50 % at 90/105/120 (`BattleSlotResourceTaxHandler`).
  A fully upgraded post gives 260 req/min, so 1.5-2.5 requisition points per player, ~2 near each new
  base; our shipped 8P counts (1.25-2.75) are in the vanilla range. `DominionMaxIncomeModifier` is the
  Necron scarab coverage at which Dominion income stops rising (target = base x (1 + m); coverage =
  team scarab area / battlefield box area / team size), so a map whose teams grow needs (1 + m) scaled
  by old/new team size: recipe field `"dominionMaxIncomeModifier": "scale"` (or a number) does it in
  MapBuilder.cs and make_pack.py; every shipped recipe uses `"scale"`. AI phase targets need power
  income, so power-poor maps slow AIs (SM most).
- Making the next map: `tools/propose.py <source id> <Name> "<Title>" [new
  players] [--free] [--pairs N] [--spacing 60] [--power 22] [--write]`
  drafts the whole recipe (deep HQ sites, plots to remove, muster, turret
  plots, heavyTurrets, resource pairs). Mirror mode needs a symmetric map;
  `--free` picks each team's site by itself for asymmetric ones (Cold
  Haven, Badzones). Defaults (spacing 75, power clearance 26) find too few
  resource points on most maps: use `--power 22 --spacing 60-70`. Then
  `make_pack.py recipes/<id>.json`, `draw_map.py`, look, run
  `buildcheck` (prints the `expect` fingerprints to paste in), one lobby
  autorun of ~170 s, `tools/runcheck.py <run dir> <id>` for the verdict.
  Built this way and self-run verified (all HQs, AI builds at the new
  bases): Shallow Crossing 8P, Wrecked Sprawl 8P (4 FFA -> four teams of
  two), Cold Haven 6P, Badzones 6P. Shallow Crossing's shipped sites
  (0,167)/(402,156) are the map-edge pair from an earlier draft; the
  current tool only lists the more forward (52,175) pair there, because it
  keeps one pair per 60-unit neighbourhood. Left out as not deep enough
  (nearest enemy / the map's own closest enemy HQ gap, `--free`): Frost
  Complex 488/718, Ruin's Promise 386/545, Factory Assault 254/410;
  Machine District 312/343 is deep but the map is small. Dark Ravine and
  Shattered Edifice give no site at all.
  The user wants 8-player maps (keep the existing 6P versions too) and
  accepts less depth for 8. Cold Haven 8P and Badzones 8P are built and
  self-run verified (`--free`, 4 new players, `--power 22 --spacing 65`).
  `--sites "x,y x,y"` (optionally `team:x,y`) drafts around hand-picked
  HQ sites; slot numbers follow the order given. draw_map.py colours are
  its own palette, not the recipe colours: name bases by number/position
  when talking to the user. Frost Complex: the two teams sit in opposite
  corners and the mirror line runs through the empty bottom-left block, so
  a true mirrored pair there would be ~110 apart; best even layout found
  (walking distances, `diag/survey/drafts/FrostComplexB.json`): team 1 at
  (323,-433) + (247,-621), team 2 at (475,-685) + (183,-901), nearest
  enemy 254-334 walking. Judge 4->8 layouts by walking distance (Dijkstra
  over the clearance grid), not straight lines. `--free` with 4 new players picks two sites per
  team; `--depth 0.3` lowers the enemy-distance floor (share of the map's
  own closest enemy HQ gap), `--out FILE` keeps a draft out of `recipes/`
  (drafts in `diag/survey/drafts/`). 4 -> 8 drafts on paper, not built:
  Badzones (new bases 583-632 from an enemy, 40k room/player), Cold Haven
  (368-388, 32k), Ruin's Promise (376-430, 27k, tight clearance 22-23),
  Frost Complex (280-364, 25k, bases fill the middle, few spots for extra
  requisition). Factory Assault cannot take 8: two spots per team and one
  enemy pair is 88 apart. Yardstick: Shallow Crossing's original enemies
  start 302 apart; Labyrinth 8P has 24.6k room/player.
- Base blueprints: some maps (Shallow Crossing, Cold Haven, Factory
  Assault, PrismSite 4p perf, several 2P) list `BattleSlotBaseBlueprints`
  in the plan: per slot and faction a file
  `\\config\BattlePlans\<map id>\<bp id>.json` (~350-500 SpawnStructure
  entries at every plot map-wide, first `InitialStructureCount` = HQ +
  turrets). `ServiceGame.SetupClient` loads them by the *running* map id,
  so a custom id finds none, logs `Base Blueprint at path ... does not
  exist` and `StartBattleTask` dies with a NullReferenceException (match
  never starts, AutoPlay quits after 5 min). CustomMaps prefixes
  `BattleSerializationUtil.GetCustomBaseBlueprintPath(s)` to swap in the
  source id. Added slots have no blueprint and build from plots fine.
  Diagnostics also dumps them (`built/<id>/blueprint_*.json`; copies in
  `dumps/build-27288060/blueprints/<source id>/`). Untested: an original
  slot's AI trying a blueprint position under a new HQ.
- Labyrinth 8P weakness found in the survey: slots 7/8 have 1 building
  plot within 90 of the HQ, slots 1-6 have 3-4; a recipe cannot add plots
  yet.
- A fourth piece per map is the base template, dumped to
  `dumps/build-27288060/basetemplates/<id>.json` (34 skirmish ones; all 53
  raw under `raw/ScriptingTemplates/BaseTemplates/`). It is named by the
  plan's `BattleSlotBaseTemplates` and holds ~200 `Plots` (`plot_hqs`,
  `plot_fortifications`, `plot_buildings`, `plot_connectors`) with absolute
  `Position`, `Rotation`, per-structure `StructureLegalResults`, and
  `StartingStructures` = list of (`BattleSlotId`, structure id), one per
  faction. The template, not the plan, places each slot's HQ and turrets
  (the plan's `SpawnStructureByTag` actions are skipped when a template
  exists). Moving or adding a start means editing both: plan for units,
  hero and camera, template for the base. Verified by swapping sides.
- The game reads config through `KingArt.GameCore.Utils.FileUtil`
  (`GetFiles`, `Exists`, `ReadAllText`) on virtual paths like
  `\\config\ScriptingTemplates\BaseTemplates\<id>.json`; all base templates
  are listed and read once at startup. Hooking those three adds files.
- "Could not find any valid unit for Tags Set_AdditionalStarterUnit /
  Set_StarterBuilderUnit" errors are normal; vanilla maps log them too.
- When moving a copied node, shift `{X, Y}` positions but never a key named
  `Direction`: on base template plots it is a unit facing vector.
- In spawn actions `SpawnPosition.Position` is the live field; the sibling
  `Position` is stale legacy data. Trigger names (`BaseSpawn_Player04`) do
  not match the slot they serve.
- Text keys are built from the lower-cased id: `scenario_<id>_title` and
  `scenario_<id>_description`. Hook `LocalizationTextManager.LocalizeString`
  to answer them; `LocalizationService.Localize` cannot be patched (its
  `TextReplacement[]` parameter fails Harmony's IL compile).
- Art is Addressables keyed by the id: `<id>` (thumbnail and in-game
  minimap), `<id>_keyArt`, `<id>_keyArt_small` (missing = pink). CustomMaps
  redirects keys starting with a pack id to meta.json `art`/`source` by
  prefixing `ImageBinding.TryLoadSynchronously` / `AsyncLoadImage` and
  `LoadingManager.HasKeyArtwork` (`ref string`). Reusing the source map's
  minimap is correct because the terrain is the same.
- Resource points are neutral (`BattleSlotId` 0) `SpawnStructure`
  `InstantActions`: `bdg_com_requisition_s1`, `bdg_com_powernode_edge_s1`
  (generator sites on the side opposite `Direction`, radians),
  `_open_s1` (sites all around), `_corner_s1`. Adding one = cloning an
  action with a new `SUID` and position (`add_resource` in make_pack.py).
  Verified: they spawn and the AI captures new power nodes within ~20 s;
  the AI goes for power first and requisition only after ~2 min.
- Labyrinth of Steel is point-symmetric about (92, -92); place additions
  in mirrored pairs. `tools/mapgeo.py` gives walkability and clearance;
  also keep ~9 units from `MediumObstacles` (small destructible props).
  The 8P pack has 15 requisition / 8 power (vanilla 6P ratio).
