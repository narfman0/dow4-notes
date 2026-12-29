<!-- Copy of ~/workspace/dow4-tyranids/notes/slots.md. Edit the source, then run tools/sync.py. -->

# Faction slots: can a Tyranid faction get its own slot?

> **The standalone Tyranid plugin was dropped on 2026-12-27.** This note was written before: `plugin/`, `data/` and the test and
> packaging scripts it names are in the history (last release: tag `v0.2.0`). The Tyranids now exist only as the pack in `pack/` for
> [dow4-factions](https://github.com/narfman0/dow4-factions), whose tools build and test them.

Game Patch 2 (build 27447005). Sources: patched Cpp2IL `diffable-cs` + `isil` dumps
(`~/.hermes/cache/scratch/cpp2il/out-*`, rebuild with `setup.sh` there), scenario dump
`dow4-mods/dumps/build-27447005/`, asset index `dow4-assets/index.jsonl`.

## How the engine names factions

- `KingArt.BattleLib.Config.Faction : int` = Destructibles -1, Neutral 0, SpaceMarine 1, Ork 2,
  Necron 3, AdeptusMechanicus 4, ImperialGuard 5. Nothing above 5.
- `FactionFlags` = `1 << faction` (Neutral 1 ... ImperialGuard 32) except Destructibles = 64.
  So enum value 6 would alias the Destructibles flag. **A new faction must use 7 or higher.**
- `SubfactionType` (visual variants) is closed too: Default, BadMoons, BloodRavens, Cadians,
  DarkAngels, Mars, SnakeBites, SzarekanDynasty. Slots also carry free-form string
  `SubFactionId`s (`bloodravens`, `darkangels`, `badmoons`, `snakebites`, `mars`,
  `szarekandynasty`, `cadian`; one campaign slot uses `bloodangels`). `ModelData.GetPuppetPrefab
  (subfactionId, variation)` picks the puppet prefab per subfaction, so subfactions can swap models
  but not rosters.

## Where the faction value is used (code paths read)

| Place | Behaviour for an unknown value (7) | Fix |
|---|---|---|
| Lobby faction dropdown: `PlayerSlotViewModel.AssignGameSetupSlot` -> `BattleSlotConfig.GetAvailableFactionsAsList()` | builds the list from `Enum.GetValues(typeof(Faction))` filtered by the slot's `AvailableFactions` flags, so 7 never appears | postfix `GetAvailableFactionsAsList` to append 7 |
| Dropdown label/icon | `FactionNameLocaKey` = `"faction_" + ToString().ToLower() + "_name"`, icon `CampaignSpriteAtlas$$Icon_Campaign_<ToString()>` -> `faction_7_name`, missing sprite | answer the loc key (our `LocalizeString` hook pattern), patch `Icon` / image binding |
| `FactionExtensions.AsFlag` | jump table for -1..5, out of range path unread | prefix: return `1 << 7` |
| `FactionExtensions.GetFactionDefaultSubfaction` / `...UnitCardSubfaction` / `GetShortcutName` / `GetFactionDefaultColor` / `IngameHUDAtlasIconPrefix` / `HasResourceType` | if-chains with a default (empty string / `ToString().ToLower()` / default colour) | prefixes returning Tyranid values (`tyr`, colours, HUD prefix) |
| `StatsSystem.ResolveFactionTagType` (used by SpawnUnitAction, AbstractSpawnStructureAction, Convert*, Crusades) | value > 5 -> `Tag+Faction_Neutral` on every spawned unit | prefix returning an existing tag type (`Faction_ImperialGuard` or `Faction_Orks`); no new tag type can be added (compiled ECS/tag classes) |
| `ResourceSystem.CreateFactionBroker` | SM/Ork/Necron/AdMech get their broker, everything else (IG included) `DefaultResourceBroker` | fine as is, or prefix to reuse e.g. the Ork broker for a synapse/frenzy mechanic |
| `FactionsAvailableHeroes` (scenario, `Dictionary<Faction, List<string>>`) | data, keyed by enum name | add an entry per scenario (CustomMaps already rewrites scenarios) |
| Skirmish AI | per-faction compositions are data (`SkirmishAI/Compositions/comp_<fac>_*`), but strings in the binary ("Faction {0} is not supported for skirmish AI", "Faction {0} #{1} not supported for skirmish AI") show a code-side whitelist; IG already hits it (`SkirmishUnitStatus.GetUnitRating`) | find the check and add our value; ModKit (Nexus 12) says its AI plays pack factions, so it is solvable |
| Base template `StartingStructures` | one entry per faction per plot; no entry = no HQ | data: add entries (CustomMaps builds templates already) |

The rest: 238 methods take a `Faction` parameter and 414 signatures mention it (statistics
trackers, crusades, army painter, audio shouts, UI). A heuristic scan of the ISIL for compare /
jump-table branching on a faction value found 13 methods (`notes/faction_branches.tsv`,
`tools/faction_branches.py`); it misses subtract-and-branch switches, so treat it as a floor.
Most data lookups are by `Faction` key (`Dictionary<Faction, ...>`), which would throw
`KeyNotFoundException` for 7 where there is no `TryGetValue`: those can only be found by running it.

## Options

1. **Ride ImperialGuard (5).** Everything above already exists for 5 (tag type, flag 32, loc key,
   icon, slot dropdown support, campaign slots already play it). Missing: HQ / construction options /
   research / AI, which a new faction needs anyway. Costs: collides with "More Factions" (UA Imperial
   Guard, Nexus 13) which also uses 5; units carry the `Faction_ImperialGuard` tag (affects
   tag-filtered buffs such as the IG commander's); label/icon must be overridden to say Tyranids.
2. **New value 7.** Coexists with IG mods and keeps Tyranids distinct, at the price of the hook
   list above plus an unknown tail of `Dictionary<Faction,...>` lookups found by test runs. Units
   still need an existing tag type (no `Faction_Tyranid` can be compiled in).
3. **Subfaction of 5** (`SubFactionId = "tyranid"` alongside `cadian`). Lets IG and Tyranids share
   slot 5 but every roster decision (HQ, construction options, AI compositions) would have to be
   switched on the subfaction by our own hooks, since the game keys those by faction.

Recommendation: prototype on **5 (ImperialGuard)** to get units on the field fastest (nothing to
patch for the faction itself), with the faction value isolated in one constant in our plugin.
In parallel run the "value 7" spike (below); if it survives a match with the listed hooks, move
the prototype to 7 before release so it can sit next to IG mods.

## Spike runs (ready, not yet run)

Test packs (local only, game data) made by `tools/factiontest_pack.py` into `dow4-mods/packs/`:

- `HiveCity_Manufactorum_Custom_FactionTestIG_6P`: Labyrinth swap, slot 5 = ImperialGuard
  (`AvailableFactions` 62, hero `unit_imp_commander_default`). Run in lobby mode: does the lobby
  offer IG with a name and icon, and what does slot 5 get in battle (HQ, hero, units, AI)?
- `HiveCity_Manufactorum_Custom_FactionTest7_6P`: slot 5 = faction 7 (`AvailableFactions` 158).
  Run with plain `Start_Scenario` (the lobby will not list 7): first exception tells where 7 breaks.

```
cd ~/workspace/dow4-mods
SYNC_PACKS=1 DOW4_HOST=9900x EXTRA='{"mode": "lobby"}' tools/autorun.sh HiveCity_Manufactorum_Custom_FactionTestIG_6P 150 ~/workspace/dow4-tyranids/out/runs/igA 30
SYNC_PACKS=1 DOW4_HOST=9900x tools/autorun.sh HiveCity_Manufactorum_Custom_FactionTest7_6P 150 ~/workspace/dow4-tyranids/out/runs/f7A 30
```

First attempt (2026-12-22 17:26) did not start: Steam on 9900x sat at
`LaunchApp waiting for user response to ProcessingShaderCache` (Vulkan shader processing
dialog needs a click), so the script gave up after 5 minutes.
