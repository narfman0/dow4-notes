<!-- Copy of ~/workspace/dow4-emperors-children/README.md. Edit the source, then run tools/sync.py. -->

# Emperor's Children for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Emperor's Children** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Skirmish; online play is experimental, read [the warnings](https://github.com/narfman0/dow4-factions#multiplayer-experimental-read-this-first) first.

**Status:** experimental. It loads, shows its own models, and its AI won its check match.

<!-- base -->
[Emperor's Children: units and buildings in the game](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Lord Exultant | `unit_spm_termcptuniq_default` | Seeks the perfect duel. |
| Sorcerer of Slaanesh | `unit_spm_chflibruniq_default` | Whispers and warpfire. |
| Herald of Slaanesh | `unit_spm_chaplainuniq_default` | Leads the dance. |
| Lord Kakophonist | `unit_spm_phoboscptuniq_default` | Conducts the wall of sound. |

### Fulgrim: bought during the match

The Phoenician, Daemon Primarch of Slaanesh (Primarch rules, `unit_spm_primarch_lion`).

He is not on the lobby's commander list. Pick one of the commanders above; in the match your headquarters, the Desecrated Stronghold,
sells Fulgrim too, so you can have both on the field, one of each. His button is there from the start but stays grey until you own an
**upgraded Daemon Pit**; its text says so. He costs 1200 requisition and 150 power, takes 45 seconds, and while he lives he takes 20
population and 90 requisition a minute. If he falls, you can buy him again for the same price (is the headquarters still selected, select
something else first, or his button may stay grey). Computer players save for him and buy him too, from Medium up; Easy and Very Easy
do not get him.

This is so since 0.6.0. In 0.5.0 he cost 700 requisition and 60 power, could be bought from the start, and computer players did not
get him.

### The Mirrored Theatre and The Final Encore

New in 0.8.0. The Final Encore is the Emperor's Children's avatar: a masked dancer with two claws, two swords and a fan of broken mirrors on his back,
12 m high, the biggest thing on the field. No building sells him. You pay for him in squads:

1. Own an **upgraded Daemon Pit** and build the **Mirrored Theatre**: 800 requisition, 120 power, 60 seconds. Everybody sees it, from the first moment, and gets a message.
2. Select infantry and right-click on the theatre. The squads go in and are gone for good; each fills it by its price, less for men already lost. It is full at 1500, and its mirrors light up one
   after the other. Commanders, Fulgrim, vehicles and Fiends of Slaanesh stay outside.
3. The bell tolls for 30 seconds, then he comes and the theatre is used up. If it is destroyed before that, everything you gave is lost.

One theatre at a time, and none while he lives. He takes 40 population, and 150 requisition and 6 power a minute. His blows hit whole groups and hurt buildings even more; **Cutting Reflections** (always on)
hurts enemies close to him and takes 2 of their armour, and **Deafening Finale** makes enemies within 40 m 30 % slower and 20 % weaker for 10 seconds. He is slow, cannot retreat or be revived, and where he
falls the ground is spoiled for 30 seconds, for your troops too. His rules and numbers are those of the Death Guard's avatar. Computer players build the theatre and use him on Hard and Very Hard.

Both models were generated with Tripo from our own description, then taken apart, rigged and animated by this project; the sounds are this project's own.
His claws, cloth and gold and the theatre's curtains, stage and gold follow the army's colours in the Army Painter.

## Units

| Emperor's Children | Space Marines unit it is a twin of |
|---|---|
| Cultists | `unit_spm_infiltrat*` |
| Emperor's Children Legionaries | `unit_spm_intercessor*` |
| Tormentors | `unit_spm_infernus*` |
| Flawless Blades | `unit_spm_asintercessor*` |
| Flawless Blades (Jump Packs): the same squad after the upgrade | `unit_spm_asintjumppack*` |
| Daemonettes | `unit_spm_bladeguard*` |
| Noise Marines | `unit_spm_eliminator*` |
| Blastmasters | `unit_spm_eradic*` |
| Chaos Terminators | `unit_spm_terminator*` |
| Fiends of Slaanesh | `unit_spm_outrider*` |
| Sonic Dreadnought | `unit_spm_dreadnoughtrdm*` |
| Seducer | `unit_spm_invictor*` |
| Chaos Predator | `unit_spm_gladiator_reaper*` |
| Chaos Vindicator | `unit_spm_gladiator_valiant*` |
| Chaos Land Raider (carries two squads) | `unit_spm_repulsorexec*` |
| Chaos Rhino (carries two squads) | extra unit, on sale in the first vehicle building |
| Fulgrim | `unit_spm_primarch*` |
| Lord Exultant | `unit_spm_termcptuniq*` |
| Sorcerer of Slaanesh | `unit_spm_chflibruniq*` |
| Herald of Slaanesh | `unit_spm_chaplainuniq*` |
| Lord Kakophonist | `unit_spm_phoboscptuniq*` |

**New in 0.7.0:** Tormentors are on sale, in the Chaos Temple beside the Emperor's Children Legionaries: 320 requisition, no power, 15 seconds. They burn whole squads from close by and have nothing to buy; commanders can join them. Up to 0.6.0 no building made
them. Computer players buy them too.

## Transports

*New in 0.7.0.* The Chaos Land Raider carries two squads, commanders on foot included. Select infantry and right-click on the transport to board; its button
"Unload" lets everybody out. A squad inside keeps its card in the unit bar, grey, and nobody shoots from inside. When the transport is destroyed,
its passengers are thrown out with 40 % less health. Vehicles, walkers, Fiends of Slaanesh and Fulgrim stay outside. Since 0.9.0 computer
players from Medium up use them too: they load fresh squads at the base, drive to the front and let them out about 40 m before the enemy.

New beside it: the **Chaos Rhino**, 280 requisition, 20 power, 20 seconds, from the first vehicle building, without its upgrade. It carries two squads, is faster than the
tanks and lightly armoured, and has only a combi-bolter against infantry. Computer players buy it since 0.9.0.

## Abilities

*New in 0.6.0. Tested in matches on 2026-12-30.* Two things make this legion: perfect blades and
unbearable noise. Each ability was seen working, and computer players use them. The new abilities are built from abilities of the stock game (all factions) with own numbers, names and texts; their sounds and most of their effects are stock. Since 0.8.0 a unit glows while one of them runs, the faction's shots and hits have colours of their own, and damaged vehicles and buildings smoke and burn (`OwnEffects = false` in the plugin's config turns this off). **New** ones are in bold.

| Who | Ability |
|---|---|
| Cultists | Shroud of Shadow (unseen from a distance); equipment: Praise the Dark Prince (more Excess) or Combat Elixirs (lost members come back) |
| Emperor's Children Legionaries | Frag Grenades; **Rapture**: +30 % damage and more armour penetration for 8 s, but 15 % more damage taken |
| Tormentors (new in 0.7.0) | Frag Grenades; **Rapture** |
| Flawless Blades | **Perfect Stroke**: +25 % damage and far more armour penetration for 8 s |
| Flawless Blades with jump packs | Jump Pack Assault, and **Perfect Stroke** stays |
| Daemonettes | **Quicksilver** (always on): 20 % less melee damage taken |
| Noise Marines | **Wall of Noise**: enemies within 45 m are 25 % slower and deal 20 % less damage for 8 s. They are no longer hidden from a distance |
| Blastmasters | **Shattering Chord**: enemies within 45 m lose armour and take 15 % more damage for 8 s |
| Chaos Terminators | **Warp Step**: gone, and there again within 45 m |
| Fiends of Slaanesh | **Stupefying Musk** (always on): enemies within 15 m are 20 % slower and deal 15 % less damage |
| Sonic Dreadnought | Frag Launcher or Blastmaster: Overcharge; **Fire Frenzy**: 50 % faster attacks for 8 s, but 20 % more damage taken |
| Seducer | **Fatal Embrace**: kills one member of a squad and heals itself |
| Chaos Predator, Chaos Vindicator | **Smoke Launchers**: 35 % less damage taken for 8 s |
| Chaos Land Raider | Frag Launcher, Plasma Destroyer Overcharge |
| Fulgrim | Daemonic Roar: everybody within 30 m deals 75 % more damage and takes 80 % less for 15 s; Daemonic Charge; **Phoenician's Perfection** (always on): Emperor's Children near him deal 10 % more damage and are 15 % faster |
| The Final Encore (new in 0.8.0) | **Cutting Reflections** (always on); **Deafening Finale**: enemies within 40 m are 30 % slower and deal 20 % less damage for 10 s |
| Lord Exultant | Call to Slaughter; equipment: **Perfect Duel** (one mighty blow that throws back whoever stands around), Maddening Allure, Fire Overwatch |
| Sorcerer of Slaanesh | Doombolt; equipment: Warp Lightning, Chains of Torment, Warp Shield, Warptime |
| Herald of Slaanesh | Dance of Excess (always on); equipment: Headlong Dance, Quickening Rhythm, Dazzling Steps |
| Lord Kakophonist | Killing Note; equipment: **Rising Cacophony** (the army near him attacks 25 % faster for 10 s), Resonance Mine. He is no longer hidden |

Upgrades, research, stratagems and abilities have pictures of the pack's own; none of the Space Marines' is left.

[Wargear of Kakophonist, Herald and Dreadnought; research; Lord Exultant, Legionaries, Noise Marines](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/panels.jpg)

The Sonic Dreadnought has a sonic blaster and, bought, a blastmaster. The Noise Marines, the Terminators, the Lord Exultant and the Lord Kakophonist carry the weapon you buy for them, too.

## Buildings

| Emperor's Children | Space Marines building it is a twin of |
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
| Mirrored Theatre (new in 0.8.0) | extra building, on the rules of `bdg_spm_production3_s1` |

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4EmperorsChildren-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. Nothing else is needed: from 0.8.0 on the zip adds one folder, `BepInEx/plugins/DoW4EmperorsChildren/`, with the faction and
   its own copy of the shared plugin. With several factions the newest copy runs for all of them, so the order of unpacking does not
   matter.
3. Pick **Emperor's Children** in the skirmish lobby's faction list.

**Update:** unpack the new zip over the old one. Up to 0.7.0 all factions lay together in `BepInEx/plugins/DoW4Factions/`. They may stay
there: of a faction that is there twice the newer one is used. Of zips up to 0.7.0 unpack the one with the highest version last.

**Uninstall:** delete `BepInEx/plugins/DoW4EmperorsChildren/`, and `BepInEx/plugins/DoW4Factions/packs/emc/` if it is there.

The download brings the faction's models, unit pictures and voices. The Final Encore and the Mirrored Theatre were generated with Tripo from our own description. All others are converted from Ultimate Apocalypse, the mods it
carries and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## Better models, if you own Space Marine 2

`python better_models.py` makes better models from your own copy of:

| Your game | Units |
|---|---|
| Warhammer 40,000: Space Marine 2 | 3: Cultists, Emperor's Children Legionaries, Sonic Dreadnought |

They stay on your machine and are never part of a download.

## What is in this repository

Data tables (identifiers, donor links, names and numbers, `pack/*.json`) and one script, MIT licence. Models, pictures and audio are in
the release zips only and are not under that licence (the screenshots in `docs/` are captures of the running game).
`mapping.json` and `voices.json` describe which model and voice set go with which unit; the DoW4 Factions tools build the files
([dow4-factions, Art](https://github.com/narfman0/dow4-factions#art)).

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.

## Screenshots

<!-- shots -->
[Emperor's Children fighting Orks in a test run](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| [Fulgrim](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/fulgrim.jpg)<br>Fulgrim | [Lord Exultant](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/lord.jpg)<br>Lord Exultant | [Sorcerer of Slaanesh](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/sorcerer.jpg)<br>Sorcerer of Slaanesh |
| [Herald of Slaanesh](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/herald.jpg)<br>Herald of Slaanesh | [Lord Kakophonist](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/kakophonist.jpg)<br>Lord Kakophonist | [Cultists](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/cultist.jpg)<br>Cultists |
| [Emperor's Children Legionaries](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/legionary.jpg)<br>Emperor's Children Legionaries | [Tormentors](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/flamer.jpg)<br>Tormentors | [Flawless Blades](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/flawless_blade.jpg)<br>Flawless Blades |
| [Chaos Terminators](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/terminator.jpg)<br>Chaos Terminators | [Noise Marines](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/noise_marine.jpg)<br>Noise Marines | [Blastmasters](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/blastmaster.jpg)<br>Blastmasters |
| [Squad champion](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/noise_champion.jpg)<br>Squad champion | [Flawless Blades (Jump Packs)](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/flawless_blade_jump.jpg)<br>Flawless Blades (Jump Packs) | [Daemonettes](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/daemonette.jpg)<br>Daemonettes |
| [Fiends of Slaanesh](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/fiend.jpg)<br>Fiends of Slaanesh | [Seducer](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/seducer.jpg)<br>Seducer | [Sonic Dreadnought](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/dreadnought.jpg)<br>Sonic Dreadnought |
| [Chaos Predator](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/predator.jpg)<br>Chaos Predator | [Chaos Vindicator](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/vindicator.jpg)<br>Chaos Vindicator | [Chaos Land Raider](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/units/land_raider.jpg)<br>Chaos Land Raider |

### Building pictures

| | | |
|---|---|---|
| [Desecrated Stronghold](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/buildings/bld_hq.jpg)<br>Desecrated Stronghold | [Chaos Temple](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/buildings/bld_temple.jpg)<br>Chaos Temple | [Machine Pit](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/buildings/bld_machine_pit.jpg)<br>Machine Pit |
| [Daemon Pit](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/buildings/bld_daemon_pit.jpg)<br>Daemon Pit | [Sacrificial Circle](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/buildings/bld_circle.jpg)<br>Sacrificial Circle | [Warp Gate](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/buildings/bld_warpgate.jpg)<br>Warp Gate |
| [Listening Post](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/buildings/bld_listening_post.jpg)<br>Listening Post | [Listening Post (upgraded)](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/buildings/bld_listening_post_2.jpg)<br>Listening Post (upgraded) | [Listening Post (fully upgraded)](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/buildings/bld_listening_post_3.jpg)<br>Listening Post (fully upgraded) |
| [Plasma Generator](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/buildings/bld_generator.jpg)<br>Plasma Generator | [Power Node](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/buildings/bld_power_node.jpg)<br>Power Node | [Heavy Bolter Turret](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/buildings/bld_turret.jpg)<br>Heavy Bolter Turret |
| [Missile Turret](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/buildings/bld_turret_missile.jpg)<br>Missile Turret | [Hellfire Tower](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/buildings/bld_tower.jpg)<br>Hellfire Tower | [Dreadclaw](https://github.com/narfman0/dow4-emperors-children/blob/main/docs/buildings/bld_dreadclaw.jpg)<br>Dreadclaw |
<!-- /shots -->

## State on 2026-12-28

- **Models:** 37 of 37 photographed in the last tour.
- **Skirmish AI:** check match **won** (this faction on VeryHard with two stock allies against three VeryEasy opponents, one map).
- **Resource:** **Excess**: Every sensation feeds it: each kill, and each place taken most of all.
- **Fulgrim** is a 3D-print sculpt: "Snakey prince full of grim" by **terxpl** ([Cults3D](https://cults3d.com/en/3d-model/game/snakey-prince-full-of-grim)). Changed by this project: reduced for the game, coloured, given a skeleton and
  animations. The sculpt stays terxpl's and is not under this repository's licence: ask the maker before using it for anything else.
  In the Army Painter he keeps his own colours in every scheme.
- **Buildings** are the Chaos Space Marines' in this legion's colours.

Not tested: voices by ear, animations judged in motion, other maps, matches between two Chaos factions.
