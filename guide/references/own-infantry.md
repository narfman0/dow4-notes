<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/own-infantry.md. Edit the source, then run tools/sync.py. -->

# Infantry of our own (model, skeleton, clips), from a description

Pipeline and scripts: `dow4-factions/art/infantry/README.md`; plan and the faction switch: `docs/own-art-plan.md`. Work folder `~/workspace/dow4-own-art/<faction>/<model>/` (`NOTES.md` there = state).
The path works up to a match (walk, fire, fall on film). A figure that works can still be refused for its design, so that comes first.

## Design first

Model, skeleton and clips cost far more than a picture, and the first figure of a faction sets the pattern for all its others.

1. Write three clearly different descriptions from our own words (no pictures of official miniatures, other games or the current models as input) and make one design picture of each.
2. One sheet: the three from front, back and the game's camera height, beside today's figure, plus a row of black outlines on grey at the size of the normal camera. Whoever cannot name the faction from
   that row has a generic soldier in faction colours: redo it before the owner sees it.
3. Put to him: which one, or which parts, with your pick, the weak point of each and the credits used and expected. Build only after his choice.
4. What carries a faction, in this order: outline (headgear, backpack, things that stick out or hang), stance, broken symmetry, worked surface (layers, cracks, faces, runes, trophies), then paint and wear.
   For Chaos: tall uneven horns, tusked or screaming helmet, glowing eyes, rack of spikes and skulls, torn banner, mismatched barbed plates, chains, hides, mutation, corroded toothed weapon, hunched with the weapon low;
   black worn to bare metal, tarnished gold, dried blood, bone, soot.
5. A squad of irregulars is not uniform: plan two or three heads and backpacks when the limits allow.
6. Refused for its looks: a new design from step 1, not horns on the old body. Keep the clips and the skeleton that still fit, and hold the sister figures until the new design has his yes.

## Building it

- Tools for the design sheet: `art/infantry/design/` (`draw.py`, `today.py`, `sheet.py`; run `sheet.py` with `~/.cache/tripo-venv/bin/python`). Machines and walkers go through the same design step as figures: designs, a model draft of each,
  and a mix of the best parts as one more choice, all beside today's model. Send the design pictures in a row of their own as well: the drafts are plainer, and he would judge the design by them. Name what the build
  will repair (chrome-bright claws, bluish armour, hard joins) and where the build changes the character of today's model (bulkier, higher).
- One picture with three views (front, back, from above) keeps a design consistent and costs one picture of the monthly Gemini limit, which all sessions share: look at `gemini-spend.json` first, and when what is left does not cover this figure plus one retry, ask him for a higher limit in the SAME message as the design question. Put render style and stance first in the words.
  An edit changes surface, never the stance, and leaves winged badges on guns: draw again from words instead.
- From the game's camera only what rises above the backpack makes the outline; a swollen arm is a lump, horns vanish against the backpack, rust on black sinks into dark ground.
- Draw the figure without its weapon and the weapon by itself. Fused equipment cannot be led by the hands nor dropped in a fall.
- `tripo_segment_model` (detailed) gives numbered parts; write by eye which part hangs on which bone. Plates then stay stiff.
- `tripo_text_to_motion` gives skeleton-only motions, reusable on every figure: one action per motion, not five in one file. 20 credits each by the public table (`www.tripo3d.ai/product-doc/studio/getting-started/pricing-credits`, readable with curl). The MCP tools report no charges: say that a count comes from the table.
- Long coats need no bones of their own: weight the cloth below the belt to the thighs (left and right half blended over the middle), ask the generator for a slit in front AND behind. Separate coat bones let more thigh through. Method and count: `~/workspace/dow4-own-art/krieg/trooper/src/{coat,measure}.py`.
- A new figure on an old converted skeleton (rider and horse on the Rough Riders'): give it its own joints under the old bone names and apply each old bone's turn from rest plus its own shift (`~/workspace/dow4-own-art/krieg/rider/src/{clips,fit}.py`). Falls need mending afterwards (sinks, tears). The clips keep their maker's credit.
- Measure before looking: helmet height against the old figure in idle, run and fire (generated soldiers stoop), largest turn per frame of every bone (flips), lowest place of the skin.
- Look at the shadow in the last frame of every fall: a backpack and broad armour leave the body hovering.
- "Near-black" from the generator is navy and metallic; take the colour out and make the plates paint.
- Cloth or bare skin: one closed mesh, parts only give the bone (`"skin": "one"`, `skin.py`). Cut pieces per bone are for stiff armour; on skin they show seams.
- The reduction spends most triangles on the head: steer with `detail` per bone, and look at the places per bone in the build output.
- A clawed or three-armed fighter: `clips_claw.py`; blows are led by hand (`leadr`/`leadl`), generated blows miss the front. Check the barrel's direction in numbers, a picture misleads.
- Film a new faction with `film_two.sh` in the hall map (`HiveCity_HighStratum_mp_2p_01`). On the desert map squads stood in high grass, nobody fought, and the picture was darker than the hall. A busy `ryza` films at 4-12 pictures a second, `mars` at about 20.
- Changed a shared script? Build the Chaos Marine with the old and the new one in a scratch folder and compare the clips before pushing.
- Switch: `tools/own_art.py <pack> status|take|on|off`. Never "on" in a live pack; films use `art/infantry/test_pack.py`, which can keep the old squad on another donor model so that one match shows old and new.
- `Image.pack()` in Blender keeps the old pixels after `foreach_set`; pass it the saved file's bytes.
- Scratch (`$TMPDIR`) is shared by all sessions: give helper scripts a name of your own and look before overwriting.
