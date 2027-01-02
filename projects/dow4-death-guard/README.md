<!-- Copy of ~/workspace/dow4-death-guard/README.md. Edit the source, then run tools/sync.py. -->

# Death Guard for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Death Guard** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI won its check match.

<!-- base -->
[Death Guard: units and buildings in the game](https://github.com/narfman0/dow4-death-guard/blob/main/docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Lord of Contagion | `unit_spm_termcptuniq_default` | Reaps with the great scythe. |
| Malignant Plaguecaster | `unit_spm_chflibruniq_default` | Breathes plague. |
| Herald of Nurgle | `unit_spm_chaplainuniq_default` | Counts the poxes aloud. |
| Plague Champion | `unit_spm_phoboscptuniq_default` | Walks where nothing lives. |

### Mortarion: bought during the match

The Death Lord, Daemon Primarch of Nurgle (Primarch rules, `unit_spm_primarch_lion`).

He is not on the lobby's commander list. Pick one of the commanders above; in the match your headquarters, the Desecrated Stronghold,
sells Mortarion too, so you can have both on the field, one of each. His button is there from the start but stays grey until you own an
**upgraded Daemon Pit**; its text says so. He costs 1200 requisition and 150 power, takes 45 seconds, and while he lives he takes 20
population and 90 requisition a minute. If he falls, you can buy him again for the same price (is the headquarters still selected, select
something else first, or his button may stay grey). Computer players save for him and buy him too, from Medium up; Easy and Very Easy
do not get him.

This is so since 0.6.0. In 0.5.0 he cost 700 requisition and 60 power, could be bought from the start, and computer players did not
get him.

### The Rotting Belfry and The Last Toll

New in 0.8.0. The Last Toll is the Death Guard's avatar: a bloated giant under moss and fungus, a cracked bronze bell hung in his open belly and a second one on a chain in his fist,
12 m high, the biggest thing on the field. Green plague fog rolls around his feet and out of his belly at all times; it is a picture only and hurts nobody. No building sells him. You pay for him in squads:

1. Own an **upgraded Daemon Pit** and build the **Rotting Belfry**: 800 requisition, 120 power, 60 seconds. Everybody sees it, from the first moment, and gets a message.
2. Select infantry and right-click on the belfry. The squads go in and are gone for good; each fills it by its price, less for men already lost. It is full at 1500.
   Commanders, Mortarion, vehicles and Blight Drones stay outside.
   The slime in its vat rises with every squad, and one pipe after another begins to run.
3. The bell tolls for 30 seconds, then he comes and the belfry is used up. If it is destroyed before that, everything you gave is lost.

One belfry at a time, and none while he lives. He takes 40 population, and 150 requisition and 6 power a minute. His blows hit whole groups and hurt buildings even more; **Creeping Rot** (always on) and
**Death Knell** (enemies within 40 m are 30 % slower and deal 20 % less damage for 10 seconds). He is slow, cannot retreat or be revived, and where he falls the ground is
blighted for 30 seconds, for your troops too. He beats a mixed army of his price; anti-tank troops of his price are about even with him. Computer players build the
belfry and use him on Hard and Very Hard.

[The Rotting Belfry and The Last Toll in a match](https://github.com/narfman0/dow4-death-guard/blob/main/docs/last-toll.jpg)

Both were generated with Tripo from our own descriptions, then taken apart, rigged and animated by this project; the sounds are this project's own.
His skin, shoulder pads and straps and the belfry's bells, rim, collars and banners follow the army's colours in the Army Painter.

## Units

| Death Guard | Space Marines unit it is a twin of |
|---|---|
| Poxwalkers | `unit_spm_infiltrat*` |
| Plague Marines | `unit_spm_intercessor*` |
| Plague Spewers | `unit_spm_infernus*` |
| Plague Cleavers | `unit_spm_asintercessor*` |
| Plague Cleavers (Jump Packs): the same squad after the upgrade | `unit_spm_asintjumppack*` |
| Plaguebearers | `unit_spm_bladeguard*` |
| Blight Launchers | `unit_spm_eliminator*` |
| Melta Plague Marines | `unit_spm_eradic*` |
| Blightlord Terminators | `unit_spm_terminator*` |
| Blight Drones | `unit_spm_outrider*` |
| Plague Dreadnought | `unit_spm_dreadnoughtrdm*` |
| Plague Hulk | `unit_spm_invictor*` |
| Chaos Predator | `unit_spm_gladiator_reaper*` |
| Chaos Vindicator | `unit_spm_gladiator_valiant*` |
| Chaos Land Raider (carries two squads) | `unit_spm_repulsorexec*` |
| Chaos Rhino (carries two squads) | extra unit, on sale in the first vehicle building |
| The Last Toll (new in 0.8.0) | extra unit, comes out of the Rotting Belfry |
| Mortarion | `unit_spm_primarch*` |
| Lord of Contagion | `unit_spm_termcptuniq*` |
| Malignant Plaguecaster | `unit_spm_chflibruniq*` |
| Herald of Nurgle | `unit_spm_chaplainuniq*` |
| Plague Champion | `unit_spm_phoboscptuniq*` |

**New in 0.7.0:** Plague Spewers are on sale, in the Chaos Temple beside the Plague Marines: 370 requisition, no power, 15 seconds. They burn whole squads from close by and have nothing to buy; commanders can join them. Up to 0.6.0 no building made
them. Computer players buy them too.

## Transports

*New in 0.7.0.* The Chaos Land Raider carries two squads, commanders on foot included. Select infantry and right-click on the transport to board; its button
"Unload" lets everybody out. A squad inside keeps its card in the unit bar, grey, and nobody shoots from inside. When the transport is destroyed,
its passengers are thrown out with 40 % less health. Vehicles, walkers, Blight Drones and Mortarion stay outside. Since 0.9.0 computer
players from Medium up use them too: they load fresh squads at the base, drive to the front and let them out about 40 m before the enemy.

New beside it: the **Chaos Rhino**, 280 requisition, 20 power, 20 seconds, from the first vehicle building, without its upgrade. It carries two squads, is faster than the
tanks and lightly armoured, and has only a combi-bolter against infantry. Computer players buy it since 0.9.0.

## Abilities

[Mortarion, the four commanders' wargear, six units with their abilities, three buildings with their research](https://github.com/narfman0/dow4-death-guard/blob/main/docs/panels.jpg)

The Terminators, the Dreadnought, the Lord of Contagion and the Plague Marines carry the weapon you buy for them.

*New in 0.6.0. Tested in matches on 2026-12-30.* The Death Guard walk slowly through enemy fire, and
whatever comes near them rots. The new abilities are built from abilities of the stock game (all factions) with own numbers, names and texts; their sounds and most of their effects are stock. Since 0.8.0 a unit glows while one of them runs, the faction's shots and hits have colours of their own, and damaged vehicles and buildings smoke and burn (`OwnEffects = false` in the plugin's config turns this off). **New** ones are in bold.

| Who | Ability |
|---|---|
| Poxwalkers | They now **walk up and fight by hand** and no longer shoot; Shroud of Flies (unseen from a distance); equipment: Spreading Sickness (more Contagion) or The Dead Rise (lost members come back) |
| Plague Marines | Blight Grenades; **Unfeeling March**: 30 % less damage taken for 10 s, but 30 % slower |
| Plague Spewers (new in 0.7.0) | Blight Grenades; **Unfeeling March** |
| Plague Cleavers | **Filth-Caked Blades**: +25 % damage and more armour penetration for 8 s |
| Plague Cleavers with jump packs | Jump Pack Assault, and **Filth-Caked Blades** stays |
| Plaguebearers, Blight Drones | **Creeping Rot** (always on): enemies near them keep losing health and armour |
| Blight Launchers | Shroud of Flies; **Blight Shell**: one heavy shell at up to 50 m |
| Melta Plague Marines | **Unfeeling March** |
| Blightlord Terminators | **Warp Step**: gone, and there again within 45 m |
| Plague Dreadnought | Frag Launcher or Plasma Cannon: Overcharge; **Fire Frenzy**: 50 % faster attacks for 8 s, but 20 % more damage taken |
| Plague Hulk | Frag Launcher; **Corroding Fog**: enemies within 50 m lose armour and take 15 % more damage for 8 s |
| Chaos Predator, Chaos Vindicator | **Smoke Launchers**: 35 % less damage taken for 8 s |
| Chaos Land Raider | Frag Launcher, Plasma Destroyer Overcharge |
| Mortarion | Daemonic Roar (+75 % damage, 80 % less damage taken near him for 15 s), Daemonic Charge; **Death Lord's Endurance** (always on): Death Guard near him take 20 % less damage |
| The Last Toll (new in 0.8.0) | **Creeping Rot** (always on); **Death Knell**: enemies within 40 m are 30 % slower and deal 20 % less damage for 10 s |
| Lord of Contagion | Call to Slaughter; equipment: Choking Miasma, Warp Withdrawal, Fire Overwatch |
| Malignant Plaguecaster | Doombolt; equipment: Warp Lightning, Plague Wind, Warp Shield |
| Herald of Nurgle | Nurgle's Blessing (always on); equipment: **Raise the Dead** (calls a squad of Poxwalkers), Dark Sermon, Litany of Endurance |
| Plague Champion | Killing Shot, Shroud of Flies; equipment: Blight Charge |

Upgrades, research, stratagems and abilities have pictures of the pack's own; none of the Space Marines' is left.

## Buildings

| Death Guard | Space Marines building it is a twin of |
|---|---|
| Desecrated Stronghold | `bdg_spm_hq*` |
| Chaos Temple | `bdg_spm_production1*` |
| Machine Pit | `bdg_spm_production2*` |
| Daemon Pit | `bdg_spm_production3*` |
| Rotting Belfry (new in 0.8.0) | extra building, on the rules of `bdg_spm_production3_s1` |
| Sacrificial Circle | `bdg_spm_researchcenter*` |
| Warp Gate | `bdg_spm_redeployment*` |
| Dreadclaw | `bdg_spm_droppod*` |
| Listening Post | `bdg_spm_listeningpost*` |
| Plasma Generator | `bdg_spm_powergenerator*` |
| Power Node | `bdg_spm_powernode*` |
| Heavy Bolter Turret | `bdg_spm_turretsmall*` |
| Hellfire Tower | `bdg_spm_turretlarge*` |

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4DeathGuard-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. Nothing else is needed: from 0.8.0 on the zip adds one folder, `BepInEx/plugins/DoW4DeathGuard/`, with the faction and
   its own copy of the shared plugin. With several factions the newest copy runs for all of them, so the order of unpacking does not
   matter.
3. Pick **Death Guard** in the skirmish lobby's faction list.

**Update:** unpack the new zip over the old one. Up to 0.7.0 all factions lay together in `BepInEx/plugins/DoW4Factions/`. They may stay
there: of a faction that is there twice the newer one is used. Of zips up to 0.7.0 unpack the one with the highest version last.

**Uninstall:** delete `BepInEx/plugins/DoW4DeathGuard/`, and `BepInEx/plugins/DoW4Factions/packs/dgu/` if it is there.

The download brings the faction's models, unit pictures and voices. The Rotting Belfry and The Last Toll's body were generated with Tripo from our own descriptions. All others are converted from Ultimate Apocalypse, the mods it
carries and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## Better models, if you own Space Marine 2

`python better_models.py` makes better models from your own copy of:

| Your game | Units |
|---|---|
| Warhammer 40,000: Space Marine 2 | 1: Plague Dreadnought |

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
[Death Guard fighting Orks in a test run](https://github.com/narfman0/dow4-death-guard/blob/main/docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| [Mortarion](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/mortarion.jpg)<br>Mortarion | [Lord of Contagion](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/lord.jpg)<br>Lord of Contagion | [Malignant Plaguecaster](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/sorcerer.jpg)<br>Malignant Plaguecaster |
| [Herald of Nurgle](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/herald.jpg)<br>Herald of Nurgle | [Plague Champion](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/champion.jpg)<br>Plague Champion | [Poxwalkers](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/poxwalker.jpg)<br>Poxwalkers |
| [Plague Marines](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/plague_marine.jpg)<br>Plague Marines | [Plague Spewers](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/plague_flamer.jpg)<br>Plague Spewers | [Plague Cleavers](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/plague_cleaver.jpg)<br>Plague Cleavers |
| [Melta Plague Marines](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/plague_melta.jpg)<br>Melta Plague Marines | [Blight Launchers](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/blight_launcher.jpg)<br>Blight Launchers | [Plague champion](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/plague_champion.jpg)<br>Plague champion |
| [Plague Cleavers (Jump Packs)](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/plague_cleaver_jump.jpg)<br>Plague Cleavers (Jump Packs) | [Blightlord Terminators](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/terminator.jpg)<br>Blightlord Terminators | [Plaguebearers](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/plaguebearer.jpg)<br>Plaguebearers |
| [Blight Drones](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/drone.jpg)<br>Blight Drones | [Plague Hulk](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/plague_hulk.jpg)<br>Plague Hulk | [Plague Dreadnought](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/dreadnought.jpg)<br>Plague Dreadnought |
| [Chaos Predator](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/predator.jpg)<br>Chaos Predator | [Chaos Vindicator](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/vindicator.jpg)<br>Chaos Vindicator | [Chaos Land Raider](https://github.com/narfman0/dow4-death-guard/blob/main/docs/units/land_raider.jpg)<br>Chaos Land Raider |

### Building pictures

| | | |
|---|---|---|
| [Desecrated Stronghold](https://github.com/narfman0/dow4-death-guard/blob/main/docs/buildings/bld_hq.jpg)<br>Desecrated Stronghold | [Chaos Temple](https://github.com/narfman0/dow4-death-guard/blob/main/docs/buildings/bld_temple.jpg)<br>Chaos Temple | [Machine Pit](https://github.com/narfman0/dow4-death-guard/blob/main/docs/buildings/bld_machine_pit.jpg)<br>Machine Pit |
| [Daemon Pit](https://github.com/narfman0/dow4-death-guard/blob/main/docs/buildings/bld_daemon_pit.jpg)<br>Daemon Pit | [Sacrificial Circle](https://github.com/narfman0/dow4-death-guard/blob/main/docs/buildings/bld_circle.jpg)<br>Sacrificial Circle | [Warp Gate](https://github.com/narfman0/dow4-death-guard/blob/main/docs/buildings/bld_warpgate.jpg)<br>Warp Gate |
| [Listening Post](https://github.com/narfman0/dow4-death-guard/blob/main/docs/buildings/bld_listening_post.jpg)<br>Listening Post | [Listening Post (upgraded)](https://github.com/narfman0/dow4-death-guard/blob/main/docs/buildings/bld_listening_post_2.jpg)<br>Listening Post (upgraded) | [Listening Post (fully upgraded)](https://github.com/narfman0/dow4-death-guard/blob/main/docs/buildings/bld_listening_post_3.jpg)<br>Listening Post (fully upgraded) |
| [Plasma Generator](https://github.com/narfman0/dow4-death-guard/blob/main/docs/buildings/bld_generator.jpg)<br>Plasma Generator | [Power Node](https://github.com/narfman0/dow4-death-guard/blob/main/docs/buildings/bld_power_node.jpg)<br>Power Node | [Heavy Bolter Turret](https://github.com/narfman0/dow4-death-guard/blob/main/docs/buildings/bld_turret.jpg)<br>Heavy Bolter Turret |
| [Missile Turret](https://github.com/narfman0/dow4-death-guard/blob/main/docs/buildings/bld_turret_missile.jpg)<br>Missile Turret | [Hellfire Tower](https://github.com/narfman0/dow4-death-guard/blob/main/docs/buildings/bld_tower.jpg)<br>Hellfire Tower | [Dreadclaw](https://github.com/narfman0/dow4-death-guard/blob/main/docs/buildings/bld_dreadclaw.jpg)<br>Dreadclaw |
<!-- /shots -->

## State on 2026-12-28

- **Models:** 37 of 37 photographed in the last tour.
- **Skirmish AI:** check match **won** (this faction on VeryHard with two stock allies against three VeryEasy opponents, one map).
- **Resource:** **Contagion**: Spreads with every point held and with time.
- **Mortarion** is a 3D-print sculpt: "Smelly moth man" by **loveofthegame** ([Cults3D](https://cults3d.com/en/3d-model/game/smelly-moth-man)). Changed by this project: the rock and small extras left out, reduced for the game, coloured, given a skeleton and
  animations. The sculpt stays loveofthegame's and is not under this repository's licence: ask the maker before using it for anything else.
  In the Army Painter he keeps his own colours in every scheme.
- **Buildings** are the Chaos Space Marines' in this legion's colours.

Not tested: voices by ear, animations judged in motion, other maps, matches between two Chaos factions.
