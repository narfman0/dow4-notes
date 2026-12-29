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

Underneath they still use the Ork rules: the same shape of tech tree, research, abilities and weapons, with Tyranid numbers.

## Screenshots

Pictures are from test runs of 0.1.0 and 0.2.0. The buildings have been remodelled since.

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
- Campaign, Last Stand and multiplayer are untouched.

## Better models, if you own Battlesector or Space Marine 2

`python better_models.py` makes better models from your own copy of these games:

| Your game | Units |
|---|---|
| Warhammer 40,000: Space Marine 2 | 13: Termagant, Hormagaunt, Warrior, Gargoyle, Rippers, Ravener, Lictor, Zoanthrope, Biovore, Spore Mines, Carnifex, Trygon, Hive Tyrant |
| Warhammer 40,000: Battlesector | 11: Termagant, Hormagaunt, Warrior, Gargoyle, Genestealer, Broodlord, Biovore, Spore Mines, Carnifex, Trygon, Hive Tyrant |

One of them is enough. With both, Space Marine 2 makes its 13 and Battlesector the Genestealer and the Broodlord.
Buildings keep the pack's models.

The script finds the games through Steam, asks before it does anything, and puts the models into this pack's
`models/override/` folder in the game. `--check` only looks, `--remove` brings the pack's own models back, `--without
sm2` or `--without battlesector` leaves a game out. It needs Python 3 and
[dow4-factions](https://github.com/narfman0/dow4-factions) cloned next to this repository. Space Marine 2 also needs its
free Mod Tools (in Steam under Tools) and the .NET 8 SDK.

Nothing of either game is in this repository. Their licences (Battlesector: section 3.4 of the End Users Agreement in
its folder; Space Marine 2: its EULA in Steam) do not allow copying or reusing their content, so using this is your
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
