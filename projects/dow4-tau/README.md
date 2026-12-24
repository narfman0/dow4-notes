<!-- Copy of ~/workspace/dow4-tau/README.md. Edit the source, then run tools/sync.py. -->

# Tau Empire for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Tau Empire** as its own entry in the
skirmish lobby, playing on the Adeptus Mechanicus rules. Single-player skirmish only.

**Status:** Names and commanders only so far: units and buildings still look and play like the donor's.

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
| Earth Caste Engineer | `unit_adm_datasmith*` |
| Crisis Battlesuits | `unit_adm_kastelan*` |
| Krootox Riders | `unit_adm_katabreach*` |
| Broadside Battlesuits | `unit_adm_katadestroy*` |
| Piranha | `unit_adm_ironstrider*` |
| Sky Ray | `unit_adm_dunecrawler*` |
| Hammerhead | `unit_adm_skorpius*` |
| Riptide | `unit_adm_knightcastellan*` |
| Gun Drone | `unit_adm_servoskull*` |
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
| Battlesuit Bay | `bdg_adm_production4*` |
| Drone Beacon | `bdg_adm_pylon*` |
| Shield Generator | `bdg_adm_shieldsmall*` |
| Large Shield Generator | `bdg_adm_shieldlarge*` |
| Orca Drop Zone | `bdg_adm_dropkeep*` |
| Manta Delivery | `bdg_adm_katadelivery*` |
| Listening Post | `bdg_adm_listeningpost*` |
| Plasma Generator | `bdg_adm_powergenerator*` |
| Power Node | `bdg_adm_powernode*` |
| Drone Turret | `bdg_adm_turretsmall*` |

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
