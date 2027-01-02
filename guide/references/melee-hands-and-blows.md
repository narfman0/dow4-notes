<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/melee-hands-and-blows.md. Edit the source, then run tools/sync.py. -->

# Weapon hand, blows of long actions, leg repairs

- **Weapon in the wrong hand:** `SyncMoves` turns our limbs like the donor's, so a figure whose blade is in the other hand than the donor's cuts with its
  shield or pistol in paired moves while its own clips look right. The donors do NOT all strike with the right hand: right = Bladeguard, Terminator captain
  with sword or hammer, Librarian, Primarch; left = assault intercessors, jump packs, Terminators, the captain with the assault cannon; riflemen use both.
  Measure the pair before turning or mirroring anything: `dow4-factions/tools/blade_check.py [<pack>]` (how far the model's own blade travels as it is and
  mirrored). `tools/hand_check.py` only says which hand holds the blade; weapons on a joint of their own (two-handed axes) are listed falsely.
  Cure for a blade in the left hand: `"leftHanded": true` in `mapping.json` and `sources.json` (a local better model: its own `.json`); the plugin mirrors the
  moves of the donors in `SyncMoves.RightHanded`. A blade in the right hand on a left-striking donor: `"rightHanded": true` in the same places
  (donors in `SyncMoves.LeftStriking`). `"leftHanded": false` means only "looked at". Moves whose mirrored blade misses the opponent stay as they are:
  `tools/mirror_check.py` lists them (`NotMirrored`, `NotMirroredLeft`). A local better model can hold its blade in the other hand than the pack's own (the Howling
  Banshee does): `blade_check.py` shows it with a `*`. A death on film: a pack copy with `hp` 0.12, strong `FOES`, `SyncFilmDeaths=true`. Details: `docs/sync-kills.md`.
- **Proving a visual change harmless in a replay:** `determinism.sh` step B may show no paired move at all (read `sync moves N ... mirrored M` in both
  `factions.log`). Use step H with `GRANT="160 look x y|161 foes <unit> x y 3|..."`, `REC=`/`REP=` with the switch off and on.
- **Before/after of the same blow:** `[Test] SyncFilm=24 SyncFilmOf=<models>`; `PoseLog=true` with `tools/pose_compare.py <run> <run>` for models that must not change.
- **Slow-motion walkers:** a donor's close-combat action can last 4 to 5 s and hold two or three hits. `CodiMoves.Plan` shows one own blow per hit, landing on
  it. The log line `blows <model>` (Census on) gives clip, times and rate; `[Test] Blows=false` is the old way.
- **Effect without a blow:** a donor's action carries effects of its own (`VfxInfo`), started at bones looked up by name in `SyncPuppet._vfxBones`: the
  Redemptor's fist flashes beside a spear. `CodiMoves.Take/Follow` answers those names with a point on our own weapon and hides it when no blow of ours is near.
  `[Test] EffectWatch=9` logs every effect that starts within 9 m; `StrikeEffects=false` is the old way. Census prints each action only once, so judge by film.
- **Long gun in a strike made for a short weapon** hangs from a bent wrist into the ground: `figure.py seat` (fist onto the cuff), then `figure.py wrist`.
- **Infantry muzzles:** `[Test] MuzzleCheck` prints `barrel check`. Points given as fixed metres in `tools/muzzles.json` do not follow a moved gun: measure
  again after any repair. `MUZZLE_ROOT` makes `muzzles.py` read a worktree's own `out/`.
- **Ours beside stock units in one picture:** a copy of the pack without the mapping line for those donors keeps the game's look in the pack's own slot;
  `unit_spm_*` ids spawned in a pack's slot are turned into the pack's.
- **Scurrying legs:** `figure.py legs` puts the legs of a better clip under a trunk; `leg_speed.py` then gives the new `moveSpeed`. Making a model larger
  needs `height`, `moveSpeed` and `runSpeed` times the same factor in `mapping.json` AND `sources.json`, and `tools/muzzles.py --write` again.
- **Melee film:** `tools/muzzle_test.sh` with `FOES=unit_spm_bladeguard_default,unit_nec_destroyerskorpekh_blades_default FOESAT=6 SCENES=fight`. Foes that
  shoot, or Boyz at 9 m, brought no blow. On OrkTest place units at `WHERE="128;-312|128;-326"`: at 104,-296 the camera sits inside an Ork banner.
- New art goes into the main checkout's `out/` together with the pushed tables, never before: tables and models of different states do not fit.
