<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/parity-check.md. Edit the source, then run tools/sync.py. -->

# Parity check: one pack against the others

## Order

1. `/usr/bin/python3 scripts/pack_parity.py [race ...]` (this skill): commanders, models, clips, cards, schemes, voices, names, triangles, meter word side
   by side. Compare with packs on the SAME donor first; then read the tables behind each number that stands out. A worktree's suffix works as a race
   (`tyranids-<topic>`).
2. From the tools checkout, for the pack and two siblings: `pack_check.py ../dow4-<race>` (with `SPEECH_ROOTS`), `aim_check.py ../dow4-<race>`,
   `die_check.py ../dow4-<race>`, `sync_check.py <race>` (a bare name). A sibling with the same warning shows whether it is a fault or normal.
3. Turrets: `aim_check.py` also catches a gun modelled facing backwards, which is easy to miss in still pictures. Settle it with a
   front/side/top render, then `"front": 180` in that `aim` entry, in `sources.json` as well as `mapping.json`, or the next redraft drops it.
   A whole model that walks tail first: pose its `.tyrm` and read where head and tail lie (`load`/`pose` in `tools/remake/tyrm.py`; import only
   the part above its last loop, which expects tank joints). Head at +Z = already right, so no `yaw`; compare with a model known to be right.
   Correct `yaw` in `mapping.json` AND `sources.json`, in every pack that borrowed the model. The census line `facing ... moves BACKWARDS`
   compares the holder, `yaw` included, with the travel direction and never looks at the mesh: `yaw` 180 always reads about -1 and 0 about +1,
   so it neither finds a backwards source nor proves a fix. Showcase photos follow the holder too and look right on a wrongly turned model.
   Proof = the unit seen moving.
4. Texts: compare `names.json` `prefixes` with a sibling's after replacing the pack id by a placeholder: keys only the sibling has, and names
   still identical to the pack it was copied from.
5. In-game half from existing logs, no new run: `decided` matches in `out/runs/*/match.md` (squads and kinds against same-donor packs with the
   same enemy level), `STRIKE` lines with and without `SyncParent` (paired kills), `voices <id>: lines played`.
   0 voice lines in one run is not a fault yet: see which units were on the field (some are mute on purpose) and read the pack's other runs.
6. Only what no log answers gets a run, usually a commander's fall (`references/unit-film.md`, the tiny `hp` rule) and the HUD on the player's own
   slot: a `hud` block in `pack.json` proves the tint, not the pictures.
7. Usual gaps of a new pack: leaders and weapon variants sharing the trooper's model, few voice sets, research and hero upgrade names, listening
   post stages. Report them as gaps with the others' range; a fault found in ANOTHER released pack is reported, not changed on the side.

## Donor name still on the Ork meter

- The word on the meter and the emblems are pictures, not text: tooltips can all be right while the meter says WAAAGH! in the pack's tint, and
  `text_check.py` stays clean because it reads texts only. Look at a screenshot.
- Every Ork-donor pack needs BOTH `"word"` (7 letters) in pack.json `hud` and the pictures of `tools/make_hud.py` in `out/hud/<id>/`.
- A `localArt` pack loads art only from `override`, so its pictures must come out of the local conversion (`out/override/hud`). Look on main for
  `make_hud.py --local` and the meter section of `pack_check.py` before writing them again.

## "Why does it still say X, did we regress?"

1. Settle three builds apart, since they can differ: tables and art on main, the public zip, and what he has installed (his `factions.log` and the
   pack folder there, read-only). Say which of them shows the fault.
2. Find the commit that removed the asset or its table entry (`git log -S`), and look in the art folders of the archived zips, before calling it a
   regression or a step that was never done.
3. An art-source migration is the first suspect: it deletes old files by folder and brings back only the kinds its converter knows.
4. Fix it together with a check that fails on the missing asset, else the next migration loses it again.

## Adversarial review

- Separate read-only reviewers, each told to disprove one claim: what the player sees and hears; gameplay and AI; install, conversion and packaging,
  the public zip included. Give each two sibling packs on the same donor to compare with.
- Give the gameplay reviewer these questions, since AI matches and table checks pass over them: what do random drops and stratagems land, do the computer player's upgrade lists name
  the pack's own copies, does the simulator's roster still hold retired units, do all buildings have a model of their own, which class (`tag`) has each big unit. A living creature counts as
  a monster, not a vehicle (owner), its bought-weapon copies included.
- Report in three groups: fixed and seen in a match, fixed but not seen, and choices for the owner (a new unit, a changed class) with a recommendation. Limits of the art source are named as such.
- Start them early and fix the known fault meanwhile. Check every finding against the files before it is reported, fixed or put on the board.
