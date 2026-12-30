<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/unit-abilities.md. Edit the source, then run tools/sync.py. -->

# Abilities per unit (units.json "abilities")

Plan, key list, stock list, evidence: `dow4-factions/docs/abilities-plan.md`; code `plugin/Abilities.cs`. Owner approves a pack's table BEFORE it
is merged; order per pack: table (now / fits / proposal) -> his yes -> build -> film.

- An ability given as a bare `AbilityLinkData` works and the computer player uses it, but the unit panel shows NO button. A button needs an
  upgrade slot that comes filled with an upgrade assigning the ability (`give` does this). So check the panel (`SelectShots=`), not only the log.
- The unit panel draws FIVE places in that row. A sixth has no button (the ability runs all the same) or lies over a stance button. Count the places a unit can
  reach with every upgrade bought before giving it another ability, and look at the panel in that state.
- Ability pictures: one shared set of flat signs (`abi_leap`, `abi_charge`, `abi_rally` ...) on a dark disc, rim in the pack's colour, for all packs, drawn by
  `tools/icons/draw_icons.py`; own sculpts only for what one faction has. Use an existing sign before adding one; `tools/icon_check.py` counts open ones.
- An upgrade the slot's whitelist does not name is not registered: own upgrades must be added there too (`Whitelists.One`).
- The computer player uses an ability only when its `AutoAbilityInfo` finds a target at the distance it looks: `melee_damage` on an ability
  with reach 0 never fires, nor on a unit whose data says `CanBeMeleeBound: false` (the Ork walker `unit_ork_deffdread`), because it waits until the unit
  is held in melee: give those another `auto`, such as `ranged_damage_model_count_prio`; `aoe_debuff` looks at 70 % of the radius. `gorkanaut_selfDmgBuff` (52 m, in combat) suits self buffs.
- Taking an ability off a unit does not reach one that an upgrade brings (the Orks' leader upgrade brings the grenade and two squads share it).
  Cure: rule key `by` (the `give` units get a copy of the shared upgrade with another ability).
- `[StartUpgradeAction] Conditions failed for upg_...` in `Player.log`: the slot option has a condition, for leader upgrades veterancy level 1,
  not a building. Tests raise it with the order `veteran <unit>` (`Game.VeterancyLevelUp`). The game takes no money for a refused upgrade.
  Stock rule, the same for Orks and packs; the option's status stays `Visible` either way. Order `conditions <unit>` (`PlayerOrders`) logs each
  upgrade's conditions and which fail; compare with a stock run (`LobbySlots=` empty, `HumanPlayer=true`) before calling it a pack fault.
- Read a condition's numbers through the typed proxy (`Graph.Walk`, `Ai.Describe`): il2cpp `FieldInfo.GetValue` prints garbage for ints and bools.
- An order sent is not an ability used: spells and grenades are refused silently to a unit held in melee. Count `ability log` lines, and for
  damage abilities compare the target's health before and after, with no turret or other squad near.
- Film abilities on open ground away from every turret (OrkTest `SpawnPos=-32;-198`), `HumanPlayer=true`, else turret shots and the computer
  player's own stratagems cover the picture. Recipe: plan section 4; cut with `tools/ability_film.py`.
- The computer player buys commanders' equipment only from the phase's OPTIONAL list, after a full army and the required upgrades.
- Non-stacking area buffs exist in compiled code only for armour, damage taken, speed and the damage stats.
- Swapping an ability leaves old words behind in three places: the upgrade's name/description, the unit's own description lines, the
  Ork words of the kept abilities. `tools/pack_check.py` finds only missing ability texts.
- Test: `tools/ability_match.sh <pack> <out> <units> SelectShots=...`, then `grep 'ability log\|ability uses' factions/factions.log`.
  Upgrades nobody buys are not covered: `[Test] BuyUpgrade` (`unit-upgrades.md`).
- Do not blame an ability for an effect seen in a picture before comparing times in the log and a control run without the table: a golden
  glow put down to a battle cry was on screen before the cry was used (probably the level-up glow).
- Proposal for a pack on Space Marine rules: read `dow4-factions/docs/passes/csm.md` first (names, signs, faults all ten share). Donor facts: Bladeguard and
  Outriders have no upgrade slots (no button, so passives only); no building sells the Infernus squad; `text_check.py` skips titles ending in
  `reinforcement` or `repair` (its `PLAIN` list; read those by hand), so "Power of the Machine Spirit" stays; the primarch's passive is taken off as a campaign ability.
- How a squad fights and hides is a table entry (`units.json`, `plugin/Fighting.cs`): `stealth` (true/false/[invisible, concealed]), `style` (melee/ranged at the start),
  `silent` (guns the model lacks). `Register()` copies the object's own fields over `SimulationData` (`UnitData.CombatStyleChange`): set the clone's field, and trust only
  the live battle (order `members`: `style Melee (fixed)`), never the `stats` line, which is written before it. Order `style <unit> ranged` presses the switch; a
  scripted slot 1 cannot spawn another pack's units, so give its own pack the trial entry. `concealed` leaves `InvisibleRange` alone: use `stealth` to give or take Stealth. `calls` = which unit an ability brings; `leaders` = own leader
  figure, `dropResearch`, `ownUpgrades` = name for another faction's upgrade (README "Squad leaders ..."). One match with all of it: `tools/additions_test.sh`,
  trial packs from `tools/trial_packs.py`; new addition = extend both, never a pack on main.
- `damage` scales areas, projectiles and the ability's own hits (`DamageTarget`, `CreateDamageCircle`). Rule limit: `by` needs an
  upgrade that assigns exactly one ability, so the empty Stealth upgrade cannot be swapped with it. The Chaplain's charge has no `AutoAbilityInfo`: set `auto`.
- To see what a player reads for every donor key: `text_check.Pack(repo).shown(key, text)` over `texts.tsv`. Reading that list finds what the checker
  calls clean: two things with one name, a tooltip that differs from its upgrade, a stock text that says the wrong thing.
- Check that a model can show how its unit fights: compare `DefaultStyle` in `sim_data.json` (Ranged/Melee, the player's combat preference toggle) with the `fire`/`melee`
  clips in `mapping.json`. A Ranged unit without `fire` clips swings its melee clip at 50 m (Poxwalkers), a Melee unit without `melee` clips idles in the fight
  (Blight Drones), and one `fire` clip for two weapons moves the wrong arm (Plague Hulk). `units.json` `melee` sets only `IsMeleeSpecialist`, not the
  style (that is `style`); carbines have `DisabledInCombatStyle` None, so they go on firing in melee style too unless `silent`. The simulator reads both fields for what-ifs.
- The simulator can try such what-ifs without touching a pack: subclass `Sim`, set `packUnits[uid]['Unit']` (`DefaultStyle`, `Combat.InvisibleRange` -1) and drop a
  unit's ranged weapons in `weapon()`; unit ids there read `unit_<pack>_...`. Print a count of units changed: a prefix that matches nothing looks like "no effect".
- An ability's reach is `Radius`; `Range` beside it is something else (Chaplain litanies: 20 and 30, it reaches 30).
- A unit the pack names and has a model for may still be out of reach: a hero missing from `pack.json` `heroes` is neither in the lobby nor at the headquarters
  (the Lion's twin in Inquisition, Eldar, Sisters). Compare `heroes` with the names table before listing him as a commander.
- Price or style what-ifs without touching the pack: `battle.Sim(packs={id: packs.Pack(folder, units_json_text)})`, change `S.d["packUnits"][unit]["Unit"]`
  (`DefaultStyle`, `Combat.InvisibleRange`) or a weapon's `Damage`, then `battle.strength`. Run it with `/usr/bin/python3` (numpy).
- When a squad changes from melee to shooting, read the bonuses of the commander who joins it: a buff with `ApplyToTags` `TypeWeapon_Melee` (Chaplain's
  `attach_buff`) then does nothing for it. Repair works only on units whose data says `Repairable` (walkers, tanks, buildings; not Outriders).
- Votann has no UA source: spare weapons are parts of the print kits on srv (`Media/Art/Warhammer 40000/Votann/*/Unsupported`); look at a part before promising it.
- Which weapons a UA kit still holds: `tools/whm_info.py` (meshes and `fire*`/`vis_*` clips); often a "missing" weapon variant is only hidden.
- The simulator counts abilities that work unasked (own-side areas, members coming back), no clicked ones and no commanders. Set prices so that
  the pack returns to the strength it had before the table.
