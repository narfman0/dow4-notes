<!-- Copy of ~/workspace/dow4-votann/README.md. Edit the source, then run tools/sync.py. -->

# Leagues of Votann for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Leagues of Votann** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. Its AI won its check matches.

<!-- base -->
[Leagues of Votann: units and buildings in the game](https://github.com/narfman0/dow4-votann/blob/main/docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| High Kâhl | `unit_spm_primarch_lion` | Lord of a whole Kindred, axe in hand and shielded by the ancestors' craft. |
| Einhyr Champion | `unit_spm_termcptuniq_default` | Hearthguard veteran in the heaviest exo-armour, first through the breach. |
| Grimnyr | `unit_spm_chflibruniq_default` | Living Ancestor who speaks with the Votann and bends the storm. |
| Brôkhyr Iron-master | `unit_spm_phoboscptuniq_default` | Guild smith who sees every weak point. |
| Hernkyn Trailmaster | `unit_spm_chaplainuniq_default` | Leads the Pioneers from the saddle of a magna-coil trike. |

## Units

| Leagues of Votann | Space Marines unit it is a twin of |
|---|---|
| Hearthkyn Warriors | `unit_spm_intercessor*` |
| Hearthkyn Warriors (Blasters) | `unit_spm_infernus*` |
| Hearthkyn Salvagers | `unit_spm_infiltrat*` |
| Hearthkyn Rail Rifles | `unit_spm_eliminator*` |
| Hearthkyn Salvagers (Jump Packs) | `unit_spm_asintjumppack*` |
| Cthonian Beserks (Axes) | `unit_spm_asintercessor*` |
| Cthonian Beserks (Gauntlets) | `unit_spm_bladeguard*` |
| Brôkhyr Thunderkyn | `unit_spm_eradic*` |
| Einhyr Hearthguard | `unit_spm_terminator*` |
| Hernkyn Pioneers | `unit_spm_outrider*` |
| Ironkin Steeljack (Guns) | `unit_spm_dreadnoughtrdm*` |
| Ironkin Steeljack (Gauntlets) | `unit_spm_invictor*` |
| Sagitaur (Autocannon) (carries one squad) | `unit_spm_gladiator_reaper*` |
| Sagitaur (Beamer) (carries one squad) | `unit_spm_gladiator_valiant*` |
| Hekaton Land Fortress (carries two squads) | `unit_spm_repulsorexec*` |

## Transports

*New in 0.7.0.* The Sagitaur carries one squad and the Hekaton Land Fortress two squads, commanders on foot included. Select infantry and right-click on the transport to board; its button
"Unload" lets everybody out. A squad inside keeps its card in the unit bar, grey, and nobody shoots from inside. When the transport is destroyed,
its passengers are thrown out with 40 % less health. Vehicles, walkers, Hernkyn Pioneers and the Trailmaster stay outside. Since 0.9.0 computer
players from Medium up use them too: they load fresh squads at the base, drive to the front and let them out about 40 m before the enemy.

**New in 0.7.0:** Hearthkyn Warriors (Blasters) are on sale, in the Hearthkyn Muster Hall beside the Hearthkyn Warriors: 340 requisition, no power, 15 seconds. They burn whole squads from close by and have nothing to buy; commanders can join them. Up to 0.6.0 no building made
them. Computer players buy them too.

## Abilities

*New in 0.6.0. Tested in matches on 2026-12-30.* The Kin come for the ground and stay on it: they judge an
enemy, then shoot him down together, and what breaks gets repaired. The new abilities are built from abilities of the stock game (all factions) with own
numbers, names and texts; their sounds and most of their effects are stock. Since 0.8.0 a unit glows while one of them runs, the faction's shots and hits have colours of their own, and damaged vehicles and buildings smoke and burn (`OwnEffects = false` in the plugin's config turns this off). **New** ones are in bold.

| Who | Ability |
|---|---|
| Hearthkyn Salvagers | Weavefield Shroud (unseen from a distance); equipment: Salvage Rights (more Yield) or Medipack (lost members come back) |
| Hearthkyn Warriors | Gravitic Grenades; **Judged Wanting**: enemies within 50 m take 15 % more damage for 10 s |
| Hearthkyn Warriors (Blasters) (new in 0.7.0) | Gravitic Grenades; **Judged Wanting** |
| Cthonian Beserks (Axes) | **Stimm Surge**: +20 % damage and 25 % less damage taken for 8 s; can be traded for Salvagers with jump packs |
| Hearthkyn Salvagers (Jump Packs) | Jump Packs |
| Cthonian Beserks (Gauntlets) | **Shattering Blows** (always on): enemies within 15 m take a little damage and lose armour |
| Hearthkyn Rail Rifles | Weavefield Shroud; **Steady Aim**: +30 % damage and more armour penetration for 8 s |
| Brôkhyr Thunderkyn | **Braced Fire**: 35 % faster attacks and more armour penetration for 10 s, but 60 % slower |
| Einhyr Hearthguard | **Teleport Strike**: gone, and there again within 45 m |
| Hernkyn Pioneers | **Pan-spectral Scanner** (always on): uncovers hidden enemies within 45 m. They now keep their distance and shoot |
| Ironkin Steeljack (Guns) | Grenade Launchers or Volkanite Overcharge; **Redline**: 50 % faster attacks for 8 s, but 20 % more damage taken |
| Ironkin Steeljack (Gauntlets) | Grenade Launchers; **Breaching Charge**: up to 35 m, knocks enemies down |
| Sagitaur (both) | **Hit and Run**: 40 % faster and 25 % less damage taken for 6 s |
| Hekaton Land Fortress | Grenade Launchers, Ion Overcharge; **Rolling Bastion** (always on): Kin within 20 m take 10 % less damage |
| High Kâhl | Kindred's Command, Lead from the Front; **High Kâhl's Example** (always on): Kin within 25 m deal 10 % more and take 10 % less damage |
| Einhyr Champion | Exemplar of the Einhyr; equipment: Weight of Grudges, Emergency Teleport Crest, Fire Overwatch |
| Grimnyr | Ancestral Wrath; equipment: Ancestral Wrath: Lightning, Storm of the Fane, Fortify, Interface Echo |
| Brôkhyr Iron-master | Graviton Shot; **Field Repair**: mends a vehicle or building beside him, but not while he has joined a squad; equipment: **Forge-tuned Guns** (Kin near him attack 25 % faster for 10 s), Mining Charge. He is no longer hidden |
| Hernkyn Trailmaster | Trail Kinship (always on); equipment: Coil Surge, Outrun and Outgun, Hold the Trail. His bonus for the Pioneers with him counts for guns too |

Upgrades, research, stratagems and abilities have pictures of the pack's own; none of the Space Marines' is left.

[Wargear of Einhyr Champion, Grimnyr, Iron-master, Trailmaster, Hearthkyn Warriors, Steeljack and Hekaton; research](https://github.com/narfman0/dow4-votann/blob/main/docs/panels.jpg)

## Buildings

| Leagues of Votann | Space Marines building it is a twin of |
|---|---|
| Hearthhold | `bdg_spm_hq*` |
| Hearthkyn Muster Hall | `bdg_spm_production1*` |
| Brôkhyr Forge | `bdg_spm_production2*` |
| Einhyr Armoury | `bdg_spm_production3*` |
| Fane of the Ancestors | `bdg_spm_researchcenter*` |
| Teleport Crest Array | `bdg_spm_redeployment*` |
| Prospect Marker | `bdg_spm_listeningpost*` |
| Core Generator | `bdg_spm_powergenerator*` |
| Seam Tap | `bdg_spm_powernode*` |
| Sentry Gun | `bdg_spm_turretsmall*` |
| Bulwark Emplacement | `bdg_spm_turretlarge*` |

**New in 0.9.0:** the Hearthkyn Muster Hall shows what it does. It is set down piece by piece under welding sparks; while it makes a squad or a walker its fans speed up, the skylights glow
like a forge, two chimneys steam and the lamps beside the gate fill up with the progress; during an upgrade the skylights pulse in cyan; the gate opens with steam and warm light. Looks only,
the other buildings are as before (`OwnEffects = false` in the plugin's config turns it off).

[Hearthkyn Muster Hall: under construction, making a squad, the gate open for it, during an upgrade](https://github.com/narfman0/dow4-votann/blob/main/docs/muster-hall.jpg)

**Resource: Yield.** A Kindred fights for what the ground holds: points taken and posts kept fill the ledger, kills hardly do.

## Squad leaders

| Leader or weapon | Where |
|---|---|
| Theyn | leads Hearthkyn Warriors and Salvagers |
| Hesyr | leads Einhyr Hearthguard, crest on the back |
| Hearthguard with heavy weapon | upgrade weapon of the Hearthguard |
| Rapid-fire Bolters, Ion Blasters, Missile Launcher | upgrades of the Hearthkyn Warriors, the launcher on one of them |
| Theyn with Concussion Gauntlet | upgrade of the Theyn, on foot and with jump pack |
| Beserk leader with Concussion Maul | upgrade of the axe Beserks' leader |
| Heavy Graviton Blast Cannons | upgrade of the Thunderkyn |
| Einhyr Champion with Mass Hammer and Shield, or with the hammer and gun gauntlet | his weapon upgrades; he starts with the axe |
| Steeljack with Heavy Volkanite Disintegrator, Hekaton with Heavy Magna-rail Cannon | their weapon upgrades |

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4Votann-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. Nothing else is needed: from 0.8.0 on the zip adds one folder, `BepInEx/plugins/DoW4Votann/`, with the faction and
   its own copy of the shared plugin. With several factions the newest copy runs for all of them, so the order of unpacking does not
   matter.
3. Pick **Leagues of Votann** in the skirmish lobby's faction list.

**Update:** unpack the new zip over the old one. Up to 0.7.0 all factions lay together in `BepInEx/plugins/DoW4Factions/`. They may stay
there: of a faction that is there twice the newer one is used. Of zips up to 0.7.0 unpack the one with the highest version last.

**Uninstall:** delete `BepInEx/plugins/DoW4Votann/`, and `BepInEx/plugins/DoW4Factions/packs/vot/` if it is there.

## Where the art comes from

The units are fan sculpts made for 3D printing, thinned, coloured, rigged and animated by this project; the Steeljacks and all buildings are its
own designs. Skeletons and most infantry animations are converted from Ultimate Apocalypse. The voices are generated. Makers and pages are in
[CREDITS.md](https://github.com/narfman0/dow4-votann/blob/main/CREDITS.md). The converted sculpts are for non-commercial use only.

## What is in this repository

Data tables (`pack/*.json`), the voice lines (`voices/`) and the scripts that build the art (`art/`), MIT licence. Models, pictures and audio will be
in the release zips only and are not under that licence. The original print files are in neither.

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.

## Screenshots

<!-- shots -->
[Leagues of Votann fighting Orks in a test run](https://github.com/narfman0/dow4-votann/blob/main/docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| [High Kâhl](https://github.com/narfman0/dow4-votann/blob/main/docs/units/high_kahl.jpg)<br>High Kâhl | [Einhyr Champion](https://github.com/narfman0/dow4-votann/blob/main/docs/units/einhyr_champion_axe.jpg)<br>Einhyr Champion | [Grimnyr](https://github.com/narfman0/dow4-votann/blob/main/docs/units/grimnyr.jpg)<br>Grimnyr |
| [Brôkhyr Iron-master](https://github.com/narfman0/dow4-votann/blob/main/docs/units/iron_master.jpg)<br>Brôkhyr Iron-master | [Hernkyn Trailmaster](https://github.com/narfman0/dow4-votann/blob/main/docs/units/trailmaster.jpg)<br>Hernkyn Trailmaster | [Hearthkyn Warriors](https://github.com/narfman0/dow4-votann/blob/main/docs/units/hearthkyn.jpg)<br>Hearthkyn Warriors |
| [Theyn](https://github.com/narfman0/dow4-votann/blob/main/docs/units/theyn.jpg)<br>Theyn | [Hearthkyn Warriors (Blasters)](https://github.com/narfman0/dow4-votann/blob/main/docs/units/hearthkyn_blaster.jpg)<br>Hearthkyn Warriors (Blasters) | [Hearthkyn Salvagers](https://github.com/narfman0/dow4-votann/blob/main/docs/units/salvager.jpg)<br>Hearthkyn Salvagers |
| [Hearthkyn Rail Rifles](https://github.com/narfman0/dow4-votann/blob/main/docs/units/hearthkyn_rail.jpg)<br>Hearthkyn Rail Rifles | [Hearthkyn Salvagers (Jump Packs)](https://github.com/narfman0/dow4-votann/blob/main/docs/units/salvager_jump.jpg)<br>Hearthkyn Salvagers (Jump Packs) | [Cthonian Beserks (Axes)](https://github.com/narfman0/dow4-votann/blob/main/docs/units/beserk.jpg)<br>Cthonian Beserks (Axes) |
| [Cthonian Beserks (Gauntlets)](https://github.com/narfman0/dow4-votann/blob/main/docs/units/beserk_gauntlet.jpg)<br>Cthonian Beserks (Gauntlets) | [Brôkhyr Thunderkyn](https://github.com/narfman0/dow4-votann/blob/main/docs/units/thunderkyn.jpg)<br>Brôkhyr Thunderkyn | [Einhyr Hearthguard](https://github.com/narfman0/dow4-votann/blob/main/docs/units/hearthguard.jpg)<br>Einhyr Hearthguard |
| [Hernkyn Pioneers](https://github.com/narfman0/dow4-votann/blob/main/docs/units/pioneer.jpg)<br>Hernkyn Pioneers | [Ironkin Steeljack (Guns)](https://github.com/narfman0/dow4-votann/blob/main/docs/units/steeljack.jpg)<br>Ironkin Steeljack (Guns) | [Ironkin Steeljack (Gauntlets)](https://github.com/narfman0/dow4-votann/blob/main/docs/units/steeljack_gauntlet.jpg)<br>Ironkin Steeljack (Gauntlets) |
| [Sagitaur (Autocannon)](https://github.com/narfman0/dow4-votann/blob/main/docs/units/sagitaur.jpg)<br>Sagitaur (Autocannon) | [Sagitaur (Beamer)](https://github.com/narfman0/dow4-votann/blob/main/docs/units/sagitaur_beamer.jpg)<br>Sagitaur (Beamer) | [Hekaton Land Fortress](https://github.com/narfman0/dow4-votann/blob/main/docs/units/hekaton.jpg)<br>Hekaton Land Fortress |
| [Einhyr Champion: Mass Hammer and Shield](https://github.com/narfman0/dow4-votann/blob/main/docs/units/einhyr_champion_hammer.jpg)<br>Einhyr Champion: Mass Hammer and Shield | [Hearthkyn Warriors: Ion Blasters](https://github.com/narfman0/dow4-votann/blob/main/docs/units/hearthkyn_ion.jpg)<br>Hearthkyn Warriors: Ion Blasters | [Beserk Leader: Concussion Maul](https://github.com/narfman0/dow4-votann/blob/main/docs/units/beserk_maul.jpg)<br>Beserk Leader: Concussion Maul |
| [Thunderkyn: Heavy Graviton Blast Cannons](https://github.com/narfman0/dow4-votann/blob/main/docs/units/thunderkyn_heavy.jpg)<br>Thunderkyn: Heavy Graviton Blast Cannons | [Steeljack: Heavy Volkanite Disintegrator](https://github.com/narfman0/dow4-votann/blob/main/docs/units/steeljack_disintegrator.jpg)<br>Steeljack: Heavy Volkanite Disintegrator | [Hekaton: Heavy Magna-rail Cannon](https://github.com/narfman0/dow4-votann/blob/main/docs/units/hekaton_rail.jpg)<br>Hekaton: Heavy Magna-rail Cannon |

### Building pictures

| | | |
|---|---|---|
| [Hearthhold](https://github.com/narfman0/dow4-votann/blob/main/docs/buildings/bld_hq.jpg)<br>Hearthhold | [Hearthkyn Muster Hall](https://github.com/narfman0/dow4-votann/blob/main/docs/buildings/bld_barracks.jpg)<br>Hearthkyn Muster Hall | [Brôkhyr Forge](https://github.com/narfman0/dow4-votann/blob/main/docs/buildings/bld_machine_shrine.jpg)<br>Brôkhyr Forge |
| [Einhyr Armoury](https://github.com/narfman0/dow4-votann/blob/main/docs/buildings/bld_hall.jpg)<br>Einhyr Armoury | [Fane of the Ancestors](https://github.com/narfman0/dow4-votann/blob/main/docs/buildings/bld_librarium.jpg)<br>Fane of the Ancestors | [Teleport Crest Array](https://github.com/narfman0/dow4-votann/blob/main/docs/buildings/bld_teleporter.jpg)<br>Teleport Crest Array |
| [Prospect Marker](https://github.com/narfman0/dow4-votann/blob/main/docs/buildings/bld_listening_post.jpg)<br>Prospect Marker | [Core Generator](https://github.com/narfman0/dow4-votann/blob/main/docs/buildings/bld_generator.jpg)<br>Core Generator | [Seam Tap](https://github.com/narfman0/dow4-votann/blob/main/docs/buildings/bld_powernode.jpg)<br>Seam Tap |
| [Sentry Gun](https://github.com/narfman0/dow4-votann/blob/main/docs/buildings/bld_turret.jpg)<br>Sentry Gun | [Bulwark Emplacement](https://github.com/narfman0/dow4-votann/blob/main/docs/buildings/bld_bunker.jpg)<br>Bulwark Emplacement |  |
<!-- /shots -->

## State on 2026-12-29

- **Models:** 36, all photographed in the game. Every unit and commander was filmed walking and fighting; falling and lying dead was filmed for
  Hearthkyn, Theyn, axe Beserks and the High Kâhl, the others were checked outside the game.
- **Skirmish AI:** two check matches **won** in 3 and 4 minutes (this faction on VeryHard with two stock allies against three VeryEasy opponents, one
  map). An even match, all six armies on VeryHard, was still undecided when the test
  stopped after 15 minutes. The Space Marine AI this one is built on trains few squads
  (12 in that match, the others 31 to 134): do not expect a hard opponent.
- **Numbers:** slower, tougher and dearer than the Space Marines. In 192 squad fights in the game against the four stock factions, at equal
  money, 1 % stronger early and 5 % stronger late (± 5). That was before the new abilities; the simulator puts the
  pack at +1 % with them (stock Space Marines +4 %). The axe Beserks cost 8 % more since.
- **Resource:** **Yield**, mostly from taking and holding points.
- **Voices:** 572 generated lines in 15 sets; the log of a test match shows them playing, no person has judged them yet.
- **Colours:** eight schemes; the game's Army Painter lists the faction, recolours it and saves an own scheme.
- **Interface:** copper, seen on a stock map with the pack picked in the lobby.
- **Known:** muzzle flashes of the infantry sit where the Space Marine unit's gun would be; Steeljacks and vehicles fire from their own barrels
  since 0.6.0. Some weapons dip into the ground in a swing. There is no advisor voice.

Not tested: voices by ear. Loading a save works: one made in 0.5.0 loaded in 0.6.0 on 2026-12-31.
