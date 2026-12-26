<!-- Copy of ~/workspace/dow4-tau/README.md. Edit the source, then run tools/sync.py. -->

# Tau Empire for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Tau Empire** as its own entry in the
skirmish lobby, playing on the Adeptus Mechanicus rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches; nobody has played it by hand yet. See [State on 2026-12-25](#state-on-2026-12-25).

## Commanders

| Commander | Rules of | |
|---|---|---|
| Tau Commander | `unit_adm_skimarshaluniq_default` | Battlesuit commander of the cadre (Skitarii Marshal rules). |
| Ethereal | `unit_adm_tchnoarchuniq_default` | Caste leader who steadies the line (Technoarcheologist rules). |

## Units

| Tau Empire | Adeptus Mechanicus unit it is a twin of |
|---|---|
| Fire Warrior Strike Team | `unit_adm_skivanguard*` |
| Pathfinders | `unit_adm_skiranger*` |
| Kroot Carnivores | `unit_adm_sicarian*` |
| Vespid Stingwings | `unit_adm_electropriest*` |
| Builder Drone | `unit_adm_datasmith*` |
| Crisis Battlesuits | `unit_adm_kastelan*` |
| Krootox Riders | `unit_adm_katabreach*` |
| Broadside Battlesuits | `unit_adm_katadestroy*` |
| Piranha | `unit_adm_ironstrider*` |
| Sky Ray | `unit_adm_dunecrawler*` |
| Hammerhead | `unit_adm_skorpius*` |
| Riptide | `unit_adm_knightcastellan*` |
| Marker Drone | `unit_adm_infoslaveskull*` |
| Tau Commander | `unit_adm_skimarshaluniq*` |
| Ethereal | `unit_adm_tchnoarchuniq*` |
| Earth Caste Overseer | `unit_adm_tchpriestuniq*` |

## Buildings

| Tau Empire | Adeptus Mechanicus building it is a twin of |
|---|---|
| Cadre Headquarters | `bdg_adm_hq*` |
| Fire Caste Barracks | `bdg_adm_production1*` |
| Kroot Shaping Centre | `bdg_adm_production2*` |
| Vehicle Beacon | `bdg_adm_production3*` |
| Mont'ka Shrine | `bdg_adm_production4*` |
| Drone Beacon | `bdg_adm_pylon*` |
| Shield Generator | `bdg_adm_shieldsmall*` |
| Large Shield Generator | `bdg_adm_shieldlarge*` |
| Orca Transport | `bdg_adm_katadelivery*` |
| Listening Post | `bdg_adm_listeningpost*` |
| Plasma Generator | `bdg_adm_powergenerator*` |
| Power Node | `bdg_adm_powernode*` |
| Drone Turret | `bdg_adm_turretsmall*` |
| Flamer Drone Turret | `bdg_adm_turretsmall_cognisflamer*` |
| Missile Drone Turret | `bdg_adm_turretsmall_cognislascannon*` |
| Plasma Drone Turret | `bdg_adm_turretsmall_plasmaculverin*` |

## State on 2026-12-25

![An AI match](docs/match.jpg)

![Showcase photos of the models](docs/models.jpg)

*In-game captures: an AI match, and the first page of showcase photos (every model spawned and photographed by an automatic camera, so some tiles are badly framed).*

- **Models:** 36 of 40 shown in the last showcase run (never drawn: `bld_delivery`, `kroot_shaper`, `overseer`, `shasui`).
- **Skirmish AI:** last test match **won** (the pack on VeryHard with two stock allies against three VeryEasy opponents, one map, about ten minutes): 39 structures, 3 production buildings, 8 upgrade stages, 7 units of 4 kinds.
- **Resource:** **Unity** (in the command point slot; pays for stratagems). Earned from time and the network's buildings: 0.1 a minute; per minute 0.05 for each headquarters, 0.06 for each relay, 0.03 for each production building. The donor's own income is off for this faction. The numbers live in `pack/pack.json` (`resource`) and nowhere else. They were scaled so the faction lands where its donor does after ten minutes; the last check match ended at 7.9 command points. One match is a range check, not proof of balance.
- **Lobby number:** `value` in `pack/pack.json` is a wish. The plugin hands the numbers out when the game starts and moves the faction to a free one if another mod holds it.

Open:

- Nobody has played this faction by hand yet: everything here is from AI matches and showcase runs.
- 6 to 9 of the AI's building sites per match are not confirmed by the game's build scheduler; not looked into.
- Two commanders only.
- The AI upgrades its production buildings only in some matches, which thins its unit variety.
- Not judged yet: animations in motion, voices by ear, unit pictures in the HUD, stratagem and ability names on screen.

## Install

1. Install the DoW4 Factions plugin (see its README).
2. Copy this repository's `pack/` folder to `BepInEx/plugins/DoW4Factions/packs/tau/`.
3. Pick **Tau Empire** in the skirmish lobby's faction list.

## Better models, if you own Battlesector

`python better_models.py` replaces 16 of the 23 unit models (Kroot, Krootox, Vespid, the builders, the Sky Ray and the buildings keep the pack's models)
with models made from your own copy of Warhammer 40,000: Battlesector and its T'au DLC. It finds both games through
Steam (and offers to open Steam's install window if Battlesector is missing), asks before it does anything, and puts the
models into this pack's `models/override/` folder in the game. `--check` only looks, `--remove` brings the pack's own models
back. It needs Python 3 and [dow4-factions](https://github.com/narfman0/dow4-factions) cloned next to this repository.

Nothing of Battlesector is in this repository. Its licence (section 3.4 of the End Users Agreement in its folder) does not
allow copying or reusing its content, so using this is your decision; do not pass the converted models on.

## What is in this repository

Data tables (identifiers, donor links, names and numbers, `pack/*.json`) and one script, MIT licence. No models,
pictures or audio are included or distributed (the two screenshots in `docs/` are captures of the running game). `mapping.json` and `voices.json` describe which model and
voice set go with which unit; the files themselves are built locally with the DoW4 Factions tools from art
you already have and stay on your machine.

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
