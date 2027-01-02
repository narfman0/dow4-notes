<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/tripo-avatars.md. Edit the source, then run tools/sync.py. -->

# An avatar (or other big single unit) from a Tripo model

Finished example: `art/leaders/bell_giant` in dow4-factions (The Last Toll). Commands in order and traps: `art/leaders/README.md` there, "An avatar from a
Tripo model". What holds for print kits holds here too (`print-kit-avatars.md`: paint shares, film, chains).

- **Tripo visibility and plan are settled, never ask about them again** (the owner, 2027-01-01: "Everything is private, dont ask again"). It holds for all models made with his account, new ones too; no card, review or
  release waits for it. Background: Tripo gives ownership only for private models made on a paid plan, and the connected tools show neither.
  Ask `tripo_list_model_assets` for small pages: every entry carries a long signed link and 50 of them flood the context.
- A finished figure for an EXISTING faction is kept aside until that whole faction is swapped (`task-board.md` "Own art"); avatars, which add a new unit, go in one by one.
- A Tripo GLB is one closed skin of about a million triangles in one pose, with good 2k pictures. Do not model or paint it again: take apart, rig, bake down.
  Tripo's own segmentation, rig and low poly were not needed; they cost the owner's credits.
- What shall swing (bells, flail, cloth, jaw) has grown into the body. Cut it free along the least seam (`onepiece.cut`, minimum cut: folds and colour edges are
  cheap to saw). Thin chain links never part cleanly: throw them away and make new ones.
- Blender's bone heat fails on such a skin. Skin weights go by the way through the flesh (`weights.py`, voxel grid and scipy, needs `~/.cache/tripo-venv`).
  A fat trunk needs its bones spread to the flanks (`WIDE`), else a raised arm pulls the belly up.
- Welding leaves folded and double faces; ONE of them stalls Blender's thinning for ever without a message. Drop them first.
- Threads of moss between arm and flank tear when the arm goes up: find them by thickness, cut them, then drop loose crumbs under 5000 faces.
- The pictures come out too dark and even from 105 m: lighten the skin, push one strong colour. Army colours need large places: give pads and straps a coat.
- Keep blows forward and down: `anim.py` prints the width of every clip, the narrowest passages are 14 m.
- Give the avatar a standing effect that fits its god and is there at all times, idle included, not only in blows: the owner wants the Death Guard one to give off green
  pestilent fog. No code needed: a line under `aura` in the pack's `effects.json` (`dow4-factions/docs/effects-plan.md`; example: dow4-death-guard). Plan it with the model, propose one for each
  sister avatar, and show it in the film from the game camera and from the front close by: it must not hide what the model is about (`WHAT=fog tools/avatar_film.sh`).
- Avatar and sacrifice building are judged apart: show each clearly in the film and ask about each. A "no" to the building does not hold up the avatar, and the reverse.
- Films: `WHAT=whole|blows|passage tools/avatar_film.sh`. Film fights from the front (the interesting side is the belly). Killed in the middle of a paired blow he strikes on for up to 8 s and then
  falls: that is the game, not a fault; film long enough.
- Look for things drawn for one frame with a script (a frame unlike both neighbours), not with a 4-a-second sheet, which misses them. Then check the game's own screen of the
  same frame: the donor's red barracks that flashed as a building fell was the film camera's timing, never seen by a player (`unit-film.md`, "A fault that lasts one frame").
- A building from a Tripo model: worked example `art/leaders/obelisk_ring` (dow4-factions): sawn by planes, lids where a cut shows, plain
  rock behind the shells. What lights up is a second bright surface on its own bone that waits inside the part and grows (`"fill"` moves or enlarges joints). Parts that
  come out of the ground must start deeper than the tallest thing on them, else its top lies on the ground.
- Judge a building's front in the order pictures (`shot`, the player's camera), not in the film: the film camera stands elsewhere. A round building takes
  `"front": "camera-round"`, a square one `"camera"` (quarter turns: at 45 degrees its front can end up sideways).
- `bursts` in `effects.json` recolours only what is on the donor model's own list. The red flash of a debuff on the enemies comes from their stock models and stays.
- Render the Tripo GLB and the finished body with one camera and height for the owner's sheet; it also shows at once whether colours were lost in the bake.
- A run that stays in `Starting` with `the match did not start within 5 minutes` and 0 ticks never left the lobby: not the model; box_away holds its place for
  30 minutes. Look at `status.json` on that machine after 10 minutes, then run it again.
  The hang comes in pairs: two games that start on `mars` in the same second both stop while loading. The game does not quit by itself then. End your OWN run with
  `kill -TERM <pid of your box_away.sh>` (it cancels and cleans up there) and start it again, instead of waiting out the 30 minutes.
- `box_away.sh` has printed its summary before the film pictures are all copied back. Start `stage_film.py` only when its process has ended, else the film lacks its end.
- **The film cameras draw in the plugin's turn of a frame and both miss and invent faults that last one frame.** For a death, a fall or a swap of models look at the player's own screen:
  `PlayerOrders` `turns <name> 9 130` right before `fell`/`raze` writes a PNG of every frame (`factions/player_<name>_<frame>.png`); compare each with both neighbours. Found that way: a flash over the
  whole screen 6 s after every avatar's death that no film had shown, and an odd pose in the film that the game never draws.
- What must be gone before the player sees it, although the game makes it after the plugin's turn: do it in `Canvas.willRenderCanvases` (`Stages.Late`). `Application.onBeforeRender` is stripped, a hook on `LateUpdate` has a jump in its first bytes.
- Price of an effect that stands always: table files `effects_<x>.json` in a test copy, `own table x` switches them at once (no `load`), `frames` of 6 s over quiet ground on `ryza`: windows differ by under 0.1 ms.
  Put `wait 4` between `frames` and `measured`, else the next window overwrites it. Large fires with light cost 0.5 ms each, without next to nothing and the same look from the game's camera: `"form": "light=0"`.
- A standing effect on the avatar has to be looked for in the picture of the game's camera: smoke at `size=0.3` was in the log and could not be seen from anywhere.
  `"joint"` in an `aura` line lets a joint of the model carry it, so that it stays on the body in a blow.
- At the game's lowest effects setting no effect of ours is drawn (`PICTURE="... low"`): what a building's meter shows has to be in the model too.
- Thin a million-triangle model with `art/leaders/thin.py` (250,000) before recipe and bake: at full size the job runs out of memory on `srv` and takes 18 GB on `ryza`.
- A wall or other thin shell that is sawn apart: close its edge with `piece(..., inner=)` (`skin.py`), a strip into the middle of the wall. The usual fan to the middle of a hole
  draws sheets across the room. Example of a round wall in pieces with lights: `art/leaders/mirrored_theatre`.
- Pieces that touch at the start of a fall blow apart when rigid bodies meet each other: let each meet only floor and plinth, and tip what stands lowest by rule.
- Bright surfaces look far paler in the game than in Blender: a light floor and lit panes came out white. Judge them in an order picture and darken before the long film.
- After his yes to an altar's model: `WHAT=model tools/altar_test.sh <pack worktree> <run folder>` shows in one match of 4 min what the film lacks (a site destroyed half built, a computer player's own
  altar, saved and loaded while half full). Before calling a flame or smoke beside a building a fault, look at the same place in a match without the building: it can be the map's own.
- A pack's general `"damage"` line for `bdg_*` in `effects.json` puts fire at places meant for closed blocks: over an open building (stage, ring, vat) it hangs in the air. List the other buildings
  there by name and give the open one a line of its own, with places measured off the GLB (`at` = metres right, share of height, metres forward). Look at it at 30 % health (`PlayerOrders` `hurt <bdg id> 0.3`).
- Merging after the owner's yes, with sister avatars landing at the same time: cherry-pick only your own commits onto `origin/main` (shared ones are there already under other ids), keep both sides in
  `art/leaders/README.md`, `docs/pack-credits.md`, `docs/avatars-plan.md`; for `docs/status.md` take main's rows and add your name again. Play the match only after `main` has been fetched once more.
- `publish_viewer.sh <race>` leaves out the working folders (`EXTRA`): bring `leaders/<name>` and the Tripo original up to `_files/_leaders-work/` too.
- `BHEAD=135 tools/avatar_film.sh` films the building from the player's side; the default looks at its back.
- A wait loop with `pgrep -f <text>` inside the same command finds itself and never ends: wait for the result file instead.
