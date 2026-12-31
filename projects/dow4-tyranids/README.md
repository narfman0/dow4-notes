<!-- Copy of ~/workspace/dow4-tyranids/README.md. Edit the source, then run tools/sync.py. -->

# Tyranids for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Tyranids** as their own entry in the
skirmish lobby, playing on the Ork rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches; nobody has played it by hand yet.
Made and tested on Linux (Proton), game Patch 2 (build 27447005).

> **The standalone Tyranid plugin (`DoW4Tyranids`, up to 0.2.0) is discontinued.** Since 0.3.0 the Tyranids are a pack of the
> shared plugin, like the other seven factions. Coming from the old plugin, **delete `BepInEx/plugins/DoW4Tyranids/` first**: the
> two make the same identifiers and clash.

![Tyranid buildings and units, placed on the map in a test run](docs/base.jpg)

![The purple interface in a battle](docs/hud.jpg)

## What you get

- **Tyranids in the lobby**, for you or an AI, beside any other pack in the same match, with four commanders: Hive Tyrant,
  Broodlord, Swarmlord and Neurothrope.
- **Own units and buildings** by name and numbers (squad size, health, speed, damage, cost): swarms are bigger and frailer,
  structures cost 10 % less, grow 20 % faster and have 15 % less health than the Ork ones.
- **The Carnifex can grow into a Norn**: a bigger melee monster in place of the donor's melee refit.
- **Biomass instead of Waaagh!** The meter fills from enemies killed (model, vehicle, building, hero) and from nothing else.

  ![The Biomass meter](docs/biomass.jpg)
- **Purple interface** in place of the Ork colours.
- **Nine colour schemes** (Leviathan, Behemoth, Kraken and others), in the game's Army Painter too, where you can make your own
  ([Colour schemes](https://github.com/narfman0/dow4-factions#colour-schemes)).
- **The skirmish AI plays Tyranids too.**
- **Tyranid models and animations, unit pictures, voices**, and the BIOMASS lettering of the meter.

- **Abilities of their own** for almost every unit and commander ([list](#abilities)), used by the computer player too.

Underneath they still use the Ork rules: the same shape of tech tree, research and weapons, with Tyranid numbers.

### Abilities

*Since 0.5.0; pictures of their own for all of them since 0.6.0.* Built from abilities of the stock game (all factions) with own numbers, names and texts; their effects are stock.

| Who | Ability |
|---|---|
| Termagants | **Restless Brood** (always on): lost members come back for free. Spore Sac (grenade) with the leader upgrade |
| Hormagaunts | **Leaping Assault** with the leader upgrade: a jump of up to 25 m onto the enemy |
| Genestealers | **Tearing Frenzy**: faster attacks that pierce more armour for 8 s |
| Tyranid Warriors (both kinds), Neurothrope | **Synaptic Web** (always on): Tyranids within 20 m deal 10 % more and take 10 % less damage |
| Raveners | **Burrow**: down, and up again within 45 m |
| Zoanthropes | **Mind Lance**: one strong psychic hit |
| Carnifex, Norn | **Battering Charge**: up to 35 m, knocks enemies down |
| Harpy | **Shrill Cry**: enemies around it deal 20 % less damage for 8 s |
| Biovore | **Birth Spore Mines** |
| Lictor | **Scent Trail**: Tyranids around it are faster and deal more damage for 10 s. It no longer repairs; Rippers do (Knit Flesh) |
| Trygon | **Undermining Charge**; **Static Discharge**: area damage, stops vehicles for 4 s |
| Hive Tyrant | **Hive Will**: +30 % damage, +20 % speed around him for 10 s (in place of the teleport home); **Mind Shriek** (equipment): enemies around him deal 35 % less damage |
| Broodlord | **Brood Fury**: more damage around him; **Unseen Approach** (equipment): vanish and appear within 45 m |
| Swarmlord | **Rising Frenzy**: more damage around him |
| Neurothrope | **Mind Storm**: psychic lightning on an area |

A squad can buy its leader once it has its first veterancy level, as with the Orks. Tyranid Warriors cost 20 % more than before,
for the Synaptic Web.

## Screenshots

Pictures are from test runs of 0.1.0 and 0.2.0, the Broodlord's and the Warriors' from 2026-12-30. The buildings have been remodelled since.
The Broodlord has his head, its horn and the claws of his upper arms since 0.6.0; up to 0.5.0 all three were missing.
The Tyranid Warriors' heads are lighter since 0.6.0: under the hood nobody could make them out from the game camera.

### Heroes and units

<!-- units -->
| | |
|---|---|
| ![Hive Tyrant (hero)](docs/units/hive_tyrant.jpg)<br>Hive Tyrant (hero) | ![Broodlord (hero)](docs/units/broodlord.jpg)<br>Broodlord (hero) |
| ![Neurothrope (hero) / Zoanthrope](docs/units/zoanthrope.jpg)<br>Neurothrope (hero) / Zoanthrope | ![Termagants](docs/units/termagant.jpg)<br>Termagants |
| ![Hormagaunts](docs/units/hormagaunt.jpg)<br>Hormagaunts | ![Rippers](docs/units/ripper_swarm.jpg)<br>Rippers |
| ![Genestealers](docs/units/genestealer.jpg)<br>Genestealers | ![Tyranid Warriors](docs/units/tyranid_warrior.jpg)<br>Tyranid Warriors |
| ![Gargoyles](docs/units/gargoyle_tm05.jpg)<br>Gargoyles | ![Raveners](docs/units/ravener.jpg)<br>Raveners |
| ![Lictor (builder)](docs/units/lictor.jpg)<br>Lictor (builder) | ![Spore Mines](docs/units/spore_mines.jpg)<br>Spore Mines |
| ![Carnifex](docs/units/carnifex.jpg)<br>Carnifex | ![Biovore](docs/units/biovore.jpg)<br>Biovore |
| ![Trygon](docs/units/trygon.jpg)<br>Trygon |  |
<!-- /units -->

### Buildings

<!-- buildings -->
| | |
|---|---|
| ![Hive Node (headquarters)](docs/buildings/bld_hq.jpg)<br>Hive Node (headquarters) | ![Spawning Pool](docs/buildings/bld_troophive.jpg)<br>Spawning Pool |
| ![Brood Nest](docs/buildings/bld_stealerhive.jpg)<br>Brood Nest | ![Hive Cyst](docs/buildings/bld_heavyhive.jpg)<br>Hive Cyst |
| ![Evolution Chamber](docs/buildings/bld_warriorhive.jpg)<br>Evolution Chamber | ![Ripper Burrow](docs/buildings/bld_elitehive.jpg)<br>Ripper Burrow |
| ![Synapse Spire](docs/buildings/bld_capillary_vein.jpg)<br>Synapse Spire | ![Capillary Tower](docs/buildings/bld_capillarytower.jpg)<br>Capillary Tower |
| ![Bio-Artillery Node](docs/buildings/bld_improved_nest.jpg)<br>Bio-Artillery Node | ![Regeneration Sac](docs/buildings/bld_sporechimney.jpg)<br>Regeneration Sac |
| ![Trygon Tunnel](docs/buildings/trygon_tunnel.jpg)<br>Trygon Tunnel |  |
<!-- /buildings -->

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods (the stock BepInEx build does not work with this game) and start the
   game once.
2. If you have the old standalone plugin, delete `BepInEx/plugins/DoW4Tyranids/` and
   `BepInEx/config/narfman0.dow4.tyranids.cfg`.
3. Download `DoW4Tyranids-<version>.zip` (0.3.1 or newer; 0.3.0 has no models) from this repository's Releases page and unpack it into the game
   folder, next to `DawnOfWar4.exe`. It holds the shared plugin and this pack (`BepInEx/plugins/DoW4Factions/packs/tyr/`). The
   zips of several factions go over each other.
4. Pick **Tyranids** in the skirmish lobby's faction list.

On Linux/Proton the BepInEx pack needs the Steam launch option `WINEDLLOVERRIDES="winhttp=n,b" %command%`.

The models, pictures and voices in the download are converted from Tyranid Mod, Ultimate Apocalypse and
four 3D-print sculpts (Zoanthrope, Swarmlord, Old One Eye, Norn) and are not ours: see [CREDITS.md](CREDITS.md). To build them yourself: [dow4-factions, Art](https://github.com/narfman0/dow4-factions#art), and
`notes/ua-tyranids.md` for this race.

## Known limits

- **Ork rules underneath.** Weapon and impact sounds, and weapon effects, are still Ork.
- **Synaptic Surge** (the buff stratagem) works but has no visual on your units: the Ork green fire is switched off and
  there is no Tyranid effect yet.
- Part of the unit bar's outer border stays Ork yellow, and the opening objective hint still says "Build a Boyz Fort!".
- The faction has not been played by a person, nor on Windows. A game update that renames the game's methods will break the
  plugin.
- Campaign and Last Stand are untouched. Private multiplayer lobbies are experimental.

## Better models, if you own Dawn of War II: Retribution, Battlesector or Space Marine 2

`python better_models.py` makes better models from your own copy of these games:

| Your game | Units |
|---|---|
| Warhammer 40,000: Space Marine 2 | 13: Termagant, Hormagaunt, Warrior, Gargoyle, Rippers, Ravener, Lictor, Zoanthrope, Biovore, Spore Mines, Carnifex, Trygon, Hive Tyrant |
| Warhammer 40,000: Battlesector | 11: Termagant, Hormagaunt, Warrior, Gargoyle, Genestealer, Broodlord, Biovore, Spore Mines, Carnifex, Trygon, Hive Tyrant |
| Warhammer 40,000: Dawn of War II: Retribution | 17, all but the Gargoyle: Termagant, Hormagaunt, Genestealer, Broodlord, Warrior, Zoanthrope, Lictor, Rippers, Spore Mines, Ravener, Trygon, Carnifex, Old One Eye, Hive Tyrant, Swarmlord, Biovore, Norn. Also all 14 buildings |

One of them is enough. With several, each model comes from the first game in this list that has it;
`python better_models.py --first dow2` takes Dawn of War II's first, so the whole army has one look. Its Broodlord, Trygon,
Biovore and Norn are that game's nearest relatives (Genestealer, Ravener, a small Carnifex, Tyrant Guard). Only Dawn of
War II has buildings; without it they keep the pack's models. It also replaces the voices: its creature calls for the units
and its Tyranid announcer ("Our base building is under attack") as the advisor; `--no-voices` keeps the pack's. The voices
need the plugin 0.6.0 or newer. Unit pictures always stay the pack's.

The script finds the games through Steam, asks before it does anything, and puts the models into this pack's
`models/override/` folder in the game. `--check` only looks, `--remove` brings the pack's own models back, `--without
sm2`, `--without battlesector` or `--without dow2` leaves a game out. It needs Python 3 and
[dow4-factions](https://github.com/narfman0/dow4-factions) cloned next to this repository. Space Marine 2 also needs its
free Mod Tools (in Steam under Tools) and the .NET 8 SDK.

Nothing of these games is in this repository. Their licences (Battlesector: section 3.4 of the End Users Agreement in
its folder; Space Marine 2: its EULA in Steam; Dawn of War II:
[Modding Terms 2 and 3(c)](https://store.steampowered.com/eula/15620_eula_0)) do not allow copying or reusing their content, so using this is your
decision; do not pass the converted models on.

## Your own models

Any model can be replaced by a better one you made or converted from a game you own: see
[dow4-factions, Your own models over a pack's](https://github.com/narfman0/dow4-factions#your-own-models-over-a-packs). Do not
share files converted from another game's assets.

## What is in this repository

Data tables (`pack/*.json`), the Tyranid part of the art tools (`tools/`) and the research behind the faction (`notes/`). Models,
pictures and audio are in the release zips only; the screenshots in `docs/` are captures of the running game. The plugin,
its tests and its packaging are in [dow4-factions](https://github.com/narfman0/dow4-factions). The code of the old standalone
plugin is in this repository's history, last at tag `v0.2.0`.

`tools/pack_draft.py` regenerates `pack/mapping.json` from `pack/sources.json`; `tools/make_hud.py` builds the interface pictures.

## Licence

Code and tables: MIT (`LICENSE`). The Tyranid art and voices belong to their authors; see [CREDITS.md](CREDITS.md).
