<!-- Copy of ~/workspace/dow4-inquisition/README.md. Edit the source, then run tools/sync.py. -->

# Inquisition for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Inquisition** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** Names and commanders only so far: units and buildings still look and play like the donor's.

## Commanders

| Commander | Rules of | |
|---|---|---|
| Grand Master | `unit_spm_termcptuniq_default` | Terminator-armoured lord of the Grey Knights (Terminator Captain rules). |
| Inquisitor Lord | `unit_spm_phoboscptuniq_default` | Daemonhunter with a retinue (Phobos Captain rules). |
| Grey Knight Librarian | `unit_spm_chflibruniq_default` | Battle psyker (Chief Librarian rules). |
| Brother-Captain | `unit_spm_chaplainuniq_default` | Leads the strike force from the front (Chaplain rules). |

## Units

| Inquisition | Space Marines unit it is a twin of |
|---|---|
| Inquisitorial Storm Troopers | `unit_spm_infiltrat*` |
| Grey Knight Squad | `unit_spm_intercessor*` |
| Incinerator Squad | `unit_spm_infernus*` |
| Death Cult Assassins | `unit_spm_asintercessor*` |
| Interceptor Squad | `unit_spm_asintjumppack*` |
| Purifier Squad | `unit_spm_bladeguard*` |
| Vindicare Assassins | `unit_spm_eliminator*` |
| Purgation Squad | `unit_spm_eradic*` |
| Grey Knight Terminators | `unit_spm_terminator*` |
| Storm Trooper Outriders | `unit_spm_outrider*` |
| Grey Knight Dreadnought | `unit_spm_dreadnoughtrdm*` |
| Dreadknight | `unit_spm_invictor*` |
| Razorback | `unit_spm_gladiator_reaper*` |
| Predator | `unit_spm_gladiator_valiant*` |
| Land Raider | `unit_spm_repulsorexec*` |
| Supreme Grand Master | `unit_spm_primarch*` |
| Grand Master | `unit_spm_termcptuniq*` |
| Inquisitor Lord | `unit_spm_phoboscptuniq*` |
| Grey Knight Librarian | `unit_spm_chflibruniq*` |
| Brother-Captain | `unit_spm_chaplainuniq*` |

## Buildings

| Inquisition | Space Marines building it is a twin of |
|---|---|
| Inquisitorial Stronghold | `bdg_spm_hq*` |
| Grey Knight Barracks | `bdg_spm_production1*` |
| Machine Shrine | `bdg_spm_production2*` |
| Hall of Champions | `bdg_spm_production3*` |
| Librarium | `bdg_spm_researchcenter*` |
| Teleportarium | `bdg_spm_redeployment*` |
| Listening Post | `bdg_spm_listeningpost*` |
| Plasma Generator | `bdg_spm_powergenerator*` |
| Power Node | `bdg_spm_powernode*` |
| Heavy Bolter Turret | `bdg_spm_turretsmall*` |
| Psycannon Turret | `bdg_spm_turretlarge*` |

## Install

1. Install the DoW4 Factions plugin (see its README).
2. Copy this repository's `pack/` folder to `BepInEx/plugins/DoW4Factions/packs/inq/`.
3. Pick **Inquisition** in the skirmish lobby's faction list.

## What is in this repository

Data tables only: identifiers, donor links, names and numbers (`pack/*.json`), MIT licence. No models,
pictures or audio are included or distributed. `mapping.json` and `voices.json` describe which model and
voice set go with which unit; the files themselves are built locally with the DoW4 Factions tools from art
you already have and stay on your machine.

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
