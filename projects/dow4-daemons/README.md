<!-- Copy of ~/workspace/dow4-daemons/README.md. Edit the source, then run tools/sync.py. -->

# Chaos Daemons for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Chaos Daemons** as its own entry in the
skirmish lobby, playing on the Orks rules. Single-player skirmish only.

**Status:** Names and commanders only so far: units and buildings still look and play like the donor's.

## Commanders

| Commander | Rules of | |
|---|---|---|
| Bloodthirster | `unit_ork_warbossuniq_default` | Greater daemon of war (Warboss rules). |
| Herald | `unit_ork_bbossuniq_default` | Leads the lesser daemons (Beastboss rules). |
| Lord of Change | `unit_ork_wurrboyuniq_default` | Greater daemon of sorcery (Weirdboy rules). |
| Herald on Juggernaut | `unit_ork_bbosssquiguniq_default` | Mounted herald (Beastboss on Squigosaur rules). |

## Units

| Chaos Daemons | Orks unit it is a twin of |
|---|---|
| Nurglings | `unit_ork_gretchin*` |
| Pink Horrors | `unit_ork_shootaboy*` |
| Bloodletters | `unit_ork_choppaboy*` |
| Furies | `unit_ork_stormboy*` |
| Daemonettes | `unit_ork_nob*` |
| Plaguebearers | `unit_ork_meganob*` |
| Flamers of Tzeentch | `unit_ork_flashgitz*` |
| Flesh Hounds | `unit_ork_beastboy*` |
| Seekers | `unit_ork_squighogboy*` |
| Brimstone Horrors | `unit_ork_bombsquig*` |
| Soul Forger | `unit_ork_mekboy*` |
| Herald of Tzeentch | `unit_ork_wurrboy*` |
| Soul Grinder | `unit_ork_deffdread*` |
| Plague Drone | `unit_ork_deffkopta*` |
| Skull Cannon | `unit_ork_gunwagon*` |
| Daemon Lord | `unit_ork_gorkanaut*` |
| Bloodthirster | `unit_ork_warbossuniq*` |
| Herald | `unit_ork_bbossuniq*` |
| Lord of Change | `unit_ork_wurrboyuniq*` |
| Herald on Juggernaut | `unit_ork_bbosssquiguniq*` |
| Alpha Flesh Hound | `unit_ork_alphasquiguniq*` |

## Buildings

| Chaos Daemons | Orks building it is a twin of |
|---|---|
| Warp Rift | `bdg_ork_hq*` |
| Daemon Gate | `bdg_ork_production1*` |
| Blood Pit | `bdg_ork_production2*` |
| Soul Forge | `bdg_ork_production3*` |
| Icon of Chaos | `bdg_ork_banner*` |
| Garden Shrine | `bdg_ork_healingpost*` |
| Warp Beacon | `bdg_ork_listeningpost*` |
| Skull Battery | `bdg_ork_mekgun*` |
| Warp Conduit | `bdg_ork_powergenerator*` |
| Power Node | `bdg_ork_powernode*` |
| Warp Storm | `bdg_ork_rok*` |
| Bone Yard | `bdg_ork_scrapyard*` |
| Kennels | `bdg_ork_squighut*` |
| Warpfire Turret | `bdg_ork_turretsmall*` |
| Hell Forge | `bdg_ork_workshop*` |

## Install

1. Install the DoW4 Factions plugin (see its README).
2. Copy this repository's `pack/` folder to `BepInEx/plugins/DoW4Factions/packs/dae/`.
3. Pick **Chaos Daemons** in the skirmish lobby's faction list.

## What is in this repository

Data tables only: identifiers, donor links, names and numbers (`pack/*.json`), MIT licence. No models,
pictures or audio are included or distributed. `mapping.json` and `voices.json` describe which model and
voice set go with which unit; the files themselves are built locally with the DoW4 Factions tools from art
you already have and stay on your machine.

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
