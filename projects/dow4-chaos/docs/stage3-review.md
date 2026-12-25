<!-- Copy of ~/workspace/dow4-chaos/docs/stage3-review.md. Edit the source, then run tools/sync.py. -->

# Stage 3 review: the first art build and the first showcase run

What the first build of all 39 models looked like, model by model, what was changed in `pack/sources.json` because
of it, and what is still open. Sources: the build logs, the converter's per-model reports, the contact sheets, the
unit pictures, and one showcase run in the game (29 photos). Nothing here was rebuilt after the changes: every
"changed" line still needs a rebuild and a second look.

Not seen: rows 10 to 23 of the unit contact sheet (judged from the unit pictures and the game photos instead), and
any model in motion (all evidence is still pictures).

## Units

| Model | Seen in | Verdict | What was seen | Changed |
|---|---|---|---|---|
| `cultist` | sheet, card, photo | right | robe, trophy rack, pistol and sword; stands on the ground | height 2.1 -> 2.3 |
| `chaos_marine` | sheet, card, photo | right | bolter, horned helmet | - |
| `havoc` | card, photo | changed | lascannon on the shoulder; one part of `backpack_2` is black | `backpack_1` |
| `plague_marine` | picture | changed | flamer, one decorated pad; a plain black pad sits under the right one | plain right pad off; height 2.75 -> 2.7 |
| `berzerker` | sheet, card, photo | right | axe and pistol; drawn a tenth smaller than the marines | height 2.75 -> 3.05 |
| `raptor` | picture, photo | right | jump pack, chainsword, pistol | dead key off |
| `possessed` | picture | right | claw, mutant head; drawn larger than the marines | height 2.8 -> 2.6 |
| `noise_marine` | picture, photo | changed | sonic blaster; plain dark pad under the right one | plain right pad off; height 2.9 -> 3.0 |
| `terminator` | picture | right | combi-bolter, power fist; almost all black (the team colour) | - |
| `biker` | sheet, picture, photo | changed | the rider has no head | `space_marine_helmet_3` shown; height 2.6 -> 2.55 |
| `aspiring_champion` | sheet, card, 3 photos | right | sword and pistol; see below for the "arms straight out" | height 2.75 -> 2.6 |
| `berzerker_champion` | sheet, card, photo | owner's eye | right parts, but red and bone beside a black and gold squad | height 2.75 -> 2.85 |
| `raptor_champion` | picture, photo | right | bare head, jump pack, pistol, chainsword | height 2.9 -> 3.0 |
| `noise_champion` | picture, 2 photos | right | horned helmet, sword, pistol; drawn smaller than its squad | height 2.8 -> 3.2 |
| `dreadnought` | card, 2 photos | right | claw, autocannon, icon on the hull; taller than the land raider beside it | height 6.5 -> 5.8 |
| `defiler` | sheet, card | right | claws, cannon; no game photo | - |
| `predator` | card, photo | right | turret, sponsons | dead key off |
| `vindicator` | picture | right | dozer blade, cannon; no game photo | height 3.7 -> 3.3 |
| `land_raider` | card, photo | right | hull, lascannon sponsons | height 4.4 -> 4.65 |
| `daemon_prince` | sheet, card | right | sword, shoulder trophies; no game photo | - |
| `lord` | card, picture, photo | right | terminator armour, sword, combi-bolter, cape | - |
| `sorcerer` | picture, photo | owner's eye | robe, horned helm, staff; the staff is black; half hidden in its photo | - |
| `apostle` | sheet, card | changed | marine with a tall icon; the icon made the body a third smaller than a marine's; black backpack part | `backpack_1`; height 4.6 -> 6.65 |
| `champion` | - | needs the converter | not built (crash while borrowing clips); keeps the donor look | - |

The figure with "arms straight out" in the Chaos Space Marines photo is the squad leader, `aspiring_champion`. Its
arms hang down holding sword and pistol. The two straight bars at shoulder height are the exhaust stalks of its
backpack, which are part of the body mesh: the outermost vertices of that mesh hang on the spine joint, and the
hand joints sit at hip height. All ten of its clips, idle ones included, were written and loaded.

## Buildings

| Model | Seen in | Verdict | What was seen | Changed |
|---|---|---|---|---|
| `bld_hq` | sheet, picture, photo | needs the converter | about half of the hull is black; small beside the donor's footprint | black plate and two parts the model itself hides taken off; height 14 -> 16.5 |
| `bld_temple` | sheet, card, photo | right | hall, pad, spire | height 14 -> 15 |
| `bld_machine_pit` | sheet, card, photo | right | flat pad with a fin | - |
| `bld_daemon_pit` | sheet, picture | right | mound, wheel, posts; never drawn in the game | - |
| `bld_circle` | sheet, card, photo | right | ring of posts on a mound | - |
| `bld_warpgate` | sheet, picture | owner's eye | two dark arcs, open at the top; never drawn in the game | - |
| `bld_listening_post` | sheet, photo | changed | a box hanging in the air, about twice too large | height 7.5 -> 3.9, lift -2.9, no clips |
| `bld_listening_post_2` | sheet, photo | changed | post with a gun, hanging a little above the ground | height 8.5 -> 8.6, lift -0.9, no clips |
| `bld_listening_post_3` | sheet, photo | changed | gun and cannon in the same place | level 2 gun and belt off; height 9.5 -> 9.1, no clips |
| `bld_generator` | sheet, photo | changed | the glow inside is black | glow mesh off |
| `bld_power_node` | sheet, photo | changed | the glow inside is black | glow mesh off |
| `bld_turret` | sheet, photo | changed | bunker with a gun; more than twice the donor turret's footprint | one stray part off; height 4.5 -> 2.6, no clips |
| `bld_turret_missile` | sheet, photo | changed | the same with missile tubes | height 4.5 -> 2.6, no clips |
| `bld_tower` | sheet, picture, photo | needs the converter | large black areas; four bowls hanging in the air | bowls off |
| `bld_dreadclaw` | sheet, photo | changed | pod on the ground; its idle clip was not in the built model | no clips |

## The loadouts stage 1 marked as guesses

Right as built: plague marine, raptor, possessed, noise marine, terminator, berzerker champion, noise champion,
dreadnought, predator, vindicator, land raider, lord. Wrong and changed: the biker (every head was hidden), the
listening post's third level (two parts too many). The dreadclaw's door pose is the closed one, because the model's
idle clips move no bone and cannot be exported.

## Names changed to what is drawn

| Was | Is |
|---|---|
| Chosen | Possessed Marines |
| Hellbrute (and three research names with it) | Chaos Dreadnought |
| Dark Apostle (commander, and one upgrade name) | Icon Bearer |
| Hellfire Turret | Hellfire Tower |

Left for later: the commander "Aspiring Champion" shares its name with the squad leaders and its model is not built.

## Open

- Black areas come from the texture bake: faces whose texture repeats (coordinates outside the unit square) get
  nothing baked. Measured in the built files: `bld_hq` (56 % of one material's vertices are outside, 60 % sample
  black), `bld_tower` (three parts, all outside, all black), `backpack_2` of the marine kit. The sorcerer's staff
  and the generators' glow bake black without that cause.
- The berzerker champion's texture has no team colour layer. One team colour for the whole pack cannot make it
  match its squad.
- The icon bearer's picture is mostly icon: the figure fills a quarter of it.
- Four spawned entries never appeared in the game and five were drawn and gone again before their photo; all
  nine have a mapping key that matches their donor puppet, so the tables are not the reason.
- `lift` below zero (two listening post levels) has not been run in the game.
