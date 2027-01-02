<!-- Copy of ~/workspace/dow4-tyranids/README.md. Edit the source, then run tools/sync.py. -->

# Tyranids for Dawn of War IV

Experimental skirmish faction for [DoW4 Factions](https://github.com/narfman0/dow4-factions). Since 0.7.0 its creatures, buildings, unit pictures and voices are those of **Dawn of War II: Retribution**, and they are in the download. One creature has another maker's shape: the Norn Emissary is a sculpt by Kaitech, moved by Retribution's skeleton and animations. The older downloads, with other art, have been withdrawn.

[Ravener Alpha leading the swarm in Dawn of War IV](https://github.com/narfman0/dow4-tyranids/blob/main/docs/swarm.jpg)

[Installation](#install-or-upgrade) · [Roster](#roster) · [In-game gallery](#in-game-gallery)

## Install or upgrade

1. Close the game. Install the [DoW4 BepInEx Pack](https://www.nexusmods.com/warhammer40000dawnofwariv/mods/2) if you do not have it, and start the game once.
2. If you have the discontinued standalone plugin (0.2.0 or older, the file `BepInEx/plugins/DoW4Tyranids/DoW4Tyranids.dll`), delete the folder `BepInEx/plugins/DoW4Tyranids` first: the two clash.
3. Unpack `DoW4Tyranids-<version>.zip` from the [Releases page](https://github.com/narfman0/dow4-tyranids/releases) into the game folder, next to `DawnOfWar4.exe`. Nothing else is needed: from 0.8.0 on the zip adds one folder, `BepInEx/plugins/DoW4Tyranids/`, with the faction and its own copy of the shared plugin. With several factions the newest copy runs for all of them, so the order of unpacking does not matter.
4. Pick **Tyranids** in the skirmish lobby's faction list.

**Update:** unpack the new zip over the old one. Up to 0.7.0 all factions lay together in `BepInEx/plugins/DoW4Factions/`. They may stay there: of a faction that is there twice the newer one is used. **Only with the 0.7.0 zip** delete `BepInEx/plugins/DoW4Factions/packs/tyr` of an older version first, and of several zips up to 0.7.0 unpack the one with the highest version last.

**Uninstall:** delete `BepInEx/plugins/DoW4Tyranids/`, and `BepInEx/plugins/DoW4Factions/packs/tyr/` if it is there.

## Roster

Hive Tyrant, Broodlord, Swarmlord and Neurothrope lead the swarm. The Broodlord is a Genestealer variant. The Ravener Alpha wears epic armour and fires from its mouth. The Barbed Strangler Carnifex provides artillery, distinct from the Venom Cannon Carnifex. That Carnifex can trade his cannon for **Crushing Claws**. The **Norn Emissary** is the swarm's giant: an 8 m melee monster from the Hive Cyst for 750 requisition and 90 power. It is slow, has no ranged attack, and breaks walkers, tanks and monsters. **Tyrant Guard**, a squad of three from the Hive Cyst for 400 requisition and 40 power, are a slow wall that shields the swarm around it. **Tyranid Warriors (Talons)**, a squad of four from the Spawning Pool for 360 requisition and 40 power, have no gun and run down what they are sent at. Internal IDs for these roles remain stable.

Gargoyles and Harpy are retired. Ravener Alpha and Barbed Strangler Carnifex take the places of Trygon and Biovore. All 19 creature and 14 structure models, their animations, pictures and voices come from Retribution. A 20th creature, the Norn Emissary, is Kaitech's sculpt on a Retribution skeleton, with its animations and voice. Army Painter uses the original team masks where available, estimating zones on four scenery textures. The interface, ability effects and weapon sounds use Dawn of War IV. The underlying technology tree is adapted from the Orks, with bigger, more fragile broods and a Biomass meter filled by kills.

**Zoomed in**, the Hormagaunts show a denser mesh of this project's own (since 0.9.0; 13,995 triangles instead of 2,260) on Retribution's skeleton and animations. In the normal view they are Retribution's, as before. `CloseUpModels = false` in the plugin's config turns it off.

### Abilities

*Since 0.5.0; pictures of their own for all of them since 0.6.0.* Built from abilities of the stock game (all factions) with own numbers, names and texts; their sounds and most of their effects are stock. Since 0.8.0 a unit glows while one of them runs, and the faction's shots and hits have colours of their own (`OwnEffects = false` in the plugin's config turns this off).

| Who | Ability |
|---|---|
| Termagants | **Restless Brood** (always on): lost members come back for free. Spore Sac (grenade) with the leader upgrade |
| Hormagaunts | **Leaping Assault** with the leader upgrade: a jump of up to 25 m onto the enemy |
| Genestealers | **Tearing Frenzy**: faster attacks that pierce more armour for 8 s |
| Tyranid Warriors (both kinds with guns), Neurothrope | **Synaptic Web** (always on): Tyranids within 20 m deal 10 % more and take 10 % less damage |
| Raveners | **Burrow**: down, and up again within 45 m |
| Zoanthropes | **Mind Lance**: one strong psychic hit |
| Carnifex, with either weapon | **Battering Charge**: up to 35 m, knocks enemies down |
| Tyrant Guard | **Guardian Organism**: Tyranids within 20 m take 25 % less damage for 10 s |
| Tyranid Warriors (Talons) | **Adrenal Surge**: 40 % faster and 20 % more damage for 8 s |
| Barbed Strangler Carnifex | **Birth Spore Mines** |
| Lictor | **Scent Trail**: Tyranids around it are faster and deal more damage for 10 s. It no longer repairs; Rippers do (Knit Flesh) |
| Ravener Alpha | **Undermining Charge**; **Static Discharge**: area damage, stops vehicles for 4 s |
| Hive Tyrant | **Hive Will**: +30 % damage, +20 % speed around him for 10 s (in place of the teleport home); **Mind Shriek** (equipment): enemies around him deal 35 % less damage |
| Broodlord | **Brood Fury**: more damage around him; **Unseen Approach** (equipment): vanish and appear within 45 m |
| Swarmlord | **Rising Frenzy**: more damage around him |
| Neurothrope | **Mind Storm**: psychic lightning on an area |
| Norn Emissary | **Singular Purpose**: tears into one enemy within 12 m, kills a member and heals itself; machines take damage instead |

A squad can buy its leader once it has its first veterancy level, as with the Orks. Tyranid Warriors cost 20 % more than before,
for the Synaptic Web.

## In-game gallery

Captured in Dawn of War IV. The close-ups use the test camera. The last two pictures show the normal battle view.

### Broods and commanders

| | |
|---|---|
| [Ravener Alpha](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/ravener-alpha.jpg)<br>Ravener Alpha | [Tyrant Guard](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/tyrant-guard.jpg)<br>Tyrant Guard |
| [Barbed Strangler Carnifex](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/barbed-strangler.jpg)<br>Barbed Strangler Carnifex | [Old One Eye](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/old-one-eye.jpg)<br>Old One Eye |
| [Tyranid Warriors (Talons)](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/warriors-talons.jpg)<br>Tyranid Warriors (Talons) | [Carnifex with Crushing Claws](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/carnifex-claws.jpg)<br>Carnifex with Crushing Claws |
| [Swarmlord](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/swarmlord.jpg)<br>Swarmlord | [Venom Cannon Carnifex](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/venom-cannon.jpg)<br>Venom Cannon Carnifex |
| [Termagants](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/termagants.jpg)<br>Termagants | [Hormagaunts](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/hormagaunts.jpg)<br>Hormagaunts |
| [Genestealers](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/genestealers.jpg)<br>Genestealers | [Zoanthrope](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/zoanthrope.jpg)<br>Zoanthrope |
| [Warrior Brood](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/warriors.jpg)<br>Warrior Brood | [Lictor](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/lictor.jpg)<br>Lictor |

### Structures

| | |
|---|---|
| [Hive Node](https://github.com/narfman0/dow4-tyranids/blob/main/docs/buildings/hive-node.jpg)<br>Hive Node | [Spawning Pool](https://github.com/narfman0/dow4-tyranids/blob/main/docs/buildings/spawning-pool.jpg)<br>Spawning Pool |
| [Bio-Artillery Node](https://github.com/narfman0/dow4-tyranids/blob/main/docs/buildings/bio-artillery.jpg)<br>Bio-Artillery Node | [Chitin Barricade](https://github.com/narfman0/dow4-tyranids/blob/main/docs/buildings/chitin-barricade.jpg)<br>Chitin Barricade |
| [Evolution Chamber](https://github.com/narfman0/dow4-tyranids/blob/main/docs/buildings/evolution-chamber.jpg)<br>Evolution Chamber | [Power Node](https://github.com/narfman0/dow4-tyranids/blob/main/docs/buildings/power-node.jpg)<br>Power Node |

### In battle

Hormagaunts in the red and black of Hive Fleet Moloch, with the build menu and Leaping Assault on the unit panel:

[Moloch Hormagaunts and the Tyranid interface](https://github.com/narfman0/dow4-tyranids/blob/main/docs/hud.jpg)

[Tyranids fighting over a capture point](https://github.com/narfman0/dow4-tyranids/blob/main/docs/battle.jpg)

## Making the art again

For work on the pack, not for playing: with this repository and `dow4-factions` side by side, `python better_models.py --build-only` makes the models, pictures and voices in `out/override` from an installed Retribution (Python 3.10+, NumPy, UnityPy, Pillow 11.2 or newer; no Blender). `--check` says what it finds. The Norn Emissary's sculpt is not in Retribution and not in this repository: without it the finished model from the download stays. The same goes for the Hormagaunts' close-up mesh.

See [Credits](https://github.com/narfman0/dow4-tyranids/blob/main/CREDITS.md).
