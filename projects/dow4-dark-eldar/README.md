<!-- Copy of ~/workspace/dow4-dark-eldar/README.md. Edit the source, then run tools/sync.py. -->

# Dark Eldar for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Dark Eldar** as its own entry in the
skirmish lobby, playing on the Orks rules. Single-player skirmish only.

**Status:** Stage 3 review of the first art build. The tables hold 38 models (21 units, 17 buildings); 36 were built and looked at, and 16 building jobs now wait for a rebuild (14 with new part lists: pieces that sat under the ground are out and the gun tower no longer shows three tiers at once; 2 new tower tiers). One showcase run in the game photographed 29 of the 36 built models; Incubi, Mandrakes, Scourges and the Dais build site were drawn but left before a picture; Sybarite, Slave Chamber and Haemonculus Laboratory were never drawn; the Hellion, Raider and beast pack photos are blocked by scenery. Voices are decoded but not judged by ear. Nothing here is a finished look.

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
