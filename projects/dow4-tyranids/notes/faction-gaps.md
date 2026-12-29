<!-- Copy of ~/workspace/dow4-tyranids/notes/faction-gaps.md. Edit the source, then run tools/sync.py. -->

# What is still Ork under the Tyranids

> **The standalone Tyranid plugin was dropped on 2026-12-27.** This note was written before: `plugin/`, `data/` and the test and
> packaging scripts it names are in the history (last release: tag `v0.2.0`). The Tyranids now exist only as the pack in `pack/` for
> [dow4-factions](https://github.com/narfman0/dow4-factions), whose tools build and test them.

Evidence: showcase runs `out/runs/p01..p04`, `v01..v08` (`tools/showcase.sh`, with enemy Ork units
walking in at 22 s), decompiled code, `~/workspace/dow4-assets/index.jsonl`.

## Background: the Ork Waaagh! data (still shared with real Orks, never edit)
- `ResourceType.Waaagh` (3). Per-slot logic is compiled: `OrkResourceBroker` (made by
  `ResourceSystem.CreateFactionBroker(Faction, slot)`); numbers are global data in
  `ResourceConfiguration.MainResourceConfig`: start 10; 7 levels (`WaaaghThresholds`
  0-5-10-18-28-40-55-70); gained from damage dealt (`WaaaghDamageThresholds` 500/800/1100/1400/1700/
  200 -> +1 each, then +0.3 per 600 recurring), reinforced models +0.05, veterancy, capturing points;
  spent/granted by abilities (`GrantResourceActionConfigData` Type Waaagh) and upgrades.
- Inputs (dow4-factions `docs/game-mechanics.md`): the damage income counts entities with the ECS stat
  `WaaaghGenerationMultiplier` (query `CollectModifiedWaaaghDamage` in our dump; "only those" is DoW-study's
  claim; buff `WaaaghGenerationMultiplierBuff`); income is scaled per slot by `GetWaaaghIncomeModifier()` = `1 +
  BattleSlot.ScenarioModifiers.AllWaaaghIncomeValue` (checked in ISIL); veterancy grants come from
  `_additionalWaaaghRewards` (`WaaaghReward[]` matched by unit tags). Biomass skips these methods, so it honours
  none of them yet.

## Done
- **Biomass** (`plugin/Biomass.cs`): the Waaagh! slot (same meter/levels/costs). For Tyranid slots
  every `OrkResourceBroker` income is skipped (`Plan` damage thresholds, `FinalizeTick`,
  `OnEntitySpawned` reinforcements, `OnVeterancyLevelGained`, `OnBattleSlotChanged` captures) and
  kills feed it instead: `StatisticSystem.OnEntityRemoved` postfix (`EntityRemovedMessage`:
  `AttackerBattleSlotId`, `EntityType`, `RemovalType.FatalDamage`), granted in the broker's own
  `Plan` via `Battle.ResourceSystem.GrantResource(..., ResourceChangeReason.Kill)`. Per kill: model
  0.15, vehicle 1.5, structure 2, manable 0.5, downed hero 3 (v03: 49 kills -> +8.7). HUD meter reads
  BIOMASS, texts reworded ("Waaagh!" -> "Biomass", banner = Synapse Spire).
- **Voices** (`plugin/Voices.cs`, `tools/make_audio.py`): 1595 UA/Tyranid Mod clips -> OGG (20 MB,
  24 kHz mono). `ShoutDirector.GetNewShoutState` postfix remembers entity/shout/prefab;
  `PlayEntityShout` prefix plays our line via `AudioManager.PlayAudioClip(clip,
  collection.AudioSourcePrefab, pos)` and skips the Ork one (a state without handle counts as stopped,
  `IsShoutStateStopped`). Advisor notifications (`PlayNotificationShout`) -> Hive Tyrant lines for a
  Tyranid local player. Buildings -> UA building lines. Decoding: NVorbis on a worker thread
  (`UnityWebRequestMultimedia` OGG loading crashed the game natively). Shout ids seen: notify_spawn,
  notify_attacked_infantry, notify_capture_done_*, action_reinforce, action_use_jump_location,
  action_produce_*, action_construct_generic; notifications action_stratagem_*,
  notify_base_attacked, waaagh_threshold_early.
- **Ability twins** (59 `abi_tyr_*`): Ripper Burrow now spawns `unit_tyr_bombsquig_squighut` (spore mines).
- **Stratagems**: twins `strat_tyr_*` registered per slot (`StratagemSystem.RegisterStratagem`
  prefix); Rok Drop brings Tyranid twins; names reworded (Mycetic Spore Drop, Spore Mines, Synaptic
  Surge); icons -> Tyranid cards (`Cards.cs`).
- **Stats** (`data/units.json`): heroes (Hive Tyrant hp 1.2 dmg 1.15; Broodlord fast/fragile/hard
  hitting; Swarmlord hp 1.35 dmg 1.25 cost 1.1; Neurothrope dmg 1.2) and every structure
  (`buildings`: hp 0.85, cost 0.9, build points 0.8: grown, not built).
- **HUD** (`plugin/Hud.cs`): prepared sprites (`tools/make_hud.py`) + runtime recolour of the rest
  (unit bar frame `Background`, `OKR_*` typo sprites, `ORK_UnitBar_Atlas`). Hero selection circle
  (`DecalMaterial_HeroCircle_ORK`, a MeshRenderer on `SelectionCircle(Clone)`, shared material) gets
  a purple texture while the local player is Tyranid, restored at battle end.
- **Effects** (`plugin/Tint.cs`): projectiles fired by Tyranid units are tinted hive purple
  (`ProjectileVisualPuppet.Init` postfix, restored when the pooled object serves an Ork).

- **Waaagh! green fire** of the buff stratagem (Synaptic Surge = Banner Overcharge) on Tyranid units:
  a per-model status-effect visual (`ModelInstanceVfxController._effectConfigs`, `VisualEffectConfiguration`
  with `StatusEffectType` UnleashTheWaaagh 10 / WaaaghCry 21 / WaaaaghOverload 33) that samples the
  hidden donor's skinned mesh, so hiding the donor never hid it, and its renderer lives in the VFX pool
  (not under the donor, not near it). Dropped from the list (`Tint.FilterStatusVfx`: postfix on
  `InitializeModelConfigs`/`InitializeVehicleConfigs`/`UpdateBattleSlotId` for `md_tyr_*` ids or
  Tyranid slots, plus `Overlay.Create` via `ModelInstance.Vfx` for Hive twins with Ork model ids).
  Verified g10u: stratagem fired, no green fire. The stratagem's own `PlayVfx` step is switched to
  `vfx_statuseffect_electromancer` (config `SurgeVfx`); no visible result seen yet.

## Left
- The unit bar's outer frame still shows Ork yellow/rust edges. It is not any Image/RawImage sprite
  under `InGameHud` (`UnitBar`'s own sprite is a 32x32 `Background` dummy, recoloured, no change),
  so probably a material/shader-drawn frame. Everything else in the HUD is purple (v12).
- Donor-attached effects stay hidden (`Overlay.HideDonor`, `KeepDonorEffects` off): muzzle flashes sit
  at Ork gun bones. The stratagem buff has no Tyranid visual of its own on units.
- Weapon/impact/footstep SFX are still Ork (`ImpactSFXAssignment`, weapon audio); ~330 UA SFX clips
  are already converted under `out/audio/sfx/`.
- Pooled-VFX hooks with `Option<Int32>` params (AttachAndPlay*) were dropped while a native crash
  was hunted; the crash was the OGG web loader, so they could come back.

## Notes
- White rectangles in photos: only in the plugin's photo camera, not the game's view.
- Neurothrope "oversized": wrong call from a photo (a building behind it); 2.6 m like the data says.
