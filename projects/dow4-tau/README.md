<!-- Copy of ~/workspace/dow4-tau/README.md. Edit the source, then run tools/sync.py. -->

# Tau Empire for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Tau Empire** as its own entry in the
skirmish lobby, playing on the Adeptus Mechanicus rules. Single-player skirmish only.

**Status:** Stage 3 review of the first art build. All 38 models were built and looked at on contact sheets and unit pictures; none has been seen in the game yet (the showcase run returned no photos). 26 look right; 7 have parts that baked black (Cadre Headquarters, Mont'ka Shrine, Drone Beacon, Tau Commander, Broadside, Hammerhead, Sky Ray: a converter fault, open); 5 had stray, missing or untextured parts and are corrected in the tables (Kroot, Krootox, Earth Caste Overseer, Vehicle Beacon, Listening Post). 9 model jobs wait for a rebuild: those 5, the headquarters and generator, and two new loadouts that have never been built (ion cannon Hammerhead, plasma turret). Known in-game fault: the Tau Commander is drawn as one of his escorts. Heights are estimates, checked against four measured donor buildings only; facing, hover height and voices are unchecked, and the HUD colour is not set.

## Commanders

| Commander | Rules of | |
|---|---|---|
| Tau Commander | `unit_adm_skimarshaluniq_default` | Battlesuit commander of the cadre (Skitarii Marshal rules). |
| Ethereal | `unit_adm_tchnoarchuniq_default` | Caste leader who steadies the line (Technoarcheologist rules). |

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
| Riptide | `unit_adm_knightcastellan*` |
| Marker Drone | `unit_adm_infoslaveskull*` |
| Tau Commander | `unit_adm_skimarshaluniq*` |
| Ethereal | `unit_adm_tchnoarchuniq*` |
| Earth Caste Overseer | `unit_adm_tchpriestuniq*` |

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

## Install

1. Install the DoW4 Factions plugin (see its README).
2. Copy this repository's `pack/` folder to `BepInEx/plugins/DoW4Factions/packs/tau/`.
3. Pick **Tau Empire** in the skirmish lobby's faction list.

## What is in this repository

Data tables only: identifiers, donor links, names and numbers (`pack/*.json`), MIT licence. No models,
pictures or audio are included or distributed. `mapping.json` and `voices.json` describe which model and
voice set go with which unit; the files themselves are built locally with the DoW4 Factions tools from art
you already have and stay on your machine.

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
