<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/map-drafts.md. Edit the source, then run tools/sync.py. -->

# Growing 4-player maps to 8: judged layouts and drafts

Read this before drafting a new 4 -> 8 map with `tools/propose.py`. The procedure itself is in SKILL.md, "Making the next map".

- Judge 4 -> 8 layouts by walking distance (Dijkstra over the clearance grid), not straight lines.
- `--free` with 4 new players picks two sites per team; `--depth 0.3` lowers the enemy-distance floor (share of the map's own closest enemy HQ
  gap); `--out FILE` keeps a draft out of `recipes/` (drafts in `diag/survey/drafts/`).
- Yardstick: Shallow Crossing's original enemies start 302 apart; Labyrinth 8P has 24.6k room per player.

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
