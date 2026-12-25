<!-- Copy of ~/workspace/dow4-tyranids/notes/roadmap.md. Edit the source, then run tools/sync.py. -->

# Roadmap: from reskin MVP to a real Tyranid faction

## Now: "Tyranids" lobby faction, own units, Ork rules underneath

How it works (plugin `plugin/`, data `data/`, art `out/tyrm`, `out/cards`):

- Lobby (`Faction7.cs`, `Lobby.cs`): the faction list of any slot that may play Orks gets **Tyranids** (enum value 7,
  name + icon ours; hidden in multiplayer). Its commander list is Hive Tyrant / Broodlord. `Game.SetupBattle`
  prefix turns 7 into Orks, the commander into its Ork twin, and remembers the slot as Tyranid.
- Units (`Units.cs`, `data/units.json`): 10 Tyranid units are clones of Ork units with own ids (`unit_tyr_*`,
  models `md_tyr_*`) and own numbers (squad size, HP, speed, damage, cost, build time as multipliers). Tyranid
  slots get the clone in every production building, Ork slots the original (`RegisterProducer` prefix). The
  skirmish AI keeps planning in Ork ids; its questions are translated per slot. Starting units by tag likewise.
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

Known issue (2026-12-25, not investigated): with this plugin installed, a lobby start of vanilla Labyrinth 6P dies
while the match loads (dow4-mods `diag/run42`, `run45`, last log line from `PrewarmPoolsTask`); without the plugin
it starts (`run44`). Lobby starts of OrkTest with the plugin work (`run38`, `run43`), and direct starts are not
affected. Details: dow4-factions `docs/dow-study.md`.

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
