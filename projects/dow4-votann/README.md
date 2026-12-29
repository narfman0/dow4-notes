<!-- Copy of ~/workspace/dow4-votann/README.md. Edit the source, then run tools/sync.py. -->

# Leagues of Votann for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Leagues of Votann** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. Its AI won its check matches; nobody has played it by hand yet.

<!-- base -->
![Leagues of Votann: units and buildings in the game](docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| High Kâhl | `unit_spm_primarch_lion` | Lord of a whole Kindred, axe in hand and shielded by the ancestors' craft. |
| Einhyr Champion | `unit_spm_termcptuniq_default` | Hearthguard veteran in the heaviest exo-armour, first through the breach. |
| Grimnyr | `unit_spm_chflibruniq_default` | Living Ancestor who speaks with the Votann and bends the storm. |
| Brôkhyr Iron-master | `unit_spm_phoboscptuniq_default` | Guild smith who sees every weak point. |
| Hernkyn Trailmaster | `unit_spm_chaplainuniq_default` | Leads the Pioneers from the saddle of a magna-coil trike. |

## Units

| Leagues of Votann | Space Marines unit it is a twin of |
|---|---|
| Hearthkyn Warriors | `unit_spm_intercessor*` |
| Hearthkyn Warriors (Blasters) | `unit_spm_infernus*` |
| Hearthkyn Salvagers | `unit_spm_infiltrat*` |
| Hearthkyn Rail Rifles | `unit_spm_eliminator*` |
| Hearthkyn Salvagers (Jump Packs) | `unit_spm_asintjumppack*` |
| Cthonian Beserks (Axes) | `unit_spm_asintercessor*` |
| Cthonian Beserks (Gauntlets) | `unit_spm_bladeguard*` |
| Brôkhyr Thunderkyn | `unit_spm_eradic*` |
| Einhyr Hearthguard | `unit_spm_terminator*` |
| Hernkyn Pioneers | `unit_spm_outrider*` |
| Ironkin Steeljack (Guns) | `unit_spm_dreadnoughtrdm*` |
| Ironkin Steeljack (Gauntlets) | `unit_spm_invictor*` |
| Sagitaur (Autocannon) | `unit_spm_gladiator_reaper*` |
| Sagitaur (Beamer) | `unit_spm_gladiator_valiant*` |
| Hekaton Land Fortress | `unit_spm_repulsorexec*` |

## Buildings

| Leagues of Votann | Space Marines building it is a twin of |
|---|---|
| Hearthhold | `bdg_spm_hq*` |
| Hearthkyn Muster Hall | `bdg_spm_production1*` |
| Brôkhyr Forge | `bdg_spm_production2*` |
| Einhyr Armoury | `bdg_spm_production3*` |
| Fane of the Ancestors | `bdg_spm_researchcenter*` |
| Teleport Crest Array | `bdg_spm_redeployment*` |
| Prospect Marker | `bdg_spm_listeningpost*` |
| Core Generator | `bdg_spm_powergenerator*` |
| Seam Tap | `bdg_spm_powernode*` |
| Sentry Gun | `bdg_spm_turretsmall*` |
| Bulwark Emplacement | `bdg_spm_turretlarge*` |

**Resource: Yield.** A Kindred fights for what the ground holds: points taken and posts kept fill the ledger, kills hardly do.

## Squad leaders

| Leader or weapon | Where |
|---|---|
| Theyn | leads Hearthkyn Warriors and Salvagers |
| Hesyr | leads Einhyr Hearthguard, crest on the back |
| Hearthguard with heavy weapon | upgrade weapon of the Hearthguard |

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4Votann-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. It holds the shared plugin and this pack (`BepInEx/plugins/DoW4Factions/packs/vot/`). The zips of
   several factions go over each other; unpack the one with the highest version last, because each brings its own plugin.
3. Pick **Leagues of Votann** in the skirmish lobby's faction list.

## Where the art comes from

The units are fan sculpts made for 3D printing, thinned, coloured, rigged and animated by this project; the Steeljacks and all buildings are its
own designs. Skeletons and most infantry animations are converted from Ultimate Apocalypse. The voices are generated. Makers and pages are in
[CREDITS.md](CREDITS.md). The converted sculpts are for non-commercial use only.

## What is in this repository

Data tables (`pack/*.json`), the voice lines (`voices/`) and the scripts that build the art (`art/`), MIT licence. Models, pictures and audio will be
in the release zips only and are not under that licence. The original print files are in neither.

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.

## Screenshots

<!-- shots -->
![Leagues of Votann fighting Orks in a test run](docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| ![High Kâhl](docs/units/high_kahl.jpg)<br>High Kâhl | ![Einhyr Champion](docs/units/einhyr_champion.jpg)<br>Einhyr Champion | ![Grimnyr](docs/units/grimnyr.jpg)<br>Grimnyr |
| ![Brôkhyr Iron-master](docs/units/iron_master.jpg)<br>Brôkhyr Iron-master | ![Hernkyn Trailmaster](docs/units/trailmaster.jpg)<br>Hernkyn Trailmaster | ![Hearthkyn Warriors](docs/units/hearthkyn.jpg)<br>Hearthkyn Warriors |
| ![Theyn](docs/units/theyn.jpg)<br>Theyn | ![Hearthkyn Warriors (Blasters)](docs/units/hearthkyn_blaster.jpg)<br>Hearthkyn Warriors (Blasters) | ![Hearthkyn Salvagers](docs/units/salvager.jpg)<br>Hearthkyn Salvagers |
| ![Hearthkyn Rail Rifles](docs/units/hearthkyn_rail.jpg)<br>Hearthkyn Rail Rifles | ![Hearthkyn Salvagers (Jump Packs)](docs/units/salvager_jump.jpg)<br>Hearthkyn Salvagers (Jump Packs) | ![Cthonian Beserks (Axes)](docs/units/beserk.jpg)<br>Cthonian Beserks (Axes) |
| ![Cthonian Beserks (Gauntlets)](docs/units/beserk_gauntlet.jpg)<br>Cthonian Beserks (Gauntlets) | ![Brôkhyr Thunderkyn](docs/units/thunderkyn.jpg)<br>Brôkhyr Thunderkyn | ![Einhyr Hearthguard](docs/units/hearthguard.jpg)<br>Einhyr Hearthguard |
| ![Hernkyn Pioneers](docs/units/pioneer.jpg)<br>Hernkyn Pioneers | ![Ironkin Steeljack (Guns)](docs/units/steeljack.jpg)<br>Ironkin Steeljack (Guns) | ![Ironkin Steeljack (Gauntlets)](docs/units/steeljack_gauntlet.jpg)<br>Ironkin Steeljack (Gauntlets) |
| ![Sagitaur (Autocannon)](docs/units/sagitaur.jpg)<br>Sagitaur (Autocannon) | ![Sagitaur (Beamer)](docs/units/sagitaur_beamer.jpg)<br>Sagitaur (Beamer) | ![Hekaton Land Fortress](docs/units/hekaton.jpg)<br>Hekaton Land Fortress |

### Building pictures

| | | |
|---|---|---|
| ![Hearthhold](docs/buildings/bld_hq.jpg)<br>Hearthhold | ![Hearthkyn Muster Hall](docs/buildings/bld_barracks.jpg)<br>Hearthkyn Muster Hall | ![Brôkhyr Forge](docs/buildings/bld_machine_shrine.jpg)<br>Brôkhyr Forge |
| ![Einhyr Armoury](docs/buildings/bld_hall.jpg)<br>Einhyr Armoury | ![Fane of the Ancestors](docs/buildings/bld_librarium.jpg)<br>Fane of the Ancestors | ![Teleport Crest Array](docs/buildings/bld_teleporter.jpg)<br>Teleport Crest Array |
| ![Prospect Marker](docs/buildings/bld_listening_post.jpg)<br>Prospect Marker | ![Core Generator](docs/buildings/bld_generator.jpg)<br>Core Generator | ![Seam Tap](docs/buildings/bld_powernode.jpg)<br>Seam Tap |
| ![Sentry Gun](docs/buildings/bld_turret.jpg)<br>Sentry Gun | ![Bulwark Emplacement](docs/buildings/bld_bunker.jpg)<br>Bulwark Emplacement |  |
<!-- /shots -->

## State on 2026-12-29

- **Models:** 36, all photographed in the game. Every unit and commander was filmed walking and fighting; falling and lying dead was filmed for
  Hearthkyn, Theyn, axe Beserks and the High Kâhl, the others were checked outside the game.
- **Skirmish AI:** two check matches **won** in 3 and 4 minutes (this faction on VeryHard with two stock allies against three VeryEasy opponents, one
  map). An even match, all six armies on VeryHard, was still undecided when the test
  stopped after 15 minutes. The Space Marine AI this one is built on trains few squads
  (12 in that match, the others 31 to 134): do not expect a hard opponent.
- **Numbers:** slower, tougher and dearer than the Space Marines. In 192 squad fights in the game against the four stock factions, at equal
  money, 1 % stronger early and 5 % stronger late (± 5).
- **Resource:** **Yield**, mostly from taking and holding points.
- **Voices:** 572 generated lines in 15 sets; the log of a test match shows them playing, no person has judged them yet.
- **Colours:** eight schemes; the game's Army Painter lists the faction, recolours it and saves an own scheme.
- **Interface:** copper, seen on a stock map with the pack picked in the lobby.
- **Known:** muzzle flashes sit where the Space Marine unit's gun would be, so on the Steeljacks they appear about a metre beside the barrel. Some
  weapons dip into the ground in a swing. There is no advisor voice.

Not tested: playing it by hand, voices by ear, stratagem and ability names on screen, saving and loading.
