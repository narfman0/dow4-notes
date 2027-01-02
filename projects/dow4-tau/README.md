<!-- Copy of ~/workspace/dow4-tau/README.md. Edit the source, then run tools/sync.py. -->

# Tau Empire for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Tau Empire** as its own entry in the
skirmish lobby, playing on the Adeptus Mechanicus rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches. Its models have normal, metal, glow and occlusion maps since 0.2.0. See [State on 2026-12-25](#state-on-2026-12-25).

<!-- base -->
[Tau Empire: units and buildings in the game](https://github.com/narfman0/dow4-tau/blob/main/docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Tau Commander | `unit_adm_skimarshaluniq_default` | Battlesuit commander of the cadre. |
| Ethereal | `unit_adm_tchnoarchuniq_default` | Caste leader who steadies the line. |

## Units

| Tau Empire | Adeptus Mechanicus unit it is a twin of |
|---|---|
| Fire Warrior Strike Team | `unit_adm_skivanguard*` |
| Pathfinders | `unit_adm_skiranger*` |
| Kroot Carnivores | `unit_adm_sicarian*` |
| Vespid Stingwings | `unit_adm_electropriest*` |
| Builder Drone | `unit_adm_datasmith*` |
| Crisis Battlesuits | `unit_adm_kastelan*` |
| Krootox Riders | `unit_adm_katabreach*` |
| Broadside Battlesuits | `unit_adm_katadestroy*` |
| Piranha | `unit_adm_ironstrider*` |
| Sky Ray | `unit_adm_dunecrawler*` |
| Hammerhead | `unit_adm_skorpius*` |
| Devilfish (carries two squads) | extra unit, on sale in the Fire Caste Barracks |
| Riptide | `unit_adm_knightcastellan*` |
| Marker Drone | `unit_adm_infoslaveskull*` |
| Tau Commander | `unit_adm_skimarshaluniq*` |
| Ethereal | `unit_adm_tchnoarchuniq*` |
| Earth Caste Overseer | `unit_adm_tchpriestuniq*` |

## Transports

*New in 0.7.0.* The **Devilfish** is a new unit from the Fire Caste Barracks: 200 requisition, 15 power, 20 seconds. It is fast, lightly armoured, shoots at infantry
with burst cannons, and carries two squads on foot, the Ethereal included. Select infantry and right-click on it to board; its button "Unload" lets everybody out.
A squad inside keeps its card in the unit bar, grey, and nobody shoots from inside. When it is destroyed, its passengers are thrown out with 40 % less health.
Battlesuits (Crisis, Broadside, the Commander), Krootox Riders and vehicles stay outside. Since 0.9.0 computer
players from Medium up buy it, load fresh squads at the base, drive to the front and let them out about 40 m before the enemy.

## Abilities

*New in 0.6.0. Tested in matches on 2026-12-30.* The bold ones were all tested in matches on 2026-12-30, and the computer
player uses them. They are built from abilities of the stock game (all factions) with own numbers, names and texts; their sounds and most of their effects are stock. Since 0.8.0 a unit glows while one of them runs, the faction's shots and hits have colours of their own, and damaged vehicles and buildings smoke and burn (`OwnEffects = false` in the plugin's config turns this off).

| Who | Ability |
|---|---|
| Fire Warrior Strike Team | **Photon Grenades**: enemies within 30 m are slower and deal 20 % less damage for 6 s |
| Pathfinders | **Markerlights**: enemies within 50 m take 15 % more damage for 10 s |
| Kroot Carnivores | Kroot Fieldcraft: unseen from a distance; Hunter's Reflexes |
| Vespid Stingwings | **Diving Strike**: a jump of up to 35 m onto the enemy |
| Builder Drone | Field Repair; Switch Support System (bought) |
| Crisis Battlesuits | **Jet Pack Jump**: up to 40 m; Shield Generator or Target Lock |
| Krootox Riders | **Trample**: a charge of up to 30 m that knocks enemies down |
| Broadside Battlesuits | **Braced Fire**: 35 % faster fire and more armour penetration for 10 s, but 60 % slower on foot |
| Piranha | **Hit and Run**: faster and harder to hurt for 6 s |
| Sky Ray | **Missile Salvo**: 35 % faster fire for 8 s |
| Hammerhead | Seeker Missile |
| Riptide | Nova Charge, Seeker Missile Strike |
| Tau Commander | Command and Control, Bodyguard, Added Bodyguards, Markerlit Targets, Battle Records, Bonding Ritual |
| Ethereal | Marker Drone, Shared Sight; one of **Storm of Fire** (30 % more damage around him), **Calm of Tides** (30 % less damage taken around him), Sense of Stone |

Bold = new or changed. The Hammerhead starts with the ion cannon against infantry; the railgun is its upgrade against vehicles. Upgrades, research,
stratagems and abilities have pictures of the pack's own; none of the Mechanicus' is left.

[Wargear of the Commander, the Ethereal and the Crisis Battlesuits; research; turret upgrades](https://github.com/narfman0/dow4-tau/blob/main/docs/panels.jpg)

## Buildings

| Tau Empire | Adeptus Mechanicus building it is a twin of |
|---|---|
| Cadre Headquarters | `bdg_adm_hq*` |
| Fire Caste Barracks | `bdg_adm_production1*` |
| Kroot Shaping Centre | `bdg_adm_production2*` |
| Vehicle Beacon | `bdg_adm_production3*` |
| Mont'ka Shrine | `bdg_adm_production4*` |
| Drone Beacon | `bdg_adm_pylon*` |
| Shield Generator | `bdg_adm_shieldsmall*` |
| Large Shield Generator | `bdg_adm_shieldlarge*` |
| Orca Transport | `bdg_adm_katadelivery*` |
| Listening Post | `bdg_adm_listeningpost*` |
| Plasma Generator | `bdg_adm_powergenerator*` |
| Power Node | `bdg_adm_powernode*` |
| Drone Turret | `bdg_adm_turretsmall*` |
| Flamer Drone Turret | `bdg_adm_turretsmall_cognisflamer*` |
| Missile Drone Turret | `bdg_adm_turretsmall_cognislascannon*` |
| Plasma Drone Turret | `bdg_adm_turretsmall_plasmaculverin*` |

## Screenshots

<!-- shots -->
[Tau Empire fighting Orks in a test run](https://github.com/narfman0/dow4-tau/blob/main/docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| [Tau Commander](https://github.com/narfman0/dow4-tau/blob/main/docs/units/commander.jpg)<br>Tau Commander | [Ethereal](https://github.com/narfman0/dow4-tau/blob/main/docs/units/ethereal.jpg)<br>Ethereal | [Fire Warrior Strike Team](https://github.com/narfman0/dow4-tau/blob/main/docs/units/fire_warrior.jpg)<br>Fire Warrior Strike Team |
| [Pathfinders](https://github.com/narfman0/dow4-tau/blob/main/docs/units/pathfinder.jpg)<br>Pathfinders | [Pathfinders (rail rifles)](https://github.com/narfman0/dow4-tau/blob/main/docs/units/pathfinder_rail.jpg)<br>Pathfinders (rail rifles) | [Kroot Carnivores](https://github.com/narfman0/dow4-tau/blob/main/docs/units/kroot.jpg)<br>Kroot Carnivores |
| [Krootox Riders](https://github.com/narfman0/dow4-tau/blob/main/docs/units/krootox.jpg)<br>Krootox Riders | [Vespid Stingwings](https://github.com/narfman0/dow4-tau/blob/main/docs/units/vespid.jpg)<br>Vespid Stingwings | [Builder Drone](https://github.com/narfman0/dow4-tau/blob/main/docs/units/builder.jpg)<br>Builder Drone |
| [Marker Drone](https://github.com/narfman0/dow4-tau/blob/main/docs/units/marker_drone.jpg)<br>Marker Drone | [Crisis Battlesuits](https://github.com/narfman0/dow4-tau/blob/main/docs/units/crisis_suit.jpg)<br>Crisis Battlesuits | [Broadside Battlesuits](https://github.com/narfman0/dow4-tau/blob/main/docs/units/broadside.jpg)<br>Broadside Battlesuits |
| [Riptide](https://github.com/narfman0/dow4-tau/blob/main/docs/units/riptide.jpg)<br>Riptide | [Piranha](https://github.com/narfman0/dow4-tau/blob/main/docs/units/piranha.jpg)<br>Piranha | [Hammerhead](https://github.com/narfman0/dow4-tau/blob/main/docs/units/hammerhead.jpg)<br>Hammerhead |
| [Sky Ray](https://github.com/narfman0/dow4-tau/blob/main/docs/units/sky_ray.jpg)<br>Sky Ray | [Kroot Shaper](https://github.com/narfman0/dow4-tau/blob/main/docs/units/kroot_shaper.jpg)<br>Kroot Shaper |  |

### Building pictures

| | | |
|---|---|---|
| [Cadre Headquarters](https://github.com/narfman0/dow4-tau/blob/main/docs/buildings/bld_hq.jpg)<br>Cadre Headquarters | [Fire Caste Barracks](https://github.com/narfman0/dow4-tau/blob/main/docs/buildings/bld_barracks.jpg)<br>Fire Caste Barracks | [Vehicle Beacon](https://github.com/narfman0/dow4-tau/blob/main/docs/buildings/bld_vehicle.jpg)<br>Vehicle Beacon |
| [Mont'ka Shrine](https://github.com/narfman0/dow4-tau/blob/main/docs/buildings/bld_battlesuit.jpg)<br>Mont'ka Shrine | [Drone Beacon](https://github.com/narfman0/dow4-tau/blob/main/docs/buildings/bld_beacon.jpg)<br>Drone Beacon | [Shield Generator](https://github.com/narfman0/dow4-tau/blob/main/docs/buildings/bld_shield.jpg)<br>Shield Generator |
| [Large Shield Generator](https://github.com/narfman0/dow4-tau/blob/main/docs/buildings/bld_shield_large.jpg)<br>Large Shield Generator | [Listening Post](https://github.com/narfman0/dow4-tau/blob/main/docs/buildings/bld_listening_post.jpg)<br>Listening Post | [Listening Post (upgraded)](https://github.com/narfman0/dow4-tau/blob/main/docs/buildings/bld_listening_post_2.jpg)<br>Listening Post (upgraded) |
| [Plasma Generator](https://github.com/narfman0/dow4-tau/blob/main/docs/buildings/bld_generator.jpg)<br>Plasma Generator | [Power Node](https://github.com/narfman0/dow4-tau/blob/main/docs/buildings/bld_power_node.jpg)<br>Power Node | [Drone Turret](https://github.com/narfman0/dow4-tau/blob/main/docs/buildings/bld_turret.jpg)<br>Drone Turret |
| [Plasma Drone Turret](https://github.com/narfman0/dow4-tau/blob/main/docs/buildings/bld_turret_plasma.jpg)<br>Plasma Drone Turret | [Kroot Shaping Centre](https://github.com/narfman0/dow4-tau/blob/main/docs/buildings/bld_kroot_nest.jpg)<br>Kroot Shaping Centre |  |

No usable picture yet: Orca Transport.
<!-- /shots -->

## State on 2026-12-25

- **Models:** 38 of 40 shown in the last showcase run (never drawn: `bld_delivery`, `overseer`).
- **Skirmish AI:** last test match **won** (the pack on VeryHard with two stock allies against three VeryEasy opponents, one map, about ten minutes): 39 structures, 3 production buildings, 8 upgrade stages, 7 units of 4 kinds.
- **Resource:** **Unity** (in the command point slot; pays for stratagems). Earned from time and the network's buildings: 0.1 a minute; per minute 0.05 for each headquarters, 0.06 for each relay, 0.03 for each production building. The donor's own income is off for this faction. The numbers live in `pack/pack.json` (`resource`) and nowhere else. They were scaled so the faction lands where its donor does after ten minutes; the last check match ended at 7.9 command points. One match is a range check, not proof of balance.
- **Lobby number:** `value` in `pack/pack.json` is a wish. The plugin hands the numbers out when the game starts and moves the faction to a free one if another mod holds it.

Open:

- 6 to 9 of the AI's building sites per match are not confirmed by the game's build scheduler; not looked into.
- Two commanders only.
- The AI upgrades its production buildings only in some matches, which thins its unit variety.
- Not judged yet: animations in motion, voices by ear, unit pictures in the HUD, stratagem and ability names on screen.

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4Tau-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. Nothing else is needed: from 0.8.0 on the zip adds one folder, `BepInEx/plugins/DoW4Tau/`, with the faction and
   its own copy of the shared plugin. With several factions the newest copy runs for all of them, so the order of unpacking does not
   matter.
3. Pick **Tau Empire** in the skirmish lobby's faction list.

**Update:** unpack the new zip over the old one. Up to 0.7.0 all factions lay together in `BepInEx/plugins/DoW4Factions/`. They may stay
there: of a faction that is there twice the newer one is used. Of zips up to 0.7.0 unpack the one with the highest version last.

**Uninstall:** delete `BepInEx/plugins/DoW4Tau/`, and `BepInEx/plugins/DoW4Factions/packs/tau/` if it is there.

The download brings the faction's models, unit pictures and voices since 0.3.1 (0.3.0 and older hold code and tables only, so
the faction looks and sounds like the one whose rules it uses). They are converted from Ultimate Apocalypse, the mods it carries
and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## Better models, if you own Battlesector

`python better_models.py` replaces 16 of the 23 unit models (Kroot, Krootox, Vespid, the builders, the Sky Ray and the buildings keep the pack's models)
with models made from your own copy of Warhammer 40,000: Battlesector and its T'au DLC. It finds both games through
Steam (and offers to open Steam's install window if Battlesector is missing), asks before it does anything, and puts the
models into this pack's `models/override/` folder in the game. `--check` only looks, `--remove` brings the pack's own models
back. It needs Python 3 and [dow4-factions](https://github.com/narfman0/dow4-factions) cloned next to this repository.

Nothing of Battlesector is in this repository. Its licence (section 3.4 of the End Users Agreement in its folder) does not
allow copying or reusing its content, so using this is your decision; do not pass the converted models on.

## What is in this repository

Data tables (identifiers, donor links, names and numbers, `pack/*.json`) and one script, MIT licence. Models, pictures and audio are in
the release zips only and are not under that licence (the screenshots in `docs/` are captures of the running game).
`mapping.json` and `voices.json` describe which model and voice set go with which unit; the DoW4 Factions tools build the files
([dow4-factions, Art](https://github.com/narfman0/dow4-factions#art)).

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
