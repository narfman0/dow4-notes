<!-- Copy of ~/workspace/dow4-world-eaters/README.md. Edit the source, then run tools/sync.py. -->

# World Eaters for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **World Eaters** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI won its check match; nobody has played it by hand yet.

<!-- base -->
![World Eaters: units and buildings in the game](docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Lord of Khorne | `unit_spm_termcptuniq_default` | Axe and fury at the head of the warband. |
| Daemon Prince of Khorne | `unit_spm_chflibruniq_default` | Raised by slaughter. |
| Blood Apostle | `unit_spm_chaplainuniq_default` | Preaches the red creed. |
| Skull Hunter | `unit_spm_phoboscptuniq_default` | Takes the heads that matter. |

### Angron: bought during the match

The Red Angel, Daemon Primarch of Khorne (Primarch rules, `unit_spm_primarch_lion`).

He is not on the lobby's commander list. Pick one of the commanders above; in the match your headquarters, the Desecrated Stronghold,
sells Angron too, so you can have both on the field, one of each. He costs 700 requisition and 60 power and takes 45 seconds. If he
falls, you can buy him again for the same price (is the headquarters still selected, select something else first, or his button does
not show). Computer players do not get him yet.

This comes with the first release after plugin 0.4.7. In the downloads up to then Angron is the first commander on the lobby's list.

## Units

| World Eaters | Space Marines unit it is a twin of |
|---|---|
| Jakhals | `unit_spm_infiltrat*` |
| World Eaters Legionaries | `unit_spm_intercessor*` |
| Burners | `unit_spm_infernus*` |
| Khorne Berzerkers | `unit_spm_asintercessor*` |
| Raptors | `unit_spm_asintjumppack*` |
| Possessed | `unit_spm_bladeguard*` |
| Autocannon Havocs | `unit_spm_eliminator*` |
| Havocs | `unit_spm_eradic*` |
| Red Butchers | `unit_spm_terminator*` |
| Bloodcrushers | `unit_spm_outrider*` |
| Khorne Dreadnought | `unit_spm_dreadnoughtrdm*` |
| Blood Slaughterer | `unit_spm_invictor*` |
| Chaos Predator | `unit_spm_gladiator_reaper*` |
| Chaos Vindicator | `unit_spm_gladiator_valiant*` |
| Chaos Land Raider | `unit_spm_repulsorexec*` |
| Angron | `unit_spm_primarch*` |
| Lord of Khorne | `unit_spm_termcptuniq*` |
| Daemon Prince of Khorne | `unit_spm_chflibruniq*` |
| Blood Apostle | `unit_spm_chaplainuniq*` |
| Skull Hunter | `unit_spm_phoboscptuniq*` |

## Buildings

| World Eaters | Space Marines building it is a twin of |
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
2. Download `DoW4WorldEaters-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. It holds the shared plugin and this pack (`BepInEx/plugins/DoW4Factions/packs/wea/`). The zips of
   several factions go over each other; unpack the one with the highest version last, because each brings its own plugin.
3. Pick **World Eaters** in the skirmish lobby's faction list.

The download brings the faction's models, unit pictures and voices. They are converted from Ultimate Apocalypse, the mods it
carries and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## Optional: another Angron

![The optional Angron in the game](docs/angron-optional.jpg)

`DoW4WorldEaters-Angron-optional.zip` on the Releases page gives Angron a second model, with axe, sword and animations of its own. Only his
look changes, not his rules; his unit card still shows the other model.

- **Install:** first the World Eaters zip (0.4.0 or newer), then unpack this one into the game folder as well.
- **Remove:** delete `angron.tyrm` and `angron.json` from `BepInEx/plugins/DoW4Factions/packs/wea/models/override/`. The faction's own Angron
  comes back.
- **Credit:** the sculpt is a 3D-print kit, "Angron (Forge)", whose maker we do not know. It is not ours and not under the MIT licence.
  Colours, skeleton and animations are by this project. If it is yours and you want it credited or taken out, open an
  [issue](https://github.com/narfman0/dow4-factions/issues) and it will be done.

## Better models, if you own Space Marine 2 or Battlesector

`python better_models.py` makes better models from your own copy of:

| Your game | Units |
|---|---|
| Warhammer 40,000: Space Marine 2 | 6: Jakhals, World Eaters Legionaries, Khorne Berzerkers, Raptors, Havocs, Khorne Dreadnought |
| Warhammer 40,000: Battlesector with its Daemons of Khorne DLC | 2: Daemon Prince of Khorne, Bloodcrushers |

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
![World Eaters fighting Orks in a test run](docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| ![Angron](docs/units/angron.jpg)<br>Angron | ![Lord of Khorne](docs/units/lord.jpg)<br>Lord of Khorne | ![Daemon Prince of Khorne](docs/units/prince.jpg)<br>Daemon Prince of Khorne |
| ![Blood Apostle](docs/units/apostle.jpg)<br>Blood Apostle | ![Skull Hunter](docs/units/executioner.jpg)<br>Skull Hunter | ![Jakhals](docs/units/jakhal.jpg)<br>Jakhals |
| ![World Eaters Legionaries](docs/units/legionary.jpg)<br>World Eaters Legionaries | ![Burners](docs/units/burner.jpg)<br>Burners | ![Khorne Berzerkers](docs/units/berzerker.jpg)<br>Khorne Berzerkers |
| ![Berzerker champion](docs/units/berzerker_champion.jpg)<br>Berzerker champion | ![Raptors](docs/units/raptor.jpg)<br>Raptors | ![Raptor champion](docs/units/raptor_champion.jpg)<br>Raptor champion |
| ![Possessed](docs/units/possessed.jpg)<br>Possessed | ![Havocs](docs/units/havoc.jpg)<br>Havocs | ![Autocannon Havocs](docs/units/autocannon.jpg)<br>Autocannon Havocs |
| ![Bloodcrushers](docs/units/juggernaut.jpg)<br>Bloodcrushers | ![Blood Slaughterer](docs/units/slaughterer.jpg)<br>Blood Slaughterer | ![Red Butchers](docs/units/terminator.jpg)<br>Red Butchers |
| ![Khorne Dreadnought](docs/units/dreadnought.jpg)<br>Khorne Dreadnought | ![Chaos Predator](docs/units/predator.jpg)<br>Chaos Predator | ![Chaos Vindicator](docs/units/vindicator.jpg)<br>Chaos Vindicator |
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
- **Resource:** **Blood Tithe**: Khorne cares not from whence the blood flows: every death counts, their own as well.
- **Buildings** are the Chaos Space Marines' in this legion's colours.

Not tested: playing it by hand, the HUD colour, voices by ear, animations judged in motion, stratagem and ability names on screen, other maps, matches between two Chaos factions.
