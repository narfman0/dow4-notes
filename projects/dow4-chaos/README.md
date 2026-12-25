<!-- Copy of ~/workspace/dow4-chaos/README.md. Edit the source, then run tools/sync.py. -->

# Chaos Space Marines for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Chaos Space Marines** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** Reviewed against a first art build (38 of 39 models) and one showcase run in the game (29 models photographed). The corrections from that review are in the tables but have not been rebuilt or run again; one commander model does not convert yet and two buildings have black areas. See docs/stage3-review.md.

## Commanders

| Commander | Rules of | |
|---|---|---|
| Chaos Lord | `unit_spm_termcptuniq_default` | Warlord of the traitor legions (Terminator Captain rules). |
| Sorcerer | `unit_spm_chflibruniq_default` | Master of the warp (Chief Librarian rules). |
| Icon Bearer | `unit_spm_chaplainuniq_default` | Carries the warband's icon into battle (Chaplain rules). |
| Aspiring Champion | `unit_spm_phoboscptuniq_default` | Raider captain (Phobos Captain rules). |

## Units

| Chaos Space Marines | Space Marines unit it is a twin of |
|---|---|
| Cultists | `unit_spm_infiltrat*` |
| Chaos Space Marines | `unit_spm_intercessor*` |
| Plague Marines | `unit_spm_infernus*` |
| Khorne Berzerkers | `unit_spm_asintercessor*` |
| Raptors | `unit_spm_asintjumppack*` |
| Possessed Marines | `unit_spm_bladeguard*` |
| Noise Marines | `unit_spm_eliminator*` |
| Havocs | `unit_spm_eradic*` |
| Chaos Terminators | `unit_spm_terminator*` |
| Chaos Bikers | `unit_spm_outrider*` |
| Chaos Dreadnought | `unit_spm_dreadnoughtrdm*` |
| Defiler | `unit_spm_invictor*` |
| Chaos Predator | `unit_spm_gladiator_reaper*` |
| Chaos Vindicator | `unit_spm_gladiator_valiant*` |
| Chaos Land Raider | `unit_spm_repulsorexec*` |
| Daemon Prince | `unit_spm_primarch*` |
| Chaos Lord | `unit_spm_termcptuniq*` |
| Sorcerer | `unit_spm_chflibruniq*` |
| Icon Bearer | `unit_spm_chaplainuniq*` |
| Aspiring Champion | `unit_spm_phoboscptuniq*` |

## Buildings

| Chaos Space Marines | Space Marines building it is a twin of |
|---|---|
| Desecrated Stronghold | `bdg_spm_hq*` |
| Chaos Temple | `bdg_spm_production1*` |
| Machine Pit | `bdg_spm_production2*` |
| Daemon Pit | `bdg_spm_production3*` |
| Sacrificial Circle | `bdg_spm_researchcenter*` |
| Warp Gate | `bdg_spm_redeployment*` |
| Dreadclaw | `bdg_spm_droppod*` |
| Listening Post | `bdg_spm_listeningpost*` |
| Plasma Generator | `bdg_spm_powergenerator*` |
| Power Node | `bdg_spm_powernode*` |
| Heavy Bolter Turret | `bdg_spm_turretsmall*` |
| Hellfire Tower | `bdg_spm_turretlarge*` |

## Install

1. Install the DoW4 Factions plugin (see its README).
2. Copy this repository's `pack/` folder to `BepInEx/plugins/DoW4Factions/packs/csm/`.
3. Pick **Chaos Space Marines** in the skirmish lobby's faction list.

## What is in this repository

Data tables only: identifiers, donor links, names and numbers (`pack/*.json`), MIT licence. No models,
pictures or audio are included or distributed. `mapping.json` and `voices.json` describe which model and
voice set go with which unit; the files themselves are built locally with the DoW4 Factions tools from art
you already have and stay on your machine.

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
