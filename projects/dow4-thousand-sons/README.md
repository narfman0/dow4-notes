<!-- Copy of ~/workspace/dow4-thousand-sons/README.md. Edit the source, then run tools/sync.py. -->

# Thousand Sons for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Thousand Sons** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI won its check match.

<!-- base -->
[Thousand Sons: units and buildings in the game](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Scarab Occult Lord | `unit_spm_termcptuniq_default` | Sorcerer in Terminator armour. |
| Exalted Sorcerer | `unit_spm_chflibruniq_default` | Master of the cabal. |
| Lord of Change | `unit_spm_chaplainuniq_default` | Greater daemon of Tzeentch. |
| Tzeentch Sorcerer | `unit_spm_phoboscptuniq_default` | Sees the thread before it is cut. |

### Magnus the Red: bought during the match

The Crimson King, Daemon Primarch of Tzeentch (Primarch rules, `unit_spm_primarch_lion`).

He is not on the lobby's commander list. Pick one of the commanders above; in the match your headquarters, the Desecrated Stronghold,
sells Magnus too, so you can have both on the field, one of each. His button is there from the start but stays grey until you own an
**upgraded Daemon Pit**; its text says so. He costs 1200 requisition and 150 power, takes 45 seconds, and while he lives he takes 20
population and 90 requisition a minute. If he falls, you can buy him again for the same price (is the headquarters still selected, select
something else first, or his button may stay grey). Computer players save for him and buy him too, from Medium up; Easy and Very Easy
do not get him.

This is so since 0.6.0. In 0.5.0 he cost 700 requisition and 60 power, could be bought from the start, and computer players did not
get him.

### The Ring of Obelisks and The Unblinking

New in 0.8.0. The Unblinking is the Thousand Sons' avatar: a one-eyed bird sorcerer in white and gold, blue wings that end in violet, a staff with splinters of crystal
floating round its head, 12 m high, the biggest thing on the field. No building sells him. You pay for him in squads:

1. Own an **upgraded Daemon Pit** and build the **Ring of Obelisks**: 800 requisition, 120 power, 60 seconds. Everybody sees it, from the first moment, and gets a message.
2. Select infantry and right-click on the ring. The squads go in and are gone for good; each fills it by its price, less for men already lost. It is full at 1500: one after another the nine
   obelisks light up and rise off their sockets. Commanders, Magnus, vehicles, Heralds of Tzeentch and Screamers stay outside.
3. A bell tolls for 30 seconds, then he comes and the ring is used up. If it is destroyed before that, everything you gave is lost.

One ring at a time, and none while he lives. He takes 40 population, and 150 requisition and 6 power a minute. His blows hit whole groups and hurt buildings even more; **Warp Glare** (always on) hurts
enemies close to him and takes 2 of their armour, and **Unblinking Gaze** makes enemies within 40 m 30 % slower and 20 % weaker for 10 seconds. He is slow, cannot retreat or be revived, and where he falls the
ground burns with warpfire for 30 seconds, for your troops too. His rules and numbers are those of the Death Guard's avatar. Computer players build the ring and use him on Hard and Very Hard.

Both models were generated with Tripo from our own description, then taken apart, rigged and animated by this project; the sounds are this project's own.
His wings, robe and gold and the ring's blue stone and gold follow the army's colours in the Army Painter.

## Units

| Thousand Sons | Space Marines unit it is a twin of |
|---|---|
| Cultists | `unit_spm_infiltrat*` |
| Rubric Marines | `unit_spm_intercessor*` |
| Pink Horrors | `unit_spm_infernus*` |
| Khopesh Rubricae | `unit_spm_asintercessor*` |
| Screamers of Tzeentch | `unit_spm_asintjumppack*` |
| Possessed | `unit_spm_bladeguard*` |
| Cabal Sorcerers | `unit_spm_eliminator*` |
| Havocs | `unit_spm_eradic*` |
| Scarab Occult Terminators | `unit_spm_terminator*` |
| Heralds of Tzeentch | `unit_spm_outrider*` |
| Sorcerous Dreadnought | `unit_spm_dreadnoughtrdm*` |
| Deceiver | `unit_spm_invictor*` |
| Chaos Predator | `unit_spm_gladiator_reaper*` |
| Chaos Vindicator | `unit_spm_gladiator_valiant*` |
| Chaos Land Raider (carries two squads) | `unit_spm_repulsorexec*` |
| Chaos Rhino (carries two squads) | extra unit, on sale in the first vehicle building |
| The Unblinking (new in 0.8.0) | extra unit, comes out of the Ring of Obelisks |
| Magnus the Red | `unit_spm_primarch*` |
| Scarab Occult Lord | `unit_spm_termcptuniq*` |
| Exalted Sorcerer | `unit_spm_chflibruniq*` |
| Lord of Change | `unit_spm_chaplainuniq*` |
| Tzeentch Sorcerer | `unit_spm_phoboscptuniq*` |

**New in 0.7.0:** Pink Horrors are on sale, in the Chaos Temple beside the Rubric Marines: 260 requisition, no power, 15 seconds. They burn whole squads from close by and have nothing to buy; commanders can join them. Up to 0.6.0 no building made
them. Computer players buy them too.

## Transports

*New in 0.7.0.* The Chaos Land Raider carries two squads, commanders on foot included. Select infantry and right-click on the transport to board; its button
"Unload" lets everybody out. A squad inside keeps its card in the unit bar, grey, and nobody shoots from inside. When the transport is destroyed,
its passengers are thrown out with 40 % less health. Vehicles, walkers, Heralds of Tzeentch on their discs, Screamers, the Lord of Change and Magnus stay outside. Since 0.9.0 computer
players from Medium up use them too: they load fresh squads at the base, drive to the front and let them out about 40 m before the enemy.

New beside it: the **Chaos Rhino**, 280 requisition, 20 power, 20 seconds, from the first vehicle building, without its upgrade. It carries two squads, is faster than the
tanks and lightly armoured, and has only a combi-bolter against infantry. Computer players buy it since 0.9.0.

## Abilities

*New in 0.6.0. Tested in matches on 2026-12-30.* Sorcerers lead, empty suits of armour obey: what
charged or threw grenades like a Space Marine casts a spell instead. The new abilities are built from abilities of the stock game (all factions) with
own numbers, names and texts; their sounds and most of their effects are stock. Since 0.8.0 a unit glows while one of them runs, the faction's shots and hits have colours of their own, and damaged vehicles and buildings smoke and burn (`OwnEffects = false` in the plugin's config turns this off). **New** ones are in bold.

| Who | Ability |
|---|---|
| Cultists | Shroud of Shadow (invisible from a distance); equipment: Praise the Changer (more Cabal Power) or Fleshchange (lost members come back) |
| Rubric Marines | Frag Grenades; **Warpfire Bolts**: +20 % damage and more armour penetration for 8 s |
| Pink Horrors (new in 0.7.0) | Brimstone Bomb; **Splitting Flesh** (always on): lost members come back one by one, free |
| Khopesh Rubricae | **Hollow Armour**: 35 % less damage taken for 8 s |
| Screamers of Tzeentch | Swoop |
| Possessed | **Warp-Knit Flesh** (always on): badly hurt, the squad heals |
| Cabal Sorcerers | Shroud of Shadow; **Cabal Doombolt**: one strong hit on a target within 50 m |
| Havocs | **Braced Fire**: 35 % faster fire and more armour penetration for 10 s, but much slower on their feet |
| Scarab Occult Terminators | **Warp Step**: gone, and there again within 45 m |
| Heralds of Tzeentch | **Veil of Fate** (always on): Thousand Sons within 20 m take 10 % less damage |
| Sorcerous Dreadnought | Frag Launcher or Plasma Cannon: Overcharge; **Warp Discharge**: damage all around it, vehicles stop for 4 s |
| Deceiver | **False Visions**: enemies within 25 m are slower and deal less damage for 8 s |
| Chaos Predator, Chaos Vindicator | **Smoke Launchers**: 35 % less damage taken for 8 s |
| Chaos Land Raider | Frag Launcher, Plasma Destroyer Overcharge |
| Magnus the Red | Crimson King's Command: everybody within 30 m deals 75 % more damage and takes 80 % less for 15 s (at least 10 % of every blow always gets through); **Crimson Storm**: warp lightning at up to 50 m; **Crimson King's Design** (always on): Thousand Sons near him deal 10 % more damage and take 10 % less |
| The Unblinking (new in 0.8.0) | **Warp Glare** (always on); **Unblinking Gaze**: enemies within 40 m are 30 % slower and deal 20 % less damage for 10 s |
| Scarab Occult Lord | Call to Slaughter; equipment: Crushing Doom, Warp Withdrawal, Fire Overwatch |
| Exalted Sorcerer | Doombolt; equipment: Doombolt: Warp Lightning, Chains of Torment, Warp Shield |
| Lord of Change | Threads of Fate (always on); equipment: **Bolt of Change** (lightning at up to 50 m), Whispered Secrets, Fate Denied |
| Tzeentch Sorcerer | Killing Shot, Shroud of Shadow; equipment: Burning Sigil |

Upgrades, research, stratagems and abilities have pictures of the pack's own; none of the Space Marines' is left.

## Buildings

| Thousand Sons | Space Marines building it is a twin of |
|---|---|
| Desecrated Stronghold | `bdg_spm_hq*` |
| Chaos Temple | `bdg_spm_production1*` |
| Machine Pit | `bdg_spm_production2*` |
| Daemon Pit | `bdg_spm_production3*` |
| Sacrificial Circle | `bdg_spm_researchcenter*` |
| Warp Gate | `bdg_spm_redeployment*` |
| Dreadclaw | `bdg_spm_droppod*` |
| Listening Post | `bdg_spm_listeningpost*` |
| Plasma Generator | `bdg_spm_powergenerator*` |
| Power Node | `bdg_spm_powernode*` |
| Heavy Bolter Turret | `bdg_spm_turretsmall*` |
| Hellfire Tower | `bdg_spm_turretlarge*` |
| Ring of Obelisks (new in 0.8.0) | extra building, on the rules of `bdg_spm_production3_s1` |

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4ThousandSons-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. Nothing else is needed: from 0.8.0 on the zip adds one folder, `BepInEx/plugins/DoW4ThousandSons/`, with the faction and
   its own copy of the shared plugin. With several factions the newest copy runs for all of them, so the order of unpacking does not
   matter.
3. Pick **Thousand Sons** in the skirmish lobby's faction list.

**Update:** unpack the new zip over the old one. Up to 0.7.0 all factions lay together in `BepInEx/plugins/DoW4Factions/`. They may stay
there: of a faction that is there twice the newer one is used. Of zips up to 0.7.0 unpack the one with the highest version last.

**Uninstall:** delete `BepInEx/plugins/DoW4ThousandSons/`, and `BepInEx/plugins/DoW4Factions/packs/tso/` if it is there.

The download brings the faction's models, unit pictures and voices. The Unblinking and the Ring of Obelisks were generated with Tripo from our own description. All others are converted from Ultimate Apocalypse, the mods it
carries and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## Better models, if you own Space Marine 2

`python better_models.py` makes better models from your own copy of:

| Your game | Units |
|---|---|
| Warhammer 40,000: Space Marine 2 | 12: Cultists, Rubric Marines, Khopesh Rubricae, Cabal Sorcerers, Aspiring Sorcerer, Havocs, Scarab Occult Terminators, Sorcerous Dreadnought, Heralds of Tzeentch, Exalted Sorcerer, Tzeentch Sorcerer, Lord of Change |

They stay on your machine and are never part of a download.

## What is in this repository

Data tables (identifiers, donor links, names and numbers, `pack/*.json`) and one script, MIT licence. Models, pictures and audio are in
the release zips only and are not under that licence (the screenshots in `docs/` are captures of the running game). Magnus has a
licence of his own, see "State" below.
`mapping.json` and `voices.json` describe which model and voice set go with which unit; the DoW4 Factions tools build the files
([dow4-factions, Art](https://github.com/narfman0/dow4-factions#art)).

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.

## Screenshots

<!-- shots -->
[Thousand Sons fighting Orks in a test run](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| [Magnus the Red](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/magnus.jpg)<br>Magnus the Red | [Scarab Occult Lord](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/lord.jpg)<br>Scarab Occult Lord | [Exalted Sorcerer](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/sorcerer.jpg)<br>Exalted Sorcerer |
| [Lord of Change](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/changer.jpg)<br>Lord of Change | [Tzeentch Sorcerer](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/exalted.jpg)<br>Tzeentch Sorcerer | [Cultists](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/cultist.jpg)<br>Cultists |
| [Rubric Marines](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/rubric.jpg)<br>Rubric Marines | [Khopesh Rubricae](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/rubric_blade.jpg)<br>Khopesh Rubricae | [Scarab Occult Terminators](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/terminator.jpg)<br>Scarab Occult Terminators |
| [Pink Horrors](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/horror.jpg)<br>Pink Horrors | [Screamers of Tzeentch](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/screamer.jpg)<br>Screamers of Tzeentch | [Possessed](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/possessed.jpg)<br>Possessed |
| [Cabal Sorcerers](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/cabalist.jpg)<br>Cabal Sorcerers | [Aspiring Sorcerer](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/aspiring_sorcerer.jpg)<br>Aspiring Sorcerer | [Havocs](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/havoc.jpg)<br>Havocs |
| [Heralds of Tzeentch](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/disc_herald.jpg)<br>Heralds of Tzeentch | [Deceiver](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/deceiver.jpg)<br>Deceiver | [Sorcerous Dreadnought](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/dreadnought.jpg)<br>Sorcerous Dreadnought |
| [Chaos Predator](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/predator.jpg)<br>Chaos Predator | [Chaos Vindicator](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/vindicator.jpg)<br>Chaos Vindicator | [Chaos Land Raider](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/units/land_raider.jpg)<br>Chaos Land Raider |

### Building pictures

| | | |
|---|---|---|
| [Desecrated Stronghold](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/buildings/bld_hq.jpg)<br>Desecrated Stronghold | [Chaos Temple](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/buildings/bld_temple.jpg)<br>Chaos Temple | [Machine Pit](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/buildings/bld_machine_pit.jpg)<br>Machine Pit |
| [Daemon Pit](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/buildings/bld_daemon_pit.jpg)<br>Daemon Pit | [Sacrificial Circle](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/buildings/bld_circle.jpg)<br>Sacrificial Circle | [Warp Gate](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/buildings/bld_warpgate.jpg)<br>Warp Gate |
| [Listening Post](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/buildings/bld_listening_post.jpg)<br>Listening Post | [Listening Post (upgraded)](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/buildings/bld_listening_post_2.jpg)<br>Listening Post (upgraded) | [Listening Post (fully upgraded)](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/buildings/bld_listening_post_3.jpg)<br>Listening Post (fully upgraded) |
| [Plasma Generator](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/buildings/bld_generator.jpg)<br>Plasma Generator | [Power Node](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/buildings/bld_power_node.jpg)<br>Power Node | [Heavy Bolter Turret](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/buildings/bld_turret.jpg)<br>Heavy Bolter Turret |
| [Missile Turret](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/buildings/bld_turret_missile.jpg)<br>Missile Turret | [Hellfire Tower](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/buildings/bld_tower.jpg)<br>Hellfire Tower | [Dreadclaw](https://github.com/narfman0/dow4-thousand-sons/blob/main/docs/buildings/bld_dreadclaw.jpg)<br>Dreadclaw |
<!-- /shots -->

## State on 2026-12-28

- **Models:** 36 of 36 photographed in the last tour.
- **Skirmish AI:** check match **won** (this faction on VeryHard with two stock allies against three VeryEasy opponents, one map).
- **Resource:** **Cabal Power**: Gathered by study: it grows with time and with the places of research.
- **Magnus** is a 3D-print sculpt: "Offering to the Emperor for 1000th follower milestone (28mm)" by **SebTheis**
  ([Thingiverse 3102374](https://www.thingiverse.com/thing:3102374)), licensed
  [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/). Changed by this project: parts put together and the base left out,
  reduced for the game, coloured, given a skeleton and animations. The changed model (`models/magnus.tyrm`), his cards and his picture here
  are under the same licence: share them with credit, not for money, under the same terms. SebTheis does not endorse this mod.
- **Buildings** are the Chaos Space Marines' in this legion's colours.

Not tested: the HUD colour, voices by ear, animations judged in motion, other maps, matches between two Chaos factions.
