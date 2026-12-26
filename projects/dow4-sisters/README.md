<!-- Copy of ~/workspace/dow4-sisters/README.md. Edit the source, then run tools/sync.py. -->

# Sisters of Battle for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Sisters of Battle** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches; nobody has played it by hand yet. See [State on 2026-12-25](#state-on-2026-12-25).

## Commanders

| Commander | Rules of | |
|---|---|---|
| Canoness | `unit_spm_phoboscptuniq_default` | Commander of the order (Phobos Captain rules). |
| Confessor | `unit_spm_chaplainuniq_default` | Preacher who drives the faithful on (Chaplain rules). |
| Living Saint | `unit_spm_chflibruniq_default` | Miracle of the battlefield (Chief Librarian rules). |
| Palatine | `unit_spm_termcptuniq_default` | Veteran field commander (Terminator Captain rules). |

## Units

| Sisters of Battle | Space Marines unit it is a twin of |
|---|---|
| Dominion Squad | `unit_spm_infiltrat*` |
| Battle Sister Squad | `unit_spm_intercessor*` |
| Flamer Sisters | `unit_spm_infernus*` |
| Sisters Repentia | `unit_spm_asintercessor*` |
| Seraphim Squad | `unit_spm_asintjumppack*` |
| Celestian Squad | `unit_spm_bladeguard*` |
| Heavy Bolter Retributors | `unit_spm_eliminator*` |
| Melta Retributors | `unit_spm_eradic*` |
| Legatines | `unit_spm_terminator*` |
| Arco-flagellants | `unit_spm_outrider*` |
| Penitent Engine | `unit_spm_dreadnoughtrdm*` |
| Vanguard Penitent Engine | `unit_spm_invictor*` |
| Immolator | `unit_spm_gladiator_reaper*` |
| Exorcist | `unit_spm_gladiator_valiant*` |
| Incarcerator | `unit_spm_repulsorexec*` |
| Archangel | `unit_spm_primarch*` |
| Canoness | `unit_spm_phoboscptuniq*` |
| Confessor | `unit_spm_chaplainuniq*` |
| Living Saint | `unit_spm_chflibruniq*` |
| Palatine | `unit_spm_termcptuniq*` |

## Buildings

| Sisters of Battle | Space Marines building it is a twin of |
|---|---|
| Ecclesiarchal Chapel | `bdg_spm_hq*` |
| Sororitas Convent | `bdg_spm_production1*` |
| Mechanised Bay | `bdg_spm_production2*` |
| Holy Reliquary | `bdg_spm_production3*` |
| Sanctuary | `bdg_spm_researchcenter*` |
| Shrine of the Saint | `bdg_spm_redeployment*` |
| Listening Post | `bdg_spm_listeningpost*` |
| Plasma Generator | `bdg_spm_powergenerator*` |
| Power Node | `bdg_spm_powernode*` |
| Inferno Turret | `bdg_spm_turretsmall*` |
| Heavy Flamer Emplacement | `bdg_spm_turretlarge*` |

## State on 2026-12-25

![An AI match](docs/match.jpg)

![Showcase photos of the models](docs/models.jpg)

*In-game captures: an AI match, and the first page of showcase photos (every model spawned and photographed by an automatic camera, so some tiles are badly framed).*

- **Models:** 36 of 36 shown in the last showcase run.
- **Skirmish AI:** last test match **won** (the pack on VeryHard with two stock allies against three VeryEasy opponents, one map, about ten minutes): 27 structures, 3 production buildings, 6 upgrade stages, 9 units of 4 kinds.
- **Resource:** **Faith** (in the command point slot; pays for stratagems). Earned from the pack's own losses and its shrines: per loss 0.1 a model, 0.5 a vehicle, 1 a hero; per minute 0.18 for each headquarters, 0.28 for each research centre, 0.35 for each redeployment building. The donor's own income is off for this faction. The numbers live in `pack/pack.json` (`resource`) and nowhere else. They were scaled so the faction lands where its donor does after ten minutes; the last check match ended at 5.3 command points. One match is a range check, not proof of balance.
- **Lobby number:** `value` in `pack/pack.json` is a wish. The plugin hands the numbers out when the game starts and moves the faction to a free one if another mod holds it.

Open:

- Nobody has played this faction by hand yet: everything here is from AI matches and showcase runs.
- The AI upgrades its production buildings only in some matches, which thins its unit variety.
- Not judged yet: animations in motion, voices by ear, unit pictures in the HUD, stratagem and ability names on screen.

## Install

1. Install the DoW4 Factions plugin (see its README).
2. Copy this repository's `pack/` folder to `BepInEx/plugins/DoW4Factions/packs/sob/`.
3. Pick **Sisters of Battle** in the skirmish lobby's faction list.

## Better models, if you own Battlesector

`python better_models.py` replaces 17 of the 23 unit models (Mistress, Legatine, Confessor, Living Saint, Arch Angel, Incarcerator and the buildings keep the pack's models)
with models made from your own copy of Warhammer 40,000: Battlesector and its Sisters of Battle DLC. It finds both games through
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
