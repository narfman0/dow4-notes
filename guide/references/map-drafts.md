<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/map-drafts.md. Edit the source, then run tools/sync.py. -->

# Growing 4-player maps to 8: judged layouts and drafts

Read this before drafting a new 4 -> 8 map with `tools/propose.py`. The procedure itself is in SKILL.md, "Making the next map".

- Judge 4 -> 8 layouts by walking distance (Dijkstra over the clearance grid), not straight lines.
- `--free` with 4 new players picks two sites per team; `--depth 0.3` lowers the enemy-distance floor (share of the map's own closest enemy HQ
  gap); `--out FILE` keeps a draft out of `recipes/` (drafts in `diag/survey/drafts/`).
- Yardstick: Shallow Crossing's original enemies start 302 apart; Labyrinth 8P has 24.6k room per player.

## Expansion survey

`tools/survey.py`: no args = per-player room table, `<id>` = mirrored pairs of base sites; pictures in `diag/survey/`. Room per player after +2, vs Labyrinth 8P's 24.6k walkable:

- Scarred Land 41k (3 clean pairs, 50 free fort plots, best 8P candidate; since built)
- Shallow Crossing 31k (one clean pair (8,179)/(390,160), left-right mirror)
- Wrecked Sprawl 73k at 6 / 54k at 8 (4 FFA -> 8 needs 4 sites; symmetry is loose)
- Badzones 54k at 6 (asymmetric, pairs lopsided)
- Small 2v2 maps (Factory Assault, Machine District) have no or one pair.

Five annihilation maps sit hidden (`ShowInMenu` 0, no base template): Scrapyard_4P_FFA_01, Manufactorum Skirmish_4P_FFA_01, DesertIndustries 2P AlongTheDam,
Manufactorum 2P_01_reduced9, NorthernFortress_2P_02; unhiding needs a recipe option and is untested.

## Frost Complex

The two teams sit in opposite corners and the mirror line runs through the empty bottom-left block, so a true mirrored pair there would be ~110
apart. Best even layout found (walking distances, `diag/survey/drafts/FrostComplexB.json`): team 1 at (323,-433) + (247,-621), team 2 at
(475,-685) + (183,-901), nearest enemy 254-334 walking.

## Drafts on paper

| Map | New bases' distance to an enemy | Room per player | Remark |
|---|---|---|---|
| Badzones | 583-632 | 40k | since built and self-run verified |
| Cold Haven | 368-388 | 32k | since built and self-run verified |
| Ruin's Promise | 376-430 | 27k | not built; tight clearance 22-23 |
| Frost Complex | 280-364 | 25k | not built; bases fill the middle, few spots for extra requisition |

Factory Assault cannot take 8: two spots per team, and one enemy pair is 88 apart.
