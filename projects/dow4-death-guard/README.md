<!-- Copy of ~/workspace/dow4-death-guard/README.md. Edit the source, then run tools/sync.py. -->

# Death Guard for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Death Guard** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI won its check match; nobody has played it by hand yet.

<!-- base -->
![Death Guard: units and buildings in the game](docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Lord of Contagion | `unit_spm_termcptuniq_default` | Reaps with the great scythe. |
| Malignant Plaguecaster | `unit_spm_chflibruniq_default` | Breathes plague. |
| Herald of Nurgle | `unit_spm_chaplainuniq_default` | Counts the poxes aloud. |
| Plague Champion | `unit_spm_phoboscptuniq_default` | Walks where nothing lives. |

### Mortarion: bought during the match

The Death Lord, Daemon Primarch of Nurgle (Primarch rules, `unit_spm_primarch_lion`).

He is not on the lobby's commander list. Pick one of the commanders above; in the match your headquarters, the Desecrated Stronghold,
sells Mortarion too, so you can have both on the field, one of each. He costs 700 requisition and 60 power and takes 45 seconds. If he
falls, you can buy him again for the same price (is the headquarters still selected, select something else first, or his button does
not show). Computer players do not get him yet.

This comes with the first release after plugin 0.4.7. In the downloads up to then Mortarion is the first commander on the lobby's list.

## Units

| Death Guard | Space Marines unit it is a twin of |
|---|---|
| Poxwalkers | `unit_spm_infiltrat*` |
| Plague Marines | `unit_spm_intercessor*` |
| Plague Spewers | `unit_spm_infernus*` |
| Plague Cleavers | `unit_spm_asintercessor*` |
| Rot Raptors | `unit_spm_asintjumppack*` |
| Plaguebearers | `unit_spm_bladeguard*` |
| Blight Launchers | `unit_spm_eliminator*` |
| Melta Plague Marines | `unit_spm_eradic*` |
| Blightlord Terminators | `unit_spm_terminator*` |
| Blight Drones | `unit_spm_outrider*` |
| Plague Dreadnought | `unit_spm_dreadnoughtrdm*` |
| Plague Hulk | `unit_spm_invictor*` |
| Chaos Predator | `unit_spm_gladiator_reaper*` |
| Chaos Vindicator | `unit_spm_gladiator_valiant*` |
| Chaos Land Raider | `unit_spm_repulsorexec*` |
| Mortarion | `unit_spm_primarch*` |
| Lord of Contagion | `unit_spm_termcptuniq*` |
| Malignant Plaguecaster | `unit_spm_chflibruniq*` |
| Herald of Nurgle | `unit_spm_chaplainuniq*` |
| Plague Champion | `unit_spm_phoboscptuniq*` |

## Buildings

| Death Guard | Space Marines building it is a twin of |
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
2. Download `DoW4DeathGuard-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. It holds the shared plugin and this pack (`BepInEx/plugins/DoW4Factions/packs/dgu/`). The zips of
   several factions go over each other; unpack the one with the highest version last, because each brings its own plugin.
3. Pick **Death Guard** in the skirmish lobby's faction list.

The download brings the faction's models, unit pictures and voices. They are converted from Ultimate Apocalypse, the mods it
carries and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## Better models, if you own Space Marine 2

`python better_models.py` makes better models from your own copy of:

| Your game | Units |
|---|---|
| Warhammer 40,000: Space Marine 2 | 2: Rot Raptors, Plague Dreadnought |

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
![Death Guard fighting Orks in a test run](docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| ![Mortarion](docs/units/mortarion.jpg)<br>Mortarion | ![Lord of Contagion](docs/units/lord.jpg)<br>Lord of Contagion | ![Malignant Plaguecaster](docs/units/sorcerer.jpg)<br>Malignant Plaguecaster |
| ![Herald of Nurgle](docs/units/herald.jpg)<br>Herald of Nurgle | ![Plague Champion](docs/units/champion.jpg)<br>Plague Champion | ![Poxwalkers](docs/units/poxwalker.jpg)<br>Poxwalkers |
| ![Plague Marines](docs/units/plague_marine.jpg)<br>Plague Marines | ![Plague Spewers](docs/units/plague_flamer.jpg)<br>Plague Spewers | ![Plague Cleavers](docs/units/plague_cleaver.jpg)<br>Plague Cleavers |
| ![Melta Plague Marines](docs/units/plague_melta.jpg)<br>Melta Plague Marines | ![Blight Launchers](docs/units/blight_launcher.jpg)<br>Blight Launchers | ![Plague champion](docs/units/plague_champion.jpg)<br>Plague champion |
| ![Rot Raptors](docs/units/raptor.jpg)<br>Rot Raptors | ![Raptor champion](docs/units/raptor_champion.jpg)<br>Raptor champion | ![Blightlord Terminators](docs/units/terminator.jpg)<br>Blightlord Terminators |
| ![Plaguebearers](docs/units/plaguebearer.jpg)<br>Plaguebearers | ![Blight Drones](docs/units/drone.jpg)<br>Blight Drones | ![Plague Hulk](docs/units/plague_hulk.jpg)<br>Plague Hulk |
| ![Plague Dreadnought](docs/units/dreadnought.jpg)<br>Plague Dreadnought | ![Chaos Predator](docs/units/predator.jpg)<br>Chaos Predator | ![Chaos Vindicator](docs/units/vindicator.jpg)<br>Chaos Vindicator |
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
- **Resource:** **Contagion**: Spreads with every point held and with time.
- **Mortarion** is a 3D-print sculpt: "Smelly moth man" by **loveofthegame** ([Cults3D](https://cults3d.com/en/3d-model/game/smelly-moth-man)). Changed by this project: the rock and small extras left out, reduced for the game, coloured, given a skeleton and
  animations. The sculpt stays loveofthegame's and is not under this repository's licence: ask the maker before using it for anything else.
  In the Army Painter he keeps his own colours in every scheme.
- **Buildings** are the Chaos Space Marines' in this legion's colours.

Not tested: playing it by hand, the HUD colour, voices by ear, animations judged in motion, stratagem and ability names on screen, other maps, matches between two Chaos factions.
