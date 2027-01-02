<!-- Copy of ~/workspace/dow4-eldar/README.md. Edit the source, then run tools/sync.py. -->

# Eldar for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Eldar** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches. Its models have normal, metal, glow and occlusion maps since 0.2.0. See [State on 2026-12-25](#state-on-2026-12-25).

<!-- base -->
[Eldar: units and buildings in the game](https://github.com/narfman0/dow4-eldar/blob/main/docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Farseer | `unit_spm_chflibruniq_default` | Seer of the craftworld, reading the skein of fate. |
| Autarch | `unit_spm_phoboscptuniq_default` | Master of every path of war, striking from the webway. |
| Warlock | `unit_spm_chaplainuniq_default` | Battle seer who walks beside the Guardians. |
| Avatar of Khaine | `unit_spm_termcptuniq_default` | The Bloody-Handed God made manifest in burning iron. |

## Units

| Eldar | Space Marines unit it is a twin of |
|---|---|
| Rangers | `unit_spm_infiltrat*` |
| Guardian Defenders | `unit_spm_intercessor*` |
| Storm Guardians | `unit_spm_infernus*` |
| Howling Banshees | `unit_spm_asintercessor*` |
| Swooping Hawks | `unit_spm_asintjumppack*` |
| Striking Scorpions | `unit_spm_bladeguard*` |
| Dark Reapers | `unit_spm_eliminator*` |
| Fire Dragons | `unit_spm_eradic*` |
| Wraithguard | `unit_spm_terminator*` |
| Jetbike Squadron | `unit_spm_outrider*` |
| Wraithlord | `unit_spm_dreadnoughtrdm*` |
| War Walker | `unit_spm_invictor*` |
| Falcon (carries one squad) | `unit_spm_gladiator_reaper*` |
| Fire Prism | `unit_spm_gladiator_valiant*` |
| Wave Serpent (carries two squads) | `unit_spm_repulsorexec*` |
| Phoenix Lord | `unit_spm_primarch*` |
| Farseer | `unit_spm_chflibruniq*` |
| Autarch | `unit_spm_phoboscptuniq*` |
| Warlock | `unit_spm_chaplainuniq*` |
| Avatar of Khaine | `unit_spm_termcptuniq*` |

**New in 0.7.0:** Storm Guardians are on sale, in the Aspect Portal beside the Guardian Defenders: 260 requisition, no power, 15 seconds. They burn whole squads from close by and have nothing to buy; commanders can join them. Up to 0.6.0 no building made
them. Computer players buy them too.

## Transports

*New in 0.7.0.* The Falcon carries one squad and the Wave Serpent two squads, commanders on foot included. Select infantry and right-click on the transport to board; its button
"Unload" lets everybody out. A squad inside keeps its card in the unit bar, grey, and nobody shoots from inside. When the transport is destroyed,
its passengers are thrown out with 40 % less health. A Falcon that is made a Fire Prism loses its room: whoever is inside gets out. Vehicles, walkers, Jetbikes and the Avatar stay outside. Since 0.9.0 computer
players from Medium up use them too: they load fresh squads at the base, drive to the front and let them out about 40 m before the enemy.

## Abilities

*New in 0.6.0. Tested in matches on 2026-12-30.* Eldar live by speed, foresight and not being hit.
The new abilities are built from abilities of the stock game (all factions) with own numbers, names and texts; their sounds and most of their effects are stock. Since 0.7.0 a unit glows while one of them runs, the faction's shots and hits have colours of their own, and damaged vehicles and buildings smoke and burn (`OwnEffects = false` in the plugin's config turns this off).
**New** ones are in bold.

| Who | Ability |
|---|---|
| Rangers | Shadow Cloak (unseen from a distance); equipment: Guiding Runes (more Psychic Might) or Healing Stones (lost members come back) |
| Guardian Defenders | Plasma Grenades; **Fleet of Foot**: 40 % faster for 8 s |
| Storm Guardians (new in 0.7.0) | Plasma Grenades; **Fleet of Foot** |
| Howling Banshees | **Banshee Howl**: enemies within 25 m are slower and deal less damage for 8 s |
| Swooping Hawks | Skyleap |
| Striking Scorpions | **Shadow Cloak** (always on): unseen from a distance until they attack |
| Dark Reapers | **Missile Salvo**: 35 % faster fire for 8 s. They are no longer invisible from a distance |
| Fire Dragons | **Fleet of Foot** |
| Wraithguard | **Hollow Armour**: 35 % less damage taken for 8 s |
| Jetbike Squadron | **Run Them Down** (always on): +50 % damage to retreating enemies |
| Wraithlord | Missile Launcher, D-Cannon Overcharge; **Crushing Stride**: a charge of up to 35 m that knocks enemies down |
| War Walker | Missile Launcher; **Hit and Run**: 40 % faster and 25 % less damage taken for 6 s |
| Falcon, Fire Prism | **Holo-fields**: 35 % less damage taken for 8 s |
| Wave Serpent | **Serpent Shield**: 35 % less damage taken for 8 s; Starcannon Overcharge |
| Phoenix Lord | War Shout, Phoenix Charge; **Living Legend** (always on): Eldar near her deal 10 % more damage and move 10 % faster |
| Farseer | Mind War or Eldritch Lightning; equipment: **Guide** (Eldar near him attack 25 % faster for 10 s), Psychic Storm, Fortune |
| Autarch | Fusion Shot, Shadow Cloak; equipment: **Skyleap** (a jump of up to 45 m that hits where he lands), Plasma Charge |
| Warlock | Runes of Battle (always on); equipment: **Destructor** (psychic fire on an area), Embolden, Protect |
| Avatar of Khaine | Wailing Doom; equipment: **Khaine's Onslaught** (a charge), **Burning Aura** (enemies near him burn and lose armour), Dread of Khaine |

The Phoenix Lord is not in the lobby: she is bought at the Webway Assembly for 1200 requisition and 150 power, once you own an upgraded Vaul Portal
(her button is grey until then). She takes 20 population and 90 requisition a minute while she lives. If she falls, she can be bought again for the
same price. Computer players buy her too, from Medium up.

Upgrades, research, stratagems and abilities have pictures of the pack's own; none of the Space Marines' is left.

[Wargear of the Avatar, Autarch, Farseer, Warlock, Guardian Defenders and Wraithguard; the Phoenix Lord; research of the Aspect Portal](https://github.com/narfman0/dow4-eldar/blob/main/docs/panels.jpg)

The Exarchs of the Banshees, Swooping Hawks and Dark Reapers have figures of their own, and the Autarch and the Dark Reaper Exarch carry the weapon you buy for them.

## Buildings

| Eldar | Space Marines building it is a twin of |
|---|---|
| Webway Assembly | `bdg_spm_hq*` |
| Aspect Portal | `bdg_spm_production1*` |
| Support Portal | `bdg_spm_production2*` |
| Vaul Portal | `bdg_spm_production3*` |
| Soul Shrine | `bdg_spm_researchcenter*` |
| Webway Gate | `bdg_spm_redeployment*` |
| Webway Portal | `bdg_spm_droppod*` |
| Listening Shrine | `bdg_spm_listeningpost*` |
| Plasma Generator | `bdg_spm_powergenerator*` |
| Power Node | `bdg_spm_powernode*` |
| Shuriken Platform | `bdg_spm_turretsmall*` |
| Heavy Brightlance Platform | `bdg_spm_turretlarge*` |

## Screenshots

<!-- shots -->
[Eldar fighting Orks in a test run](https://github.com/narfman0/dow4-eldar/blob/main/docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| [Farseer](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/farseer.jpg)<br>Farseer | [Autarch](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/autarch.jpg)<br>Autarch | [Warlock](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/warlock.jpg)<br>Warlock |
| [Avatar of Khaine](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/avatar.jpg)<br>Avatar of Khaine | [Phoenix Lord](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/phoenix_lord.jpg)<br>Phoenix Lord | [Rangers](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/ranger.jpg)<br>Rangers |
| [Guardian Defenders](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/guardian.jpg)<br>Guardian Defenders | [Storm Guardians](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/storm_guardian.jpg)<br>Storm Guardians | [Howling Banshees](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/banshee.jpg)<br>Howling Banshees |
| [Swooping Hawks](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/swooping_hawk.jpg)<br>Swooping Hawks | [Striking Scorpions](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/scorpion.jpg)<br>Striking Scorpions | [Dark Reapers](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/dark_reaper.jpg)<br>Dark Reapers |
| [Fire Dragons](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/fire_dragon.jpg)<br>Fire Dragons | [Jetbike Squadron](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/jetbike.jpg)<br>Jetbike Squadron | [War Walker](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/war_walker.jpg)<br>War Walker |
| [Wraithlord](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/wraithlord.jpg)<br>Wraithlord | [Wave Serpent](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/wave_serpent.jpg)<br>Wave Serpent | [Falcon](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/falcon.jpg)<br>Falcon |
| [Fire Prism](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/fire_prism.jpg)<br>Fire Prism | [Wraithguard](https://github.com/narfman0/dow4-eldar/blob/main/docs/units/wraithguard.jpg)<br>Wraithguard |  |

### Building pictures

| | | |
|---|---|---|
| [Webway Assembly](https://github.com/narfman0/dow4-eldar/blob/main/docs/buildings/bld_hq.jpg)<br>Webway Assembly | [Aspect Portal](https://github.com/narfman0/dow4-eldar/blob/main/docs/buildings/bld_aspect_portal.jpg)<br>Aspect Portal | [Support Portal](https://github.com/narfman0/dow4-eldar/blob/main/docs/buildings/bld_support_portal_2.jpg)<br>Support Portal |
| [Vaul Portal](https://github.com/narfman0/dow4-eldar/blob/main/docs/buildings/bld_vaul_portal.jpg)<br>Vaul Portal | [Soul Shrine](https://github.com/narfman0/dow4-eldar/blob/main/docs/buildings/bld_soul_shrine.jpg)<br>Soul Shrine | [Webway Gate](https://github.com/narfman0/dow4-eldar/blob/main/docs/buildings/bld_webway_gate.jpg)<br>Webway Gate |
| [Webway Portal](https://github.com/narfman0/dow4-eldar/blob/main/docs/buildings/bld_webway_portal.jpg)<br>Webway Portal | [Listening Shrine](https://github.com/narfman0/dow4-eldar/blob/main/docs/buildings/bld_listening_post.jpg)<br>Listening Shrine | [Listening Shrine (fully upgraded)](https://github.com/narfman0/dow4-eldar/blob/main/docs/buildings/bld_listening_post_3.jpg)<br>Listening Shrine (fully upgraded) |
| [Plasma Generator](https://github.com/narfman0/dow4-eldar/blob/main/docs/buildings/bld_generator.jpg)<br>Plasma Generator | [Power Node](https://github.com/narfman0/dow4-eldar/blob/main/docs/buildings/bld_power_node.jpg)<br>Power Node | [Shuriken Platform](https://github.com/narfman0/dow4-eldar/blob/main/docs/buildings/bld_platform.jpg)<br>Shuriken Platform |
| [Brightlance Platform](https://github.com/narfman0/dow4-eldar/blob/main/docs/buildings/bld_platform_heavy.jpg)<br>Brightlance Platform |  |  |
<!-- /shots -->

## State on 2026-12-25

- **Models:** 40 of 40 shown in the last showcase run.
- **Skirmish AI:** last test match **won** (the pack on VeryHard with two stock allies against three VeryEasy opponents, one map, about ten minutes): 16 structures, 3 production buildings, 2 upgrade stages, 8 units of 5 kinds.
- **Resource:** **Psychic Might** (in the command point slot; pays for stratagems). Earned from time and buildings, a little from kills: 0.2 a minute; per minute 0.1 for each headquarters, 0.3 for each Soul Shrine, 0.2 for each Webway Gate; per kill 0.01 a model, 0.2 a hero. The donor's own income is off for this faction. The numbers live in `pack/pack.json` (`resource`) and nowhere else. They were scaled so the faction lands where its donor does after ten minutes; the last check match ended at 5.6 command points. One match is a range check, not proof of balance.
- **Lobby number:** `value` in `pack/pack.json` is a wish. The plugin hands the numbers out when the game starts and moves the faction to a free one if another mod holds it.

Open:

- Some objective texts still name the donor ("Build a Thunderhawk Relay").
- The AI upgrades its production buildings only in some matches, which thins its unit variety.
- Not judged yet: animations in motion, voices by ear, unit pictures in the HUD, stratagem and ability names on screen.

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4Eldar-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. Nothing else is needed: from 0.8.0 on the zip adds one folder, `BepInEx/plugins/DoW4Eldar/`, with the faction and
   its own copy of the shared plugin. With several factions the newest copy runs for all of them, so the order of unpacking does not
   matter.
3. Pick **Eldar** in the skirmish lobby's faction list.

**Update:** unpack the new zip over the old one. Up to 0.7.0 all factions lay together in `BepInEx/plugins/DoW4Factions/`. They may stay
there: of a faction that is there twice the newer one is used. Of zips up to 0.7.0 unpack the one with the highest version last.

**Uninstall:** delete `BepInEx/plugins/DoW4Eldar/`, and `BepInEx/plugins/DoW4Factions/packs/eld/` if it is there.

The download brings the faction's models, unit pictures and voices since 0.3.1 (0.3.0 and older hold code and tables only, so
the faction looks and sounds like the one whose rules it uses). They are converted from Ultimate Apocalypse, the mods it carries
and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## Better models, if you own Dawn of War III

`python better_models.py` replaces 13 of the 23 unit models with models made from your own copy of Warhammer 40,000: Dawn
of War III: Ranger, Howling Banshee, Striking Scorpion, Dark Reaper, Wraithguard, both Wraithlords, Falcon, Fire Prism,
Phoenix Lord, Farseer, Autarch, and the Guardian (a Dire Avenger stands in). That game has no Storm Guardian,
Swooping Hawk, Fire Dragon, Warlock, Avatar, jetbike, War Walker or Wave Serpent: those and the buildings keep the pack's
models. The script finds both games through Steam (and offers to open Steam's install window if Dawn of War III is
missing), asks before it does anything, and puts the models into this pack's `models/override/` folder in the game.
`--check` only looks, `--remove` brings the pack's own models back. It needs Python 3 and
[dow4-factions](https://github.com/narfman0/dow4-factions) cloned next to this repository.

[Twelve units in the game, each with the pack's model and the one made from Dawn of War III](https://github.com/narfman0/dow4-eldar/blob/main/docs/better_models.jpg)

Screenshots of two test runs of Dawn of War IV, same places and same light: left the pack's model, right the one the
script makes. Not pictured: the Wraithguard, hidden by scenery in both runs. The replacements keep Dawn of War III's own
designs, so some differ from the pack in more than detail: the Falcon and Fire Prism are mostly bone, the Autarch has
wings, the Farseer is Macha and the Phoenix Lord is Jain Zar.

Nothing of Dawn of War III is in this repository. Its licence ([section 6(e)](https://store.steampowered.com/eula/285190_eula_1))
does not allow copying, modifying or derivative works, so using this is your decision; do not pass the converted models on.

## What is in this repository

Data tables (identifiers, donor links, names and numbers, `pack/*.json`) and one script, MIT licence. Models, pictures and audio are in
the release zips only and are not under that licence (the screenshots in `docs/` are captures of the running game).
`mapping.json` and `voices.json` describe which model and voice set go with which unit; the DoW4 Factions tools build the files
([dow4-factions, Art](https://github.com/narfman0/dow4-factions#art)).

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
