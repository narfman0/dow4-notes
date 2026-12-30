<!-- Copy of ~/workspace/dow4-thousand-sons/README.md. Edit the source, then run tools/sync.py. -->

# Thousand Sons for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Thousand Sons** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI won its check match; nobody has played it by hand yet.

<!-- base -->
![Thousand Sons: units and buildings in the game](docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Scarab Occult Lord | `unit_spm_termcptuniq_default` | Sorcerer in Terminator armour. |
| Exalted Sorcerer | `unit_spm_chflibruniq_default` | Master of the cabal. |
| Lord of Change | `unit_spm_chaplainuniq_default` | Greater daemon of Tzeentch. |
| Tzeentch Sorcerer | `unit_spm_phoboscptuniq_default` | Sees the thread before it is cut. |

### Magnus the Red: bought during the match

The Crimson King, Daemon Primarch of Tzeentch (Primarch rules, `unit_spm_primarch_lion`).

He is not on the lobby's commander list. Pick one of the commanders above; in the match your headquarters, the Desecrated Stronghold,
sells Magnus too, so you can have both on the field, one of each. He costs 700 requisition and 60 power and takes 45 seconds. If he
falls, you can buy him again for the same price (is the headquarters still selected, select something else first, or his button does
not show). Computer players do not get him yet.

This comes with the first release after plugin 0.4.7. In the downloads up to then Magnus is the first commander on the lobby's list.

## Units

| Thousand Sons | Space Marines unit it is a twin of |
|---|---|
| Cultists | `unit_spm_infiltrat*` |
| Rubric Marines | `unit_spm_intercessor*` |
| Pink Horrors | `unit_spm_infernus*` |
| Khopesh Rubricae | `unit_spm_asintercessor*` |
| Screamers of Tzeentch | `unit_spm_asintjumppack*` |
| Possessed | `unit_spm_bladeguard*` |
| Cabal Sorcerers | `unit_spm_eliminator*` |
| Havocs | `unit_spm_eradic*` |
| Scarab Occult Terminators | `unit_spm_terminator*` |
| Heralds of Tzeentch | `unit_spm_outrider*` |
| Sorcerous Dreadnought | `unit_spm_dreadnoughtrdm*` |
| Deceiver | `unit_spm_invictor*` |
| Chaos Predator | `unit_spm_gladiator_reaper*` |
| Chaos Vindicator | `unit_spm_gladiator_valiant*` |
| Chaos Land Raider | `unit_spm_repulsorexec*` |
| Magnus the Red | `unit_spm_primarch*` |
| Scarab Occult Lord | `unit_spm_termcptuniq*` |
| Exalted Sorcerer | `unit_spm_chflibruniq*` |
| Lord of Change | `unit_spm_chaplainuniq*` |
| Tzeentch Sorcerer | `unit_spm_phoboscptuniq*` |

## Buildings

| Thousand Sons | Space Marines building it is a twin of |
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

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4ThousandSons-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. It holds the shared plugin and this pack (`BepInEx/plugins/DoW4Factions/packs/tso/`). The zips of
   several factions go over each other; unpack the one with the highest version last, because each brings its own plugin.
3. Pick **Thousand Sons** in the skirmish lobby's faction list.

The download brings the faction's models, unit pictures and voices. They are converted from Ultimate Apocalypse, the mods it
carries and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## Better models, if you own Space Marine 2

`python better_models.py` makes better models from your own copy of:

| Your game | Units |
|---|---|
| Warhammer 40,000: Space Marine 2 | 12: Cultists, Rubric Marines, Khopesh Rubricae, Cabal Sorcerers, Aspiring Sorcerer, Havocs, Scarab Occult Terminators, Sorcerous Dreadnought, Heralds of Tzeentch, Exalted Sorcerer, Tzeentch Sorcerer, Lord of Change |

They stay on your machine and are never part of a download.

## What is in this repository

Data tables (identifiers, donor links, names and numbers, `pack/*.json`) and one script, MIT licence. Models, pictures and audio are in
the release zips only and are not under that licence (the screenshots in `docs/` are captures of the running game). Magnus has a
licence of his own, see "State" below.
`mapping.json` and `voices.json` describe which model and voice set go with which unit; the DoW4 Factions tools build the files
([dow4-factions, Art](https://github.com/narfman0/dow4-factions#art)).

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.

## Screenshots

<!-- shots -->
![Thousand Sons fighting Orks in a test run](docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| ![Magnus the Red](docs/units/magnus.jpg)<br>Magnus the Red | ![Scarab Occult Lord](docs/units/lord.jpg)<br>Scarab Occult Lord | ![Exalted Sorcerer](docs/units/sorcerer.jpg)<br>Exalted Sorcerer |
| ![Lord of Change](docs/units/changer.jpg)<br>Lord of Change | ![Tzeentch Sorcerer](docs/units/exalted.jpg)<br>Tzeentch Sorcerer | ![Cultists](docs/units/cultist.jpg)<br>Cultists |
| ![Rubric Marines](docs/units/rubric.jpg)<br>Rubric Marines | ![Khopesh Rubricae](docs/units/rubric_blade.jpg)<br>Khopesh Rubricae | ![Scarab Occult Terminators](docs/units/terminator.jpg)<br>Scarab Occult Terminators |
| ![Pink Horrors](docs/units/horror.jpg)<br>Pink Horrors | ![Screamers of Tzeentch](docs/units/screamer.jpg)<br>Screamers of Tzeentch | ![Possessed](docs/units/possessed.jpg)<br>Possessed |
| ![Cabal Sorcerers](docs/units/cabalist.jpg)<br>Cabal Sorcerers | ![Aspiring Sorcerer](docs/units/aspiring_sorcerer.jpg)<br>Aspiring Sorcerer | ![Havocs](docs/units/havoc.jpg)<br>Havocs |
| ![Heralds of Tzeentch](docs/units/disc_herald.jpg)<br>Heralds of Tzeentch | ![Deceiver](docs/units/deceiver.jpg)<br>Deceiver | ![Sorcerous Dreadnought](docs/units/dreadnought.jpg)<br>Sorcerous Dreadnought |
| ![Chaos Predator](docs/units/predator.jpg)<br>Chaos Predator | ![Chaos Vindicator](docs/units/vindicator.jpg)<br>Chaos Vindicator | ![Chaos Land Raider](docs/units/land_raider.jpg)<br>Chaos Land Raider |

### Building pictures

| | | |
|---|---|---|
| ![Desecrated Stronghold](docs/buildings/bld_hq.jpg)<br>Desecrated Stronghold | ![Chaos Temple](docs/buildings/bld_temple.jpg)<br>Chaos Temple | ![Machine Pit](docs/buildings/bld_machine_pit.jpg)<br>Machine Pit |
| ![Daemon Pit](docs/buildings/bld_daemon_pit.jpg)<br>Daemon Pit | ![Sacrificial Circle](docs/buildings/bld_circle.jpg)<br>Sacrificial Circle | ![Warp Gate](docs/buildings/bld_warpgate.jpg)<br>Warp Gate |
| ![Listening Post](docs/buildings/bld_listening_post.jpg)<br>Listening Post | ![Listening Post (upgraded)](docs/buildings/bld_listening_post_2.jpg)<br>Listening Post (upgraded) | ![Listening Post (fully upgraded)](docs/buildings/bld_listening_post_3.jpg)<br>Listening Post (fully upgraded) |
| ![Plasma Generator](docs/buildings/bld_generator.jpg)<br>Plasma Generator | ![Power Node](docs/buildings/bld_power_node.jpg)<br>Power Node | ![Heavy Bolter Turret](docs/buildings/bld_turret.jpg)<br>Heavy Bolter Turret |
| ![Missile Turret](docs/buildings/bld_turret_missile.jpg)<br>Missile Turret | ![Hellfire Tower](docs/buildings/bld_tower.jpg)<br>Hellfire Tower | ![Dreadclaw](docs/buildings/bld_dreadclaw.jpg)<br>Dreadclaw |
<!-- /shots -->

## State on 2026-12-28

- **Models:** 36 of 36 photographed in the last tour.
- **Skirmish AI:** check match **won** (this faction on VeryHard with two stock allies against three VeryEasy opponents, one map).
- **Resource:** **Cabal Power**: Gathered by study: it grows with time and with the places of research.
- **Magnus** is a 3D-print sculpt: "Offering to the Emperor for 1000th follower milestone (28mm)" by **SebTheis**
  ([Thingiverse 3102374](https://www.thingiverse.com/thing:3102374)), licensed
  [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/). Changed by this project: parts put together and the base left out,
  reduced for the game, coloured, given a skeleton and animations. The changed model (`models/magnus.tyrm`), his cards and his picture here
  are under the same licence: share them with credit, not for money, under the same terms. SebTheis does not endorse this mod.
- **Buildings** are the Chaos Space Marines' in this legion's colours.

Not tested: playing it by hand, the HUD colour, voices by ear, animations judged in motion, stratagem and ability names on screen, other maps, matches between two Chaos factions.
