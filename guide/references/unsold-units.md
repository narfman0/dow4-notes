<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/unsold-units.md. Edit the source, then run tools/sync.py. -->

# Putting a stock unit on sale that no building of the game sells

`units.json` `offers` does the button and the price. The unit itself can be half finished in the game's data: read these before offering it
(`dow4-decomp/data/sim_data.json`, `units`), and compare each with a squad the game does sell.

- **`BaseUnitIdentifier` empty:** the squad is paid for and never comes out, and every later tick of the battle breaks. Signs: `The key '' was not
  present in the dictionary` in `LogOutput.log` (not in `factions.log`, whose summary still says 0 faults), health bars 0/0. The plugin makes such an offered unit its own base unit.
- **`Attach_*` and `Flag_Biological` tags missing:** no commander can join it and bleeding wounds pass it by. `"marks": true` in the entry copies them from the `like` unit.
- **`Rating` 0:** enemy computer players count it as nothing. `"rating"` in the entry; it stands as written, because `stats` are applied before the offers.
- **Upgrades it can never buy** (made for a leader or a gun it lacks): `drop`, by name; never `"*"` when the grenade or an own ability has to stay.
- **Card and panel of another unit:** the card is looked up by the unit id. When that does not contain its model's name: `"cards": {"<word of the unit id>": "<model>"}` in `mapping.json`.
- `cost` in `stats` would multiply the offer's price: give `upkeep` instead (8 % of the price is what the other squads pay).

- **An `extra` unit is drawn as its donor's pack model** unless `mapping.json` `units` has its whole name without a star (`"tyr_norn_emissary": "norn_emissary"`): a key with `*`
  loses to the donor's own key. Check the `members` line (`drawn as ...`), not the card.
- **It also gets every ability given to its donor**: put its id into that ability's `take`. `drop` `"*"` removes the donor's weapon swaps, `equipment` names its weapon.
- Computer players buy it once a list in `pack/ai.json` names its id. With a weight like its neighbours' it may still not turn up in one match: for the proof raise the weight in a
  COPY of the pack (`PACKS=`, `RichSlot=1 AiLate=<army>`), and say so. After changing lists run `tools/ai_late.py <repo>` and put the top lines of `docs/ai/<id>.md` right.
- **A melee squad from a shooting donor:** `"melee": true, "style": "melee", "silent": ["<donor gun id>"]`; the `members` line must say `style Melee (fixed)` and the gun `off`.
- **Film of a fight shows empty ground:** the game's camera was elsewhere, and what it does not see is put away. Order `look`/`lookat` there first, then `film`, and film the unit, not a fixed spot.
  A unit's fall: start the film, THEN `fell`; afterwards there is nothing left to film. All of it in one run: `tools/tyr_squads_test.sh`.
- New Retribution builds of a creature: `tools/dow2.json` (`meshes` from `dow2_glb.py list`, `cast` = clip of an ability), then `pack_dow2.py`, `dow2_cards.py`, `pack_dow2_voices.py`; the counts in
  `tools/test_retribution.py` go up. Copy the result into the main checkout's `out/override` after the push, else the next zip lacks it.

A squad put on the map by a test (`SpawnUnits`, `spawn`, a film scene) hides every one of these faults. BUY it: `tools/sale_test.sh` (menu, tooltip,
purchase, panel, walk and fight with the very squad that came out, abilities, reinforcement, a commander joins), then `tools/sale_film.py <run>`. Always count the errors in `LogOutput.log` too.

Price: the simulator takes `offers` of a donor unit. Compare the squad alone AND in place of the main squad, then the whole faction
(`DOW4_PACKS=<repo> battle.py pack <id>`): matching a main squad that is itself too strong lifts the whole faction (Sisters +5 to +10 %).
Scripts: `dow4-factions/out/passes/flamer/` (`sim.py`, `tune.py`, `price.py`, `all.sh`, `read.sh`). Facts: `dow4-factions/docs/passes/flamer-squads.md`.

Grenade scene in a film: with Choppa Boyz as enemies the squad is in close combat before the throw and the game drops the order; use Shoota Boyz.
