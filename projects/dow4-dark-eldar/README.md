<!-- Copy of ~/workspace/dow4-dark-eldar/README.md. Edit the source, then run tools/sync.py. -->

# Dark Eldar for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Dark Eldar** as its own entry in the
skirmish lobby, playing on the Orks rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches. Its models have normal, metal, glow and occlusion maps since 0.2.0. See [State on 2026-12-25](#state-on-2026-12-25).

<!-- base -->
[Dark Eldar: units and buildings in the game](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Archon | `unit_ork_warbossuniq_default` | Kabal lord leading the raid (Warboss rules). |
| Succubus | `unit_ork_bbossuniq_default` | Arena champion of a Wych Cult (Beastboss rules). |
| Haemonculus | `unit_ork_wurrboyuniq_default` | Flesh-sculptor of the covens (Weirdboy rules). |
| Beastmaster | `unit_ork_bbosssquiguniq_default` | Drives the beast packs on foot (Beastboss on Squigosaur rules). |

## Units

| Dark Eldar | Orks unit it is a twin of |
|---|---|
| Tormented Slaves | `unit_ork_gretchin*` |
| Kabalite Warriors | `unit_ork_shootaboy*` |
| Wyches | `unit_ork_choppaboy*` |
| Scourges | `unit_ork_stormboy*` |
| Incubi | `unit_ork_meganob*` |
| Kabalite Trueborn | `unit_ork_flashgitz*` |
| Khymerae Pack | `unit_ork_beastboy*` |
| Reaver Jetbikes | `unit_ork_squighogboy*` |
| Shredder Drones | `unit_ork_bombsquig*` |
| Wrack | `unit_ork_mekboy*` |
| Mandrake | `unit_ork_wurrboy*` |
| Talos | `unit_ork_deffdread*` |
| Hellions | `unit_ork_deffkopta*` |
| Raider (carries one squad) | `unit_ork_gunwagon*` |
| Dais of Destruction | `unit_ork_gorkanaut*` |
| Archon | `unit_ork_warbossuniq*` |
| Succubus | `unit_ork_bbossuniq*` |
| Haemonculus | `unit_ork_wurrboyuniq*` |
| Beastmaster | `unit_ork_bbosssquiguniq*` |
| Alpha Khymera | `unit_ork_alphasquiguniq*` |

## Transports

*New in 0.7.0.* The Raider carries one squad, commanders on foot included. Select infantry and right-click on the transport to board; its button
"Unload" lets everybody out. A squad inside keeps its card in the unit bar, grey, and nobody shoots from inside. When the transport is destroyed,
its passengers are thrown out with 40 % less health. Vehicles, walkers, Reaver Jetbikes, Hellions, the Khymerae and their Alpha, Shredder Drones and the Devouring Shadow stay outside. Since 0.9.0 computer
players from Medium up use them too: they load fresh squads at the base, drive to the front and let them out about 40 m before the enemy.

## Abilities

*New in 0.6.0. Tested in matches on 2026-12-30.* Every unit has abilities that fit the Dark Eldar, and the
computer player uses them too. They are built from abilities of the stock game (all factions) with own numbers, names and texts; their sounds and most of their effects are stock. Since 0.8.0 a unit glows while one of them runs, the faction's shots and hits have colours of their own, and damaged vehicles and buildings smoke and burn (`OwnEffects = false` in the plugin's config turns this off).

| Who | Ability |
|---|---|
| Tormented Slaves | Forced Labour: repairs vehicles and buildings, the only unit that does |
| Kabalite Warriors | Plasma Grenades with the Sybarite; the member bought with the splinter cannon carries it |
| Wyches | **Combat Drugs** with their leader, the Hekatrix: 25 % faster, in walking and in attacks, for 10 s |
| Scourges | Skyleap |
| Incubi | **Perfect Stroke**: +25 % damage and more armour penetration for 8 s |
| Kabalite Trueborn | **Lance Volley**: 35 % faster fire for 8 s |
| Khymerae Pack | **Pounce**: a jump of up to 25 m onto the enemy |
| Reaver Jetbikes | **Razor Pass**: a charge of up to 40 m through the enemy, knocks him down |
| Wrack | **Paralysing Vapours**: enemies within 25 m are slower and deal less damage for 8 s |
| Mandrake | **Shadow Step**: gone, and there again within 45 m |
| Talos | **Reap**: kills one enemy near it and heals itself |
| Hellions | **Hit and Run**: faster and harder to hurt for 6 s |
| Raider | **Night Veil**: takes 35 % less damage for 8 s |
| Dais of Destruction | Shock Prow (charge); **Splinter Racks**: double fire for 8 s, no longer at the cost of its own health |
| Archon | Webway Strike; **Soul Trap** (equipment): takes one life and heals him |
| Succubus | **Cult Fury**: more damage around her; **Arena Leap** (trait): a jump of up to 30 m; Shardnet (equipment) |
| Haemonculus | **Crucible of Malediction**: area damage at up to 50 m; **Dulled Nerves** (always on): Dark Eldar near him take 10 % less damage |
| Beastmaster | **Blood Frenzy**: more damage around him; **Loose the Pack** (trait): calls a Khymerae Pack; Howl of the Pack (equipment) |

Upgrades, research, stratagems and abilities have pictures of the pack's own; none of the Orks' is left. The research *Soul Thirst*, which did
nothing for this faction, is off the menu.

[Dark Eldar units and commanders with their ability buttons](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/abilities.jpg)

*From a test match, 2026-12-30.*

## Buildings

| Dark Eldar | Orks building it is a twin of |
|---|---|
| Kabal Fortress | `bdg_ork_hq*` |
| Hall of Blood | `bdg_ork_production1*` |
| Wych Cult Arena | `bdg_ork_production2*` |
| Skimmer Shop | `bdg_ork_production3*` |
| Soul Cage | `bdg_ork_banner*` |
| Haemonculus Laboratory | `bdg_ork_healingpost*` |
| Dark Tower | `bdg_ork_listeningpost*` |
| Dark Lance Emplacement | `bdg_ork_mekgun*` |
| Plasma Generator | `bdg_ork_powergenerator*` |
| Power Node | `bdg_ork_powernode*` |
| Beast Pens | `bdg_ork_squighut*` |
| Slave Chamber | `bdg_ork_workshop*` |
| Blade Barricade | `bdg_ork_cover*` |
| Kabal Gate | `bdg_ork_gate*` |
| Dais of Destruction | `bdg_ork_gorkanaut*` |

## Screenshots

<!-- shots -->
[Dark Eldar fighting Orks in a test run](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| [Archon](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/archon.jpg)<br>Archon | [Succubus](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/succubus.jpg)<br>Succubus | [Haemonculus](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/haemonculus.jpg)<br>Haemonculus |
| [Beastmaster](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/beastmaster.jpg)<br>Beastmaster | [Alpha Khymera](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/great_beast.jpg)<br>Alpha Khymera | [Tormented Slaves](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/slave.jpg)<br>Tormented Slaves |
| [Kabalite Warriors](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/warrior.jpg)<br>Kabalite Warriors | [Wyches](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/wych.jpg)<br>Wyches | [Kabalite Trueborn](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/trueborn.jpg)<br>Kabalite Trueborn |
| [Incubi](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/incubus.jpg)<br>Incubi | [Scourges](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/scourge.jpg)<br>Scourges | [Hellions](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/hellion.jpg)<br>Hellions |
| [Mandrakes](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/mandrake.jpg)<br>Mandrakes | [Wracks](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/wrack.jpg)<br>Wracks | [Khymerae Pack](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/warp_beast.jpg)<br>Khymerae Pack |
| [Reaver Jetbikes](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/reaver.jpg)<br>Reaver Jetbikes | [Talos](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/talos.jpg)<br>Talos | [Raider](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/raider.jpg)<br>Raider |
| [Dais of Destruction](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/dais.jpg)<br>Dais of Destruction | [Sybarite](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/sybarite.jpg)<br>Sybarite | [Shredder Drone](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/units/drone.jpg)<br>Shredder Drone |

### Building pictures

| | | |
|---|---|---|
| [Kabal Fortress](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/buildings/bld_hq.jpg)<br>Kabal Fortress | [Hall of Blood](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/buildings/bld_hall_of_blood.jpg)<br>Hall of Blood | [Wych Cult Arena](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/buildings/bld_arena.jpg)<br>Wych Cult Arena |
| [Skimmer Shop](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/buildings/bld_skimmer_shop.jpg)<br>Skimmer Shop | [Soul Cage](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/buildings/bld_soul_cage.jpg)<br>Soul Cage | [Haemonculus Laboratory](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/buildings/bld_laboratory.jpg)<br>Haemonculus Laboratory |
| [Slave Chamber](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/buildings/bld_foundry.jpg)<br>Slave Chamber | [Beast Pens](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/buildings/bld_beast_pens.jpg)<br>Beast Pens | [Dark Tower](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/buildings/bld_listening_post.jpg)<br>Dark Tower |
| [Dark Tower (upgraded)](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/buildings/bld_listening_post_2.jpg)<br>Dark Tower (upgraded) | [Dark Lance Emplacement](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/buildings/bld_dark_lance.jpg)<br>Dark Lance Emplacement | [Plasma Generator](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/buildings/bld_generator.jpg)<br>Plasma Generator |
| [Power Node](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/buildings/bld_node.jpg)<br>Power Node | [Blade Barricade](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/buildings/bld_cover.jpg)<br>Blade Barricade | [Kabal Gate](https://github.com/narfman0/dow4-dark-eldar/blob/main/docs/buildings/bld_gate.jpg)<br>Kabal Gate |
<!-- /shots -->

## State on 2026-12-25

- **Models:** 37 of 38 shown in the last showcase run (never drawn: `bld_dais`).
- **Skirmish AI:** last test match **won** (the pack on VeryHard with two stock allies against three VeryEasy opponents, one map, about ten minutes): 27 structures, 3 production buildings, 1 upgrade stages, 21 units of 7 kinds.
- **Resource:** **Soul Essence** (in the Ork meter's slot; its levels work as the Ork meter's do). Earned only from enemies killed: model 0.2, vehicle 1.5, building 0.5, manned building 0.25, hero 4. The donor's own income is off for this faction. The numbers live in `pack/pack.json` (`resource`) and nowhere else. They were scaled so the faction lands where its donor does after ten minutes; the last check match ended at 52 of 70. One match is a range check, not proof of balance.
- **Lobby number:** `value` in `pack/pack.json` is a wish. The plugin hands the numbers out when the game starts and moves the faction to a free one if another mod holds it.

Open:

- The building `bld_dais` never appears in the game.
- The AI upgrades its production buildings only in some matches, which thins its unit variety.
- Not judged yet: animations in motion, voices by ear, unit pictures in the HUD.

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4DarkEldar-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. Nothing else is needed: from 0.8.0 on the zip adds one folder, `BepInEx/plugins/DoW4DarkEldar/`, with the faction and
   its own copy of the shared plugin. With several factions the newest copy runs for all of them, so the order of unpacking does not
   matter.
3. Pick **Dark Eldar** in the skirmish lobby's faction list.

**Update:** unpack the new zip over the old one. Up to 0.7.0 all factions lay together in `BepInEx/plugins/DoW4Factions/`. They may stay
there: of a faction that is there twice the newer one is used. Of zips up to 0.7.0 unpack the one with the highest version last.

**Uninstall:** delete `BepInEx/plugins/DoW4DarkEldar/`, and `BepInEx/plugins/DoW4Factions/packs/dke/` if it is there.

The download brings the faction's models, unit pictures and voices since 0.3.1 (0.3.0 and older hold code and tables only, so
the faction looks and sounds like the one whose rules it uses). They are converted from Ultimate Apocalypse, the mods it carries
and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## What is in this repository

Data tables (identifiers, donor links, names and numbers, `pack/*.json`), MIT licence. Models, pictures and audio are in
the release zips only and are not under that licence (the screenshots in `docs/` are captures of the running game).
`mapping.json` and `voices.json` describe which model and voice set go with which unit; the DoW4 Factions tools build the files
([dow4-factions, Art](https://github.com/narfman0/dow4-factions#art)).

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
