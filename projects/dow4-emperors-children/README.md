<!-- Copy of ~/workspace/dow4-emperors-children/README.md. Edit the source, then run tools/sync.py. -->

# Emperor's Children for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Emperor's Children** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Skirmish; online play is experimental, read [the warnings](https://github.com/narfman0/dow4-factions#multiplayer-experimental-read-this-first) first.

**Status:** experimental. It loads, shows its own models, and its AI won its check match; nobody has played it by hand yet.

<!-- base -->
![Emperor's Children: units and buildings in the game](docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Lord Exultant | `unit_spm_termcptuniq_default` | Seeks the perfect duel. |
| Sorcerer of Slaanesh | `unit_spm_chflibruniq_default` | Whispers and warpfire. |
| Herald of Slaanesh | `unit_spm_chaplainuniq_default` | Leads the dance. |
| Lord Kakophonist | `unit_spm_phoboscptuniq_default` | Conducts the wall of sound. |

### Fulgrim: bought during the match

The Phoenician, Daemon Primarch of Slaanesh (Primarch rules, `unit_spm_primarch_lion`).

He is not on the lobby's commander list. Pick one of the commanders above; in the match your headquarters, the Desecrated Stronghold,
sells Fulgrim too, so you can have both on the field, one of each. He costs 700 requisition and 60 power and takes 45 seconds. If he
falls, you can buy him again for the same price (is the headquarters still selected, select something else first, or his button does
not show). Computer players do not get him yet.

This comes with the first release after plugin 0.4.7. In the downloads up to then Fulgrim is the first commander on the lobby's list.

## Units

| Emperor's Children | Space Marines unit it is a twin of |
|---|---|
| Cultists | `unit_spm_infiltrat*` |
| Emperor's Children Legionaries | `unit_spm_intercessor*` |
| Tormentors | `unit_spm_infernus*` |
| Flawless Blades | `unit_spm_asintercessor*` |
| Raptors | `unit_spm_asintjumppack*` |
| Daemonettes | `unit_spm_bladeguard*` |
| Noise Marines | `unit_spm_eliminator*` |
| Blastmasters | `unit_spm_eradic*` |
| Chaos Terminators | `unit_spm_terminator*` |
| Fiends of Slaanesh | `unit_spm_outrider*` |
| Sonic Dreadnought | `unit_spm_dreadnoughtrdm*` |
| Seducer | `unit_spm_invictor*` |
| Chaos Predator | `unit_spm_gladiator_reaper*` |
| Chaos Vindicator | `unit_spm_gladiator_valiant*` |
| Chaos Land Raider | `unit_spm_repulsorexec*` |
| Fulgrim | `unit_spm_primarch*` |
| Lord Exultant | `unit_spm_termcptuniq*` |
| Sorcerer of Slaanesh | `unit_spm_chflibruniq*` |
| Herald of Slaanesh | `unit_spm_chaplainuniq*` |
| Lord Kakophonist | `unit_spm_phoboscptuniq*` |

## Buildings

| Emperor's Children | Space Marines building it is a twin of |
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
2. Download `DoW4EmperorsChildren-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. It holds the shared plugin and this pack (`BepInEx/plugins/DoW4Factions/packs/emc/`). The zips of
   several factions go over each other; unpack the one with the highest version last, because each brings its own plugin.
3. Pick **Emperor's Children** in the skirmish lobby's faction list.

The download brings the faction's models, unit pictures and voices. They are converted from Ultimate Apocalypse, the mods it
carries and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## Better models, if you own Space Marine 2

`python better_models.py` makes better models from your own copy of:

| Your game | Units |
|---|---|
| Warhammer 40,000: Space Marine 2 | 4: Cultists, Emperor's Children Legionaries, Raptors, Sonic Dreadnought |

They stay on your machine and are never part of a download.

## What is in this repository

Data tables (identifiers, donor links, names and numbers, `pack/*.json`) and one script, MIT licence. Models, pictures and audio are in
the release zips only and are not under that licence (the screenshots in `docs/` are captures of the running game).
`mapping.json` and `voices.json` describe which model and voice set go with which unit; the DoW4 Factions tools build the files
([dow4-factions, Art](https://github.com/narfman0/dow4-factions#art)).

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.

## Screenshots

<!-- shots -->
![Emperor's Children fighting Orks in a test run](docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| ![Fulgrim](docs/units/fulgrim.jpg)<br>Fulgrim | ![Lord Exultant](docs/units/lord.jpg)<br>Lord Exultant | ![Sorcerer of Slaanesh](docs/units/sorcerer.jpg)<br>Sorcerer of Slaanesh |
| ![Herald of Slaanesh](docs/units/herald.jpg)<br>Herald of Slaanesh | ![Lord Kakophonist](docs/units/kakophonist.jpg)<br>Lord Kakophonist | ![Cultists](docs/units/cultist.jpg)<br>Cultists |
| ![Emperor's Children Legionaries](docs/units/legionary.jpg)<br>Emperor's Children Legionaries | ![Tormentors](docs/units/flamer.jpg)<br>Tormentors | ![Flawless Blades](docs/units/flawless_blade.jpg)<br>Flawless Blades |
| ![Chaos Terminators](docs/units/terminator.jpg)<br>Chaos Terminators | ![Noise Marines](docs/units/noise_marine.jpg)<br>Noise Marines | ![Blastmasters](docs/units/blastmaster.jpg)<br>Blastmasters |
| ![Squad champion](docs/units/noise_champion.jpg)<br>Squad champion | ![Raptors](docs/units/raptor.jpg)<br>Raptors | ![Raptor champion](docs/units/raptor_champion.jpg)<br>Raptor champion |
| ![Daemonettes](docs/units/daemonette.jpg)<br>Daemonettes | ![Fiends of Slaanesh](docs/units/fiend.jpg)<br>Fiends of Slaanesh | ![Seducer](docs/units/seducer.jpg)<br>Seducer |
| ![Sonic Dreadnought](docs/units/dreadnought.jpg)<br>Sonic Dreadnought | ![Chaos Predator](docs/units/predator.jpg)<br>Chaos Predator | ![Chaos Vindicator](docs/units/vindicator.jpg)<br>Chaos Vindicator |
| ![Chaos Land Raider](docs/units/land_raider.jpg)<br>Chaos Land Raider |  |  |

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

- **Models:** 37 of 37 photographed in the last tour.
- **Skirmish AI:** check match **won** (this faction on VeryHard with two stock allies against three VeryEasy opponents, one map).
- **Resource:** **Excess**: Every sensation feeds it: each kill, and each place taken most of all.
- **Fulgrim** is a 3D-print sculpt: "Snakey prince full of grim" by **terxpl** ([Cults3D](https://cults3d.com/en/3d-model/game/snakey-prince-full-of-grim)). Changed by this project: reduced for the game, coloured, given a skeleton and
  animations. The sculpt stays terxpl's and is not under this repository's licence: ask the maker before using it for anything else.
  In the Army Painter he keeps his own colours in every scheme.
- **Buildings** are the Chaos Space Marines' in this legion's colours.

Not tested: playing it by hand, the HUD colour, voices by ear, animations judged in motion, stratagem and ability names on screen, other maps, matches between two Chaos factions.
