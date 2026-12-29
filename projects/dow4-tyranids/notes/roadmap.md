<!-- Copy of ~/workspace/dow4-tyranids/notes/roadmap.md. Edit the source, then run tools/sync.py. -->

# Roadmap: from reskin MVP to a real Tyranid faction

> **The standalone Tyranid plugin was dropped on 2026-12-27.** This note was written before: `plugin/`, `data/` and the test and
> packaging scripts it names are in the history (last release: tag `v0.2.0`). The Tyranids now exist only as the pack in `pack/` for
> [dow4-factions](https://github.com/narfman0/dow4-factions), whose tools build and test them.

## Decision (2026-12-25): the Tyranids become a pack of dow4-factions

The owner decided that the Tyranids ship as a faction pack of the shared plugin
([dow4-factions](https://github.com/narfman0/dow4-factions), plan in its `docs/parity-plan.md` sections 1 and 3):
this repository, its art, README and screenshots stay; the faction's tables move to `pack/`; what only this plugin
has moves into the shared plugin as pack options. One plugin then carries Tyranids and the seven other packs, at
the same level and in one match. The standalone plugin (`plugin/`, `data/`) and the 0.1.0 download stay untouched
until he says otherwise.

State (branch `pack`, not merged):

- Written: `pack/pack.json`, `units.json`, `names.json`, `sources.json`, generated `mapping.json`, `voices.json`;
  `tools/pack_draft.py` regenerates the mapping and compares it with `data/mapping.json` (0 differences).
- Art: the built models, pictures, voices and interface sprites are used as they are (same formats in both
  plugins); only folder names differ. No rebuild.
- Checked without the game: dow4-factions `tools/pack_check.py` and `DRY=1 tools/pack_all.sh` pass.
- **Not run in the game.** The merge waits for one showcase and one AI match of the pack that match what the
  standalone plugin shows today.
- Waiting on dow4-factions: faction resources (Biomass as `pack.json` `resource`), installing a pack's interface
  pictures, and the list in [pack-port.md](pack-port.md) section 5 (lobby value 7, effect tint, selection circle,
  unit bar, stratagem effect).

Everything below describes the standalone plugin.

## Now: "Tyranids" lobby faction, own units, Ork rules underneath

How it works (plugin `plugin/`, data `data/`, art `out/tyrm`, `out/cards`):

- Lobby (`Faction7.cs`, `Lobby.cs`): the faction list of any slot that may play Orks gets **Tyranids** (enum value 7,
  name + icon ours; hidden in multiplayer). Its commander list is Hive Tyrant / Broodlord. `Game.SetupBattle`
  prefix turns 7 into Orks, the commander into its Ork twin, and remembers the slot as Tyranid.
- Units (`Units.cs`, `data/units.json`): 10 Tyranid units are clones of Ork units with own ids (`unit_tyr_*`,
  models `md_tyr_*`) and own numbers (squad size, HP, speed, damage, cost, build time as multipliers). Tyranid
  slots get the clone in every production building, Ork slots the original (`RegisterProducer` prefix). The
  skirmish AI planned in Ork ids with its questions translated per slot (0.1.0); since branch `ai-fix` it gets the
  Ork build order in Tyranid ids (Known issues below). Starting units by tag likewise.
  Unchanged donors (builder Mekboy, Nobz, Weirdboyz, Bomb Squigs, heroes ...) are still Ork units, drawn as
  Tyranids.
- Battle visuals (`Overlay.cs`): every unit model of a Tyranid slot gets its renderers switched off and a Tyranid
  model (own skeleton, UA clips) drawn in its place. Animation state from the donor (`WalkCycle`, `CombatLayer`).
  Deaths leave a dying "ghost"; the Ork corpse is hidden.
- Text and pictures: `unit_tyr_*` keys and (while the local player is Tyranid) Ork unit/building keys answer with
  Tyranid names (`data/names.json`); unit cards and lobby pictures from `out/cards` (`Cards.cs`, ImageBinding and
  DropdownImageBinding prefixes).

Verified by AI-vs-AI runs (f01, u04, f05): Tyranid slots chosen in the lobby, build `unit_tyr_*` with a mix like a
vanilla Ork AI, Ork slot in the same match unaffected.

Limits: Ork buildings, research, abilities, Waaagh! and heroes; weapons are Ork weapons with scaled damage; no team
colours on Tyranid models (UA Leviathan paint); VFX/sounds are Ork; single-player skirmish only.

Fixed in 0.2.0: lobby starts of vanilla Labyrinth 6P died while the match loaded. The plugin patched
`FactionExtensions.GetFactionDefaultSubfaction`, whose first bytes are short jumps that do not survive a patch;
`PrewarmPoolsTask` asks it with Space Marines in slot 1. Only `AsFlag`, `FactionNameLocaKey` and `Icon` are patched now.

### Known issues: upgrades and the skirmish AI (found 2026-12-25 in dow4-factions)

Four faults were found and fixed in dow4-factions (`0c4b73f`; audit and reasoning in its `docs/ai-ids.md`, table in
`docs/requests.md` "Batch 6 (AI)"). This plugin has the same code paths, so they were ported. **Status: fixed after 0.1.0 and run once
in the game** (one AI match on 2026-12-25, its logs were not kept, Tyranids on slot 1 of OrkTest, VeryHard: 3 kinds of production building
instead of 26 of one, 4 listening post upgrade stages, 8 power generators, 17 squads, no whitelist warning, match
won in 10.3 min). In that run the AI was on the fallback of fix 2 (books under both ids): the build order copy in
Tyranid ids did not pass its own read-back check (`a CompositionItem put into a list reads back x0`), as in
dow4-factions. Fix 3 never triggered (no Ork weapon aimed with a sibling). 0.1.0 (the download) has faults 1 and 2.

| # | Fault | Seen in this plugin's own runs (`out/runs`) | Fix on `ai-fix` |
|---|---|---|---|
| 1 | Nothing a Tyranid slot owns can be upgraded, for a player and for the AI: no listening post stage 2 or 3, no power generator upgrade, no production building tier, no weapon upgrade. Cause: every scenario slot carries whitelists of stock ids, and a slot whose upgrade list is not empty gets exactly the listed upgrades registered (`UpgradeSystem..ctor`), so a twin has none | 34 `bdg_tyr_listeningpost_s1` spawned over 32 runs, not one `_s2` or `_s3`; `Could not find Whitelist entry for con_tyr_*` in Player.log (33 lines each in `v14`, `v15`). `u03`, from before the building twins, has Ork-id listening posts at stage 2 and 3 on the same slots | `plugin/Whitelists.cs`: at `Game.SetupBattle` every Tyranid slot's construction, production, research and upgrade lists get an entry per twin with its donor's status; stock slots get the construction entries (silences the warning). `[Test] Whitelists=false` = as before |
| 2 | The Tyranid AI buys the same building over and over and does not advance. Cause: its data (build order phases, army compositions, base template build spots, unit settings, compiled-in id lists) is in Ork ids, its books and everything it reads from the battle are in Tyranid ids, and the two are compared by inlined string equality | `h03`, `h04` (360 s of play): 27 and 26 `bdg_tyr_production1_s1` | `plugin/Ai.cs` (+ `Pack.cs`, the shape dow4-factions gives a pack): the AI of a Tyranid slot gets its own copy of the Ork phase data and army compositions in Tyranid ids, its build spots rewritten, twin keys in the unit settings, the Tyranid stratagem and cover ids in the agents' lists. Fallback when a copy cannot be made or does not read back, and with `[Test] AiPhases=false`: the AI stays on Ork ids and the blackboard files its books under the Ork ids too (`Book*` postfixes in `Units.cs`; `AiBooks=true` forces the double filing) |
| 3 | A copied weapon that aims with a sibling weapon's bone still names the donor's sibling: the weapon's view throws (`failed to find its SharedAimBoneWeapon`) and the game disposes the battle when such a unit spawns | never seen here (in dow4-factions it was an AdeptusMechanicus tank; no Ork weapon is known to aim that way). The path exists: 12 of the 14 units in `data/units.json` have a damage multiplier and so get copied weapons | `Units.CloneWeapons`: each copy is pointed at the copy of its sibling (object reference and `SharedAimBoneWeaponIdentifier`); one `units: wpn_tyr_...: aims with ...` line per case |
| 4 | Camera moves went to the wrong side of the map (`ICameraManager.LerpToPosition` takes world x,z; plugin map positions have y = -world z) | not in this plugin: it never moves the game's camera (no `LerpToPosition` call; gallery and showcase pictures come from the plugin's own photo camera placed from world transforms) | nothing to fix |

The test for 1 and 2 is one AI match: `tools/aside.sh bash tools/matchrun.sh out/runs/<name>` (Tyranids on slot 1
of OrkTest from the lobby, team 1 VeryHard, team 2 VeryEasy, stock Ork AIs on slots 4 and 6; `CONTROL=4` puts the
stock Ork of slot 4 on VeryHard too). `tools/match_summary.py` writes `match.md`: every slot's structures side by
side and the AI census. With `Census=true` (always on in `tools/testrun.sh`) `tyranids.log` gets a line a minute per
Tyranid slot and per stock Ork AI slot: `ai tyr slot 1: phase <i> <name>, army ..., income ..., owns structures
{...}, units {...}, ..., purchases N, last [...]` and `ai stock Ork slot 4: ...`. Fixed looks like: `whitelists:
slot 1 (tyr): ... added for the pack's twins: N constructions, N units, N research, N upgrades` with N upgrades > 0
and `ai tyr slot 1: N of N upgrades of the pack are registered for the slot`; `ai tyr: 7 phases of the Ork build
order copied with the pack's ids`; `ai tyr slot 1: planning in the pack's ids`; the phase index of slot 1 climbs
like the stock Ork's; `owns structures` has `bdg_tyr_listeningpost_s2/_s3`; no building kind is bought more than a
few times. ("pack" in those lines is the Tyranid faction: the lines are dow4-factions' word for word.)
`AiPhases=false Whitelists=false` on the same command is the plugin as it was.

Not covered by the port, as in dow4-factions: the AI's cost estimate for a building keeps the Ork option's cost
(`units.json` `buildings.cost` is not in it); a saved game made with 0.1.0 has books in mixed ids.

## Next steps toward a real faction

1. **More own units / heroes.** Clone the rest of the roster (builder, Nobz, Weirdboyz, Bomb Squigs) and the heroes
   (`unit_tyr_hivetyrant` as a real UnitData; hero respawn options use `IsHeroUnspawnedConditionData`, AI
   `HeroAgent`). Own abilities: clone `AbilityData` from donors and swap in `UnitySystemData`.
2. **Own buildings.** Clone `StructureData` (`bdg_tyr_*`) + `ConstructionOptions` for the Tyranid builder; base
   templates' `StartingStructures` need a Tyranid HQ (or swap the HQ at spawn for Tyranid slots). Production
   then needs no per-slot filtering. Models: UA (all 17 `bld_*` converted). AI: building ids need the same translation as units.
3. **Own research/upgrades** that name unit ids (clone or translate).
4. **Own resource mechanic.** Biomass moves into a broker class of our own, returned from
   `ResourceSystem.CreateFactionBroker` (proven in game, see Direction below); it stays in an existing resource slot,
   since a new `ResourceType` value stalls the simulation.
5. **More factions side by side:** the Faction7 pattern takes any value >= 7 (8, 9 ...), each riding a donor
   faction's rules with its own clones; Imperial Guard can use its own enum value 5 the same way.
6. **Art:** UA stays the default. Better models are local stand-ins a player converts from games they own
   (`models/override/`, `notes/model-sources.md`); the work left is one converter per source game. Also: team
   colour via Army Painter baking, own VFX/sounds.

## Direction (2026-12-24)

The findings behind this are kept with the faction-pack plugin: [native-faction.md](https://github.com/narfman0/dow4-factions/blob/main/docs/native-faction.md)
(a faction without a donor: what works in game, what the engine refuses) and [modkit.md](https://github.com/narfman0/dow4-factions/blob/main/docs/modkit.md) (what
DoW4 ModKit covers). Art policy and local model overrides: `model-sources.md` here.

Next, in order:

1. Keep faction value 7 through the battle (ModKit's hook list), Ork as donor for lookups only; Biomass moves into
   a broker class of our own via `CreateFactionBroker`. One showcase run proves it.
2. Probe the game's own content loading with the smallest thing possible: one renamed `UnitData` in a hand-made
   catalog under `Addressables/Tyranids/`; does it show up in `UnitData.AllEntries()` with no plugin help?
3. Choose how data is authored from that result (own assets from JSON at runtime, or a content pack built in the
   Unity editor); replace the cloned Ork data piece by piece.
4. Native models: one unit (Hormagaunt) as prefab + `AnimationSet`, driven by the game's animator; compare with
   the overlay before converting the rest. Needs the Unity editor and a Unity login.
5. Later, if wanted: find why a `ResourceType` value above 7 stalls the simulation; a hand-built value-type
   class for an own faction tag.

Faction mechanics to borrow (facts and confidence in
[game-mechanics.md](https://github.com/narfman0/dow4-factions/blob/main/docs/game-mechanics.md); none run yet):

- **Synapse** as a network like the AdMech Noosphere on twin structures: range nodes link up, creatures inside get a
  buff. The network code has no faction check, so Noosphere system data on Tyranid twins may run on an Ork slot.
  Needs one probe first.
- **Biomass broker** (step 4) should scale income by `1 + BattleSlot.ScenarioModifiers.AllWaaaghIncomeValue` like
  `OrkResourceBroker`, so the scenario income setting still works for Tyranid slots.
- **Per-unit Biomass rates** as data: the Ork broker only counts damage from entities with the
  `WaaaghGenerationMultiplier` stat (buff `WaaaghGenerationMultiplierBuff`). Our kill-based broker can read the same
  stat (or a buff of ours) on the killer instead of a fixed table.
- **Reclamation pool**: twin the Necron resurrection gallery (`UnitRestorationOptionSimulationData`) and prefix
  `RestorationProductionSystem.OnUnitRemoved` (it acts only for faction 3) so Tyranid slots count. Warning for
  Direction 1: a Necron-donor faction that keeps its own faction value loses resurrection unless that check is
  handled.
- **Stat flavour** through the units.json keys coming in dow4-factions engine batch 3: `armor`, `invuln`, `ap`,
  `melee` (melee specialist), `tag` = Monster for Carnifex/Tyrant-sized bugs, `concealed` for the Lictor. Port them
  here once proven there.
- **Todo, `plugin/Units.cs`:** same gaps as the pack plugin. `damage` scales only `WeaponSharedData.Damage`, not
  `AreaBlastDamage`/`BlastDamage`, `DamagePerSec` or the projectile; `RatingForSkirmish` (AI strength) is not
  scaled, so a 1.5x-HP clone is rated like its Ork donor.
- **AI build orders:** copy the Ork phase data per Tyranid blackboard with ids remapped (ModKit `AiProfiles.cs`
  pattern) instead of only translating questions; research/upgrade purchases are not translated today.

Open decisions:

- Release 0.1.1 with local model overrides (in the code, not in the 0.1.0 download).
- Where a converter for another game's models may be published.
- Humanoid races: packs for DoW4 ModKit instead of our own plugins, if ModKit is updated for the current game.

Untested: save/load with an injected broker class; `cards/override/`; frame rate with models heavier than the
UA ones.
