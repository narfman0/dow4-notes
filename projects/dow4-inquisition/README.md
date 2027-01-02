<!-- Copy of ~/workspace/dow4-inquisition/README.md. Edit the source, then run tools/sync.py. -->

# Inquisition for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Inquisition** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches. Its models have normal, metal, glow and occlusion maps since 0.2.0. See [State on 2026-12-25](#state-on-2026-12-25).

<!-- base -->
[Inquisition: units and buildings in the game](https://github.com/narfman0/dow4-inquisition/blob/main/docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Grand Master | `unit_spm_termcptuniq_default` | Terminator-armoured lord of the Grey Knights. |
| Inquisitor Lord | `unit_spm_phoboscptuniq_default` | Daemonhunter with a retinue. |
| Grey Knight Librarian | `unit_spm_chflibruniq_default` | Battle psyker. |
| Brother-Captain | `unit_spm_chaplainuniq_default` | Leads the strike force from the front. |

## Units

| Inquisition | Space Marines unit it is a twin of |
|---|---|
| Inquisitorial Storm Troopers | `unit_spm_infiltrat*` |
| Grey Knight Squad | `unit_spm_intercessor*` |
| Incinerator Squad | `unit_spm_infernus*` |
| Death Cult Assassins | `unit_spm_asintercessor*` |
| Interceptor Squad | `unit_spm_asintjumppack*` |
| Purifier Squad | `unit_spm_bladeguard*` |
| Acolyte Marksmen | `unit_spm_eliminator*` |
| Purgation Squad | `unit_spm_eradic*` |
| Grey Knight Terminators | `unit_spm_terminator*` |
| Land Speeder Tempests | `unit_spm_outrider*` |
| Grey Knight Dreadnought | `unit_spm_dreadnoughtrdm*` |
| Dreadknight | `unit_spm_invictor*` |
| Razorback (carries one squad) | `unit_spm_gladiator_reaper*` |
| Predator | `unit_spm_gladiator_valiant*` |
| Land Raider (carries two squads) | `unit_spm_repulsorexec*` |
| Supreme Grand Master | `unit_spm_primarch*` |
| Grand Master | `unit_spm_termcptuniq*` |
| Inquisitor Lord | `unit_spm_phoboscptuniq*` |
| Grey Knight Librarian | `unit_spm_chflibruniq*` |
| Brother-Captain | `unit_spm_chaplainuniq*` |

**New in 0.7.0:** the Incinerator Squad is on sale, in the Grey Knight Barracks beside the Grey Knight Squad: 350 requisition, no power, 15 seconds. It burns whole squads from close by and has nothing to buy; commanders can join it. Up to 0.6.0 no building made
it. Computer players buy it too.

## Transports

*New in 0.7.0.* The Razorback carries one squad and the Land Raider two squads, commanders on foot included. Select infantry and right-click on the transport to board; its button
"Unload" lets everybody out. A squad inside keeps its card in the unit bar, grey, and nobody shoots from inside. When the transport is destroyed,
its passengers are thrown out with 40 % less health. A Razorback that is made a Predator loses its room: whoever is inside gets out. Vehicles, walkers, Land Speeder Tempests stay outside. Since 0.9.0 computer
players from Medium up use them too: they load fresh squads at the base, drive to the front and let them out about 40 m before the enemy.

## Abilities

*New in 0.6.0. Tested in matches on 2026-12-30.* Two armies in one: the Inquisitor's people work
unseen, the Grey Knights teleport in and burn what is unclean. The new abilities are built from abilities of the stock game (all factions) with own
numbers, names and texts; their sounds and most of their effects are stock. Since 0.8.0 a unit glows while one of them runs, the faction's shots and hits have colours of their own, and damaged vehicles and buildings smoke and burn (`OwnEffects = false` in the plugin's config turns this off). **New** ones are in bold.

| Who | Ability |
|---|---|
| Inquisitorial Storm Troopers | Covert Operatives (invisible from a distance); **Hot-shot Volley**: +20 % damage and more armour penetration for 8 s; equipment: Reports to the Ordo (more Sanction) or Field Medicae (lost members come back) |
| Grey Knight Squad | Psyk-out Grenades; **Psybolt Volley**: +20 % damage and more armour penetration for 8 s |
| Incinerator Squad (new in 0.7.0) | Psyk-out Grenades; **Purging Heat**: +25 % damage and more armour penetration for 8 s |
| Death Cult Assassins | **Covert Operatives**: invisible from a distance until they strike, their pistols are silent; **Perfect Stroke**: +25 % damage and more armour penetration for 8 s |
| Interceptor Squad | **Personal Teleporter**: gone, and there again within 50 m |
| Purifier Squad | **Purifying Fire** (always on): enemies nearby keep losing health and armour |
| Acolyte Marksmen | Covert Operatives; **Steady Aim**: +30 % damage and more armour penetration for 8 s |
| Purgation Squad | **Braced Fire**: 35 % faster fire and more armour penetration for 10 s, but much slower on their feet |
| Grey Knight Terminators | **Teleport Strike**: gone, and there again within 45 m; a commander who has joined them stays behind |
| Land Speeder Tempests | keep their distance and shoot; they no longer fly into the enemy |
| Grey Knight Dreadnought | Frag Launchers or Plasma Overcharge; **Psychic Shockwave**: damage all around, vehicles stand still for 4 s |
| Dreadknight | **Crushing Stride**: a charge of up to 35 m that knocks enemies down |
| Razorback, Predator | **Smoke Launchers**: 35 % less damage taken for 8 s |
| Land Raider | Frag Launchers, Plasma Overcharge |
| Supreme Grand Master | Prognostication, Titan's Charge; **Aegis of Titan** (always on): the faction's units near him deal 10 % more and take 10 % less damage |
| Grand Master | Brotherhood Banner; equipment: Emergency Teleport Reserve, Terror of the Unclean |
| Inquisitor Lord | Executioner Shot, Covert Operatives; equipment: Psyk-out Charge |
| Grey Knight Librarian | Purging Flame; equipment: Purging Flame: Warp Lightning, Holocaust, Psychic Ward, Quicksilver |
| Brother-Captain | Brotherhood Unbroken (always on); equipment: Righteous Charge, Rites of Battle, Unyielding Resolve |

The **Supreme Grand Master** is bought at the headquarters beside your commander, for 1200 requisition and 150 power, once you own an
upgraded Hall of Champions (his button is grey until then). He takes 20 population and 90 requisition a minute while he lives, and coming back costs the same.
Computer players buy him too, from Medium up.

Upgrades, research, stratagems and abilities have pictures of the pack's own; none of the Space Marines' is left.

[Wargear of the Grand Master, Librarian, Brother-Captain and Inquisitor Lord; Grey Knight Squad, Assassins, the headquarters with the Supreme Grand Master, research](https://github.com/narfman0/dow4-inquisition/blob/main/docs/panels.jpg)

The Grand Master, the Inquisitor Lord, the Justicars, the Grey Knights, the Dreadnought and the small turret carry the weapon you buy for them.

## Buildings

| Inquisition | Space Marines building it is a twin of |
|---|---|
| Inquisitorial Stronghold | `bdg_spm_hq*` |
| Grey Knight Barracks | `bdg_spm_production1*` |
| Machine Shrine | `bdg_spm_production2*` |
| Hall of Champions | `bdg_spm_production3*` |
| Librarium | `bdg_spm_researchcenter*` |
| Teleportarium | `bdg_spm_redeployment*` |
| Listening Post | `bdg_spm_listeningpost*` |
| Plasma Generator | `bdg_spm_powergenerator*` |
| Power Node | `bdg_spm_powernode*` |
| Heavy Bolter Turret | `bdg_spm_turretsmall*` |
| Inquisitorial Bunker | `bdg_spm_turretlarge*` |

## Screenshots

<!-- shots -->
[Inquisition fighting Orks in a test run](https://github.com/narfman0/dow4-inquisition/blob/main/docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| [Grand Master](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/grandmaster.jpg)<br>Grand Master | [Inquisitor Lord](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/inquisitor.jpg)<br>Inquisitor Lord | [Grey Knight Librarian](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/librarian.jpg)<br>Grey Knight Librarian |
| [Brother-Captain](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/chaplain.jpg)<br>Brother-Captain | [Supreme Grand Master](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/supreme_grand_master.jpg)<br>Supreme Grand Master | [Inquisitorial Storm Troopers](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/storm_trooper.jpg)<br>Inquisitorial Storm Troopers |
| [Grey Knight Squad](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/grey_knight.jpg)<br>Grey Knight Squad | [Incinerator Squad](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/incinerator.jpg)<br>Incinerator Squad | [Interceptor Squad](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/interceptor.jpg)<br>Interceptor Squad |
| [Purifier Squad](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/purifier.jpg)<br>Purifier Squad | [Purgation Squad](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/purgation.jpg)<br>Purgation Squad | [Grey Knight Terminators](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/terminator_psycannon.jpg)<br>Grey Knight Terminators |
| [Death Cult Assassins](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/death_cultist.jpg)<br>Death Cult Assassins | [Acolyte Marksmen](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/marksman.jpg)<br>Acolyte Marksmen | [Land Speeder Tempests](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/land_speeder.jpg)<br>Land Speeder Tempests |
| [Grey Knight Dreadnought](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/dreadnought.jpg)<br>Grey Knight Dreadnought | [Dreadknight](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/dreadknight_incinerator.jpg)<br>Dreadknight | [Predator](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/predator.jpg)<br>Predator |
| [Razorback](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/razorback.jpg)<br>Razorback | [Land Raider](https://github.com/narfman0/dow4-inquisition/blob/main/docs/units/land_raider.jpg)<br>Land Raider |  |

### Building pictures

| | | |
|---|---|---|
| [Inquisitorial Stronghold](https://github.com/narfman0/dow4-inquisition/blob/main/docs/buildings/bld_hq.jpg)<br>Inquisitorial Stronghold | [Grey Knight Barracks](https://github.com/narfman0/dow4-inquisition/blob/main/docs/buildings/bld_barracks.jpg)<br>Grey Knight Barracks | [Machine Shrine](https://github.com/narfman0/dow4-inquisition/blob/main/docs/buildings/bld_machine_shrine.jpg)<br>Machine Shrine |
| [Hall of Champions](https://github.com/narfman0/dow4-inquisition/blob/main/docs/buildings/bld_hall.jpg)<br>Hall of Champions | [Librarium](https://github.com/narfman0/dow4-inquisition/blob/main/docs/buildings/bld_librarium.jpg)<br>Librarium | [Teleportarium](https://github.com/narfman0/dow4-inquisition/blob/main/docs/buildings/bld_teleporter.jpg)<br>Teleportarium |
| [Listening Post](https://github.com/narfman0/dow4-inquisition/blob/main/docs/buildings/bld_listening_post.jpg)<br>Listening Post | [Plasma Generator](https://github.com/narfman0/dow4-inquisition/blob/main/docs/buildings/bld_generator.jpg)<br>Plasma Generator | [Power Node](https://github.com/narfman0/dow4-inquisition/blob/main/docs/buildings/bld_powernode.jpg)<br>Power Node |
| [Heavy Bolter Turret](https://github.com/narfman0/dow4-inquisition/blob/main/docs/buildings/bld_turret.jpg)<br>Heavy Bolter Turret | [Inquisitorial Bunker](https://github.com/narfman0/dow4-inquisition/blob/main/docs/buildings/bld_bunker.jpg)<br>Inquisitorial Bunker |  |
<!-- /shots -->

## State on 2026-12-25

- **Models:** 36 of 36 shown in the last showcase run.
- **Skirmish AI:** last test match **won** (the pack on VeryHard with two stock allies against three VeryEasy opponents, one map, about ten minutes): 22 structures, 3 production buildings, 6 upgrade stages, 7 units of 4 kinds.
- **Resource:** **Sanction** (in the command point slot; pays for stratagems). Earned from purges and research: per kill 0.03 a model, 1 a vehicle, 0.3 a building, 0.2 a manned building, 1.5 a hero; 0.3 a minute for each research centre. The donor's own income is off for this faction. The numbers live in `pack/pack.json` (`resource`) and nowhere else. They were scaled so the faction lands where its donor does after ten minutes; the last check match ended at 6.3 command points. One match is a range check, not proof of balance.
- **Lobby number:** `value` in `pack/pack.json` is a wish. The plugin hands the numbers out when the game starts and moves the faction to a free one if another mod holds it.

Open:

- The Supreme Grand Master's storm shield is very dark: painted that way, not a fault of the conversion.
- The AI upgrades its production buildings only in some matches, which thins its unit variety.
- Not judged yet: animations in motion, voices by ear, unit pictures in the HUD, stratagem and ability names on screen.

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4Inquisition-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. Nothing else is needed: from 0.8.0 on the zip adds one folder, `BepInEx/plugins/DoW4Inquisition/`, with the faction and
   its own copy of the shared plugin. With several factions the newest copy runs for all of them, so the order of unpacking does not
   matter.
3. Pick **Inquisition** in the skirmish lobby's faction list.

**Update:** unpack the new zip over the old one. Up to 0.7.0 all factions lay together in `BepInEx/plugins/DoW4Factions/`. They may stay
there: of a faction that is there twice the newer one is used. Of zips up to 0.7.0 unpack the one with the highest version last.

**Uninstall:** delete `BepInEx/plugins/DoW4Inquisition/`, and `BepInEx/plugins/DoW4Factions/packs/inq/` if it is there.

The download brings the faction's models, unit pictures and voices since 0.3.1 (0.3.0 and older hold code and tables only, so
the faction looks and sounds like the one whose rules it uses). They are converted from Ultimate Apocalypse, the mods it carries
and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## What is in this repository

Data tables (identifiers, donor links, names and numbers, `pack/*.json`), MIT licence. Models, pictures and audio are in
the release zips only and are not under that licence (the screenshots in `docs/` are captures of the running game).
`mapping.json` and `voices.json` describe which model and voice set go with which unit; the DoW4 Factions tools build the files
([dow4-factions, Art](https://github.com/narfman0/dow4-factions#art)).

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
