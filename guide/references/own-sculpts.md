<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/own-sculpts.md. Edit the source, then run tools/sync.py. -->

# Own sculpts of leaders (original characters only)

Public packs get original leaders: own name, silhouette, colours, emblem and gear. New geometry does not make a likeness of an existing
character publishable, so do not sculpt named Games Workshop characters, and do not brief subagents to.

- Place: `art/leaders/` in dow4-factions, on `main`. Design: `docs/avatars-plan.md`. `README.md` = how to use it,
  `build.sh <leader> sculpt|fast|anim|final|look`. Output in `~/.cache/dow4-build/leaders/<leader>/`.
- Rigs with clips and placeholder bodies: `heavy` (armoured biped), `serpent` (tail, wings), `floater` (wings, pole weapon). Copy, rename, write `recipe.py`.
- Path: `recipe.py` (monster-forge `tools/build/kit.py` shapes, weighted to the fixed bones) -> `hero.blend` -> `bake.py` (monster-forge's
  `export_game.py` with patched lines; it asserts that each line still exists once) -> `body.blend` -> `anim.py` -> GLB.
- Prove rig, bake and clips with a capsule on every bone before anyone sculpts: seconds, and it shows path faults early.
- Bake every part apart from the others, or plates take the colour of the trim lying on them.
- Clips were keyed for the first weapons: re-check floor and weapon collisions for each new weapon.
- Budget 50,000 triangles; the stock `spm_primarch_lion` has 54,000 and is the quality yardstick.
- The plugin plays only idle, move, melee, fire and die lists, but each list takes several clips: variety comes from idle_2, melee_3, die_2.
- Nothing goes into a pack before the owner has seen it.
