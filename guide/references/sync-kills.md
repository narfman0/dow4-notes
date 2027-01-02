<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/sync-kills.md. Edit the source, then run tools/sync.py. -->

# Sync kills (Combat Director, "CoDi") and donor moves on pack skeletons

Mechanics write-up: `dow4-factions/docs/sync-kills.md`. Code: `plugin/SyncMoves.cs` (puppet hook, donor rig, retarget, death),
`plugin/SyncFilm.cs` (test camera), hand-over in `plugin/Overlay.cs`; probe and offline retarget prototype in `spikes/synckill`.
Strikes of models that cannot show a paired move: `plugin/CodiMoves.cs`. Offline check of every model: `tools/sync_check.py`.

## How the game does it

- Pairs are matched by sorted tag lists in `<model>_sync_combat` (`PlanningModelData`), never by unit or faction. A pack unit on a
  donor therefore already takes part in sync kills in the simulation; only the overlay's picture has to be made.
- `VisualPuppetController` is not driven during an encounter, so the overlay sees only "moving". Read `SyncPuppet` (postfix on
  `UpdateFrame`): `_model` 0x28, `_sharedState` 0x48 (`PlayingAction` +0x100), `_stateFlag` 0x3C8. Read raw: the interop getters box the
  whole struct.
- Take clip and time from the animator, not from the action: `ModelInstance._animator` 0x50, `_currentlyPlayedClipInstanceId` 0x50 in it
  (`Resources.InstanceIDToObject`), `WrappedAnimator.GetTime()`. The puppet also plays turns, idles and transitions the action does not name.
- `CanDie == Dying` means the model MAY die in this move; damage decides. Treat it as a death only when the entity is gone or the corpse
  switch happened.
- Corpse switch: `_stateFlag & 1` and `_model` now holds the corpse object (`cha_*_corpse*`). Follow the puppet through it, and hide
  exactly that object's renderers (give them back afterwards, it is pooled) instead of searching for corpses nearby. Keep the last move shown
  on the record: the donor object can go a frame before or after its puppet, and a link dropped then falls back to the ordinary death clip.
- Record the unit's position, rotation and scale every frame of the move, and put the dying model back from that record. When the overlay
  hears of the death the donor is already pooled at 0,0,0 with scale 0, and unparenting the holder with "keep world position" keeps exactly
  that: the model vanishes. Some deaths have no corpse object at all, so following the corpse alone does not cover them.
- After the switch the corpse plays its OWN clip (most dying moves have one, `<move>_KDb_NN`), often flung for metres. Read clip and time from
  the corpse's animator the same way and turn that clip; going on with the donor's move makes the body slide along the ground lying down.
- A unit killed while it lies knocked down (`reaction_KDb_idle` / `reaction_KDc_idle`, `CanDie` None) has to stay in that clip: an ordinary
  `die` clip starts standing, so the body pops upright first.
- The game leaves more of the donor than the corpse object: 1-2 s later a final corpse (`CorpsesManager.TrySpawn`; its parts are ECS entities,
  so no Renderer search or `forceRenderingOff` finds them), limbs by TWO routes (`VisualPuppetCorpseHelper.SpawnFragments` at the switch,
  `DestructiblePartsVisibilityHandler.SpawnCorpseFragment` while the corpse clip plays) and armour and weapons (`SpawnDebris`, pooled
  GameObjects). Stop or hide them at those calls, for our units only: stock units keep their gore.
- Decide whose piece it is by the entity whose puppet drops it, not by distance: prefix `SyncPuppet.UpdateFrame` and `TrySpawnCorpse`
  (entity 0x70) and `ReactionVisualPuppet.SpawnCorpse` / `SetupAnimatedCorpseSpectacle` (0x60) and remember it while they run. Distance rules
  failed every time: a weapon in an outstretched hand is a metre off, and a stock enemy dies closer than that. `Destroy` of both classes
  starts with a jump and must not be hooked. Set the hidden flag again each time a pooled piece is handed out.

## Ordinary deaths (shots, blasts): `ReactionVisualPuppet`, type Killed

- The game swaps the soldier for a corpse object at once and keeps it about 1 s. `plugin/Felled.cs` knows these objects; the model falls on them without hanging under them,
  because the object is switched off a frame early and `HideCorpses` hides everything below a root named "corpse", our own mesh included.
- Loose pieces (`SpawnDebris`) are drawn by the entity renderer: keep `ArmyPainterDestructible.SetVisibility(true)` from running, `forceRenderingOff` does nothing. A log line "ours True" only
  says whose piece it is, not that it is hidden.
- A dead member's entity can outlive its picture: never decide "no body" by asking whether the entity is alive, in fog or parked.
- Test: `tools/fall_test.sh <pack> <repo> <out> <unit>...`, `tools/fall_read.py <out>`; `FallAtOnce=false HidePieces=false` = the old way. Look at EVERY film frame of the fall (a model missing for
  0.25 s did not show in a sheet of 16). Log lists are capped: in a whole match go by the counters in the status line, not by counting lines.

## Vehicles (walkers, tanks, bikes, and commanders who are vehicles in the data)

- The unit is gone from the simulation at once, but the vehicle's own entity and object stay 2-16 s for the wreck animation, so "entity gone"
  is far too late as the moment of death. Hook `VehicleVisualPuppet.StartDestruction` (entity 0xF0, wreck type 0x1CC, seconds 0x1D4).
- With the explosion the game puts a `<donor>_destruction_set` there: a real obstacle until destroyed. It is drawn by the game's entity
  renderer through `ArmyPainterDestructible.SetVisibility(true)`; `forceRenderingOff`, `enabled` and `SetActive` on its renderers do nothing.
  Skip that call for ours, leave the obstacle alone and let our body lie there while the object is active.
- Those objects are pooled: judge a hidden one anew on every use, or a stock wreck disappears later.
- When something stays visible, look for a component that hands it to the entity renderer before trying more renderer switches.
- Test: `tools/death_test.sh <out>` + `tools/death_sheet.py <out>` (dow4-factions; films per donor in one launch). A clean log said "not drawn"
  while the wreck stood in the picture: judge by the sheets. List and times: `dow4-factions/docs/vehicle-deaths.md`.

## Showing a donor move on another skeleton

1. Full donor skeleton: instantiate the live donor's Animator object under an INACTIVE parent, destroy its scripts and any `fac_*` children,
   call `UnityEngine.AnimatorUtility::DeoptimizeTransformHierarchy_Injected` (resolve the internal call, pass `m_CachedPtr`). Never on the
   live donor. One rig per avatar.
   A corpse is not optimized, so a copy of a live one stands in the pose of that moment, not at rest, and every limb turned from it is bent.
   Check left/right symmetry of the rig's rest pose (0.000 m when right) and take the corpse's rest pose from its loaded prefab. Do not
   borrow the donor's: an Ork corpse rests with its arms 33 degrees off the Choppa Boy's. Look the prefab up among the `Animator`s
   (`Resources.FindObjectsOfTypeAll`, about 15 ms); going through all GameObjects froze the battle for 0.7 s.
2. Set `applyRootMotion = false` on the copy. It inherits whatever the live donor had, and that decides whether the travel lands on the
   copy's object or on its `ROOT` bone.
3. `AnimationClip.SampleAnimation`, then read bones relative to `ROOT`. The game moves the unit itself, so any travel left in the pose
   slides the body metres off the unit.
4. Turn the bind pose limb by limb to the donor's, then give each mapped bone the donor bone's rotation change; hips by leg length ratio.
   The deoptimized rest pose equals the donor's bind pose, so no bind matrices are needed from the game.
5. Bake per (avatar, clip, model, height) into an ordinary `Clip`, each frame on first use (about 0.1 ms), and play it through the normal
   sample/apply path. Cut between two moves of a chain, blend only on entry and exit, as the game does.

- Look at what the player really sees before choosing a skeleton: `out/override/models` stand-ins replace the packaged model and bring other
  skeletons (Dawn of War III `root_m`/`hip_l`, Guardian `*_lores*`, Space Marine 2 `*SHJnt`). Add a family to `Skeleton.Families`;
  `bip01` covers only the Ultimate Apocalypse models. Test with `OVERRIDE=1`.
- Sicarian donors lack the common donor bone names and need a table of their own.
- Commanders and walkers have no `VisualPuppetController`; a filter on it leaves them out without a word.
- Check the bind pose against the idle pose before turning limbs from it. Some stand-ins are skinned part by part in different places
  (joints doubled as `..__bind24`); turned from there the skin tears. Use the first idle frame, and do not turn its facing.
- A humanoid bone set is not enough: riders, crews and things on discs have one too. Test that hips are over knees over feet near the ground.
- Beasts with a hunched back: standing, keep the hunch; lying, lay the trunk down in one piece, else the back stands off the ground.
  Tails trail away from the head.
- Loose parts on the root (skirts, capes, staffs): measure in the model's own idle and melee clips how far they wander from the hips.
  Up to 6 % of the model's height hangs on the hips, about 25 % is a held weapon; it goes to the hand that is nearer on average, since some
  models change hands in a blow. Names do not decide it: `punisher` and `bone09` are weapons. Read every `loose parts X > Y` log line.
- Survey ALL packs' models, stand-ins included, before setting a threshold or a rule: the one that fits the two known cases put a cape
  in a hand.
- UA `sync_kill_*` / `sync_death_*` clips do not line up with stock victims; use them pack against pack only.
- Models with no humanoid skeleton: `CodiMoves` plays own strikes, `SyncMoves.Own` only falls, lying and getting up. Do not add a second
  strike path.

## Testing it
- "The Playable is null" from `WrappedAnimator.GetTime`: no clip loaded yet. Test the handle at `WrappedAnimator` +0x58 first. The `status:` line counts
  `waits` and `faults`; a log limited to N lines per run says nothing about how long a fault lasted.

Order: `tools/sync_check.py` (offline, all models) -> `tools/sync_fight.sh <run> <pack id>` (`OVERRIDE=1` for stand-ins, `DRY=1` to
preview) -> read the log counters -> `tools/sync_film.py out.png <run> <film>:<frame>,<frame>...` for close-ups -> look at them.
After the last code change or merge, rerun the packs that change touches; name the ones not rerun in the report.

- Read `factions.log` with `grep -a`: a block of zero bytes in the copy makes plain grep print only "binary file matches", which looks
  like an empty run.
- Flat red and cyan patches in films are the game's outline of hidden units, seen by the film camera only. Compare with a screenshot of
  the real view before calling anything in a film a fault.
- `body off` is measured at the first joint, so a model on its own clips (Carnifex lunge) reads 1.5 m and more without being off its unit.
- Frame cost: the Census `pace:` lines split the frame time and the share of this code. Compare a run with `General.SyncMoves=false`, but
  judge by the measured share: two runs of one setup differ by more than the feature costs.
- Stage a melee with `SpawnUnits` / `EnemyUnits` at `SPEED=1`, `PICTURE="1920x1080 medium"`, `SyncFilm=<n>`: films of killing and dying moves
  land in the run's `factions/film_NN_*.jpg`, with a log line per frame. For deaths the pack side must LOSE: give the enemy heroes and elites,
  equal squads produce almost none.
- Deaths per run vary a lot (1 to 16 with the same setup). Use `SyncFilmDeaths=true`, which moves the camera to a unit the moment it dies;
  a camera that starts on moves a unit MIGHT die in comes home with survivors.
- Limit a capped diagnostic log to events near pack models (`Overlay.NearestAt`). Stock Orks dying across the map used up the whole quota
  before the first event that mattered.
- Crop and enlarge the film frames around the body before judging. Contact sheets hid a shoulder pad and a severed arm that lay on it for
  about a second.
- Judge by the `body off` figure (body to unit distance, about 1 m at most in a lunge) as well as by eye: in a crowd a body metres off its
  unit looks like just another fighter. Exactly 0.00 on every frame is a fault, not a perfect fit: the model is scaled to nothing.
- To show that a move on an exception list (`NotMirrored`, `NotMirroredLeft`) really stays as it is: two runs of one staging with `PoseLog=true`, one with
  `RightHanded=false` (or `LeftHanded=false`), and compare the checksums in `poses.tsv` by model, rig, clip and frame: the listed move must be the same, all others differ.
- Which paired moves come up is chance: five launches with Celestians never played one given move. Variety comes from EVEN fights (equal numbers of Bladeguard, assault
  intercessors, Choppa Boys) in waves of `foes` orders with `HumanPlayer=true`, before a fixed `look`, at speed 5: 26 kinds of moves in one launch, uneven ones gave 12.
  Do not chase a single move for more than two launches; say that it was not seen.
- `determinism.sh` takes no `OVERRIDE`: for a local better model put it into `out/models/override/` of a pack copy and point `PACKS_FROM` at the folder of copies.
- A log line saying a death was taken over proves the hand-over, not the picture. Watch the film from the fall to at least 3 s after it
  before telling the user that deaths work: a vanished model and the late donor corpse both came with a clean log and 0 plugin faults.
- The follow camera must stand still while filming; the game drops puppets the main camera no longer sees.
- When a fix makes the symptom go away, check that the run exercised it (a counter in the status line). Copied live state differs between
  runs, so a clean run can be luck.
- Static reading of the ISIL got root motion wrong. Probe before building on a view-side claim: `SPIKE=<build dir>
  SPIKE_FLAGS="on=1 deopt=1" tools/boxmatch.sh ...` installs a probe plugin for that run only.
- Pictures for the user: say whether it is an offline render or the game, and send game footage as soon as there is some.
- Spawn units for the slot that plays the pack: units of the wrong slot fight without a pack model and the run tests nothing while it
  looks clean. Check that `sync moves <n>` is above 0.
