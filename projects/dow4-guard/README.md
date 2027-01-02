<!-- Copy of ~/workspace/dow4-guard/README.md. Edit the source, then run tools/sync.py. -->

# Imperial Guard for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Imperial Guard** as its own entry in the
skirmish lobby, built on the Adeptus Mechanicus rules. Skirmish; online play is experimental, read [the warnings](https://github.com/narfman0/dow4-factions#multiplayer-experimental-read-this-first) first.

The game ships Cadians, Scout Sentinels and the Rogal Dorn for its campaign, with models, weapons, animations and voices, but no
Guard faction to play. This pack puts them into one. What the game does not have comes from Ultimate Apocalypse.

**Status:** experimental. 30 of its 36 borrowed models were seen clearly in the game (2026-12-29); its AI won two
easy matches with allies and lost two even ones, in which stock Mechanicus lost as well.

<!-- base -->
[Imperial Guard: units and buildings in the game](https://github.com/narfman0/dow4-guard/blob/main/docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Lord General | `unit_adm_skimarshaluniq_default` | Commander of the regiment, with a plasma gunner bodyguard. |
| Primaris Psyker | `unit_adm_tchnoarchuniq_default` | Sanctioned battle psyker who throws lightning. |

## Units

| Unit | Slot it fills | Model, weapons and voice |
|---|---|---|
| Cadian Shock Troops (10, plasma guns) | `unit_adm_skivanguard*` | the game's own |
| Cadian Infantry Platoon (20, grenade launchers) | `unit_adm_skiranger*` | the game's own |
| Scout Sentinel (multilaser, missile launcher) | `unit_adm_ironstrider*` | the game's own |
| Armoured Sentinels (pair; plasma cannon, missile launcher) | `unit_adm_kastelan*` | the game's own |
| Rogal Dorn Battle Tank | `unit_adm_skorpius_ferrumitecannon` | the game's own, its big cannon fires only as the cannon shot ability (that is how the game made it), the other guns by themselves |
| Cadian Castellan | extra unit, joins Cadian squads | the game's own |
| Commissar | extra unit, joins Cadian squads | Ultimate Apocalypse model, rules of the game's Veteran |
| Leman Russ, Vanquisher, Hydra | `unit_adm_dunecrawler*` | Ultimate Apocalypse models; Leman Russ and Vanquisher fire the Skorpius' shell cannon, the Hydra keeps the donor's anti-air guns |
| Chimera (carries one squad on foot) | extra unit | Ultimate Apocalypse model, multilaser of the Sentinel |
| Basilisk | `unit_adm_skorpius_belleroscannon*` | Ultimate Apocalypse model, donor's weapon |
| Baneblade | `unit_adm_knightcastellan*` | Ultimate Apocalypse model, donor's weapons |
| Rough Riders | `unit_adm_sicarian*` | Ultimate Apocalypse model, donor's weapons |
| Ogryns | `unit_adm_electropriest*` | Ultimate Apocalypse model, donor's weapons |
| Heavy Weapons Team (heavy bolter, lascannon) | `unit_adm_katabreach*` | Ultimate Apocalypse model, donor's weapons |
| Kasrkin (hellgun, plasma, flamer) | `unit_adm_katadestroy*` | Ultimate Apocalypse model, donor's weapons |
| Techpriest Enginseer (builder) | `unit_adm_datasmith*` | Ultimate Apocalypse model, donor's rules |

The computer player has a build order of its own since 0.7.0 and fields everything on this list, the Castellan, the Commissar, the Chimera and the Basilisk too. Since 0.9.0 it also carries squads in the Chimera, from Medium up.

## Abilities

*New in 0.6.0. Tested in matches on 2026-12-30.* Every unit has abilities that fit the
Guard. They are built from abilities of the stock game (all factions) with own numbers, names and texts; their sounds and most of their effects are stock. Since 0.8.0 a unit glows while one of them runs, and damaged vehicles and buildings smoke and burn (`OwnEffects = false` in the plugin's config turns this off).

| Who | Ability |
|---|---|
| Cadian Shock Troops | **Frag Grenades**: thrown up to 25 m, a krak grenade against vehicles |
| Cadian Infantry Platoon | **Fresh Recruits** (always on): lost men come back one by one, free |
| Heavy Weapons Team | **Suppressing Fire**: enemies within 45 m are slower and deal less damage for 8 s |
| Kasrkin | **Storm Assault**: +25 % damage and more armour penetration for 8 s |
| Ogryns | **Thick Skulls**: take 35 % less damage for 8 s |
| Rough Riders | **Lance Charge**: up to 35 m, knocks enemies down; Outriders: unseen from a distance until they attack; Ride Through |
| Scout Sentinel | **Target Spotted**: enemies within 50 m take 15 % more damage for 10 s |
| Armoured Sentinels | **Overwatch**: 35 % faster fire for 10 s, but slow; Hold the Line (always on) |
| Leman Russ, Vanquisher, Hydra, Chimera | **Smoke Launchers**: take 35 % less damage for 8 s |
| Rogal Dorn | Oppressor Cannon Shot |
| Basilisk | **Earthshaker Salvo**: 16 shells at one target, up to 70 m |
| Baneblade | High-Explosive Shell; Hunter-Killer Missiles |
| Techpriest Enginseer | Field Repair |
| Cadian Castellan | **For Cadia!**: Guard within 25 m are faster and hit harder for 10 s; **Lead by Example** (always on): the squad he joins deals 15 % more damage and takes 10 % less |
| Commissar | **Stand Fast!**: Guard within 25 m take 25 % less damage for 10 s; **Iron Discipline**: his squad resists psychic attacks; Overcharged Shot |
| Lord General | First Rank, Fire!; Voice of Command; Command Squad and its improvements |
| Primaris Psyker | **Psychic Storm**: area damage around him, stops vehicles; **Terrifying Visions**: enemies near him deal 35 % less damage; Open to the Warp; Servo-Skull; Prescience |

Upgrades, research, stratagems and abilities have pictures of the pack's own, or the game's own Guard pictures where it has them; none of the
Mechanicus' is left.

## Buildings

| Imperial Guard | Adeptus Mechanicus building it is a twin of |
|---|---|
| Regimental Command | `bdg_adm_hq*` |
| Infantry Barracks | `bdg_adm_production1*` |
| Tactica Control | `bdg_adm_production2*` |
| Motor Pool | `bdg_adm_production3*` |
| Mars Pattern Command | `bdg_adm_production4*` |
| Vox Relay | `bdg_adm_pylon*` |
| Void Shield Generator | `bdg_adm_shieldsmall*` |
| Large Void Shield Generator | `bdg_adm_shieldlarge*` |
| Valkyrie Transport | `bdg_adm_katadelivery*` |
| Listening Post | `bdg_adm_listeningpost*` |
| Plasma Generator | `bdg_adm_powergenerator*` |
| Power Node | `bdg_adm_powernode*` |
| Heavy Bolter Emplacement | `bdg_adm_turretsmall*` |
| Heavy Flamer Emplacement | `bdg_adm_turretsmall_cognisflamer*` |
| Lascannon Emplacement | `bdg_adm_turretsmall_cognislascannon*` |
| Plasma Emplacement | `bdg_adm_turretsmall_plasmaculverin*` |

## Strength

By the squad fights of [dow4-balance](https://github.com/narfman0/dow4-balance), 2 % weaker than the four stock factions for the same
money (stock Mechanicus: 1 % weaker). The Castellan and the Commissar are not in that number.

<!-- shots -->
[Imperial Guard in a match between AI players](https://github.com/narfman0/dow4-guard/blob/main/docs/match.jpg)

*A match between AI players. The picture at the top is a test run that places the faction's units and buildings on the map at once; the ones below are from the same kind of run.*

### Unit pictures

| | | |
|---|---|---|
| [Leman Russ](https://github.com/narfman0/dow4-guard/blob/main/docs/units/leman_russ.jpg)<br>Leman Russ | [Hydra](https://github.com/narfman0/dow4-guard/blob/main/docs/units/hydra.jpg)<br>Hydra | [Basilisk](https://github.com/narfman0/dow4-guard/blob/main/docs/units/basilisk.jpg)<br>Basilisk |
| [Kasrkin](https://github.com/narfman0/dow4-guard/blob/main/docs/units/kasrkin.jpg)<br>Kasrkin | [Kasrkin (plasma gun)](https://github.com/narfman0/dow4-guard/blob/main/docs/units/kasrkin_plasma.jpg)<br>Kasrkin (plasma gun) | [Ogryns](https://github.com/narfman0/dow4-guard/blob/main/docs/units/ogryn.jpg)<br>Ogryns |
| [Heavy Weapons Team (heavy bolter)](https://github.com/narfman0/dow4-guard/blob/main/docs/units/heavy_bolter_team.jpg)<br>Heavy Weapons Team (heavy bolter) | [Heavy Weapons Team (lascannon)](https://github.com/narfman0/dow4-guard/blob/main/docs/units/lascannon_team.jpg)<br>Heavy Weapons Team (lascannon) | [Rough Riders](https://github.com/narfman0/dow4-guard/blob/main/docs/units/rough_rider_sergeant.jpg)<br>Rough Riders |
| [Techpriest Enginseer](https://github.com/narfman0/dow4-guard/blob/main/docs/units/enginseer.jpg)<br>Techpriest Enginseer |  |  |

### Building pictures

| | | |
|---|---|---|
| [Regimental Command](https://github.com/narfman0/dow4-guard/blob/main/docs/buildings/bld_hq.jpg)<br>Regimental Command | [Infantry Barracks](https://github.com/narfman0/dow4-guard/blob/main/docs/buildings/bld_barracks.jpg)<br>Infantry Barracks | [Motor Pool](https://github.com/narfman0/dow4-guard/blob/main/docs/buildings/bld_motor_pool.jpg)<br>Motor Pool |
| [Mars Pattern Command](https://github.com/narfman0/dow4-guard/blob/main/docs/buildings/bld_mars_pattern.jpg)<br>Mars Pattern Command | [Listening Post](https://github.com/narfman0/dow4-guard/blob/main/docs/buildings/bld_listening_post.jpg)<br>Listening Post | [Listening Post, armed](https://github.com/narfman0/dow4-guard/blob/main/docs/buildings/bld_listening_post_2.jpg)<br>Listening Post, armed |
| [Plasma Generator](https://github.com/narfman0/dow4-guard/blob/main/docs/buildings/bld_generator.jpg)<br>Plasma Generator | [Lascannon Emplacement](https://github.com/narfman0/dow4-guard/blob/main/docs/buildings/bld_turret_lascannon.jpg)<br>Lascannon Emplacement | [Tactica Control](https://github.com/narfman0/dow4-guard/blob/main/docs/buildings/bld_tactica.jpg)<br>Tactica Control |

No usable picture yet: Primaris Psyker, Lord General, Leman Russ Vanquisher, Void Shield Generators, Plasma Emplacement, Valkyrie Transport.
<!-- /shots -->

## Limits

- The colour schemes change the Ultimate Apocalypse models only. The game's own models keep the Cadian colours they come with.
- Since 0.7.0 the Chimera carries one squad on foot (right click on it to board, button "Unload" to get out). Rough Riders and vehicles stay outside, nobody shoots from inside. Since 0.9.0 computer players from Medium up load a fresh squad at the base and let it out about 40 m before the enemy. The card of a squad inside stays in the unit bar, grey. A saved game with a squad aboard loads.
- Weapon numbers of the game's own units were made for the campaign and are scaled here with the simulator of [dow4-balance](https://github.com/narfman0/dow4-balance); nobody has balanced them in play.

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4Guard-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. Nothing else is needed: from 0.8.0 on the zip adds one folder, `BepInEx/plugins/DoW4Guard/`, with the faction and
   its own copy of the shared plugin. With several factions the newest copy runs for all of them, so the order of unpacking does not
   matter.
3. Pick **Imperial Guard** in the skirmish lobby's faction list.

**Update:** unpack the new zip over the old one. Up to 0.7.0 all factions lay together in `BepInEx/plugins/DoW4Factions/`. They may stay
there: of a faction that is there twice the newer one is used. Of zips up to 0.7.0 unpack the one with the highest version last.

**Uninstall:** delete `BepInEx/plugins/DoW4Guard/`, and `BepInEx/plugins/DoW4Factions/packs/gua/` if it is there.

## What is in this repository

Data tables (`pack/*.json`) and our own icons (`pack/icons/`), both MIT licence, and pictures of test runs. The models, unit pictures and voices are in the release zip only; they
are not ours and not under the MIT licence, see [CREDITS.md](https://github.com/narfman0/dow4-guard/blob/main/CREDITS.md).

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
