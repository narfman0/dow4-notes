<!-- Copy of ~/workspace/dow4-world-eaters/README.md. Edit the source, then run tools/sync.py. -->

# World Eaters for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **World Eaters** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI won its check match; nobody has played it by hand yet.

<!-- base -->
[World Eaters: units and buildings in the game](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Lord of Khorne | `unit_spm_termcptuniq_default` | Axe and fury at the head of the warband. |
| Daemon Prince of Khorne | `unit_spm_chflibruniq_default` | Raised by slaughter. |
| Blood Apostle | `unit_spm_chaplainuniq_default` | Preaches the red creed. |
| Skull Hunter | `unit_spm_phoboscptuniq_default` | Takes the heads that matter. |

### Angron: bought during the match

The Red Angel, Daemon Primarch of Khorne (Primarch rules, `unit_spm_primarch_lion`).

He is not on the lobby's commander list. Pick one of the commanders above; in the match your headquarters, the Desecrated Stronghold,
sells Angron too, so you can have both on the field, one of each. His button is there from the start but stays grey until you own an
**upgraded Daemon Pit**; its text says so. He costs 1200 requisition and 150 power, takes 45 seconds, and while he lives he takes 20
population and 90 requisition a minute. If he falls, you can buy him again for the same price (is the headquarters still selected, select
something else first, or his button may stay grey). Computer players save for him and buy him too, from Medium up; Easy and Very Easy
do not get him.

This is so since 0.6.0. In 0.5.0 he cost 700 requisition and 60 power, could be bought from the start, and computer players did not
get him.

## Units

| World Eaters | Space Marines unit it is a twin of |
|---|---|
| Jakhals | `unit_spm_infiltrat*` |
| World Eaters Legionaries | `unit_spm_intercessor*` |
| Burners | `unit_spm_infernus*` |
| Khorne Berzerkers | `unit_spm_asintercessor*` |
| Raptors | `unit_spm_asintjumppack*` |
| Possessed | `unit_spm_bladeguard*` |
| Autocannon Havocs | `unit_spm_eliminator*` |
| Havocs | `unit_spm_eradic*` |
| Red Butchers | `unit_spm_terminator*` |
| Bloodcrushers | `unit_spm_outrider*` |
| Khorne Dreadnought | `unit_spm_dreadnoughtrdm*` |
| Blood Slaughterer | `unit_spm_invictor*` |
| Chaos Predator | `unit_spm_gladiator_reaper*` |
| Chaos Vindicator | `unit_spm_gladiator_valiant*` |
| Chaos Land Raider (carries two squads) | `unit_spm_repulsorexec*` |
| Chaos Rhino (carries two squads) | extra unit, on sale in the first vehicle building |
| Angron | `unit_spm_primarch*` |
| Lord of Khorne | `unit_spm_termcptuniq*` |
| Daemon Prince of Khorne | `unit_spm_chflibruniq*` |
| Blood Apostle | `unit_spm_chaplainuniq*` |
| Skull Hunter | `unit_spm_phoboscptuniq*` |

**Not in 0.6.0:** Burners are on sale, in the Chaos Temple beside the World Eaters Legionaries: 320 requisition, no power, 15 seconds. They burn whole squads from close by and have nothing to buy; commanders can join them. Up to 0.6.0 no building made
them. Computer players do not buy them yet. It needs a shared plugin newer than 0.6.0.

## Transports

Not in 0.6.0. The Chaos Land Raider carries two squads, commanders on foot included. Select infantry and right-click on the transport to board; its button
"Unload" lets everybody out. A squad inside keeps its card in the unit bar, grey, and nobody shoots from inside. When the transport is destroyed,
its passengers are thrown out with 40 % less health. Vehicles, walkers, Bloodcrushers, the Daemon Prince and Angron stay outside. The computer player
does not load its transports.

New beside it: the **Chaos Rhino**, 280 requisition, 20 power, 20 seconds, from the first vehicle building, without its upgrade. It carries two squads, is faster than the
tanks and lightly armoured, and has only a combi-bolter against infantry. The computer player does not buy it. It needs a shared plugin newer than 0.6.0.

## Abilities

*New in 0.6.0; it needs the shared plugin 0.6.0, so update both together. Tested in matches on 2026-12-30.* Khorne hates sorcery, hiding and running away, so
the abilities that did just that are gone. The new ones are built from abilities of the stock game (all factions) with own numbers, names and texts;
their effects and sounds are stock. **New** ones are in bold.

| Who | Ability |
|---|---|
| Jakhals | **Howling Rush**: 40 % faster and +15 % damage for 8 s. They are no longer invisible from a distance; equipment: Praise the Blood God (more Blood Tithe) or Blood Stimms (lost members come back) |
| World Eaters Legionaries | Frag Grenades; **Blood Price**: +30 % damage and more armour penetration for 8 s, but 15 % more damage taken |
| Burners (not in 0.6.0) | Frag Grenades; **Blood Price** |
| Khorne Berzerkers | **Blood Rage**: +25 % damage and 25 % faster for 8 s |
| Raptors | Jump Pack Assault |
| Possessed | **Warp-Knit Flesh** (always on): badly hurt, the squad heals |
| Autocannon Havocs | **Suppressing Fire**: enemies within 45 m are slower and deal less damage for 8 s. They are no longer invisible from a distance |
| Havocs | **Braced Fire**: 35 % faster fire and more armour penetration for 10 s, but much slower on their feet |
| Red Butchers | **Blind Rage**: +50 % damage for 30 s; for the first 12 s they fight on their own and take no orders |
| Bloodcrushers | **Run Them Down** (always on): +50 % damage to retreating enemies |
| Khorne Dreadnought | Frag Launcher or Plasma Cannon: Overcharge; **Fire Frenzy**: 50 % faster attacks for 8 s, but 20 % more damage taken |
| Blood Slaughterer | **Claw Rush**: a charge of up to 35 m that knocks enemies down |
| Chaos Predator, Chaos Vindicator | **Smoke Launchers**: 35 % less damage taken for 8 s |
| Chaos Land Raider | Frag Launcher, Plasma Destroyer Overcharge |
| Angron | Daemonic Roar, Daemonic Charge; **Red Angel's Rage** (always on): World Eaters near him deal 20 % more damage |
| Lord of Khorne | Call to Slaughter; equipment: **Headlong Charge**, Stench of Slaughter |
| Daemon Prince of Khorne | **Claim the Skull**: kills one of a squad and heals him; equipment: **Reaping Blow**, **Descent of Wrath** (dives onto the enemy), **Boiling Blood** (enemies take more damage), Endless Slaughter |
| Blood Apostle | The Red Creed (always on); equipment: Dark Zeal (a charge), Dark Sermon, Litany of Endurance |
| Skull Hunter | Killing Shot, Shroud of Shadow; equipment: Skull Mine |

Upgrades, research, stratagems and abilities have pictures of the pack's own; none of the Space Marines' is left.

The Red Butchers and the Dreadnought carry the weapon you buy for them.

## Buildings

| World Eaters | Space Marines building it is a twin of |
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

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4WorldEaters-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. It holds the shared plugin and this pack (`BepInEx/plugins/DoW4Factions/packs/wea/`). The zips of
   several factions go over each other; unpack the one with the highest version last, because each brings its own plugin.
3. Pick **World Eaters** in the skirmish lobby's faction list.

The download brings the faction's models, unit pictures and voices. They are converted from Ultimate Apocalypse, the mods it
carries and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## Optional: another Angron

[The optional Angron in the game](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/angron-optional.jpg)

`DoW4WorldEaters-Angron-optional.zip` on the Releases page gives Angron a second model, with axe, sword and animations of its own. Only his
look changes, not his rules; his unit card still shows the other model.

- **Install:** first the World Eaters zip (0.4.0 or newer), then unpack this one into the game folder as well.
- **Remove:** delete `angron.tyrm` and `angron.json` from `BepInEx/plugins/DoW4Factions/packs/wea/models/override/`. The faction's own Angron
  comes back.
- **Credit:** the sculpt is a 3D-print kit, "Angron (Forge)", whose maker we do not know. It is not ours and not under the MIT licence.
  Colours, skeleton and animations are by this project. If it is yours and you want it credited or taken out, open an
  [issue](https://github.com/narfman0/dow4-factions/issues) and it will be done.

## Better models, if you own Space Marine 2 or Battlesector

`python better_models.py` makes better models from your own copy of:

| Your game | Units |
|---|---|
| Warhammer 40,000: Space Marine 2 | 6: Jakhals, World Eaters Legionaries, Khorne Berzerkers, Raptors, Havocs, Khorne Dreadnought |
| Warhammer 40,000: Battlesector with its Daemons of Khorne DLC | 2: Daemon Prince of Khorne, Bloodcrushers |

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
[World Eaters fighting Orks in a test run](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| [Angron](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/angron.jpg)<br>Angron | [Lord of Khorne](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/lord.jpg)<br>Lord of Khorne | [Daemon Prince of Khorne](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/prince.jpg)<br>Daemon Prince of Khorne |
| [Blood Apostle](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/apostle.jpg)<br>Blood Apostle | [Skull Hunter](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/executioner.jpg)<br>Skull Hunter | [Jakhals](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/jakhal.jpg)<br>Jakhals |
| [World Eaters Legionaries](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/legionary.jpg)<br>World Eaters Legionaries | [Burners](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/burner.jpg)<br>Burners | [Khorne Berzerkers](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/berzerker.jpg)<br>Khorne Berzerkers |
| [Berzerker champion](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/berzerker_champion.jpg)<br>Berzerker champion | [Raptors](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/raptor.jpg)<br>Raptors | [Raptor champion](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/raptor_champion.jpg)<br>Raptor champion |
| [Possessed](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/possessed.jpg)<br>Possessed | [Havocs](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/havoc.jpg)<br>Havocs | [Autocannon Havocs](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/autocannon.jpg)<br>Autocannon Havocs |
| [Bloodcrushers](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/juggernaut.jpg)<br>Bloodcrushers | [Blood Slaughterer](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/slaughterer.jpg)<br>Blood Slaughterer | [Red Butchers](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/terminator.jpg)<br>Red Butchers |
| [Khorne Dreadnought](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/dreadnought.jpg)<br>Khorne Dreadnought | [Chaos Predator](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/predator.jpg)<br>Chaos Predator | [Chaos Vindicator](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/vindicator.jpg)<br>Chaos Vindicator |
| [Chaos Land Raider](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/units/land_raider.jpg)<br>Chaos Land Raider |  |  |

### Building pictures

| | | |
|---|---|---|
| [Desecrated Stronghold](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/buildings/bld_hq.jpg)<br>Desecrated Stronghold | [Chaos Temple](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/buildings/bld_temple.jpg)<br>Chaos Temple | [Machine Pit](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/buildings/bld_machine_pit.jpg)<br>Machine Pit |
| [Daemon Pit](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/buildings/bld_daemon_pit.jpg)<br>Daemon Pit | [Sacrificial Circle](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/buildings/bld_circle.jpg)<br>Sacrificial Circle | [Warp Gate](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/buildings/bld_warpgate.jpg)<br>Warp Gate |
| [Listening Post](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/buildings/bld_listening_post.jpg)<br>Listening Post | [Listening Post (upgraded)](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/buildings/bld_listening_post_2.jpg)<br>Listening Post (upgraded) | [Listening Post (fully upgraded)](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/buildings/bld_listening_post_3.jpg)<br>Listening Post (fully upgraded) |
| [Plasma Generator](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/buildings/bld_generator.jpg)<br>Plasma Generator | [Power Node](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/buildings/bld_power_node.jpg)<br>Power Node | [Heavy Bolter Turret](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/buildings/bld_turret.jpg)<br>Heavy Bolter Turret |
| [Missile Turret](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/buildings/bld_turret_missile.jpg)<br>Missile Turret | [Hellfire Tower](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/buildings/bld_tower.jpg)<br>Hellfire Tower | [Dreadclaw](https://github.com/narfman0/dow4-world-eaters/blob/main/docs/buildings/bld_dreadclaw.jpg)<br>Dreadclaw |
<!-- /shots -->

## State on 2026-12-28

- **Models:** 37 of 37 photographed in the last tour.
- **Skirmish AI:** check match **won** (this faction on VeryHard with two stock allies against three VeryEasy opponents, one map).
- **Resource:** **Blood Tithe**: Khorne cares not from whence the blood flows: every death counts, their own as well.
- **Buildings** are the Chaos Space Marines' in this legion's colours.

Not tested: playing it by hand, the HUD colour, voices by ear, animations judged in motion, stratagem and ability names on screen, other maps, matches between two Chaos factions.
