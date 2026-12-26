<!-- Copy of ~/workspace/dow4-dark-eldar/README.md. Edit the source, then run tools/sync.py. -->

# Dark Eldar for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Dark Eldar** as its own entry in the
skirmish lobby, playing on the Orks rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches; nobody has played it by hand yet. See [State on 2026-12-25](#state-on-2026-12-25).

## Commanders

| Commander | Rules of | |
|---|---|---|
| Archon | `unit_ork_warbossuniq_default` | Kabal lord leading the raid (Warboss rules). |
| Succubus | `unit_ork_bbossuniq_default` | Arena champion of a Wych Cult (Beastboss rules). |
| Haemonculus | `unit_ork_wurrboyuniq_default` | Flesh-sculptor of the covens (Weirdboy rules). |
| Beastmaster | `unit_ork_bbosssquiguniq_default` | Drives the beast packs on foot (Beastboss on Squigosaur rules). |

## Units

| Dark Eldar | Orks unit it is a twin of |
|---|---|
| Tormented Slaves | `unit_ork_gretchin*` |
| Kabalite Warriors | `unit_ork_shootaboy*` |
| Wyches | `unit_ork_choppaboy*` |
| Scourges | `unit_ork_stormboy*` |
| Incubi | `unit_ork_meganob*` |
| Kabalite Trueborn | `unit_ork_flashgitz*` |
| Khymerae Pack | `unit_ork_beastboy*` |
| Reaver Jetbikes | `unit_ork_squighogboy*` |
| Shredder Drone | `unit_ork_bombsquig*` |
| Wracks | `unit_ork_mekboy*` |
| Mandrakes | `unit_ork_wurrboy*` |
| Talos | `unit_ork_deffdread*` |
| Hellions | `unit_ork_deffkopta*` |
| Raider | `unit_ork_gunwagon*` |
| Dais of Destruction | `unit_ork_gorkanaut*` |
| Archon | `unit_ork_warbossuniq*` |
| Succubus | `unit_ork_bbossuniq*` |
| Haemonculus | `unit_ork_wurrboyuniq*` |
| Beastmaster | `unit_ork_bbosssquiguniq*` |
| Alpha Khymera | `unit_ork_alphasquiguniq*` |
| Devouring Shadow | `unit_ork_wurrboyjaw*` |

## Buildings

| Dark Eldar | Orks building it is a twin of |
|---|---|
| Kabal Fortress | `bdg_ork_hq*` |
| Hall of Blood | `bdg_ork_production1*` |
| Wych Cult Arena | `bdg_ork_production2*` |
| Skimmer Shop | `bdg_ork_production3*` |
| Soul Cage | `bdg_ork_banner*` |
| Haemonculus Laboratory | `bdg_ork_healingpost*` |
| Dark Tower | `bdg_ork_listeningpost*` |
| Dark Lance Emplacement | `bdg_ork_mekgun*` |
| Plasma Generator | `bdg_ork_powergenerator*` |
| Power Node | `bdg_ork_powernode*` |
| Beast Pens | `bdg_ork_squighut*` |
| Slave Chamber | `bdg_ork_workshop*` |
| Blade Barricade | `bdg_ork_cover*` |
| Kabal Gate | `bdg_ork_gate*` |
| Dais of Destruction | `bdg_ork_gorkanaut*` |

## State on 2026-12-25

![An AI match](docs/match.jpg)

![Showcase photos of the models](docs/models.jpg)

*In-game captures: an AI match, and the first page of showcase photos (every model spawned and photographed by an automatic camera, so some tiles are badly framed).*

- **Models:** 36 of 38 shown in the last showcase run (never drawn: `bld_dais`, `sybarite`).
- **Skirmish AI:** last test match **won** (the pack on VeryHard with two stock allies against three VeryEasy opponents, one map, about ten minutes): 27 structures, 3 production buildings, 1 upgrade stages, 21 units of 7 kinds.
- **Resource:** **Soul Essence** (in the Ork meter's slot; its levels work as the Ork meter's do). Earned only from enemies killed: model 0.2, vehicle 1.5, building 0.5, manned building 0.25, hero 4. The donor's own income is off for this faction. The numbers live in `pack/pack.json` (`resource`) and nowhere else. They were scaled so the faction lands where its donor does after ten minutes; the last check match ended at 52 of 70. One match is a range check, not proof of balance.
- **Lobby number:** `value` in `pack/pack.json` is a wish. The plugin hands the numbers out when the game starts and moves the faction to a free one if another mod holds it.

Open:

- Nobody has played this faction by hand yet: everything here is from AI matches and showcase runs.
- The meter's word is a picture and still reads "WAAAGH!", in the pack's colours.
- The building `bld_dais` never appears in the game.
- The AI upgrades its production buildings only in some matches, which thins its unit variety.
- Not judged yet: animations in motion, voices by ear, unit pictures in the HUD, stratagem and ability names on screen.

## Install

1. Install the DoW4 Factions plugin (see its README).
2. Copy this repository's `pack/` folder to `BepInEx/plugins/DoW4Factions/packs/dke/`.
3. Pick **Dark Eldar** in the skirmish lobby's faction list.

## What is in this repository

Data tables only: identifiers, donor links, names and numbers (`pack/*.json`), MIT licence. No models,
pictures or audio are included or distributed (the two screenshots in `docs/` are captures of the running game). `mapping.json` and `voices.json` describe which model and
voice set go with which unit; the files themselves are built locally with the DoW4 Factions tools from art
you already have and stay on your machine.

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
