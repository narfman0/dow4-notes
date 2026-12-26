<!-- Copy of ~/workspace/dow4-eldar/README.md. Edit the source, then run tools/sync.py. -->

# Eldar for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Eldar** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches; nobody has played it by hand yet. See [State on 2026-12-25](#state-on-2026-12-25).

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

## State on 2026-12-25

![An AI match](docs/match.jpg)

![Showcase photos of the models](docs/models.jpg)

*In-game captures: an AI match, and the first page of showcase photos (every model spawned and photographed by an automatic camera, so some tiles are badly framed).*

- **Models:** 40 of 40 shown in the last showcase run.
- **Skirmish AI:** last test match **won** (the pack on VeryHard with two stock allies against three VeryEasy opponents, one map, about ten minutes): 16 structures, 3 production buildings, 2 upgrade stages, 8 units of 5 kinds.
- **Resource:** **Psychic Might** (in the command point slot; pays for stratagems). Earned from time and buildings, a little from kills: 0.2 a minute; per minute 0.1 for each headquarters, 0.3 for each Soul Shrine, 0.2 for each Webway Gate; per kill 0.01 a model, 0.2 a hero. The donor's own income is off for this faction. The numbers live in `pack/pack.json` (`resource`) and nowhere else. They were scaled so the faction lands where its donor does after ten minutes; the last check match ended at 5.6 command points. One match is a range check, not proof of balance.
- **Lobby number:** `value` in `pack/pack.json` is a wish. The plugin hands the numbers out when the game starts and moves the faction to a free one if another mod holds it.

Open:

- Nobody has played this faction by hand yet: everything here is from AI matches and showcase runs.
- Black parts on: `autarch`.
- Some objective texts still name the donor ("Build a Thunderhawk Relay").
- The AI upgrades its production buildings only in some matches, which thins its unit variety.
- Not judged yet: animations in motion, voices by ear, unit pictures in the HUD, stratagem and ability names on screen.

## Install

1. Install the DoW4 Factions plugin (see its README).
2. Copy this repository's `pack/` folder to `BepInEx/plugins/DoW4Factions/packs/eld/`.
3. Pick **Eldar** in the skirmish lobby's faction list.

## What is in this repository

Data tables only: identifiers, donor links, names and numbers (`pack/*.json`), MIT licence. No models,
pictures or audio are included or distributed (the two screenshots in `docs/` are captures of the running game). `mapping.json` and `voices.json` describe which model and
voice set go with which unit; the files themselves are built locally with the DoW4 Factions tools from art
you already have and stay on your machine.

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
