<!-- Copy of ~/workspace/dow4-inquisition/README.md. Edit the source, then run tools/sync.py. -->

# Inquisition for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Inquisition** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches; nobody has played it by hand yet. See [State on 2026-12-25](#state-on-2026-12-25).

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

## State on 2026-12-25

![An AI match](docs/match.jpg)

![Showcase photos of the models](docs/models.jpg)

*In-game captures: an AI match, and the first page of showcase photos (every model spawned and photographed by an automatic camera, so some tiles are badly framed).*

- **Models:** 33 of 36 shown in the last showcase run (never drawn: `justicar`, `storm_sergeant`, `terminator_justicar`).
- **Skirmish AI:** last test match **won** (the pack on VeryHard with two stock allies against three VeryEasy opponents, one map, about ten minutes): 22 structures, 3 production buildings, 6 upgrade stages, 7 units of 4 kinds.
- **Resource:** **Sanction** (in the command point slot; pays for stratagems). Earned from purges and research: per kill 0.03 a model, 1 a vehicle, 0.3 a building, 0.2 a manned building, 1.5 a hero; 0.3 a minute for each research centre. The donor's own income is off for this faction. The numbers live in `pack/pack.json` (`resource`) and nowhere else. They were scaled so the faction lands where its donor does after ten minutes; the last check match ended at 6.3 command points. One match is a range check, not proof of balance.
- **Lobby number:** `value` in `pack/pack.json` is a wish. The plugin hands the numbers out when the game starts and moves the faction to a free one if another mod holds it.

Open:

- Nobody has played this faction by hand yet: everything here is from AI matches and showcase runs.
- Black parts on: `supreme_grand_master`.
- The AI upgrades its production buildings only in some matches, which thins its unit variety.
- Not judged yet: animations in motion, voices by ear, unit pictures in the HUD, stratagem and ability names on screen.

## Install

1. Install the DoW4 Factions plugin (see its README).
2. Copy this repository's `pack/` folder to `BepInEx/plugins/DoW4Factions/packs/inq/`.
3. Pick **Inquisition** in the skirmish lobby's faction list.

## What is in this repository

Data tables only: identifiers, donor links, names and numbers (`pack/*.json`), MIT licence. No models,
pictures or audio are included or distributed (the two screenshots in `docs/` are captures of the running game). `mapping.json` and `voices.json` describe which model and
voice set go with which unit; the files themselves are built locally with the DoW4 Factions tools from art
you already have and stay on your machine.

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
