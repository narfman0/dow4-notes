<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Factions and units (probed Patch 2)

- `KingArt.BattleLib.Config.Faction` is a closed enum: Destructibles, Neutral,
  SpaceMarine, Ork, Necron, AdeptusMechanicus, ImperialGuard. Per faction there
  is compiled code a data mod cannot add: an ECS tag struct (`Faction_<X>`,
  also used as `Tag+Faction_<X>` gameplay tag classRefs), a resource broker
  class (Waaagh / command points; IG has none), `FactionExtensions` (icon,
  colour, loc key, HUD atlas prefix, default subfaction). A "new" faction has
  to ride an existing enum value (IG is the free one: vanilla non-playable,
  skirmish AI logs "Faction ImperialGuard is not supported") or be a subfaction
  (`SubFactionId`/`AvailableSubFactions` are strings).
- Unit gameplay data is ScriptableObjects in Addressables bundles with type
  trees (UnityPy `read_typetree()` works): `Assets/Configs/{UnitConfigurations,
  WeaponConfigurations,Abilities,UpgradeConfigurations,ResearchConfigurations,
  ConstructionOptions,SkirmishAI,ArmyPainter,VeterancyConfigurations,...}`.
  `unit_*` has `Models` (-> `mod_*` model configs -> prefab), `SimulationData`
  (Faction int, ranges, armour), tags, upgrade slots. Not in `config.dat` and
  not read through `FileUtil`.
- Vanilla IG content: guardsman squads (5 weapons) + sgt, commander,
  veteran, governor, sentinel x3, Rogal Dorn, buildings production1 /
  ordnance bombast / gate. No HQ, construction options, research or AI.
- Prior art on Nexus: list the current mods (recipe under "Finding mods and news") and read the page of
  anything overlapping BEFORE proposing a faction, unit, sculpt or plumbing work, and lead the answer
  with it: the user does not want to duplicate a mod that exists, and new faction mods appear weekly.
  Say what the mod lacks, and offer that gap (or other work) instead of a rival version.
  Mod 126 Chaos Rises (zorelmo; read from its page, never run here): Chaos Space Marines faction with its
  own `Addressables/ChaosRises` folder, god picked in the stratagem bar in the match (1.1.1); Khorne gives a Lord,
  Berzerkers, Terminators, Dreadnought, Predator, Leviathan and melee blessings; no separate World Eaters
  faction, no Angron, Eightbound, Jakhals or daemon units, its AI always plays Undivided; planned: daemon
  engines, unique stratagems per god. It overlaps `dow4-chaos`.
  DoW4 ModKit (mod 12,
  ToasterOven0714, source zip on its Files tab, login needed): JSON+model
  packs for new factions, units, buildings, research, skinned infantry,
  turrets, AI build orders, single-player only; 0.5.0 is locked to two
  November builds and has no path for own skeletons/clips (source review in
  `references/faction-packs.md`).
  Mod 13 "More Factions": 46-unit Ultimate Apocalypse Guard on the IG slot
  (UA infantry meshes on DoW4 skeletons/clips). Mod 119 Bastion Corps: new
  faction with custom models (some donor skeletons). Mod 110 Blood Angels
  (ModKit, works on Patch 2). Mod 61 adds IG units to SM/AdMech.
- Non-humanoid units (e.g. Tyranids) have no donor skeleton/clip set in the
  game: they need their own rig and full clip set, which is the real cost.
- Tyranid faction project: `~/workspace/dow4-tyranids` (public `narfman0/dow4-tyranids`;
  `src/`/`out/` hold third-party art, git-ignored, never publish). Read
  `notes/slots.md` first (enum use sites, options, spike packs), then
  `notes/model-injection.md`, `ua-tyranids.md`, `model-sources.md`. Art policy
  (user's decision): Ultimate Apocalypse models are the default and what a
  release is built from; better models are local stand-ins a player converts
  from games they own, never shipped. The plugin reads
  `models/override/<model>.tyrm` (+ optional `<model>.json` with the mapping
  fields that differ, `cards/override/<model>.png`) and falls back to the
  packaged model when the file is broken or lacks idle/move clips (verified in
  game; cards override untested). `tools/make_override.py <model> <glb>` makes
  them into `out/override/models/`; `OVERRIDE=<dir>` on `testrun.sh` installs
  them for a test. New art work = one converter per source game that emits a
  GLB; do not plan art that has to be shipped. `dow4-factions` was copied
  before this existed and needs the same change.
- Slot facts: `FactionFlags` = `1 << faction`, Destructibles = 64, so a new
  enum value must be >= 7. Lobby dropdown = `BattleSlotConfig.
  GetAvailableFactionsAsList()` (Enum.GetValues filtered by the slot's
  `AvailableFactions`); label `faction_<name>_name`, icon
  `CampaignSpriteAtlas$$Icon_Campaign_<Name>`. `StatsSystem.
  ResolveFactionTagType` gives values > 5 the Neutral tag;
  `ResourceSystem.CreateFactionBroker` gives IG/unknown `DefaultResourceBroker`.
- Cpp2IL: `tools/cpp2il_setup.sh` in dow4-tyranids installs .NET 9 into scratch,
  builds the patched Cpp2IL and dumps diffable-cs + isil (~4 min total).
- Patch 2 (build 27447005) unit visuals, verified in game: `VehicleSystem` has
  NO puppets (`_puppets`, `_puppetsByEntityId` empty, `CreateVisualPuppet` and
  `VehicleVisualPuppet.UpdateFrame` never called), so the Killa Kans/Trazyn
  hooks below are dead on this build. Each squad member is a pooled GameObject
  `<prefab>(Clone)` (e.g. `ork_shootaboy_shoota(Clone)`) with components
  Animator, ModelLODController, `EntityInfoComponent` (`Identifier` = prefab id
  like `ork_choppaboy_choppa`, `EntityId` = member entity) and
  `Assets.Code.Gameplay.Puppet.VisualPuppetController` (its `WalkCycle.Current`:
  0 idle 1 cover 2 combat 3 run 4 charge 5 retreat 6 stop; `CombatLayer.
  GetAppliedWeights()` 13 weights: 1/2 melee L/R, 3-8 ranged, 9 special, 10
  ranged pre-attack). Find them with `FindObjectsOfType<VisualPuppetController>`
  (its `Play` postfix never fired). Owner slot: `PuppetFactory.Instance.
  EntityService.GetBattleSlotId(entityId)`; a dead member's id returns -100.
  `IsVisibleInFogOfWar(memberId, out fog)` returns false (member ids have no
  info actor). Corpses are separate objects `cha_<fac>_corpse*` carrying an
  EntityInfoComponent with the dead member's id. `Game.SetupBattle` prefix
  (`__4` BattleSetup, `__5` multiplayer) and `ApplicationUpdateBehaviour.Update`
  work. Our implementation: `~/workspace/dow4-tyranids/plugin/Overlay.cs`.
  Discovery cost: `FindObjectsOfType<VisualPuppetController>` takes ~70 ms
  (thousands of pooled objects): never per frame. Use postfixes on
  `KingArt.Dow.Pool.ModelInstance.OnRetrieveInstance` / `RefreshID(int,
  KingArt.BattleLib.Factions.FactionSchemeID, string)` and read the
  EntityInfoComponent a frame later. Posing 50 overlays with own transforms
  costs ~0.4 ms/frame. CombatLayer weights: shooters report melee weight 1
  while firing; unused inputs are NaN. Heroes and vehicles (warboss,
  deff dread, gorkanaut, gunwagon, kopta) have NO VisualPuppetController:
  scan `EntityInfoComponent` (skip `bdg_*`, EntityId < 0) every few seconds;
  their Identifier may carry `md_`/`vehicle_` prefixes. An
  `EntityInfoComponent.LinkEntity` postfix never fired. Test spawns:
  `Game.SpawnUnit(id, slot, 0, Vector2D, dir, 1, EntitySpawnedSource.Production, 1)`
  (dow4-tyranids `SpawnTest.cs`, config `SpawnUnits=`).
- Own units on an existing faction (works, dow4-tyranids `plugin/Units.cs`,
  `data/units.json`): in the `Game.SetupBattle` prefix `Instantiate` the donor
  `UnitData` plus each `Models[i].Model` (infantry, `ModelData`) or
  `Vehicles[i].Vehicle` (vehicles; infantry have an EMPTY `Vehicles` list),
  rename (`unit_tyr_*`, `md_tyr_*`), scale stats, `Register()`.  Skirmish
  balance lives in `_skirmishOverrides` (31 `OVERRIDE_KEY_*` keys, e.g. `Health`,
  `Damage`, `BlastDamage`, `ImpactDamage`, `Armor`, `InvulnerabilitySave`, `ArmorPenetration`,
  `Rating`, `ArmourOfContempt`, `ResourceCost`, `RequisitionUpkeep`): scale the
  override AND the raw field. Weapon damage also sits in `AreaBlastDamage`, damage-per-second and
  shared projectile configs (clone before scaling); the AI judges units by `Rating`. Combat math
  and the full key list: `dow4-factions/docs/game-mechanics.md`. Clone pitfalls (Patch 2 dump):
  `WeaponSharedData.Register` fills its fresh sim from the SO: damage fields, and projectile/adaptive/combi ids
  from the OBJECT fields `Projectile`/`AdaptiveProjectile`/`AttachedCombiWeaponSharedData`: swap those before
  `Register`, read the ids back after (before it they are always ''). `ProjectileData.Register` builds its own
  explosion `aoe_<projectile id>` from the projectile's numbers: never copy explosions. ISIL truncates long methods:
  `objdump -d -M intel --start-address=..` on GameAssembly.dll shows the rest. `CombatSystem.
  RegisterCombatData` overwrites the spawn-time damage tag with `CombatData.SimulationData.Tag`; stealth ranges
  apply only when `DamageModel.HasVisibilityStats`. Engine batch 3 does all this (README "Unit numbers"). Model speeds (`RunSpeed`/`ChargeSpeed`/
  `CombatSpeed`) are filled by `Register()`: scale after it. Clear the
  clone's `UnitData.SpawnlordTags` (else tag spawns hand it to every slot).
  Per-slot rosters: add cloned `UnitBuildOptionData` to the shared
  `bdg_ork_*` structures (KillaKans pattern) and prefix
  `ProductionSystem.RegisterProducer`/`RemoveProducer(int,string,
  BattleSlotId,UnitBuildOptionSimulationData)` to give each slot either the
  clone or the original. The skirmish AI plans in donor ids: translate ids
  per slot in prefixes on `AbstractUnitAgent.CanProduceUnit*`,
  `CombatUnitAgent.ShouldConsiderUnit` and Blackboard `AllowedToProduceUnit`,
  `Find*ProductionOption(s)`, `OwnsUnit`, `Post*UnitProduction`,
  `CanStructureProduceUnit`, `CanUpgradedBuildingProduceUnit` (without
  OwnsUnit it never counts its clones and spams the cheapest unit);
  postfix `BattlePlanUtil.GetSpawnUnitByTagIdentifierList` for starting
  units. Puppets of clones report `EntityInfoComponent.Identifier` =
  `md_tyr_*`. Verified: Tyranid AI build mix matches a vanilla Ork AI.
- Whole-faction twin (works, dow4-tyranids `plugin/Hive.cs` + `Graph.cs`): the
  sim is a string-id graph (structures list `UnitBuildOption`/
  `StructureBuildOption(ConstructionOptionIdentifier)`/`UpgradeOption`/
  `ResearchOption` by id; builders own their construction options `con_ork_*`).
  In the SetupBattle prefix `Instantiate` every Ork UnitData, StructureData,
  ConstructionOptionData, UpgradeData, ResearchData (Instantiate returns a
  plain Object proxy: re-wrap via `il2cpp_object_get_class` -> proxy type, else
  `case UnitData` never matches), rename `_ork_`->`_tyr_`, walk each clone
  reflectively (interop field accessors = properties whose getter LACKS
  `CachedScanResultsAttribute`) rewriting every string id and SO reference
  that has a twin, then `Register()` (~0.4 s for ~290 entries). Keep slots on
  their ids by prefixing `AbstractSpawnStructureAction.SpawnStructure(string)`
  (`_battleSlotId`), `SpawnUtil.SpawnStructure` and `SpawnUnitAction.Execute`
  (+ subclasses), plus every ConstructionSystem/ProductionSystem/UpgradeSystem/
  ResearchSystem method with a BattleSlotId and string params (change a by-value
  argument with `ref <type> __N`; `object[] __args` is only copied back for by-ref ones). Plot `StructureLegalResults` are editor
  data, not needed. Structure GameObjects report `EntityInfoComponent.
  Identifier` = the twin id (`bdg_tyr_*`); cover reports `RuntimeEntityId<n>`
  (use the prefab name). Phases swap GameObjects (`_preview`, `_buildup`,
  `_idle`). AutoPlay's spawns.tsv logs the action's pre-translation id.
- Of the `FactionExtensions` helpers patch only `AsFlag`, `FactionNameLocaKey` and `Icon`, on
  `PlayerSlotViewModel.AssignGameSetupSlot`, and unpatch them in the SetupBattle prefix. The others
  (`GetFactionDefaultSubfaction`, `...UnitCardSubfaction`, `GetFactionDefaultColor`, `HasResourceType`,
  `GetShortcutName`, `IngameHUDAtlasIconPrefix`) begin with short jumps inside the bytes a detour
  overwrites, so the next caller crashes natively (`PrewarmPoolsTask` while a battle loads);
  `ShowBuildButton` shares its address with ~1100 methods. The lobby rows need none of them.
- Testing: the user wants SHORT checks (~5 min) that cover everything at
  once, not long AI team games, and not one game run per change: once a
  code path is proven, batch the remaining edits (data tables, more packs,
  more features) and run ONE combined test at the end. Code that all packs
  share is proven on ONE faction, the others are checked outside the game
  (he objects to a match per faction); when another session's runs are in the
  queue, say which runs are yours. Each run on `9900x` takes over
  his monitor for 5-10 minutes. Per-step runs are for hunting a crash only. `tools/showcase.sh <name>` spawns every
  Tyranid building/unit at 6 s near slot 1 and photographs them. AutoPlay
  camera `views` are unreliable (fog, wrong height); use the plugin's photos.
- Faction leftovers (dow4-tyranids `notes/faction-gaps.md`): Waaagh is
  `OrkResourceBroker` (compiled, per slot) + global `ResourceConfiguration.
  MainResourceConfig` (shared with Orks, never edit). HUD = prefab
  `InGameHud_ORK` (GameObject.Find works) with `ORK_HUD_*`/`WAAAGH*` sprites
  from IngameHUDAtlas (bundle 1ec1cc23...; UnityPy `Sprite.image`); swap
  `Image.sprite` keeping rect/pivot/border/ppu (`plugin/Hud.cs`). Stratagems:
  per-faction `StratagemCollectionData`, slot registration via private
  `StratagemSystem.RegisterStratagem(string, BattleSlotId, status)` (prefix
  it; it runs after the whitelist check, so translate there, not in
  `RegisterStratagemToBattleSlot`). Unit voices = `ModelData.Shouts`
  (ShoutAssignment -> AudioCollection of Addressables clip refs). DoW1 `.fda`
  decodes with vgmstream-cli (build with cmake, all codecs OFF). The plugin's
  photo camera draws some ground effects as white quads that the game camera
  does not: check AutoPlay screenshots before chasing them.
- Own faction resource / voices / effects (works, dow4-tyranids Biomass.cs,
  Voices.cs, Tint.cs, notes/faction-gaps.md): skip `OrkResourceBroker` Plan/
  FinalizeTick/OnEntitySpawned/OnVeterancyLevelGained/OnBattleSlotChanged per
  slot and grant in Plan via `Battle.ResourceSystem.GrantResource`; kills come
  from a `StatisticSystem.OnEntityRemoved` postfix (`EntityRemovedMessage.
  AttackerBattleSlotId`). Voices: `ShoutDirector.GetNewShoutState` postfix
  (Result: EntityId, ShoutId, ShoutItem) + `PlayEntityShout`/`PlayNotification
  Shout` skip-prefix calling `AudioManager.PlayAudioClip(AudioClip, prefab,
  Nullable<Vector3>)` (null handle = stopped, safe). NEVER load audio with
  `UnityWebRequestMultimedia.GetAudioClip` OGG: native crash under Proton;
  decode with NVorbis (PackageReference, copy NVorbis.dll next to the plugin)
  on a ThreadPool thread, then `AudioClip.Create`+`SetData` on the main thread.
  Twin abilities too (`AbstractAbilityData`, skip `tls*`): structure abilities
  spawn units by string id. Ork status effects (Waaagh fire) are VFX graphs
  with baked colour: exposed-property tinting does nothing, keep donor effects
  hidden. Interop strips `ParticleSystem.MinMaxGradient` gradients/mode and
  `colorOverLifetime`. Native crashes leave no trace in Player.log: first rerun the same
  scenario and start mode with the new plugin absent (plain
  `dow4-mods/tools/autorun.sh`), because a start that dies without it sends
  every toggle run down a false trail; then bisect
  with config toggles (NoVoices/NoTint/NoBiomass/HiveNoAbilities) and
  `HiveTrace`. Scratch prunes cpp2il output: rerun the dotnet commands of
  `tools/cpp2il_setup.sh` directly (its `timeout` wrapper got killed).
- Test enemies: showcase.sh `EnemyUnits=`/`EnemySlot=4`/`EnemyPos=` spawn Ork
  units next to the Tyranids at 22 s so kills, voices and effects get exercised.
- Ork status-effect visuals (Waaagh! green fire of Banner Overcharge) are NOT
  under the donor: `ModelInstanceVfxController` (`ModelInstance.Vfx`) plays
  `_effectConfigs` entries (`VisualEffectConfiguration.StatusEffectType`
  UnleashTheWaaagh 10 / WaaaghCry 21 / WaaaaghOverload 33) that sample the
  hidden donor's skinned mesh from a pooled VFX object elsewhere. Remove them
  from the list (postfix `InitializeModelConfigs`: `_identifier` is the model
  id, `_battleSlotId` is still -1 there). Swapping the stratagem's PlayVfx step
  does nothing for it. `StratagemData.SimulationData.Sequences` is empty at
  setup (built from Steps on Register).
- Screenshots (dow4-tyranids `tools/gallery.sh <run> units|buildings`, config
  `PhotoGallery`): models off the game camera's screen are pooled away (no
  puppet, no overlay), so spawn within slot 1's start view (around the HQ).
  A plugin photo camera must copy `Camera.main.cullingMask` (else helper
  meshes `InvisibleFloorHeight` render as white quads) and must NOT render
  through the main camera or copy its HDAdditionalCameraData (motion blur).
  `tools/testrun.sh` uninstalls the plugin after every run: rerun
  `tools/install.sh` before telling the user it is installed.
- dow4-tyranids is published as `narfman0/dow4-tyranids` (plugin id
  `narfman0.dow4.tyranids`, config `narfman0.dow4.tyranids.cfg`; release zip
  `tools/package.sh`, `DLL=<tested dll>`). Its git-ignored `private/` folder
  holds notes that must stay out of that repo's history.
- A new lobby faction (works, `plugin/Faction7.cs`): postfix
  `BattleSlotConfig.GetAvailableFactionsAsList` to add `(Faction)7`; prefix
  `FactionExtensions.AsFlag` (return Ork's flag), `FactionNameLocaKey`,
  `Icon`, and no other helper (see the `FactionExtensions` rule above); lobby label key
  `FactionNameLocaKey`, icon `CampaignSpriteAtlas$$Icon_Campaign_<ToString()>`
  (= `..._7`). `GameSetupSlot.SwitchFaction(7)` works, slots stay ready; the
  `Game.SetupBattle` prefix turns 7 into Ork before the battle exists.
  Lobby dropdown pictures (faction, commander) are NOT ImageBinding: prefix
  `DropdownImageBinding.AsyncLoadCaptionImage` (set
  `Dropdown.captionImage/OpenStateCaptionImage/DisabledStateCaptionImage`
  sprites, return `Task.CompletedTask`) and `AsyncLoadImage` (set
  `OptionData.image`).
- Tyranid MVP design (works, user-verified pending): Tyranids ride the Ork
  rules. Lobby: `PlayerSlotViewModel.RefreshFactionHeroes` postfix adds
  `unit_tyr_*` commander entries (Lion Commander pattern); the shown icon is
  set before the postfix runs, so set `FactionHeroSetting.Icon` yourself.
  `Game.SetupBattle` prefix swaps them to Ork heroes and marks the slot.
  Text keys are `<unit or bdg id>_name/_description/_role`; card image keys
  look like `UnitCardSpriteAtlas$$Icon_UnitCard_ORK_Chopaboy` (sic). The user
  wants real factions later (own data/buildings/faction value), see
  `notes/roadmap.md`.
- Open-source precedent for new units with custom models in battle (brief with
  file/line refs: `~/workspace/dow4-tyranids/notes/model-injection.md`):
  infinity-xhrh/DawnOfWar4-Assets (Killa Kans = own 32-bone skinned rig + baked
  pose tracks sampled by the plugin; Trazyn, Morkanaut; NO licence, read only),
  iwan0129/DOW4-Lion-Commander (MIT, `ProductionSystem.RegisterProducer`
  postfix), Uriel1339/dow4-armoury (Army Painter bake of custom pieces, painter
  screen only, all rights reserved). Pattern: `Instantiate` donor `UnitData` +
  `VehicleData` (`md_*`) in a `Game.SetupBattle` prefix, rename `_identifier`,
  `Register()`; overlay own runtime-built Mesh under the donor
  `VehicleVisualPuppet` (`VehicleSystem.CreateVisualPuppet`/`Interpolate`/
  `VehicleVisualPuppet.Reset`), hide donor with `forceRenderingOff`. No mod uses
  AnimationClip/Playables/AssetBundles; none has team colours in battle.
