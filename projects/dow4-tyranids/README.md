<!-- Copy of ~/workspace/dow4-tyranids/README.md. Edit the source, then run tools/sync.py. -->

# DoW4 Tyranids

A BepInEx plugin for Warhammer 40,000: Dawn of War IV that adds **Tyranids** as a faction in single-player
skirmish. They have their own units, heroes, buildings, resource (Biomass), voices and interface. The art comes from
the Dawn of War (2004) fan mods Tyranid Mod and Ultimate Apocalypse (see [Credits](CREDITS.md)).

**Status: experimental prototype.** Made and tested on one machine, on Linux (Proton), against game Patch 2
(build 27447005). Single-player skirmish only; the plugin switches itself off in multiplayer. See
[What is and is not tested](#what-is-and-is-not-tested).

![Tyranid base in battle: Hive Node, Evolution Chamber, Regeneration Sac, purple interface](docs/hud.jpg)

## What you get

- **Tyranids in the lobby.** Every skirmish slot that may play Orks also offers Tyranids (yours or an AI's), with
  four commanders: Hive Tyrant, Broodlord, Swarmlord and Neurothrope.
- **Own units and heroes** with Tyranid models and animations: Termagants, Hormagaunts, Rippers, Genestealers,
  Tyranid Warriors, Gargoyles, Raveners, Lictor, Zoanthrope, Spore Mines, Carnifex, Biovore, Trygon, and the four
  heroes. Each has its own numbers (squad size, health, speed, damage, cost); swarms are bigger and frailer.
- **Own buildings**: Hive Node, Spawning Pool, Brood Nest, Hive Cyst, Evolution Chamber, Ripper Burrow, Synapse Spire,
  Capillary Tower, Bio-Artillery Node, Regeneration Sac, Trygon Tunnel. Tyranid structures cost 10 % less, grow
  20 % faster and have 15 % less health than the Ork ones.
- **Biomass instead of Waaagh!** The meter fills from enemies killed (model, vehicle, building, hero), not from
  damage dealt or capturing points.

  ![The Biomass meter](docs/biomass.jpg)
- **Voices**: units speak with the Tyranid Mod's voice lines; the advisor is the Hive Tyrant.
- **Interface**: purple frames and the BIOMASS meter, Tyranid unit cards and stratagem icons, Tyranid names
  everywhere (Mycetic Spore Drop, Spore Mines, Synaptic Surge stratagems).
- **The skirmish AI plays Tyranids too.**

Under the hood the Tyranids still use the Ork rules: the same tech tree shape, research, abilities and weapons (with
Tyranid numbers). See [Known limits](#known-limits).

## Screenshots

### Lobby

![Skirmish lobby with two Tyranid slots](docs/lobby.jpg)

### Heroes and units

<!-- units -->
| | |
|---|---|
| ![Hive Tyrant (hero; the Swarmlord uses this model too)](docs/units/hive_tyrant.jpg)<br>Hive Tyrant (hero; the Swarmlord uses this model too) | ![Broodlord (hero)](docs/units/broodlord.jpg)<br>Broodlord (hero) |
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

1. Install the **DoW4 BepInEx Pack** from Nexus Mods (the stock BepInEx build does not work with this game) and
   start the game once so it finishes its first-run setup.
2. Download `DoW4Tyranids-<version>.zip` from this repository's Releases page and unpack it into the game folder,
   next to `DawnOfWar4.exe`. It adds one folder: `BepInEx/plugins/DoW4Tyranids/`.
3. In a skirmish lobby, pick **Tyranids** in a slot's faction list.

On Linux/Proton the BepInEx pack needs the Steam launch option `WINEDLLOVERRIDES="winhttp=n,b" %command%`.

To remove the mod, delete `BepInEx/plugins/DoW4Tyranids/` and `BepInEx/config/narfman0.dow4.tyranids.cfg`.

## Known limits

- **Ork rules underneath.** Research, upgrades, abilities and weapons are the Ork ones with Tyranid names and
  numbers. Weapon and impact sounds are still Ork.
- **Upgrades and the computer player (0.1.0).** In the 0.1.0 download nothing a Tyranid player owns can be
  upgraded (no listening post stage 2 or 3, no power generator upgrade, no building tier, no weapon upgrade),
  for you and for a Tyranid AI alike, and a Tyranid AI keeps buying its first production building instead of
  advancing. Both are fixed in the source after 0.1.0; the fixes have not been run in the game yet
  ([notes/roadmap.md](notes/roadmap.md), "Known issues").
- **Synaptic Surge** (the buff stratagem) works but has no visual on your units: the Ork green fire is switched
  off and there is no Tyranid effect yet. Weapon effects are the Ork ones, tinted purple.
- The Digestion Pool, Chitin Barricade and Chitin Gate have Tyranid models in the data but have not shown up
  in a test; they probably still look like Ork structures.
- Part of the unit bar's outer border stays Ork yellow, and the opening objective hint still says
  "Build a Boyz Fort!".
- No team colours on Tyranid models: they keep the Leviathan paint of the original mod.
- The art is DoW1 models from 2004-2020, scaled up. You can put better models of your own in their place
  (below).
- Single-player skirmish only. Campaign, Last Stand and multiplayer are untouched.

## Better models, if you own Battlesector

`python better_models.py` replaces 11 units (Zoanthrope, Lictor, Ravener, Rippers and the buildings keep the pack's models)
with models made from your own copy of Warhammer 40,000: Battlesector. It finds both games through
Steam (and offers to open Steam's install window if Battlesector is missing), asks before it does anything, and puts the
models into this pack's `models/override/` folder in the game. `--check` only looks, `--remove` brings the pack's own models
back. It needs Python 3 and [dow4-factions](https://github.com/narfman0/dow4-factions) cloned next to this repository.

Nothing of Battlesector is in this repository. Its licence (section 3.4 of the End Users Agreement in its folder) does not
allow copying or reusing its content, so using this is your decision; do not pass the converted models on.

## Your own models

*In the source now; not in the 0.1.0 download.* Any model can be replaced by a better one you made or converted
from a game you own. Put
`<model>.tyrm` into `BepInEx/plugins/DoW4Tyranids/models/override/` (model names are the file names in
`models/`); the plugin uses it instead of the packaged one and falls back to the packaged one if the file is
broken. `tools/make_override.py` in this repository makes the file from a GLB;
[notes/model-sources.md](notes/model-sources.md) has the details. Do not share files converted from another
game's assets.

## As a pack of dow4-factions

*Run on 2026-12-25 with dow4-factions `3d61017`: one showcase (29 of 32 models photographed, the three others are spares no unit uses; purple HUD and BIOMASS meter art shown) and three AI matches (won; a normal base, 17-23 squads, Biomass granted from kills with the Ork income off). Not yet played by a person.* The same faction is also written as a faction pack
for the shared plugin [dow4-factions](https://github.com/narfman0/dow4-factions), which loads any number of extra
factions (Eldar, Tau, Chaos Daemons ...) into one lobby, so Tyranids can share a match with them. The standalone
plugin above and its 0.1.0 download are unchanged; use one or the other, never both at once (both would make
the same Tyranid identifiers).

How to install it that way: install dow4-factions, then make the folder
`BepInEx/plugins/DoW4Factions/packs/tyr/` and put in it

- the files of [`pack/`](pack/) (`pack.json`, `units.json`, `names.json`, `mapping.json`, `voices.json`),
- the art you built (see Building from source), under the names the shared plugin reads: `out/tyrm/` as
  `models/`, `out/cards/` as `cards/`, `out/audio/` as `audio/`, `out/hud/tyr/` as `hud/`. The files are the same
  ones the standalone plugin uses; nothing has to be converted again.

What is the same: the 14 units and four commanders with the same numbers, every name and word swap, the same
models, sizes and animations (`pack/mapping.json` is generated and compared with `data/mapping.json` by
`tools/pack_draft.py`), unit pictures, voices, the purple interface and its pictures.

What differs:

- The lobby entry's number is not 7: the shared plugin hands the numbers out when the game starts (`"value": 23` in
  `pack.json` is a wish) and moves a faction to a free one if another mod holds it.
- **Biomass needs dow4-factions from 2026-12-25 or later** (faction resources, `"resource"` in `pack.json`). With an
  older one a Tyranid player has the Ork Waaagh! income under the Biomass name.
- Not available to a pack yet: purple shots and effects, the purple hero selection circle, the replaced screen
  effect of the buff stratagem. The list, with what each needs: [notes/pack-port.md](notes/pack-port.md).
- More than the standalone plugin does, going by what the shared plugin does for its other packs: the numbers
  also hold for squads that took an upgrade, damage scales blast and projectile damage too, prices and build times
  act on the build options, and the computer player rates Tyranid units by their own numbers. The crash seen when
  a stock map is started from the lobby with the standalone plugin installed has not been seen with the shared
  plugin. Carnifex and Trygon count as monsters and Hormagaunts, Genestealers and the Broodlord as melee
  specialists (new numbers, see the notes).

Tested: the tables only, without the game (`tools/pack_draft.py`, dow4-factions `tools/pack_check.py` and its
dry runs). Not tested: everything in the game.

## What is and is not tested

Tested on Linux (Proton), game Patch 2, by scripted 5-minute matches that spawn every Tyranid building and unit and
send Ork units at them:

- Tyranid slots chosen in the real lobby; the AI builds Tyranid units and fights with them (short runs only:
  over a longer match the 0.1.0 AI does not advance, see Known limits).
- Every unit and building pictured above, drawn in battle (the pictures come from these runs, taken by the
  plugin's own test camera: `tools/gallery.sh`).
- Biomass from kills, Ork income switched off for Tyranid slots, Ork slots in the same match unaffected.
- Voices, interface swap, stratagems (Mycetic Spore Drop brings Tyranid units).

Not tested: Windows; a full match played to the end by a person; upgrades of Tyranid buildings and units by a
person (after 0.1.0 a Tyranid AI upgraded listening posts and built a normal base over one whole match); other
game versions (an update that renames the game's methods will break the plugin).

## Building from source

You need a .NET SDK (8 or newer) and a copy of the game's `BepInEx/core` and `BepInEx/interop` folders (they appear
once the game has been started with BepInEx installed).

```sh
tools/build.sh                  # plugin into build/DoW4Tyranids/
tools/package.sh                # release zip into dist/ (needs the converted art in out/, below)
```

The art is not in this repository. `notes/ua-tyranids.md` describes the pipeline: Tyranid Mod and Ultimate
Apocalypse files -> Blender (`blender_dow`) -> GLB -> `tools/make_models.py` -> `out/tyrm/`; unit cards
`tools/render_portraits.py` + `tools/make_cards.py`; voices `tools/make_audio.py` (vgmstream); interface
`tools/make_hud.py`. `notes/` holds the research behind the plugin (`slots.md`, `model-injection.md`,
`faction-gaps.md`, `roadmap.md`, `model-sources.md`); findings about the game that are not Tyranid-specific are
in [dow4-factions/docs](https://github.com/narfman0/dow4-factions/tree/main/docs).

## Licence

Code: MIT (`LICENSE`). The Tyranid art and voices belong to their authors; see [CREDITS.md](CREDITS.md).
