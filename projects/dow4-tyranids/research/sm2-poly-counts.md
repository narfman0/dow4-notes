<!-- Copy of ~/workspace/dow4-tyranids/private/sm2-poly-counts.md. Edit the source, then run tools/sync.py. -->

# Space Marine 2 against DoW4: triangle counts

Measured 2026-12-26. Our own counts; none of Saber's files are in this repo.

**SM2 characters carry about 3-10 times the triangles of the matching DoW4 unit at full detail, but SM2 ships six
detail levels, each about half the one before. SM2's LOD1 (gaunt) to LOD3 (plain marine) land on DoW4's own budget, so
a conversion can use a shipped level instead of decimating.**

## Full detail (LOD0), triangles

| Type | SM2 | DoW4's own | Our DoW1-era model | Battlesector |
|---|---|---|---|---|
| Line marine with bolt rifle | 163,873 (143,007 + 20,866 rifle) | 15,781 Intercessor | 2,604 Chaos Marine | - |
| Ornate marine, no gun | 269,203 | 56,818 Bladeguard | - | - |
| Hero | 203,642 Titus, helmet, no gun (244,525 bare head) | 46,309 Terminator Captain; 53,951 Lion | 4,334 Chaos Lord | - |
| Light melee swarm | 34,580-45,590 Hormagaunt | 14,496 Choppa Boy | 2,125 Hormagaunt | 6,310 Hormagaunt |
| Largest unit | not measured | 159,142 Knight Castellan | 6,055 Trygon | 17,976 Trygon |

DoW4 unit medians, wrecks left out: Space Marines 22,913, Imperial Guard 32,988, Necrons 37,141, AdMech 42,765,
Orks 44,559, all 141 variants 34,996.

## SM2 detail levels, triangles

| Model | LOD0 | LOD1 | LOD2 | LOD3 | LOD4 | LOD5 | Nearest to DoW4 |
|---|---|---|---|---|---|---|---|
| Hormagaunt, plainest parts | 34,580 | 18,674 | 9,405 | 4,752 | 2,461 | 1,301 | LOD1 (Choppa Boy 14,496) |
| Hormagaunt, all extras | 45,590 | 22,132 | 10,951 | 5,544 | 2,867 | 1,481 | LOD2 (same) |
| Plain marine, no gun | 143,007 | 72,524 | 36,365 | 18,247 | 9,206 | 4,623 | LOD3 (Intercessor 15,781 with gun) |
| Plain marine with rifle | 163,873 | 82,946 | 41,567 | 20,992 | 11,100 | 6,517 | LOD3 (same) |
| Ornate marine, no gun | 269,203 | 136,765 | 68,767 | 34,240 | 16,986 | 8,393 | LOD2 (Bladeguard 56,818) |
| Titus, helmet, no gun | 203,642 | 101,121 | 49,929 | 24,709 | 12,381 | 6,217 | LOD2 (Terminator Captain 46,309) |
| Bolt rifle with scope | 20,866 | 10,422 | 5,202 | 2,745 | 1,894 | 1,894 | LOD3 |

Bones: Hormagaunt 57, Titus 193, marine 238; DoW4 Intercessor 115.

## What this means for conversions

- Start from LOD1 for gaunts, LOD3 for line marines, LOD2 for heroes. How these levels look at DoW4's camera
  distance has not been checked.
- No SM2 model has run in our plugin, which poses every joint on the CPU: test one squad for frame rate first,
  above all with the 193- and 238-bone marine rigs.

## Where the numbers come from

- SM2: the sample models in Saber's own Mod Tools (Steam app 3856330, 2.7 GB, installed on `ai`), not the game's
  files: `ModelConverter/PremadeTemplates/{cc_hormagaunt,cc_titus,cc_sm_constructor_soldier,wpn_bolt_rifle_01}.blend`.
  Counted by `tools/sm2_counts.py` in dow4-notes.
- Characters are kits of parts. The marines are assembled by us from the constructor file and checked by eye in a
  render; other loadouts differ. Left out: collision and cloth-simulation meshes, and `hormagaunt_caps` (39,198
  triangles, gib material).
- Titus's head (59,536 at LOD0) comes from the templates; tutorial 05's `cc_titus.gltf` has a swapped 3,102-triangle head.
- **Not measured:** Termagant, Warrior, Lictor, Ravener, Zoanthrope, Carnifex, Hive Tyrant and all Chaos units. They
  are only in the full game, which is on `9900x` (unreachable on this date).
- DoW4: LOD0 of the exported GLBs in `~/workspace/dow4-assets/out/glb`, weapons included. DoW1-era and Battlesector:
  `out/glb` and `out/battlesector` of the pack repos.
