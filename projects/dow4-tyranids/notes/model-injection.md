<!-- Copy of ~/workspace/dow4-tyranids/notes/model-injection.md. Edit the source, then run tools/sync.py. -->

# How existing DoW4 mods put new models into battle and register new units

> **The standalone Tyranid plugin was dropped on 2026-12-27.** This note was written before: `plugin/`, `data/` and the test and
> packaging scripts it names are in the history (last release: tag `v0.2.0`). The Tyranids now exist only as the pack in `pack/` for
> [dow4-factions](https://github.com/narfman0/dow4-factions), whose tools build and test them.

Sources read on 2026-12-22, read only, nothing run. Clones are in `~/.hermes/cache/scratch/dow4src/`
(`assets/` = partial sparse clone of infinity-xhrh/DawnOfWar4-Assets @ main, `armoury/`, `lion/`).
Paths below are relative to each repo. **[inferred]** marks my reading, not something the code or docs say.

| Repo | What it is | Licence |
| --- | --- | --- |
| infinity-xhrh/DawnOfWar4-Assets | Solemnace (Trazyn, Necron hero), KillaKans (Ork walker squad), OrkUnits = UnitFoundry (Morkanaut) + MekGunz + CoopGateCompat, PrimarchTrial (3 primarchs reskinned on the Lion) | **None** (no root LICENSE; GitHub `license: null`). OrkUnits README says it is a modified copy of someone's "Unit Foundry 1.2.0 / Mek Gunz 1.0.0" and claims no copyright or licence. Treat as all rights reserved: read, learn, re-implement; do not copy code or assets. |
| Uriel1339/dow4-armoury | Army Painter add-on pieces (GLB loader, AP bake) | "All rights reserved ... please ask before reusing the code" (LICENSE). Do not copy. |
| iwan0129/DOW4-Lion-Commander | Adds the vanilla Lion unit to commander list + Chapter Keep production | **MIT** (LICENSE; GitHub shows NOASSERTION only because of an appended disclaimer). Reusable with attribution. |
| NVG-Games/dow4-astra-militarum | "IG as 5th faction": only an M0 skeleton (build gate + id dump) | MIT, but nothing useful yet |
| Athalor-JO/DoW4_Unit_Editor | Offline bundle editor (AssetsTools.NET) for unit/weapon balance | MIT |
| beppenlin/the-blessing-of-iron | Iron Hands meshes by binary-patching 9 stock bundles (delta recipes) | None |

Other `search/repositories q=dow4 / "dawn of war 4" / "dawn of war iv"` hits (93) are tools, wikis, trainers or
malware-bait "optimizer/ping guard/hack" repos; none injects models or units. Not downloaded.

**Headline:** nobody ships a Unity AssetBundle, nobody creates an `AnimationClip`, and nobody touches
`WrappedAnimator`/Playables. Every in-battle custom model is an **overlay**: a cloned vanilla unit drives the sim and an
invisible donor puppet; the plugin parents its own runtime-built `Mesh` objects under the donor's pooled model,
hides the donor's renderers with `forceRenderingOff`, and poses its own transforms every frame from its own data.

---

## 1. Getting the mesh into the game

All battle mods build `UnityEngine.Mesh` at runtime from their own gzip binary files in `BepInEx/plugins/<mod>/`.

| Mod | File / format | Loader | Mesh kind | LODs |
| --- | --- | --- | --- | --- |
| Solemnace (Trazyn) | `Solemnace.mesh`, gzip, magic `SOL4`, 18 sections x 3 LODs, per section 16-byte name + pivot, then per LOD `nv, nt`, interleaved pos/normal/uv floats (32 B/vertex), int indices | `plugins/Solemnace/src/Regalia.cs:16-71` | **Rigid** pieces, `MeshFilter`+`MeshRenderer` per part, parented into a hand-built hierarchy (`Regalia.cs:91-107`) | 3 (132k/100k/27k tris), chosen by camera distance with hysteresis 20/43 m (`Regalia.cs:133-143`) |
| Killa Kans | `Kans.mesh` (gzip, magic `0x334e414b`, 11 parts) + `steel.bin` raw RGBA 1024² | `plugins/KillaKans/src/Kan.cs:15-59`, skeleton+clips `Motion.cs:13-28` | **Skinned**: own 32-joint rig, 2 bones/vertex (`ids[3k]`,`ids[3k+1]`, weight byte), `mesh.bindposes=Motion.Inverse` (translation-only inverse binds), `SkinnedMeshRenderer` with `bones=rig`, `rootBone=body`, fixed `localBounds` (`Kan.cs:45-54, 113-118`) | none (one LOD, ~6k tris) |
| Morkanaut (UnitFoundry) | `Morkanaut.lod` (magic `GEO1`, offset table, 5 gzip LOD chunks, 15 pieces) + `Morkanaut.mrk` (`TEX1`, 3 texture tiers) | `plugins/OrkUnits/src/UnitFoundry/Armour.cs:29-103` | Rigid pieces per donor bone | 5, by projected screen height (`Rig.cs:291-312`) |
| Mek Gunz | `Runts.mesh` + `Enamel.tex` | `MekGunz/Garage.cs` | Rigid, 6 parts | 3 by camera height (`MekGunz/Cart.cs` `Select()`) |
| PrimarchTrial | `G/K/S.p4m` embedded as assembly resources | `maps/PrimarchTrial/source/PrimarchPlugin.cs:37`, `PrimarchData.cs` | **Skinned**, 2-bone blend (`PrimarchSurface.cs` ~L113-133: `Il2CppStructArray<BoneWeight>`, `bindposes`, `triangles`, safe bounds) | 3, picked from the game's own `ModelInstance.LODLevel` plus a close-up override (`PrimarchStage.cs:113-119`) |
| Armoury (Army Painter only, **not battle**) | `parts/<id>/LOD0..5.glb` + PNG maps, `part.json` | `armoury/Glb.cs:35-200`: minimal GLB reader (JSON+BIN chunks, float accessors, JOINTS_0/WEIGHTS_0), converts glTF->Unity by negating X (pos, normal, tangent.x, tangent.w), reversing winding, `v=1-v` | Plain or skinned onto the unit's own bones **by name** (`Mount.cs:470-525`: weights top-4 renormalised, `bindposes`, `smr.bones`, `rootBone=Hip_JNT`) | 6 GLB LODs |

Mesh-building details they all repeat: bulk `MemoryMarshal.Cast<byte,float>` instead of per-vertex interop calls
(`Armour.cs:33-35` says per-vertex native vector calls are expensive on IL2CPP); `IndexFormat.UInt32` above 65535
verts; split triangles into 2 submeshes by UV tile to get an emissive second material (`Regalia.cs:54-67`,
`Armour.cs:59-66`); `RecalculateBounds/RecalculateTangents/UploadMeshData(true)`; `hideFlags=DontUnloadUnusedAsset`
on meshes, textures and materials so scene unloads don't free them.

Third route seen: **The Blessing of Iron** replaces meshes *inside* the stock Addressables bundles (binary delta
patches against exact stock bytes, `installer-source/delta.go`); colours then come from the player's Army Painter
scheme for free ("Your Army Painter scheme supplies the colours", README). It changes game files, breaks on every
patch and is cosmetic replacement, not a new unit.

### Materials / shaders

- Battle mods: `Shader.Find("HDRP/Lit")`, check `isSupported`, `new Material(shader)`, set `_BaseColorMap`,
  `_MaskMap` (+`EnableKeyword("_MASKMAP")`), `_NormalMap`, metallic/smoothness remap, `_EmissiveColor`, then
  `HDMaterial.ValidateMaterial(mat)` (`Regalia.cs:32-42`; `KillaKans/src/HullSurface.cs`; `UnitFoundry/HullSurface.cs:28-70`).
- PrimarchTrial tries `HDRP/Lit`, `HDRP/LitTessellation`, `HDRP/Unlit` ... and as last resort clones the donor's
  material and blanks its normal/detail maps (`PrimarchSurface.cs` `CreatePaint`, ~L57-100). Armoury clones the
  donor body's `sharedMaterial` and swaps textures (`Mount.cs:1052-1060`) so "the game's shader draws it like the unit".
- Pitfalls they document: the shipped HDRP variant may have the emissive-map keyword stripped, so drive emission by
  colour only (`Armour.cs` ~L120, `PrimarchSurface.cs` ~L95); vehicle materials need `renderQueue = 2225` or terrain
  tracks/decals draw over them, and `ValidateMaterial` can rewrite the queue so set it after and read it back
  (`UnitFoundry/HullSurface.cs:8-10, 64-68`); set `_DISABLE_DECALS`, `_DISABLE_SSR`, opaque surface, ZWrite.
- Renderer setup copies the donor renderer's `gameObject.layer`, `renderingLayerMask` (OR vehicle bit 7 = 128, clear
  ground bits 6/10/11 = `~3136` / `~(64|1024|2048)`), `shadowCastingMode`, `lightProbeUsage`, `receiveShadows`
  (`Regalia.cs:92-98`, `Kan.cs:120-123`, `UnitFoundry/HullSurface.cs:13-24`). The mask bits keep the selection
  outline and lighting. **[inferred]** outline/selection works because those bits match.
- **Team colours / Army Painter in battle: no battle mod supports it.** Trazyn and the Kans ship fixed paint
  ("固定红色涂装，不跟随军队配色", KillaKans README L35). The only working Army Painter path is Armoury, in the painter
  screen only (README: "Battle support is coming soon"): `armoury/Bake.cs:61-140` builds its own
  `ArmyPainterModelData` (`ScriptableObject.CreateInstance`, fields `_regionMaskTexture`=APid, `_effectMaskTexture`=APmaskA,
  `_meshDataTexture`=APnuv, `_regionMaskLookup`, `_mesh`=bake mesh split by material type, `_material` cloned from the
  unit's, `_library` from the unit), then `new ArmyPainterModelBaker(data, src._library)`, `Allocate(material)`,
  sets `_stack` to the scheme's `IModelTextureModifier<ArmyPainterModelBaker>` list (from
  `ArmyPainterModelBakerScope._stack` or `ArmyPainterSceneManager._modelTextureModifiers`) and `Bake(rt)`, then
  `rt.Apply(material)`. AP map encodings are in `Pack.cs:805-831` (APid R = body part, G = material type, both
  `index*255/31`; APmaskA = wear/top light/edges/shade; APnuv = u, normal.y, v, normal.x). Doing this in battle needs
  the per-player baker scope; nobody has found it yet.

## 2. Skinning and animation

Four distinct techniques. None uses `AnimationClip`, `Animator`, `Animation` (legacy) or Playables.

1. **Procedural rigid limbs (Solemnace).** 18 rigid parts parented into a pelvis/spine/limb tree (`Regalia.cs:101-107`);
   `Motion.cs` computes everything per frame: two-bone analytic IK for legs and arms (`Motion.cs:30-42`), step cycle
   advanced by distance actually moved by the puppet root (`Motion.cs:115-132`), melee swings as hand-authored key
   tables (`cleave`, `sweep`) with Catmull-Rom-like interpolation (`Motion.cs:58-87`), cape/apron sway. Melee state =
   own range test against `Unit.SyncAttackTargets` + `puppet._inCombat/_inCoDi` (`Motion.cs:88-113`). Donor animations
   were only *measured* with UnityPy for timing (`src/motionread.py`, `motion-review.txt`).
2. **Own skeleton + baked pose tracks (Killa Kans) - closest to what we need.** `Kans.mesh` holds 32 joints
   (name, parent index, bind position) and 5 tracks of `frames x 32` local (position, quaternion) poses
   (`Motion.cs:13-28`): 0 idle, 1 walk, 2-4 strikes. Joints are plain `GameObject`s created under a holder parented to
   `puppet.Model.transform` (`Kan.cs:94-101`). Each frame (`Kan.cs:195-282`) samples idle, blends to walk by stride
   weight, blends to strike by `swing`, with lerp/slerp between frames (`Motion.cs:31-43`), and writes
   `SetLocalPositionAndRotation` on every joint. Phase sources: walk phase advances with forward root displacement
   (`Kan.cs:211-216`), idle by time, strike by time while engaged. Clips came from Dawn of War III's Killa Kan Havok
   2014.2 animation pack, decoded by `assets/KillaKans/source/motion.py` + `hk.py` ("Decode local ArtOrk Havok
   quantized animation tracks"); i.e. a *third-party* rig and clips, re-baked to their own format.
3. **Donor skeleton drives rigid pieces (Morkanaut).** The donor Gorkanaut's own animated (but hidden)
   `SkinnedMeshRenderer` keeps animating; each frame the plugin reads the world pose of named donor joints
   (`hip_JNT`, `L_thigh_JNT`, ...) and copies it onto its own pieces, with per-bone bind corrections and an X mirror
   (`Rig.cs:117-129, 208-223`). Gets all vanilla timing (walk, shoot, death) for free but needs a donor with a
   compatible skeleton.
4. **Retarget a new skinned mesh onto donor joints (PrimarchTrial).** Reads the Lion's exposed transforms ("sockets"
   such as `att_R_hand`, `head_JNT`, `root_JNT`) every LateUpdate, `RigSolver` fills in the missing bones (Optimize
   GameObjects hides most; it reconstructs arm/leg chains with length-preserving spans, foot planting, secondary
   motion for wings/capes) and writes them to its own joint transforms that a new `SkinnedMeshRenderer` uses
   (`PrimarchStage.cs:59-111, 179-232`; `PrimarchData.cs:105-270`). Comment at `PrimarchStage.cs:17`: "Never add bones
   to the optimized native Animator".

How they hook the puppet (all from `Assets.Code.Gameplay.Vehicles`; every squad member/hero model is a
`VehicleVisualPuppet`, data `VehicleData` = the `md_*` asset):

- Discover: postfix `VehicleSystem.CreateVisualPuppet` (returns the new `VehicleVisualPuppet`; `Kan`: `Fleet.cs:38-43`,
  `Rig.cs:409-414`) plus a periodic scan of `VehicleSystem._puppetsByEntityId` for `p.Identifier == <our md id>`
  (`Regalia.cs:166-173`, `Fleet.cs:12-18`). Work is queued in a `ConcurrentQueue` and done in the frame hook.
- Per-frame: postfix `VehicleSystem.Interpolate` (2nd arg is dt) (`Regalia.cs:155-180`, `Fleet.cs:50-56`,
  `UnitFoundry/Plugin.cs:67-76`). PrimarchTrial uses RTS camera `OnLateUpdate` instead (`PrimarchPlugin.cs:59`).
- Pool return: prefix `VehicleVisualPuppet.Reset` disposes the overlay (`Regalia.cs:181-184`, `Fleet.cs:44-49`). Also
  each frame verify `puppet.Model.transform == root && puppet.UnitEntityId == owner && puppet.Identifier == id`
  (puppets are pooled and recycled) (`Regalia.cs:122`, `Kan.cs:196`).
- Visibility: only show when `puppet.IsVisible`, donor renderers enabled/active, and
  `PuppetFactory.Instance.EntityService.IsVisibleInFogOfWar(unitId, out hidden) && !hidden` (`Regalia.cs:124-128`,
  `Kan.cs:197-200`); otherwise hide overlay and restore donor `forceRenderingOff`.
- State inputs used: root position delta (movement), `puppet.IsMoving`, `puppet._inCombat`, `puppet._inCoDi`
  (combat director / sync kill), `Battle.CombatSystem.IsInCombat(id, WeaponIterationMode, CombatInteractionType.Melee)`,
  `puppet._weapons._visualWeapons` -> `RangedVisualPuppetWeapon._visualState & VisualWeaponState.Shooting`,
  `.AttackTarget/.AimTarget.RangedHitPosition` for aiming, `MeleeVisualPuppetWeapon.AttackTarget` (`Kan.cs:154-194,
  205-210, 247-268`).
- Weapon VFX/muzzles: they keep the donor's weapon data so the game's VFX pipeline fires from the donor's `eff_*`
  socket transforms, and move those sockets every frame to the new muzzle position (`Kan.cs:131-135, 273-277`;
  `Rig.cs:134-161, 221-222`). Restore socket local pose on hide.
- **Death:** none of them animate death. They stop when the puppet is hidden/pooled or the unit is
  `IsMarkedForDelayedDeath` (`Kan.cs:155`, `Motion.cs:89`). **[inferred]** the donor's hidden death/ragdoll still plays,
  the overlay just vanishes; a death clip would need its own trigger (member `IsDead`, delayed death flag).
- Attack/move/idle mapping (Kans): idle track always, walk weight = smoothed forward speed, strike weight = engaged
  (`InMelee()`), alternating two strike tracks; ranged = gun bone aims at target with recoil on the shooting edge.

## 3. Making the unit exist in the sim

Pattern used by Solemnace, KillaKans, Morkanaut and MekGunz (identical shape; Lion differs, below):

1. **When:** prefix on `KingArt.GameLib.Game.SetupBattle` (args: `__1` ScenarioConfig, `__2` BattlefieldConfig,
   `__4` BattleSetup, `__5` isMultiplayerGame) (`Hero.cs:67-87`, `KillaKans/src/Plugin.cs:224-253`,
   `CoopGateCompat/Plugin.cs:31-39`). Solemnace also builds it at `GameSetupService.SetupGame` prefix so the lobby can list it (`Hero.cs:51-56`).
2. **Clone:** `UnitData.DataByName[donorId]` -> `Object.Instantiate(parent)`; also `Instantiate` the donor's
   `Vehicles[0].Vehicle` (`VehicleData`, the `md_*`) and assign it to the clone (`Hero.cs:13-17`,
   `KillaKans/src/Plugin.cs:92-96, 201-206`, `MorkUnit.cs:42-52`, `MekGunz/Plugin.cs:60-69`). They **assert the clone is
   deep**: `clone.SimulationData.Pointer != src.SimulationData.Pointer`, same for `Vehicles[0]`, `UnitySystemData`,
   weapon `SimulationData`, projectiles, upgrade effects (`Hero.cs:16`, `KillaKans/src/Plugin.cs:71,80,95,144,203`).
3. **Rename:** `x.name = x._identifier = "unit_..."` / `"md_..."`.
4. **Edit:** `s._skirmishOverrides = new SkirmishOverrideCollection()` (else per-skirmish override entries
   from the donor win), then backing fields: `_armor`, `_invulnerabilitySave`, `_rangedCombatRange`, `MeleeCombatRange`,
   `DefaultStyle`, `IsMeleeSpecialist`, `_requisitionUpkeep`, `RatingForSkirmish`; vehicle sim `_maxHealth`,
   `MotionSpeed`, `RotationSpeed`, `BodyLength/Width/Mass`; `VehicleData.HoveredWidth/Height`, `FallbackCollider*`,
   `UIBalancingData` (`KillaKans/src/Plugin.cs:105-119, 207-211`). Squad size: `u.Vehicles[0].Amount = 2`
   (`KillaKans/src/Plugin.cs:206`); pop cost via `PopulationCostOptionData.SimulationData._amount`. Components live in
   `UnitySystemData._list` (a `SystemDataList` of `IAbstractSystemData`): find with `TryCast<T>()`
   (`WeaponData`, `UIEntityData`, `UpgradeSlotsData`, `AbilityLinkData`, `PopulationCostOptionData`), remove with
   `_list.Remove(x.Cast<IAbstractSystemData>())` (`Hero.cs:27-42`).
5. **Weapons:** `Instantiate(w.WeaponSharedData)`, rename, set `Damage`, `DamagePerMinute`, `ArmorPenetration`,
   `MaxRange`, `CombatRangeOverride`, projectile clone, `.Register()`; reassign `WeaponData.WeaponSharedData`,
   `VisualRangeWeapon`, `SimulationData.Enabled`, aim angles (`KillaKans/src/Plugin.cs:66-91, 120-133`). Visual weapon
   borrowed from another weapon by `WeaponSharedData.DataByName[...].VisualWeapon` (`MorkUnit.cs:68-91`).
6. **Register:** `vehicle.Register(); unit.Register();` then verify `UnitSimulationData.HasEntry(id)`,
   `VehicleSimulationData.HasEntry(md)`, `s.Vehicles[0].VehicleDataIdentifier == md`,
   `WeaponSimulationData.AllEntries(md).Count` (`Hero.cs:44-46`, `KillaKans/src/Plugin.cs:134-135, 219-220`,
   `MorkUnit.cs:107-114`). Lookups: `UnitData.DataByName`, `StructureData.DataByName`, `UpgradeData.DataByName`,
   `WeaponSharedData.DataByName/TryGetData`, `AbstractScriptableData<UnitData>.AllEntries()` (Lion).
   Registration is kept across battles (`if(unit==null) Define()`), production options are added/removed per battle.
7. **Production (clone donor build option):** from `StructureData.DataByName["bdg_..."]`, take the donor's
   `UnitBuildOptionData` in `UnitySystemData`, `MemberwiseClone().Cast<UnitBuildOptionData>()` and the same for its
   `UnitBuildOptionSimulationData`; set `Id`, `Unit`, `sim.UnitIdentifier`, `_buildTime`, `_buildCost =
   new ResourceCost[]{new(ResourceType.Requisition, n), ...}`, `_cachedCombinedBuildCost = null`,
   `SpawnsBuildingInsteadOfUnit=false`, `AlwaysHide/HideIfConditionsFail=false`; `hq.UnitySystemData._list.Add(b)`;
   `b.Register(hq.SimulationData.SystemData, hqId)` and, if `UnitBuildOptionSimulationData.AllEntries(hqId)` did not
   grow, `b.SimulationData.Register(hqId)` (`KillaKans/src/Plugin.cs:237-250`, `Recruitment.cs:18-57`,
   `MorkUnit.cs:118-147`). Hero options also clone `IsHeroUnspawnedConditionData` with the new unit
   (`Recruitment.cs:33-46`). **Undo on battle end** (prefix `Game.UnloadBattle` and `ServiceGame.CleanUp`): remove from
   `_list`, `hq.SimulationData.SystemData.Remove(sim)`, `UnitBuildOptionSimulationData.DataByOwner.Remove(hqId, sim)`,
   `UnitBuildOptionData.DataByIdentifier.Remove(hqId, b)` (`KillaKans/src/Plugin.cs:265-280`, `Recruitment.cs:60-72`).
8. **Lion alternative (MIT, reusable):** the Lion already exists as vanilla data, so no clone. Presentation option =
   `new UnitBuildOptionData{Id, SimulationData, Unit, Conditions=new ConditionDataList(), ...}` added to
   `StructureData.UnitySystemData` (`lion/src/LionCommander/Plugin.cs:253-323`); simulation option = one shared
   `new UnitBuildOptionSimulationData()` per structure with cost/time copied from the keep's priciest option
   (`Plugin.cs:680-768`); a postfix on `ProductionSystem.RegisterProducer(int entityId, string structureId,
   BattleSlotId, UnitBuildOptionSimulationData)` calls `RegisterProducer` again with the Lion option when the keep
   registers (`Plugin.cs:575-678`), guarded by `IsProductionProvider` + `TryGetProductionOptionModelId`. Comment:
   presentation and sim options must share the same sim data object or the UI can't link them (`Plugin.cs:683-684`).
9. **Commander/hero list:** postfix `PlayerSlotViewModel.RefreshFactionHeroes` adds a `DropDownImageEntry(id, icon)`
   to `FactionHeroSetting.AvailableEntries` (Lion `Plugin.cs:335-373`) or temporarily adds the id to
   `scenario.FactionsAvailableHeroes[faction]` and removes it in a finalizer (Solemnace `Cabinet.cs:10-25`); prefix
   `PlayerSlotViewModel.OnFactionHeroChanged` calls `AssignedSetupSlot.ChangeFactionHero(id)` (`Cabinet.cs:26-33`);
   postfix `ScenarioSetupViewModel.GetFactionsAvailableHeroes` (`Hero.cs:57-66`). Lion also prefixes
   `StratagemSystem.RegisterStratagemToBattleSlot` to grant other commanders' abilities.
10. **Upgrades/wargear:** clone `UpgradeData` templates, swap `ReplaceVehicleInUnitActionConfigData.Vehicle` /
    `AddVehicleToUnitActionConfigData.VehicleData`, build a new `UpgradeSlotList`, `Register()`; options only appear
    after `Battle.UpgradeSystem.SetUpgradeOptionStatus(slot, id, Visible, ...)` in a `ResourceSystem.Plan` postfix
    (`KillaKans/src/Plugin.cs:138-177, 254-264`).
11. **Names:** prefix `KingArt.Localization.Internal.Text.LocalizationTextManager.LocalizeString(string key)`; keys
    are whatever you put in `UIEntityData.LocaKeyNameOverride/RoleOverride/DescriptionOverride` (+`_description`,
    `_role` suffixes), and clear `_cachedLocaKeyName/Description/Role` (`Hero.cs:18-20, 95-107`,
    `KillaKans/src/Plugin.cs:213-216, 282-297`). Production tile title also forced in a postfix on
    `ProductionModuleViewModel.RefreshProductionOptions` (`KillaKans/src/Plugin.cs:298-311`).
12. **Portraits/icons:** set `UIEntityData.CardIdentifier/CardSquareIdentifier/CutOutImageIdentifier` to a private key;
    prefix `KingArt.Ui.Public.MVVM.ImageBinding.OnPropertyChanged(string key)` and for that key load a PNG with
    `ImageConversion.LoadImage`, `Sprite.Create`, `AssignSprite`, set `_value`, `_imageDirty=false`, skip original
    (`KillaKans/src/Portrait.cs:4-33`, `Solemnace/src/Portrait.cs`). Postfix `InfoCardViewModel.RefreshSelection`
    sets `PortraitData = null; ShowCutOutImage = false` so the donor's animated portrait doesn't show. Cheap
    alternative: reuse a vanilla atlas key, e.g. `"UnitCardSpriteAtlas$$con_ork_mekgun"`,
    `MainIcon = "IngameHUDAtlas$$Generic_Icon_EnergyBlast"` (`MekGunz/Plugin.cs` L83-84).

## 4. Harmony hook points (complete list seen)

Sim/data: `Game.SetupBattle` (prefix), `Game.UnloadBattle`, `KingArt.Application.ServiceGame.CleanUp`,
`GameSetupService.SetupGame`, `ProductionSystem.RegisterProducer`, `ResourceSystem.Plan`, `Battle.ComputeTick`,
`Battle.Dispose`, `DamageModel.DoDamageToHealth` (Solemnace damage transfer), `UnitSystem.CreateVehicle`,
`Unit.FinishedSpawning`, `Unit.FinishDeserialization`, `ShieldingSystemService.Update`,
`StratagemSystem.RegisterStratagemToBattleSlot`.
Visual: `VehicleSystem.CreateVisualPuppet`, `VehicleSystem.Interpolate`, `VehicleVisualPuppet.Reset`,
`Assets.Code.WalkerIK.WalkerIKFootHandler.PlayVFX`, RTS camera `OnLateUpdate`, `View.DestroyVisualization/DeInit`.
UI: `PlayerSlotViewModel.RefreshFactionHeroes/OnFactionHeroChanged`, `ScenarioSetupViewModel.GetFactionsAvailableHeroes`,
`ProductionModuleViewModel.RefreshProductionOptions/UpdateInfo`, `SingleUpgradeSlotItemViewModel.GetValidUpgradeOptions/UpdateToolTip`,
`UpgradeItemViewModel.UpdateToolTip`, `ImageBinding.OnPropertyChanged`, `InfoCardViewModel.RefreshSelection`,
`LocalizationTextManager.LocalizeString`, `ApplicationUpdateBehaviour.Update/OnGUI` (per-frame tick and IMGUI).
Army Painter: `ArmyPainterSceneManager.Update/SetSelectedBodyParts`, `ArmyPainterViewModel.Prepare`,
`ArmyPainterPartSelectionInputMode.LeftMouseButton`.

IL2CPP pitfalls documented in the code:
- Positional args `__0, __1 ...` for IL2CPP methods whose parameter names are unreliable; CoopGate checks the
  `SetupBattle` signature (9 params, types, `args[5].Name=="isMultiplayerGame"`) before patching
  (`CoopGateCompat/Plugin.cs:31-36`).
- Il2Cpp object identity: compare `.Pointer`, dictionaries keyed by `IntPtr`; `TryCast<T>()` / `Cast<T>()`;
  `MemberwiseClone().Cast<T>()` gives a shallow copy, so clone nested `SimulationData` separately.
- `Object.Instantiate` on a ScriptableObject copies nested serialized data (they assert pointer inequality; treat as
  required check, not guarantee).
- Il2Cpp arrays: `Il2CppStructArray<BoneWeight>`, `Il2CppReferenceArray<Transform>` for `skin.bones`
  (`PrimarchStage.cs:93-100`). Mod authors assign managed arrays directly in KillaKans (`skin.bones=rig`), so the
  implicit conversion works too.
- Puppets are pooled: re-validate owner each frame, rebuild on `Reset`; overlay on the pooled model must be removed
  or it follows the model to a different unit.
- Don't mutate shared stock assets: copy `WalkerFootstepConfig` before changing it (`Rig.cs:32-43`), never write a
  stock material ("Never write to a stock material, texture or animation controller", `PrimarchSurface.cs` ~L58).
- Graphics/file IO must not decide sim registration: Mork registers the unit first, then loads art in a try/catch and
  just runs without visuals on failure (`MorkUnit.cs:144-146`).
- Not stated by them but from our own notes: Harmony can't patch IL2CPP constructors here; don't inject custom
  `MonoBehaviour`s (coreclr crash) - consistent with them adding only stock components.

## 5. Multiplayer / determinism

- Solemnace and Killa Kans refuse anything but single-player skirmish: `__5` (multiplayer) false and
  `ScenarioModes` must include Skirmish|Singleplayer and exclude Multiplayer|Campaign|Crusade|TheLastStand
  (`Hero.cs:73-75`, `KillaKans/src/Plugin.cs:229-230`). Solemnace uses `Guid.NewGuid()` for build-option and condition
  Ids (`Recruitment.cs:25,37`) - fine offline, non-deterministic across clients.
- OrkUnits 2.0.3 claims private-lobby co-op on 9 whitelisted maps (`CoopGateCompat/Policy.cs`): all clients must run
  the same plugin set; exact game build gate via `version.txt` (`CoopGateCompat/Plugin.cs:24-28`); fixed GUID strings
  for build options (`MorkUnit.cs:129`, KillaKans `Plugin.cs:241`); shield allocation moved to sim-side events in unit
  ID order and off render frames "to avoid frame-rate and visibility affecting sync" (OrkUnits README). Real 4-PC
  multiplayer is listed as **not verified**.
- Visual overlay code reads sim state but never writes it, so it is lockstep-safe by construction. All sim data
  changes happen in `SetupBattle` prefix on every client from the same code.
- Astra Militarum README (same lockstep reasoning): off by default, private lobbies only, version check before start.
- Unit Editor README: modified bundles desync online.

## 6. Recommended recipe: one non-humanoid infantry squad with its own skinned model and clips

Based on the Killa Kans pattern (own rig + own pose tracks) for visuals and the clone/register pattern for data.
Everything below is written by us; nothing copied from the unlicensed repos (Lion's MIT code may be reused).

**A. Offline asset pipeline (Blender, our repo)**
1. Model + rig the Tyranid (e.g. a Termagant: spine, head, jaw, 2 claw arms, 2 gun arms, 4 digitigrade leg
   chains, tail; ~40-60 bones; max 4 weights/vertex, 2 is enough).
2. Author clips in Blender: idle, walk (in-place, note stride length in metres per cycle), run, melee A/B,
   shoot (recoil), hit-react optional, death (1-2 variants). Fixed 30 fps.
3. Exporter script writes one gzip binary (`tyr_<unit>.mesh`): header/version, bone table (name, parent, rest
   local TRS, inverse bind matrix), per-LOD mesh (pos, normal, tangent, uv0, 4x bone idx + weight, indices, submesh
   ranges), per-clip (name, fps, frame count, loop flag, root-motion distance, per frame per bone local pos+quat).
   Do the glTF/Blender->Unity handedness flip offline (negate X, flip winding, v=1-v; see `armoury/Glb.cs:6-9`
   for the exact rule). Write 3 LODs. Optional: also emit APid/APmaskA/APnuv for a later team-colour pass.
4. Textures: BaseColor, Mask (HDRP: R metal, G AO, B detail, A smoothness), Normal; raw RGBA or BC7 blobs.

**B. Sim data (plugin, `Game.SetupBattle` prefix, gated to SP skirmish first)**
1. Pick the donor: a vanilla *infantry squad* close in size/role (e.g. `unit_ork_choppaboy_choppa_default` or
   `unit_nec_warrior_gaussflayer_default`) so footprint, selection, hit zones, melee/ranged combat director and
   reinforcement already behave like infantry. Its `md_*` must exist on the faction slot we ride (our Tyranid
   faction must sit on an existing enum value, see skill notes; IG slot is the free one).
2. `Instantiate` `UnitData` and `Vehicles[0].Vehicle`; rename to `unit_tyr_termagant_default` / `md_tyr_termagant`;
   assert deep copies by `.Pointer`; reset `_skirmishOverrides`; set squad size via `Vehicles[0].Amount`, HP, armour,
   speed, ranges, pop, upkeep; clone and register weapons (`WeaponSharedData`, keep a donor `VisualWeapon` for VFX);
   strip donor upgrade slots/abilities you don't want; `vehicle.Register(); unit.Register();` and verify
   `UnitSimulationData.HasEntry`.
3. Production: clone the donor's `UnitBuildOptionData` + sim data from the chosen structure with a **fixed** GUID
   string, register as in 3.7, or use Lion's `RegisterProducer` postfix. Remove everything on
   `Game.UnloadBattle` / `ServiceGame.CleanUp`.
4. Names via `LocalizeString` prefix; portrait via `ImageBinding.OnPropertyChanged` prefix + `InfoCardViewModel.RefreshSelection`.

**C. Visual overlay (plugin)**
1. Load the `.mesh` once; build `Mesh` per LOD with `bindposes` and `boneWeights`; one `HDRP/Lit` material (or clone
   of the donor's material with our textures), `ValidateMaterial`, `DontUnloadUnusedAsset`.
2. Postfix `VehicleSystem.CreateVisualPuppet` + scan `_puppetsByEntityId` in `VehicleSystem.Interpolate` postfix for
   `puppet.Identifier == "md_tyr_termagant"`. For each: create holder GO under `puppet.Model.transform`, create bone
   GOs from the bone table, one `SkinnedMeshRenderer` (bones, rootBone, generous `localBounds`, donor's layer,
   renderingLayerMask, shadow settings). Hide donor renderers with `forceRenderingOff` while shown; restore on hide.
   Dispose in `VehicleVisualPuppet.Reset` prefix.
3. Per frame: validate owner/model/identifier, fog-of-war visibility, pick LOD (distance or `ModelInstance.LODLevel`),
   then pose: our own sampler (lerp/slerp between frames), layered as idle -> locomotion (phase from root
   displacement / stride length, weight from speed) -> melee (from `_inCombat/_inCoDi`/`CombatSystem.IsInCombat`
   melee) -> shoot (edge of `RangedVisualPuppetWeapon._visualState & Shooting`, aim from `AimTarget`) -> death
   (new: trigger on member death / `IsMarkedForDelayedDeath`, freeze last frame; **untested by anyone**).
   Move the donor's `eff_*` muzzle sockets to our gun bone so tracer/muzzle VFX line up.
4. Never write sim state from this code.

**D. Why not an AnimationClip / WrappedAnimator path [inferred]:** runtime `AnimationClip.SetCurve` only produces
legacy clips (Unity docs), which the game's PlayableGraph of `AnimationClipPlayable`s (Generic avatar, optimized
hierarchy) can't bind to new bones; a real Generic clip+Avatar needs an AssetBundle built with Unity 6000.3.23f1 +
matching HDRP, which no mod has tried. Keep it as a later experiment; the overlay+sampler path is proven in battle.

**E. Team colour later:** either tint per `BattleSlotId` colour (simple), or port Armoury's idea (our own
implementation): create `ArmyPainterModelData` with our AP maps and run `ArmyPainterModelBaker` with the owning
player's modifier stack; the battle-side scope for that stack is unknown and needs ISIL reading.

**F. Test order:** SP skirmish spawn via debug `SpawnUnit` (KillaKans `Trial.cs:116` uses
`Game.SpawnUnit(id, slot, 0, pos, 0, 1, EntitySpawnedSource.Production, 1)`), then production, then AI, then a
private 2-PC lobby with identical plugin sets.
