<!-- Copy of ~/workspace/dow4-dark-eldar/README.md. Edit the source, then run tools/sync.py. -->

# Dark Eldar for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Dark Eldar** as its own entry in the
skirmish lobby, playing on the Orks rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches; nobody has played it by hand yet. Its models have normal, metal, glow and occlusion maps since 0.2.0. See [State on 2026-12-25](#state-on-2026-12-25).

<!-- base -->
![Dark Eldar: units and buildings in the game](docs/base.jpg)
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
| Shredder Drone | `unit_ork_bombsquig*` |
| Wracks | `unit_ork_mekboy*` |
| Mandrakes | `unit_ork_wurrboy*` |
| Talos | `unit_ork_deffdread*` |
| Hellions | `unit_ork_deffkopta*` |
| Raider | `unit_ork_gunwagon*` |
| Dais of Destruction | `unit_ork_gorkanaut*` |
| Archon | `unit_ork_warbossuniq*` |
| Succubus | `unit_ork_bbossuniq*` |
| Haemonculus | `unit_ork_wurrboyuniq*` |
| Beastmaster | `unit_ork_bbosssquiguniq*` |
| Alpha Khymera | `unit_ork_alphasquiguniq*` |
| Devouring Shadow | `unit_ork_wurrboyjaw*` |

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
![Dark Eldar fighting Orks in a test run](docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| ![Archon](docs/units/archon.jpg)<br>Archon | ![Succubus](docs/units/succubus.jpg)<br>Succubus | ![Haemonculus](docs/units/haemonculus.jpg)<br>Haemonculus |
| ![Beastmaster](docs/units/beastmaster.jpg)<br>Beastmaster | ![Alpha Khymera](docs/units/great_beast.jpg)<br>Alpha Khymera | ![Tormented Slaves](docs/units/slave.jpg)<br>Tormented Slaves |
| ![Kabalite Warriors](docs/units/warrior.jpg)<br>Kabalite Warriors | ![Wyches](docs/units/wych.jpg)<br>Wyches | ![Kabalite Trueborn](docs/units/trueborn.jpg)<br>Kabalite Trueborn |
| ![Incubi](docs/units/incubus.jpg)<br>Incubi | ![Scourges](docs/units/scourge.jpg)<br>Scourges | ![Hellions](docs/units/hellion.jpg)<br>Hellions |
| ![Mandrakes](docs/units/mandrake.jpg)<br>Mandrakes | ![Wracks](docs/units/wrack.jpg)<br>Wracks | ![Khymerae Pack](docs/units/warp_beast.jpg)<br>Khymerae Pack |
| ![Reaver Jetbikes](docs/units/reaver.jpg)<br>Reaver Jetbikes | ![Talos](docs/units/talos.jpg)<br>Talos | ![Raider](docs/units/raider.jpg)<br>Raider |
| ![Dais of Destruction](docs/units/dais.jpg)<br>Dais of Destruction | ![Sybarite](docs/units/sybarite.jpg)<br>Sybarite | ![Shredder Drone](docs/units/drone.jpg)<br>Shredder Drone |

### Building pictures

| | | |
|---|---|---|
| ![Kabal Fortress](docs/buildings/bld_hq.jpg)<br>Kabal Fortress | ![Hall of Blood](docs/buildings/bld_hall_of_blood.jpg)<br>Hall of Blood | ![Wych Cult Arena](docs/buildings/bld_arena.jpg)<br>Wych Cult Arena |
| ![Skimmer Shop](docs/buildings/bld_skimmer_shop.jpg)<br>Skimmer Shop | ![Soul Cage](docs/buildings/bld_soul_cage.jpg)<br>Soul Cage | ![Haemonculus Laboratory](docs/buildings/bld_laboratory.jpg)<br>Haemonculus Laboratory |
| ![Slave Chamber](docs/buildings/bld_foundry.jpg)<br>Slave Chamber | ![Beast Pens](docs/buildings/bld_beast_pens.jpg)<br>Beast Pens | ![Dark Tower](docs/buildings/bld_listening_post.jpg)<br>Dark Tower |
| ![Dark Tower (upgraded)](docs/buildings/bld_listening_post_2.jpg)<br>Dark Tower (upgraded) | ![Dark Lance Emplacement](docs/buildings/bld_dark_lance.jpg)<br>Dark Lance Emplacement | ![Plasma Generator](docs/buildings/bld_generator.jpg)<br>Plasma Generator |
| ![Power Node](docs/buildings/bld_node.jpg)<br>Power Node | ![Blade Barricade](docs/buildings/bld_cover.jpg)<br>Blade Barricade | ![Kabal Gate](docs/buildings/bld_gate.jpg)<br>Kabal Gate |
<!-- /shots -->

## State on 2026-12-25

- **Models:** 37 of 38 shown in the last showcase run (never drawn: `bld_dais`).
- **Skirmish AI:** last test match **won** (the pack on VeryHard with two stock allies against three VeryEasy opponents, one map, about ten minutes): 27 structures, 3 production buildings, 1 upgrade stages, 21 units of 7 kinds.
- **Resource:** **Soul Essence** (in the Ork meter's slot; its levels work as the Ork meter's do). Earned only from enemies killed: model 0.2, vehicle 1.5, building 0.5, manned building 0.25, hero 4. The donor's own income is off for this faction. The numbers live in `pack/pack.json` (`resource`) and nowhere else. They were scaled so the faction lands where its donor does after ten minutes; the last check match ended at 52 of 70. One match is a range check, not proof of balance.
- **Lobby number:** `value` in `pack/pack.json` is a wish. The plugin hands the numbers out when the game starts and moves the faction to a free one if another mod holds it.

Open:

- Nobody has played this faction by hand yet: everything here is from AI matches and showcase runs.
- The meter's word is a picture and still reads "WAAAGH!", in the pack's colours.
- The building `bld_dais` never appears in the game.
- The AI upgrades its production buildings only in some matches, which thins its unit variety.
- Not judged yet: animations in motion, voices by ear, unit pictures in the HUD, stratagem and ability names on screen.

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4DarkEldar-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. It holds the shared plugin and this pack (`BepInEx/plugins/DoW4Factions/packs/dke/`). The zips of
   several factions go over each other.
3. Pick **Dark Eldar** in the skirmish lobby's faction list.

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
