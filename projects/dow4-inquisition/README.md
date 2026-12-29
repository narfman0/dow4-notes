<!-- Copy of ~/workspace/dow4-inquisition/README.md. Edit the source, then run tools/sync.py. -->

# Inquisition for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Inquisition** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches; nobody has played it by hand yet. Its models have normal, metal, glow and occlusion maps since 0.2.0. See [State on 2026-12-25](#state-on-2026-12-25).

<!-- base -->
![Inquisition: units and buildings in the game](docs/base.jpg)
<!-- /base -->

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
| Acolyte Marksmen | `unit_spm_eliminator*` |
| Purgation Squad | `unit_spm_eradic*` |
| Grey Knight Terminators | `unit_spm_terminator*` |
| Land Speeder Tempests | `unit_spm_outrider*` |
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
| Inquisitorial Bunker | `bdg_spm_turretlarge*` |

## Screenshots

<!-- shots -->
![Inquisition fighting Orks in a test run](docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| ![Grand Master](docs/units/grandmaster.jpg)<br>Grand Master | ![Inquisitor Lord](docs/units/inquisitor.jpg)<br>Inquisitor Lord | ![Grey Knight Librarian](docs/units/librarian.jpg)<br>Grey Knight Librarian |
| ![Brother-Captain](docs/units/chaplain.jpg)<br>Brother-Captain | ![Supreme Grand Master](docs/units/supreme_grand_master.jpg)<br>Supreme Grand Master | ![Inquisitorial Storm Troopers](docs/units/storm_trooper.jpg)<br>Inquisitorial Storm Troopers |
| ![Grey Knight Squad](docs/units/grey_knight.jpg)<br>Grey Knight Squad | ![Incinerator Squad](docs/units/incinerator.jpg)<br>Incinerator Squad | ![Interceptor Squad](docs/units/interceptor.jpg)<br>Interceptor Squad |
| ![Purifier Squad](docs/units/purifier.jpg)<br>Purifier Squad | ![Purgation Squad](docs/units/purgation.jpg)<br>Purgation Squad | ![Grey Knight Terminators](docs/units/terminator_psycannon.jpg)<br>Grey Knight Terminators |
| ![Death Cult Assassins](docs/units/death_cultist.jpg)<br>Death Cult Assassins | ![Acolyte Marksmen](docs/units/marksman.jpg)<br>Acolyte Marksmen | ![Land Speeder Tempests](docs/units/land_speeder.jpg)<br>Land Speeder Tempests |
| ![Grey Knight Dreadnought](docs/units/dreadnought.jpg)<br>Grey Knight Dreadnought | ![Dreadknight](docs/units/dreadknight.jpg)<br>Dreadknight | ![Predator](docs/units/predator.jpg)<br>Predator |
| ![Razorback](docs/units/razorback.jpg)<br>Razorback | ![Land Raider](docs/units/land_raider.jpg)<br>Land Raider |  |

### Building pictures

| | | |
|---|---|---|
| ![Inquisitorial Stronghold](docs/buildings/bld_hq.jpg)<br>Inquisitorial Stronghold | ![Grey Knight Barracks](docs/buildings/bld_barracks.jpg)<br>Grey Knight Barracks | ![Machine Shrine](docs/buildings/bld_machine_shrine.jpg)<br>Machine Shrine |
| ![Hall of Champions](docs/buildings/bld_hall.jpg)<br>Hall of Champions | ![Librarium](docs/buildings/bld_librarium.jpg)<br>Librarium | ![Teleportarium](docs/buildings/bld_teleporter.jpg)<br>Teleportarium |
| ![Listening Post](docs/buildings/bld_listening_post.jpg)<br>Listening Post | ![Plasma Generator](docs/buildings/bld_generator.jpg)<br>Plasma Generator | ![Power Node](docs/buildings/bld_powernode.jpg)<br>Power Node |
| ![Heavy Bolter Turret](docs/buildings/bld_turret.jpg)<br>Heavy Bolter Turret | ![Inquisitorial Bunker](docs/buildings/bld_bunker.jpg)<br>Inquisitorial Bunker |  |
<!-- /shots -->

## State on 2026-12-25

- **Models:** 36 of 36 shown in the last showcase run.
- **Skirmish AI:** last test match **won** (the pack on VeryHard with two stock allies against three VeryEasy opponents, one map, about ten minutes): 22 structures, 3 production buildings, 6 upgrade stages, 7 units of 4 kinds.
- **Resource:** **Sanction** (in the command point slot; pays for stratagems). Earned from purges and research: per kill 0.03 a model, 1 a vehicle, 0.3 a building, 0.2 a manned building, 1.5 a hero; 0.3 a minute for each research centre. The donor's own income is off for this faction. The numbers live in `pack/pack.json` (`resource`) and nowhere else. They were scaled so the faction lands where its donor does after ten minutes; the last check match ended at 6.3 command points. One match is a range check, not proof of balance.
- **Lobby number:** `value` in `pack/pack.json` is a wish. The plugin hands the numbers out when the game starts and moves the faction to a free one if another mod holds it.

Open:

- Nobody has played this faction by hand yet: everything here is from AI matches and showcase runs.
- Black parts on: `supreme_grand_master`.
- The AI upgrades its production buildings only in some matches, which thins its unit variety.
- Not judged yet: animations in motion, voices by ear, unit pictures in the HUD, stratagem and ability names on screen.

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4Inquisition-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. It holds the shared plugin and this pack (`BepInEx/plugins/DoW4Factions/packs/inq/`). The zips of
   several factions go over each other.
3. Pick **Inquisition** in the skirmish lobby's faction list.

The download brings the faction's models, unit pictures and voices since 0.3.1 (0.3.0 and older hold code and tables only, so
the faction looks and sounds like the one whose rules it uses). They are converted from Ultimate Apocalypse, the mods it carries
and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## What is in this repository

Data tables (identifiers, donor links, names and numbers, `pack/*.json`), MIT licence. Models, pictures and audio are in
the release zips only and are not under that licence (the screenshots in `docs/` are captures of the running game).
`mapping.json` and `voices.json` describe which model and voice set go with which unit; the DoW4 Factions tools build the files
([dow4-factions, Art](https://github.com/narfman0/dow4-factions#art)).

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
