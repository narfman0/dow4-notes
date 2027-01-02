<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/ai-match-review.md. Edit the source, then run tools/sync.py. -->

# Reading matches of computer players (build orders, `pack/ai.json`)

Counting which units were bought over many matches hides a slot that dies early or stands still. Check per slot, from `factions/factions.log`
(`Census` and `[Test] AiWatchStock=true`):

- **Base lost:** the first `ai <pack> slot N: tick ...` line whose `owns structures {...}` has no `_hq_`. Afterwards the slot buys next to nothing.
  Compare the rate per faction and per donor.
- **Standing still:** a stretch over a minute without an `ai buy: slot N` line while `ai state: slot N` shows a full bank and fewer squads than
  the phase wants. With many squads and a full bank it is only the army limit.
- **Which table was played:** compare the `own build order, phase ...` lines with the final `ai.json`. Count units bought with older tables apart.
- **Money gifts** (` gift <slot> <req> <power>` lines) make banks and unit counts unlike a normal match: say how many matches had them.
- `ai buy:` does not show research: `ai research:` does (with `Census`), `ai stratagem:` shows what was chosen, `[Test] StratagemLog=true` what the game carried out.
- **`ai waits:`** = a building that could be paid is being waited for. On Mechanicus rules (Guard, Tau) a building is a request until a builder stands at the site, and in the
  game's `PurchaseScheduler` only the most urgent wish acts per round, so one stuck building stops all buying. `plugin/AiPatience.cs` cures it (`[Test] AiPatience=0` = old behaviour).
- **Gifts flatter some donors:** a computer player buys one thing a round however rich it is. Cheap squads that take several purchases (Guard, Tau) fall behind in gift matches; check
  a base loss against a match without gifts before calling a pack weak.
- **A won match does not prove a late-game purchase:** VeryHard against VeryEasy can end before the later phases buy anything. For an upgrade or unit of phase 4 and up, find an `ai buy:` line
  with that phase; an entry in the build order only shows that it is wanted. Without the line call it unproven and use a longer match (`ENEMIES=4`).
- **A donor unit in `spawns.tsv` is not yet a leak:** read its slot first. A stock enemy of the donor faction drops and builds the same units.
- **Compare a fix with the old behaviour in the same slots**, then once more in other slots: positions on Scarred Land are not equal.
- The Tyranids load only with their local models: `OVERRIDE=1`, no `NOART`, and `out/` of the checkout that has them. Else the log says "incomplete Retribution conversion" and a
  STOCK faction silently plays the slot: check the `slot N plays` lines of every run.

Report what these show even when strength is judged in the simulator: one-sided losses of one donor's packs also question the simulator's figures.
