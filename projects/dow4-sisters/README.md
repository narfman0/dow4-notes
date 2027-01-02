<!-- Copy of ~/workspace/dow4-sisters/README.md. Edit the source, then run tools/sync.py. -->

# Sisters of Battle for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Sisters of Battle** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches. Its models have normal, metal, glow and occlusion maps since 0.2.0. See [State on 2026-12-25](#state-on-2026-12-25).

<!-- base -->
[Sisters of Battle: units and buildings in the game](https://github.com/narfman0/dow4-sisters/blob/main/docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Canoness | `unit_spm_phoboscptuniq_default` | Commander of the order. |
| Confessor | `unit_spm_chaplainuniq_default` | Preacher who drives the faithful on. |
| Living Saint | `unit_spm_chflibruniq_default` | Miracle of the battlefield. |
| Palatine | `unit_spm_termcptuniq_default` | Veteran field commander. |

The **Archangel** is no choice in the lobby: a player buys him in the match, at the headquarters, for 1200 requisition and 150 power,
once there is an upgraded Holy Reliquary (his button is grey until then). He takes 20 population and 90 requisition a minute while he lives, and coming back costs
the same. Computer players buy him too, from Medium up. All this since 0.6.0.

## Units

| Sisters of Battle | Space Marines unit it is a twin of |
|---|---|
| Dominion Squad | `unit_spm_infiltrat*` |
| Battle Sister Squad | `unit_spm_intercessor*` |
| Flamer Sisters | `unit_spm_infernus*` |
| Sisters Repentia | `unit_spm_asintercessor*` |
| Seraphim Squad | `unit_spm_asintjumppack*` |
| Celestian Squad | `unit_spm_bladeguard*` |
| Heavy Bolter Retributors | `unit_spm_eliminator*` |
| Melta Retributors | `unit_spm_eradic*` |
| Legatines | `unit_spm_terminator*` |
| Arco-flagellants | `unit_spm_outrider*` |
| Penitent Engine | `unit_spm_dreadnoughtrdm*` |
| Vanguard Penitent Engine | `unit_spm_invictor*` |
| Immolator (carries one squad) | `unit_spm_gladiator_reaper*` |
| Rhino (carries two squads) | extra unit, on sale in the first vehicle building |
| Exorcist | `unit_spm_gladiator_valiant*` |
| Incarcerator | `unit_spm_repulsorexec*` |
| Archangel | `unit_spm_primarch*` |
| Canoness | `unit_spm_phoboscptuniq*` |
| Confessor | `unit_spm_chaplainuniq*` |
| Living Saint | `unit_spm_chflibruniq*` |
| Palatine | `unit_spm_termcptuniq*` |

**New in 0.7.0:** Flamer Sisters are on sale, in the Sororitas Convent beside the Battle Sister Squad: 290 requisition, no power, 15 seconds. They burn whole squads from close by and have nothing to buy; commanders can join them. Up to 0.6.0 no building made
them. Computer players buy them too.

## Transports

*New in 0.7.0.* The Immolator carries one squad, commanders on foot included. Select infantry and right-click on the transport to board; its button
"Unload" lets everybody out. A squad inside keeps its card in the unit bar, grey, and nobody shoots from inside. When the transport is destroyed,
its passengers are thrown out with 40 % less health. An Immolator that is made an Exorcist loses its room: whoever is inside gets out. Vehicles and walkers stay outside. Since 0.9.0 computer
players from Medium up use them too: they load fresh squads at the base, drive to the front and let them out about 40 m before the enemy.

New beside it: the **Rhino**, 280 requisition, 20 power, 20 seconds, from the first vehicle building, without its upgrade. It carries two squads, is faster than the
tanks and lightly armoured, and has only a storm bolter against infantry. Computer players buy it since 0.9.0.

## Abilities

*New in 0.6.0. Tested in matches on 2026-12-30.* Faith makes them stand, penance makes them burn. The
new abilities are built from abilities of the stock game (all factions) with own numbers, names and texts; their sounds and most of their effects are stock. Since 0.8.0 a unit glows while one of them runs, and damaged vehicles and buildings smoke and burn (`OwnEffects = false` in the plugin's config turns this off). **New**
ones are in bold.

| Who | Ability |
|---|---|
| Dominion Squad | Stealth; equipment: Simulacrum Imperialis (more Faith) or Hospitaller (lost members come back) |
| Battle Sister Squad | Frag Grenades; Searing Shot with one of the Superior's weapons; **Steadfast Faith**: 30 % less damage taken for 8 s |
| Flamer Sisters (new in 0.7.0) | Frag Grenades; **Purging Heat** |
| Sisters Repentia | **Final Penance**: +30 % damage and +25 % speed for 8 s, but 20 % more damage taken |
| Seraphim Squad | Jump Pack |
| Celestian Squad | **Sacred Guardians** (always on): Sisters within 20 m take 10 % less damage |
| Heavy Bolter Retributors | **Suppressing Fire**: enemies within 45 m are 30 % slower and deal 15 % less damage for 8 s. They are no longer hidden |
| Melta Retributors | **Purging Heat**: +25 % damage and more armour penetration for 8 s |
| Legatines | They now **fight with their swords** and no longer shoot; **Angel's Fury**: +40 % speed and +15 % damage for 8 s |
| Arco-flagellants | **Hunt the Heretic** (always on): +50 % damage to retreating enemies |
| Penitent Engine | **Penitent Rush**: a charge of up to 35 m; **Whirling Saws** (area damage, knocks down) or Melta Blast, by weapon |
| Vanguard Penitent Engine | **Agony Unleashed**: 50 % faster attacks for 8 s, but 20 % more damage taken |
| Immolator | **Smoke Launchers**: 35 % less damage taken for 8 s |
| Exorcist | **Missile Salvo**: 35 % faster attacks for 8 s |
| Incarcerator | **Captive's Scream**: enemies within 50 m deal 20 % less damage for 8 s; Plasma Overcharge |
| Archangel | Hymn of Battle, Crusader's Charge; **Angelic Presence** (always on): Sisters within 25 m deal 10 % more and take 10 % less damage |
| Canoness | Condemning Shot; equipment: **Storm of Retribution** (Sisters within 30 m attack 25 % faster for 10 s), Melta Charge. She is no longer hidden |
| Confessor | Fire of Faith (always on); equipment: Zealous Charge, Fiery Sermon, Litany of Protection |
| Living Saint | Wrath of the Saint; equipment: **Miraculous Intervention** (when she would fall, she cannot be hurt and heals until she is whole, at most every 3 minutes), Ardent Blade, Shield of Faith |
| Palatine | Rallying Cry; equipment: Holy Dread, Emergency Withdrawal, Fire Overwatch |

Upgrades, research, stratagems and abilities have pictures of the pack's own; none of the Space Marines' is left.

[Wargear of Canoness, Confessor and Penitent Engine; research; Living Saint, Canoness, Battle Sisters, Legatines](https://github.com/narfman0/dow4-sisters/blob/main/docs/panels.jpg)

The Superiors, the Palatine and the Canoness carry the weapon you buy for them. Hand flamers are the exception: the source models have none, so a Superior with one keeps her old weapon.

## Buildings

| Sisters of Battle | Space Marines building it is a twin of |
|---|---|
| Ecclesiarchal Chapel | `bdg_spm_hq*` |
| Sororitas Convent | `bdg_spm_production1*` |
| Mechanised Bay | `bdg_spm_production2*` |
| Holy Reliquary | `bdg_spm_production3*` |
| Sanctuary | `bdg_spm_researchcenter*` |
| Shrine of the Saint | `bdg_spm_redeployment*` |
| Listening Post | `bdg_spm_listeningpost*` |
| Plasma Generator | `bdg_spm_powergenerator*` |
| Power Node | `bdg_spm_powernode*` |
| Inferno Turret | `bdg_spm_turretsmall*` |
| Heavy Flamer Emplacement | `bdg_spm_turretlarge*` |

## Screenshots

<!-- shots -->
[Sisters of Battle fighting Orks in a test run](https://github.com/narfman0/dow4-sisters/blob/main/docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| [Canoness](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/canoness.jpg)<br>Canoness | [Living Saint](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/living_saint.jpg)<br>Living Saint | [Palatine](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/palatine.jpg)<br>Palatine |
| [Archangel](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/arch_angel.jpg)<br>Archangel | [Dominion Squad](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/dominion.jpg)<br>Dominion Squad | [Battle Sister Squad](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/battle_sister.jpg)<br>Battle Sister Squad |
| [Sister Superior](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/superior.jpg)<br>Sister Superior | [Flamer Sisters](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/flamer_sister.jpg)<br>Flamer Sisters | [Celestian Squad](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/celestian.jpg)<br>Celestian Squad |
| [Seraphim Squad](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/seraphim_superior.jpg)<br>Seraphim Squad | [Sisters Repentia](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/repentia.jpg)<br>Sisters Repentia | [Repentia Mistress](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/mistress.jpg)<br>Repentia Mistress |
| [Heavy Bolter Retributors](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/retributor.jpg)<br>Heavy Bolter Retributors | [Melta Retributors](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/melta_retributor.jpg)<br>Melta Retributors | [Legatines](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/legatine.jpg)<br>Legatines |
| [Arco-flagellants](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/arcoflagellant.jpg)<br>Arco-flagellants | [Penitent Engine](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/penitent_engine.jpg)<br>Penitent Engine | [Immolator](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/immolator.jpg)<br>Immolator |
| [Exorcist](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/exorcist.jpg)<br>Exorcist | [Incarcerator](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/incarcerator.jpg)<br>Incarcerator | [Confessor](https://github.com/narfman0/dow4-sisters/blob/main/docs/units/confessor.jpg)<br>Confessor |

### Building pictures

| | | |
|---|---|---|
| [Ecclesiarchal Chapel](https://github.com/narfman0/dow4-sisters/blob/main/docs/buildings/bld_hq.jpg)<br>Ecclesiarchal Chapel | [Sororitas Convent](https://github.com/narfman0/dow4-sisters/blob/main/docs/buildings/bld_convent.jpg)<br>Sororitas Convent | [Mechanised Bay](https://github.com/narfman0/dow4-sisters/blob/main/docs/buildings/bld_mechanised_bay.jpg)<br>Mechanised Bay |
| [Holy Reliquary](https://github.com/narfman0/dow4-sisters/blob/main/docs/buildings/bld_reliquary.jpg)<br>Holy Reliquary | [Sanctuary](https://github.com/narfman0/dow4-sisters/blob/main/docs/buildings/bld_sanctuary.jpg)<br>Sanctuary | [Shrine of the Saint](https://github.com/narfman0/dow4-sisters/blob/main/docs/buildings/bld_shrine.jpg)<br>Shrine of the Saint |
| [Listening Post](https://github.com/narfman0/dow4-sisters/blob/main/docs/buildings/bld_listening_post.jpg)<br>Listening Post | [Listening Post (fully upgraded)](https://github.com/narfman0/dow4-sisters/blob/main/docs/buildings/bld_listening_post_3.jpg)<br>Listening Post (fully upgraded) | [Power Node](https://github.com/narfman0/dow4-sisters/blob/main/docs/buildings/bld_power_node.jpg)<br>Power Node |
| [Inferno Turret](https://github.com/narfman0/dow4-sisters/blob/main/docs/buildings/bld_turret_small.jpg)<br>Inferno Turret | [Heavy Flamer Emplacement](https://github.com/narfman0/dow4-sisters/blob/main/docs/buildings/bld_turret_large.jpg)<br>Heavy Flamer Emplacement | [Plasma Generator](https://github.com/narfman0/dow4-sisters/blob/main/docs/buildings/bld_generator.jpg)<br>Plasma Generator |
<!-- /shots -->

## State on 2026-12-25

- **Models:** 36 of 36 shown in the last showcase run.
- **Skirmish AI:** last test match **won** (the pack on VeryHard with two stock allies against three VeryEasy opponents, one map, about ten minutes): 27 structures, 3 production buildings, 6 upgrade stages, 9 units of 4 kinds.
- **Resource:** **Faith** (in the command point slot; pays for stratagems). Earned from the pack's own losses and its shrines: per loss 0.1 a model, 0.5 a vehicle, 1 a hero; per minute 0.18 for each headquarters, 0.28 for each research centre, 0.35 for each redeployment building. The donor's own income is off for this faction. The numbers live in `pack/pack.json` (`resource`) and nowhere else. They were scaled so the faction lands where its donor does after ten minutes; the last check match ended at 5.3 command points. One match is a range check, not proof of balance.
- **Lobby number:** `value` in `pack/pack.json` is a wish. The plugin hands the numbers out when the game starts and moves the faction to a free one if another mod holds it.

Open:

- The AI upgrades its production buildings only in some matches, which thins its unit variety.
- Not judged yet: animations in motion, voices by ear, unit pictures in the HUD, stratagem and ability names on screen.

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4Sisters-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. Nothing else is needed: from 0.8.0 on the zip adds one folder, `BepInEx/plugins/DoW4Sisters/`, with the faction and
   its own copy of the shared plugin. With several factions the newest copy runs for all of them, so the order of unpacking does not
   matter.
3. Pick **Sisters of Battle** in the skirmish lobby's faction list.

**Update:** unpack the new zip over the old one. Up to 0.7.0 all factions lay together in `BepInEx/plugins/DoW4Factions/`. They may stay
there: of a faction that is there twice the newer one is used. Of zips up to 0.7.0 unpack the one with the highest version last.

**Uninstall:** delete `BepInEx/plugins/DoW4Sisters/`, and `BepInEx/plugins/DoW4Factions/packs/sob/` if it is there.

The download brings the faction's models, unit pictures and voices since 0.3.1 (0.3.0 and older hold code and tables only, so
the faction looks and sounds like the one whose rules it uses). They are converted from Ultimate Apocalypse, the mods it carries
and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## Better models, if you own Battlesector

`python better_models.py` replaces 17 of the 23 unit models (Mistress, Legatine, Confessor, Living Saint, Arch Angel, Incarcerator and the buildings keep the pack's models)
with models made from your own copy of Warhammer 40,000: Battlesector and its Sisters of Battle DLC. It finds both games through
Steam (and offers to open Steam's install window if Battlesector is missing), asks before it does anything, and puts the
models into this pack's `models/override/` folder in the game. `--check` only looks, `--remove` brings the pack's own models
back. It needs Python 3 and [dow4-factions](https://github.com/narfman0/dow4-factions) cloned next to this repository.

Nothing of Battlesector is in this repository. Its licence (section 3.4 of the End Users Agreement in its folder) does not
allow copying or reusing its content, so using this is your decision; do not pass the converted models on.

## What is in this repository

Data tables (identifiers, donor links, names and numbers, `pack/*.json`) and one script, MIT licence. Models, pictures and audio are in
the release zips only and are not under that licence (the screenshots in `docs/` are captures of the running game).
`mapping.json` and `voices.json` describe which model and voice set go with which unit; the DoW4 Factions tools build the files
([dow4-factions, Art](https://github.com/narfman0/dow4-factions#art)).

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
