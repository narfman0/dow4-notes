<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Models and animations

Extraction pipeline lives in `~/workspace/dow4-assets` on `ryza` (private, game
data, never publish; README there). `src/Base` = rsync of
`Addressables/Base` (59 GB). Steps: `tools/index_bundles.py src/Base
index.jsonl` -> `tools/catalog.py` (units.json: 157 variants) ->
`tools/list_renderers.py` (renderers.json) -> `tools/ap_archetypes.py` ->
`tools/export_units.py [--faction F] [--only v1,v2]` (out/glb/<fac>/<variant>.glb
+ .json report). GLB is the one deliverable format (user's choice). Then
`tools/validate.py`, `tools/previews.sh`. validate flags ~27 files whose
clips move the whole body far away: that is root motion (paired-kill
victims thrown, ui talking head offset), not corruption.
The exported pack is also served on the LAN (see the `(private)` section at the
end). Python =
`~/.cache/unitypy-venv` (UnityPy, numpy, pillow; keep it out of scratch, which is pruned); Blender via `tools/blender.sh` (`env -i`, strips
the Hermes venv so Fedora's system numpy/cattrs resolve — the glTF exporter needs them; clearing only
PYTHONPATH/VIRTUAL_ENV with `env -u` still fails with ModuleNotFoundError numpy).

Why a custom exporter (AssetStudio/AssetRipper give empty rigs):
- Root prefab `<pkg>/<unit>/<variant>/prefabs/<variant>.prefab` has the
  Animator + Avatar but Optimize-GameObjects is on: only exposed
  transforms exist and the `main` SMR has no mesh and no bones. A
  MonoBehaviour `_entries` lists renderer slots (`_renderer`) with LOD
  prefab GUIDs; the mesh comes from `<variant>_<slot>_LOD0.prefab` (or the
  unit's `_base` folder, e.g. termcptuniq). Skip `*remains*` slots.
- Full skeleton = Avatar `m_AvatarSkeleton` (parents, `m_ID` path hashes)
  + `m_TOS` (hash -> path) + `m_DefaultPose`. Mesh `m_BoneNameHashes` and
  clip binding paths are those same path hashes. Default pose != bind pose
  (2 m off): use inverse bindposes as rest for weighted bones.
- Some vehicles are rigid-skinned (BlendIndices dim 1, no weights: weight
  1) or MeshFilter parts (attach to nearest exposed ancestor bone).
- Clips are plain `.anim` per variant folder (`motion/`, `sync-combat/`,
  `codi-*`); no AnimatorController (game drives Playables). Sergeant/alpha
  variants have none: borrow the sibling's. Decode mecanim: streamed
  (hermite coeffs per key, eval `((c0*dt+c1)*dt+c2)*dt+c3`), dense, constant;
  curve index order streamed -> dense -> constant over genericBindings.
- Textures: unit-level army-painter atlas `shared/<unit>_LOD0.asset`
  (`_material` -> HDRP BaseColor/Normal (DXT5nm: X in A, Y in G)/Mask);
  units without one share by `md_<variant>.asset` ArmyPainterArchetype.
- Unity->glTF: mirror X (t.x, q.y, q.z negate; S*M*S matrices; flip winding).
- One shared glTF skin over all skeleton nodes so Blender makes every node
  a bone (else eff_/aim nodes become empties and FBX gets 8x the takes).
  In Blender 5 pick the action slot `OB<armature>`, not `slots[0]`.
- Processes over ~4 GB RSS got OOM-killed in the Hermes scope: run big jobs
  via `systemd-run --user --scope -p MemoryMax=12G`.
- 3 huge bundles (3.5-7 GB) are only movies.

Probe notes:

- Unit art is plain Unity: `Addressables/Base/*.bundle` (494 bundles,
  59 GB, hashed names, plain `UnityFS` 6000.3.23f1, no encryption) plus
  per-biome `biomes/<B>/Addressables`. `strings catalog_base.bin` lists the
  asset names (2333 `.anim`, prefabs, fbx; `SE_1vs1_*` = paired sync-kill
  clips) for mapping names to bundles.
- Units render as GameObject "visual puppets" (`ModelInstance` pool,
  `VisualPuppetController`, `Dow4.Gameplay.Puppet.Standalone`), animated by
  `KingArt.Animations.WrappedAnimator`: a PlayableGraph of
  `AnimationClipPlayable`s + AnimatorControllers. ECS is the sim and terrain
  only. Hook point for swapping clips at runtime: `AnimationClipPlayable.Create`
  callers / WrappedAnimator.
- Bundles hold `Avatar` (all Generic, not Humanoid; 45-250 bones, names in
  `m_TOS`), `SkinnedMeshRenderer` (bindposes, BlendWeight/Indices channels),
  `AnimatorController`, mecanim-compressed `AnimationClip`s (streamed/dense/
  constant, 60 fps, binding paths are CRC hashes resolved via the Avatar).
  Prefab bundles reference other CABs: load a faction's dependent bundles
  together or PPtr deref fails.
- Bundles with one `<unit>_LODn_Mesh` + `_APnuv/_APmaskA/_APid` textures and a
  `_meshDataTexture` MonoBehaviour are Army Painter data, not the rig.
- UnityPy reads Unity 6 packed vertex channels wrong (normal channel
  dimension 52).
