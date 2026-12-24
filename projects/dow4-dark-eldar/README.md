<!-- Copy of ~/workspace/dow4-dark-eldar/README.md. Edit the source, then run tools/sync.py. -->

# Dark Eldar for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Dark Eldar** as its own entry in the
skirmish lobby, playing on the Orks rules. Single-player skirmish only.

**Status:** Names and commanders only so far: units and buildings still look and play like the donor's.

## Commanders

| Commander | Rules of | |
|---|---|---|
| Archon | `unit_ork_warbossuniq_default` | Kabal lord leading the raid (Warboss rules). |
| Succubus | `unit_ork_bbossuniq_default` | Arena champion of a Wych Cult (Beastboss rules). |
| Haemonculus | `unit_ork_wurrboyuniq_default` | Flesh-sculptor of the covens (Weirdboy rules). |
| Beastmaster | `unit_ork_bbosssquiguniq_default` | Rides at the head of the pack (Beastboss on Squigosaur rules). |

## Units

| Dark Eldar | Orks unit it is a twin of |
|---|---|
| Tormented Slaves | `unit_ork_gretchin*` |
| Kabalite Warriors | `unit_ork_shootaboy*` |
| Wyches | `unit_ork_choppaboy*` |
| Scourges | `unit_ork_stormboy*` |
| Incubi | `unit_ork_nob*` |
| Grotesques | `unit_ork_meganob*` |
| Kabalite Trueborn | `unit_ork_flashgitz*` |
| Khymerae Pack | `unit_ork_beastboy*` |
| Reaver Jetbikes | `unit_ork_squighogboy*` |
| Razorwing Flock | `unit_ork_bombsquig*` |
| Wracks | `unit_ork_mekboy*` |
| Mandrakes | `unit_ork_wurrboy*` |
| Talos | `unit_ork_deffdread*` |
| Venom | `unit_ork_deffkopta*` |
| Raider | `unit_ork_gunwagon*` |
| Dais of Destruction | `unit_ork_gorkanaut*` |
| Archon | `unit_ork_warbossuniq*` |
| Succubus | `unit_ork_bbossuniq*` |
| Haemonculus | `unit_ork_wurrboyuniq*` |
| Beastmaster | `unit_ork_bbosssquiguniq*` |
| Alpha Khymera | `unit_ork_alphasquiguniq*` |

## Buildings

| Dark Eldar | Orks building it is a twin of |
|---|---|
| Kabal Fortress | `bdg_ork_hq*` |
| Hall of Blood | `bdg_ork_production1*` |
| Wych Cult Arena | `bdg_ork_production2*` |
| Skimmer Shop | `bdg_ork_production3*` |
| Soul Cage | `bdg_ork_banner*` |
| Haemonculus Laboratory | `bdg_ork_healingpost*` |
| Listening Post | `bdg_ork_listeningpost*` |
| Dark Lance Emplacement | `bdg_ork_mekgun*` |
| Plasma Generator | `bdg_ork_powergenerator*` |
| Power Node | `bdg_ork_powernode*` |
| Webway Portal | `bdg_ork_rok*` |
| Slave Pens | `bdg_ork_scrapyard*` |
| Beast Pens | `bdg_ork_squighut*` |
| Splinter Turret | `bdg_ork_turretsmall*` |
| Dark Foundry | `bdg_ork_workshop*` |

## Install

1. Install the DoW4 Factions plugin (see its README).
2. Copy this repository's `pack/` folder to `BepInEx/plugins/DoW4Factions/packs/dke/`.
3. Pick **Dark Eldar** in the skirmish lobby's faction list.

## What is in this repository

Data tables only: identifiers, donor links, names and numbers (`pack/*.json`), MIT licence. No models,
pictures or audio are included or distributed. `mapping.json` and `voices.json` describe which model and
voice set go with which unit; the files themselves are built locally with the DoW4 Factions tools from art
you already have and stay on your machine.

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
