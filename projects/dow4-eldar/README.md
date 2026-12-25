<!-- Copy of ~/workspace/dow4-eldar/README.md. Edit the source, then run tools/sync.py. -->

# Eldar for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Eldar** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** All 40 models (23 units, 17 buildings) are built; each was checked on its render sheet row or unit picture, and 30 of them on a photo from one in-game showcase run (10 were not caught: 5 walked off, 5 were never drawn). After that review 4 models wait for a rebuild (both Wraithlords move to another source model that was never converted, because the first one's torso bakes black; both War Walkers lose two black parts) and the size or hover height of 6 models was changed; none of those changes has been seen in the game. Voices are built (692 lines) but not checked by ear.

## Commanders

| Commander | Rules of | |
|---|---|---|
| Farseer | `unit_spm_chflibruniq_default` | Seer of the craftworld, reading the skein of fate (Chief Librarian rules). |
| Autarch | `unit_spm_phoboscptuniq_default` | Master of every path of war, striking from the webway (Phobos Captain rules). |
| Warlock | `unit_spm_chaplainuniq_default` | Battle seer who walks beside the Guardians (Chaplain rules). |
| Avatar of Khaine | `unit_spm_termcptuniq_default` | The Bloody-Handed God made manifest in burning iron (Terminator Captain rules). |

## Units

| Eldar | Space Marines unit it is a twin of |
|---|---|
| Rangers | `unit_spm_infiltrat*` |
| Guardian Defenders | `unit_spm_intercessor*` |
| Storm Guardians | `unit_spm_infernus*` |
| Howling Banshees | `unit_spm_asintercessor*` |
| Swooping Hawks | `unit_spm_asintjumppack*` |
| Striking Scorpions | `unit_spm_bladeguard*` |
| Dark Reapers | `unit_spm_eliminator*` |
| Fire Dragons | `unit_spm_eradic*` |
| Wraithguard | `unit_spm_terminator*` |
| Jetbike Squadron | `unit_spm_outrider*` |
| Wraithlord | `unit_spm_dreadnoughtrdm*` |
| War Walker | `unit_spm_invictor*` |
| Falcon | `unit_spm_gladiator_reaper*` |
| Fire Prism | `unit_spm_gladiator_valiant*` |
| Wave Serpent | `unit_spm_repulsorexec*` |
| Phoenix Lord | `unit_spm_primarch*` |
| Farseer | `unit_spm_chflibruniq*` |
| Autarch | `unit_spm_phoboscptuniq*` |
| Warlock | `unit_spm_chaplainuniq*` |
| Avatar of Khaine | `unit_spm_termcptuniq*` |

## Buildings

| Eldar | Space Marines building it is a twin of |
|---|---|
| Webway Assembly | `bdg_spm_hq*` |
| Aspect Portal | `bdg_spm_production1*` |
| Support Portal | `bdg_spm_production2*` |
| Vaul Portal | `bdg_spm_production3*` |
| Soul Shrine | `bdg_spm_researchcenter*` |
| Webway Gate | `bdg_spm_redeployment*` |
| Webway Portal | `bdg_spm_droppod*` |
| Listening Shrine | `bdg_spm_listeningpost*` |
| Plasma Generator | `bdg_spm_powergenerator*` |
| Power Node | `bdg_spm_powernode*` |
| Shuriken Platform | `bdg_spm_turretsmall*` |
| Brightlance Platform | `bdg_spm_turretlarge*` |

## Install

1. Install the DoW4 Factions plugin (see its README).
2. Copy this repository's `pack/` folder to `BepInEx/plugins/DoW4Factions/packs/eld/`.
3. Pick **Eldar** in the skirmish lobby's faction list.

## What is in this repository

Data tables only: identifiers, donor links, names and numbers (`pack/*.json`), MIT licence. No models,
pictures or audio are included or distributed. `mapping.json` and `voices.json` describe which model and
voice set go with which unit; the files themselves are built locally with the DoW4 Factions tools from art
you already have and stay on your machine.

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
