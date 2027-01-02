<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/new-pack-stand-ins.md. Edit the source, then run tools/sync.py. -->

# A new pack before its models exist

Write rules, names and resource first and play them with stand-ins; art tasks deliver into fixed names afterwards. Pattern: `dow4-genestealer-cults`
(`art/models.json` = every model name with its task and stand-in, `art/standins.py <folder>` = a test copy filled from other packs' `out/`,
`tests/truck.sh` = its transport by orders).

- Keep such a checkout outside the `~/workspace/dow4-*` row (`~/workspace/gsc/`): release, lobby and test tools take every pack beside dow4-factions.
- Ork donor: replace both Weirdboy jaw abilities with `like`, take `WaaaghGenerationMultiplier` out of the commanders' buffs and drop
  `res_ork_boost_waaagh_1`, else Ork beasts and Waaagh remain.
- Every stage that delivers models, voices or icons also corrects the pack's README and CREDITS in the same push: they still say "no models yet" from the first stage, and a review sends the card back for that alone.
- Abilities stage: say for each new ability whether the computer player uses it by itself or only by order, and carry the ones it ignores to the finishing stage.
- Finishing stage, before packing: run `tools/make_hud.py` (meter word and emblems are not in git), and have the owner's answer on the voices (`cutscene-audio.md`, listening sample).
- `pack_check` needs one Census match first for the twin and wargear lists; `text_check --list` needs none, so clear it before the first run.
- `tools/lobby_lists.sh` tests only siblings of its checkout: for a pack elsewhere call `box_away.sh` with its `EXTRA`, `PACKS` and `FactionListWalk`.
- `transport_test.sh` with `WHAT=drive STAGE=1` sets the hulls down itself: it proves that computer players load them, not that they buy them.
