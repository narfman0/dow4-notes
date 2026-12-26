<!-- Copy of ~/workspace/dow4-daemons/README.md. Edit the source, then run tools/sync.py. -->

# Chaos Daemons for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Chaos Daemons** as its own entry in the
skirmish lobby, playing on the Orks rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches; nobody has played it by hand yet. See [State on 2026-12-25](#state-on-2026-12-25).

## Commanders

| Commander | Rules of | |
|---|---|---|
| Bloodthirster | `unit_ork_warbossuniq_default` | Greater daemon of war (Warboss rules). |
| Herald | `unit_ork_bbossuniq_default` | Leads the lesser daemons (Beastboss rules). |
| Lord of Change | `unit_ork_wurrboyuniq_default` | Greater daemon of sorcery (Weirdboy rules). |
| Herald on Juggernaut | `unit_ork_bbosssquiguniq_default` | Mounted herald (Beastboss on Squigosaur rules). |

## Units

| Chaos Daemons | Orks unit it is a twin of |
|---|---|
| Nurglings | `unit_ork_gretchin*` |
| Pink Horrors | `unit_ork_shootaboy*` |
| Bloodletters | `unit_ork_choppaboy*` |
| Furies | `unit_ork_stormboy*` |
| Plaguebearers | `unit_ork_meganob*` |
| Blue Horrors | `unit_ork_flashgitz*` |
| Flesh Hounds | `unit_ork_beastboy*` |
| Fiends | `unit_ork_squighogboy*` |
| Brimstone Horrors | `unit_ork_bombsquig*` |
| Lost Soul | `unit_ork_mekboy*` |
| Herald of Tzeentch | `unit_ork_wurrboy*` |
| Soul Grinder | `unit_ork_deffdread*` |
| Blight Drone | `unit_ork_deffkopta*` |
| Blood Slaughterer | `unit_ork_gunwagon*` |
| Brass Scorpion | `unit_ork_gorkanaut*` |
| Bloodthirster | `unit_ork_warbossuniq*` |
| Herald | `unit_ork_bbossuniq*` |
| Lord of Change | `unit_ork_wurrboyuniq*` |
| Herald on Juggernaut | `unit_ork_bbosssquiguniq*` |
| Alpha Flesh Hound | `unit_ork_alphasquiguniq*` |
| Screamer | `unit_ork_wurrboyjaw*` |
| Target Dummy | `unit_ork_targetdummy*` |

## Buildings

| Chaos Daemons | Orks building it is a twin of |
|---|---|
| Warp Rift | `bdg_ork_hq*` |
| Daemon Gate | `bdg_ork_production1*` |
| Blood Pit | `bdg_ork_production2*` |
| Warp Arch | `bdg_ork_production3*` |
| Eye of Terror | `bdg_ork_banner*` |
| Garden Shrine | `bdg_ork_healingpost*` |
| Warp Beacon | `bdg_ork_listeningpost*` |
| Claw Obelisk | `bdg_ork_mekgun*` |
| Warp Conduit | `bdg_ork_powergenerator*` |
| Power Node | `bdg_ork_powernode*` |
| Obelisk Rows | `bdg_ork_squighut*` |
| Ritual Circle | `bdg_ork_workshop*` |
| Star Gateway | `bdg_ork_gorkanaut*` |
| Bone Barricade | `bdg_ork_cover*` |
| Brass Gate | `bdg_ork_gate*` |

## State on 2026-12-25

![An AI match](docs/match.jpg)

![Showcase photos of the models](docs/models.jpg)

*In-game captures: an AI match, and the first page of showcase photos (every model spawned and photographed by an automatic camera, so some tiles are badly framed).*

- **Models:** 30 of 33 shown in the last showcase run (never drawn: `bld_gateway`, `daemonette`).
- **Skirmish AI:** last test match **won** (the pack on VeryHard with two stock allies against three VeryEasy opponents, one map, about ten minutes): 28 structures, 3 production buildings, 4 upgrade stages, 15 units of 4 kinds.
- **Resource:** **Warp Favour** (in the Ork meter's slot; its levels work as the Ork meter's do). Earned from enemies killed and from the pack's own losses: per kill 0.09 a model, 0.6 a vehicle, 0.6 a building, 0.2 a manned building, 1.2 a hero; per loss 0.09 a model, 0.6 a vehicle, 1.2 a hero. The donor's own income is off for this faction. The numbers live in `pack/pack.json` (`resource`) and nowhere else. They were scaled so the faction lands where its donor does after ten minutes; the last check match ended at 40 of 70. One match is a range check, not proof of balance.
- **Lobby number:** `value` in `pack/pack.json` is a wish. The plugin hands the numbers out when the game starts and moves the faction to a free one if another mod holds it.

Open:

- Nobody has played this faction by hand yet: everything here is from AI matches and showcase runs.
- Black parts on: `bld_icon`.
- The meter's word is a picture and still reads "WAAAGH!", in the pack's colours.
- The building `bld_gateway` never appears in the game, and some Daemons buildings have no donor building to stand on.
- The AI upgrades its production buildings only in some matches, which thins its unit variety.
- Not judged yet: animations in motion, voices by ear, unit pictures in the HUD, stratagem and ability names on screen.

## Install

1. Install the DoW4 Factions plugin (see its README).
2. Copy this repository's `pack/` folder to `BepInEx/plugins/DoW4Factions/packs/dae/`.
3. Pick **Chaos Daemons** in the skirmish lobby's faction list.

## Better models, if you own Battlesector

`python better_models.py` replaces the six Khorne models: Bloodletter, Flesh Hound, Alpha Hound, Juggernaut, Soul Grinder, Bloodthirster
with models made from your own copy of Warhammer 40,000: Battlesector and its Daemons of Khorne DLC. It finds both games through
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
