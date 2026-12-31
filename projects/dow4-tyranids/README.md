<!-- Copy of ~/workspace/dow4-tyranids/README.md. Edit the source, then run tools/sync.py. -->

# Tyranids for Dawn of War IV

Experimental skirmish faction for [DoW4 Factions](https://github.com/narfman0/dow4-factions). The **0.7.0 development version** converts Tyranid models, pictures and voices from **Dawn of War II: Retribution** on your computer. The old art downloads have been retired. Do not use the 0.6.0 plugin with these tables.

[Ravener Alpha leading the swarm in Dawn of War IV](https://github.com/narfman0/dow4-tyranids/blob/main/docs/swarm.jpg)

[Installation](#install-or-upgrade) · [Roster](#roster) · [In-game gallery](#in-game-gallery)

## Install or upgrade

1. Close the game. Install the DoW4 BepInEx Pack, the matching DoW4 Factions plugin and these pack tables. Move any discontinued standalone `DoW4Tyranids` plugin outside `BepInEx/plugins` first.
2. Use matching checkouts of `dow4-factions` and `dow4-tyranids` side by side. In `dow4-tyranids`, run `python better_models.py --check`. If Steam cannot find the games, supply `--dow2 DIR` and `--dow4 DIR` with the respective installation directories.
3. Run `python better_models.py` (Python 3.10+, NumPy, UnityPy and Pillow 11.2 or newer; no Blender). For an upgrade, add `--force`: the installer **moves all previous models, cards, audio and HUD files**, including custom overrides, to `BepInEx/DoW4-art-backups/tyr-*` before installing clean directories. It does not change other factions. No previous art is needed.
4. Pick Tyranids in skirmish. The plugin skips the faction if the conversion is missing or old art remains. `--build-only` writes to `out/override` without touching the game. `--remove` archives the art and disables the pack. To roll back, restore the previous plugin, pack tables and matching archived directories together.

## Roster

Hive Tyrant, Broodlord, Swarmlord and Neurothrope lead the swarm. The Broodlord is a Genestealer variant. The Ravener Alpha wears epic armour and fires from its mouth. The Barbed Strangler Carnifex provides artillery, distinct from the Venom Cannon Carnifex. That Carnifex can be replaced with a Tyrant Guard via its melee upgrade. Internal IDs for these roles remain stable; start a new match after upgrading.

Gargoyles and Harpy are retired. Ravener Alpha, Barbed Strangler Carnifex and Tyrant Guard take the places of Trygon, Biovore and Norn. All 17 creature and 14 structure models, animated clips, portraits and voice sets use Retribution. Army Painter uses the original team masks where available, estimating zones on four scenery textures. The interface, ability effects and weapon sounds use Dawn of War IV. The underlying technology tree is adapted from the Orks, with bigger, more fragile broods and a Biomass meter filled by kills.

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
| Carnifex, Tyrant Guard | **Battering Charge**: up to 35 m, knocks enemies down |
| Barbed Strangler Carnifex | **Birth Spore Mines** |
| Lictor | **Scent Trail**: Tyranids around it are faster and deal more damage for 10 s. It no longer repairs; Rippers do (Knit Flesh) |
| Ravener Alpha | **Undermining Charge**; **Static Discharge**: area damage, stops vehicles for 4 s |
| Hive Tyrant | **Hive Will**: +30 % damage, +20 % speed around him for 10 s (in place of the teleport home); **Mind Shriek** (equipment): enemies around him deal 35 % less damage |
| Broodlord | **Brood Fury**: more damage around him; **Unseen Approach** (equipment): vanish and appear within 45 m |
| Swarmlord | **Rising Frenzy**: more damage around him |
| Neurothrope | **Mind Storm**: psychic lightning on an area |

A squad can buy its leader once it has its first veterancy level, as with the Orks. Tyranid Warriors cost 20 % more than before,
for the Synaptic Web.

## In-game gallery

Captured in Dawn of War IV with the local Retribution conversion. The close-ups use the test camera. The last two pictures show the normal battle view.

### Broods and commanders

| | |
|---|---|
| [Ravener Alpha](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/ravener-alpha.jpg)<br>Ravener Alpha | [Tyrant Guard](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/tyrant-guard.jpg)<br>Tyrant Guard |
| [Barbed Strangler Carnifex](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/barbed-strangler.jpg)<br>Barbed Strangler Carnifex | [Old One Eye](https://github.com/narfman0/dow4-tyranids/blob/main/docs/units/old-one-eye.jpg)<br>Old One Eye |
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

See [Credits](https://github.com/narfman0/dow4-tyranids/blob/main/CREDITS.md).
