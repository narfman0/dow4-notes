<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/unit-abilities.md. Edit the source, then run tools/sync.py. -->

# Abilities per unit (units.json "abilities")

Plan, key list, stock list, evidence: `dow4-factions/docs/abilities-plan.md`; code `plugin/Abilities.cs`. Owner approves a pack's table BEFORE it
is merged; order per pack: table (now / fits / proposal) -> his yes -> build -> film.

- An ability given as a bare `AbilityLinkData` works and the computer player uses it, but the unit panel shows NO button. A button needs an
  upgrade slot that comes filled with an upgrade assigning the ability (`give` does this). So check the panel (`SelectShots=`), not only the log.
- The game's panel row has FIVE places (a leader's `Loadout` slot takes two). `plugin/PanelRow.cs` lifts that to ten buttons and draws a wider row smaller, so six
  or seven places are fine. `tools/pack_check.py` section 9 names such units; picture test: `tools/panel_test.sh` (`HUD=sm` = Space Marine panel); how the row is filled: `docs/unit-panel.md`.
  Any change to a panel's layout: photograph it with the wargear menu open too, with a commander alone and in a squad (the row grows upwards then). Unity layout groups:
  scaled children need `childScaleWidth` only; `childScaleHeight` with force-expand sinks every child that is lower than the row.
  Every commander has five already, so any `give` or `stealth` on one makes six. When testing with scripted upgrades, grant the faction's resource too
  (`grant req power own`): without it the upgrade is refused and the state you wanted to photograph never happens.
- Ability pictures: one shared set of flat signs (`abi_leap`, `abi_charge`, `abi_rally` ...) on a dark disc, rim in the pack's colour, for all packs, drawn by
  `tools/icons/draw_icons.py`; own sculpts only for what one faction has (`tools/icons/subjects_<pack>.py`, functions `<pack>_...`). Use an existing sign before adding one; `tools/icon_check.py` counts open ones.
- An upgrade the slot's whitelist does not name is not registered: own upgrades must be added there too (`Whitelists.One`).
- The computer player uses an ability only when its `AutoAbilityInfo` finds a target at the distance it looks: `melee_damage` on an ability
  with reach 0 never fires, nor on a unit whose data says `CanBeMeleeBound: false` (the Ork walker `unit_ork_deffdread`), because it waits until the unit
  is held in melee: give those another `auto`, such as `ranged_damage_model_count_prio`; `aoe_debuff` looks at 70 % of the radius. `gorkanaut_selfDmgBuff` (52 m, in combat) suits self buffs.
  `melee_damage` looks at HALF the reach: a commander's 6-8 m ability (squig bite, stun) is never used either. Same cure; a unit that shoots needs 12 m of reach too.
- A button's title that ignores the pack's name comes from a shared text entry (`ToolTipLocaKeyNameOverride`); `Names.OwnTooltip` clears it when the pack has a name.
  `text_check.py` and `lockeys.tsv` say the right name all the same: only the tooltip shows it. Read it with `tips <name> ActiveAbility` in `PlayerOrders`;
  without that last word the tour reads all ~56 tooltips and eats the run. It also reads hidden buttons left from units selected before ("Pounce" on a tank): go by
  the picture `order_<name>.png` for what a unit really has. `tips strat Stratagem` finds nothing; stratagem names stand in `lockeys.tsv`.
- Proving a landing or area hit: film it with target `enemy` and foes that shoot (they stand still); squads that charge have left the spot. Proving a phase
  without control: `track`, then `wait 48` + `move`, `wait 176` + `move` after the ability. Space such orders with `wait`, not with ticks: once one is late, the rest follow at once.
- New models that wait for his yes: put them in a trial copy of the pack (pack/ copied and patched, `out/` as links) and let the film run play that copy, so no extra match is needed.
- Commander equipment in a computer player's match: leave `HumanPlayer` out and buy by `PlayerOrders` (`700 grant 9000 5000|730 upgrade <unit>#1 <upgrade>`); it then uses it by itself.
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
- A unit with `damage`/`ap` in `stats` AND an ability that fires a weapon (`TriggerWeaponAbilityData`: Seeker Missile, Fragstorm, Overcharge): the plugin
  must not copy that weapon, or the button does nothing (`Units.AbilityGuns`). Check such kept abilities too, not only the new ones. A gun the ability's weapon AIMS with stays unscaled as well: `damage` then does
  nothing for that unit's ordinary shots (Cadian commander's plasma gun). The log says `an ability names it, not copied`.
- Before a pass's test scripts are run, look at their `DRY=1` output: `LobbySlots`, `SpawnSlot` and the human's slot 1 must name the same slot (`boxmatch.sh` puts a
  Mechanicus pack on slot 2 when `SLOT` is left out), and the checkout they `cd` into must hold the plugin that is to be tested.
- Film and order tests of a Mechanicus pack: slot 1 of `HiveCity_Manufactorum_Custom_AdmTest_6P` (`SLOT=1`, `EXTRA` with that scenario). A pass's matches as
  one script with `DRY=1`: `dow4-factions/tools/pass_test_tau.sh` (film, panels, ai, final), copy it for the next pack and check its ids against `twins_<pack>.tsv`.
- An ability that starts is not yet one that works: read its effect off a number. A healing ability copied from a single figure logged its use and gave a squad
  6 health instead of 500 (`LimitAidToModelsHealth`; key `"fallen": true` lifts it, and `amount` counts 16 times a second). Measure with `PlayerOrders`
  `hurt <unit> 0.25` plus a `shot` of the panel every 40 ticks (`dow4-factions/out/passes/csm/heal.sh`).
- Click and hotkey tests without a window: `xdotool` reaches the sandbox's own X server through `nsenter` into gamescope's namespaces
  (`dow4-factions/out/passes/csm/click.sh`); hold a key for 0.2 s, a tap is missed. Only for runs on `ai`.
- Orders for slot 1 need a map whose slot 1 carries the pack: Space Marine rules `HiveCity_HighStratum_mp_2p_01` with `SLOT=1`.
- Icon sculpts: a boolean cut needs closed solids (a slab open at the back turns the cut into an extra bar); a ring needs its last face left out, else it is a disc.
- The simulator counts abilities that work unasked (own-side areas, members coming back), no clicked ones and no commanders. Set prices so that
  the pack returns to the strength it had before the table.
