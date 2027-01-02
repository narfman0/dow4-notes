<!-- Copy of ~/workspace/dow4-custodes/README.md. Edit the source, then run tools/sync.py. -->

# Adeptus Custodes for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Adeptus Custodes** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. Its AI won its check match.

<!-- base -->
[Adeptus Custodes: units and buildings in the game](https://github.com/narfman0/dow4-custodes/blob/main/docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Trajann Valoris | `unit_spm_primarch_lion` | Captain-General of the Ten Thousand, bearer of the Watcher's Axe. |
| Shield-Captain | `unit_spm_phoboscptuniq_default` | Master of the stances, sent ahead of the host. |
| Allarus Shield-Captain | `unit_spm_termcptuniq_default` | Strikes from golden light in Allarus plate. |
| Shield-Captain on Dawneagle Jetbike | `unit_spm_chaplainuniq_default` | Leads the charge from the saddle. |
| Knight-Centura | `unit_spm_chflibruniq_default` | Sister of Silence whose presence smothers the warp. |

## Units

| Adeptus Custodes | Space Marines unit it is a twin of |
|---|---|
| Prosecutors | `unit_spm_infiltrat*` |
| Custodian Guard | `unit_spm_intercessor*` |
| Custodian Guard (Pyrithite Spears) | `unit_spm_infernus*` |
| Vigilators | `unit_spm_asintercessor*` |
| Venatari Custodians | `unit_spm_asintjumppack*` |
| Custodian Guard (Sentinel Blades) | `unit_spm_bladeguard*` |
| Sagittarum Guard | `unit_spm_eliminator*` |
| Custodian Wardens | `unit_spm_eradic*` |
| Allarus Custodians | `unit_spm_terminator*` |
| Vertus Praetors | `unit_spm_outrider*` |
| Contemptor-Achillus Dreadnought | `unit_spm_dreadnoughtrdm*` |
| Telemon Heavy Dreadnought | `unit_spm_invictor*` |
| Pallas Grav-Attack | `unit_spm_gladiator_reaper*` |
| Caladius Grav-Tank | `unit_spm_gladiator_valiant*` |
| Coronus Grav-Carrier (carries two squads) | `unit_spm_repulsorexec*` |
| Trajann Valoris | `unit_spm_primarch*` |
| Allarus Shield-Captain | `unit_spm_termcptuniq*` |
| Shield-Captain | `unit_spm_phoboscptuniq*` |
| Knight-Centura | `unit_spm_chflibruniq*` |
| Shield-Captain on Dawneagle Jetbike | `unit_spm_chaplainuniq*` |

**New in 0.7.0:** the Custodian Guard (Pyrithite Spears) are on sale, in the Hall of Guardians beside the Custodian Guard: 320 requisition, no power, 15 seconds. They burn whole squads from close by and have nothing to buy; commanders can join them. Up to 0.6.0 no building made
them. Computer players buy them too.

## Transports

*New in 0.7.0.* The Coronus Grav-Carrier carries two squads, commanders on foot included. Select infantry and right-click on the transport to board; its button
"Unload" lets everybody out. A squad inside keeps its card in the unit bar, grey, and nobody shoots from inside. When the transport is destroyed,
its passengers are thrown out with 40 % less health. Vehicles, walkers, Vertus Praetors and the Shield-Captain on Dawneagle Jetbike stay outside. Since 0.9.0 computer
players from Medium up use them too: they load fresh squads at the base, drive to the front and let them out about 40 m before the enemy.

## Abilities

*New in 0.6.0. Tested in matches on 2026-12-30.* The Custodes hold their ground in plain sight, the
Silent Sisters smother the enemy. The new abilities are built from abilities of the stock game (all factions) with own numbers, names and texts; their sounds and most of their effects are stock. Since 0.8.0 a unit glows while one of them runs, the faction's shots and hits have colours of their own, and damaged vehicles and buildings smoke and burn (`OwnEffects = false` in the plugin's config turns this off). **New** ones are in bold.

| Who | Ability |
|---|---|
| Prosecutors | Shrouding (unseen from a distance); **Null Grenades**; equipment: Thoughtmark Signals (more Vigilance) or Vigil Medicae (lost members come back) |
| Custodian Guard | **Golden Vigil**: Custodes within 20 m deal 15 % more damage for 8 s; Searing Shot with one of the leader's weapons |
| Custodian Guard (Pyrithite Spears) (new in 0.7.0) | **Purging Heat**: +25 % damage and more armour penetration for 8 s |
| Vigilators | They fight with their greatblades and no longer shoot; **Silent Advance**: +40 % speed and +15 % damage for 8 s |
| Venatari Custodians | Venatari Harness (jump) |
| Custodian Guard (Sentinel Blades) | **Praesidium Shields** (always on): Custodes within 20 m take 10 % less damage |
| Sagittarum Guard | **Adrastus Salvo**: 35 % faster attacks for 8 s. They are no longer hidden |
| Custodian Wardens | **Warden's Oath**: 35 % less damage taken for 8 s |
| Allarus Custodians | **Teleport Strike**: gone, and there again within 45 m |
| Vertus Praetors | **Run Them Down** (always on): +50 % damage to retreating enemies |
| Contemptor-Achillus | **Dreadspear Charge** (up to 35 m, knocks down) or Las-Pulser: Overcharge, by weapon |
| Telemon | Spiculus Launcher |
| Pallas | **Hit and Run**: +40 % speed and 25 % less damage taken for 6 s |
| Caladius, Coronus | **Flare Shield**: 35 % less damage taken for 8 s; the Coronus also Plasma Overcharge |
| Trajann Valoris | Captain-General's Command, Golden Onslaught (charge); **Moment Shackle**: enemies within 20 m nearly stand still for 5 s |
| Shield-Captain | Executioner Shot; equipment: **Kaptaris Stance** (units within 30 m take 25 % less damage for 10 s), Null Charge, Pyrithite Blast. He is no longer hidden and has double health |
| Allarus Shield-Captain | Wrath of the Ten Thousand; equipment: Emperor's Judgement, Emergency Teleport Reserve, Fire Overwatch |
| Shield-Captain on Dawneagle | Golden Example (always on); equipment: Interceptor Charge, Dacatarai Stance, Unwavering Sentinel |
| Knight-Centura | **Culling Stroke** (kills one member of a squad) or, bought, **Culling Stroke: Sweep** (area damage, knocks down); equipment: **Null Aegis** (enemies within 30 m deal 35 % less damage for 10 s), **Creeping Dread** (they take 20 % more). No psychic attacks any more |

[Wargear of Knight-Centura, Allarus Shield-Captain and Shield-Captain; Hall of Guardians; Trajann, Shield-Captain on Dawneagle, Sentinel Blades, Wardens](https://github.com/narfman0/dow4-custodes/blob/main/docs/panels.jpg)

The Custodian Guard's leader, the Allarus Custodians and the Allarus Shield-Captain carry the weapon you buy for them; with it the Guard's leader puts the Vexilla away.

Upgrades, research, stratagems and abilities have pictures of the pack's own, buildings their own cards; none of the Space Marines' is left.

## Buildings

| Adeptus Custodes | Space Marines building it is a twin of |
|---|---|
| Golden Bastion | `bdg_spm_hq*` |
| Hall of Guardians | `bdg_spm_production1*` |
| Forge of the Ten Thousand | `bdg_spm_production2*` |
| Hall of Armouries | `bdg_spm_production3*` |
| Archivum | `bdg_spm_researchcenter*` |
| Teleportarium | `bdg_spm_redeployment*` |
| Listening Post | `bdg_spm_listeningpost*` |
| Plasma Generator | `bdg_spm_powergenerator*` |
| Power Node | `bdg_spm_powernode*` |
| Sentinel Turret | `bdg_spm_turretsmall*` |
| Auric Bunker | `bdg_spm_turretlarge*` |

## Squad leaders

Leaders stand out from their squads by white plumes, bare heads or other weapons.

| Squad | Its leader |
|---|---|
| Custodian Guard | carries the Vexilla, the winged banner |
| Custodian Guard (Sentinel Blades), Sagittarum Guard | bare-headed |
| Custodian Wardens | Castellan Axe and Misericordia dagger |
| Venatari Custodians | white skull helmet and white wing crests |
| Allarus Custodians | bare-headed, white plume, Castellan Axe |
| Prosecutors | face mask and tall white plume |
| Vigilators | plumed helmet |

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4Custodes-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. Nothing else is needed: from 0.8.0 on the zip adds one folder, `BepInEx/plugins/DoW4Custodes/`, with the faction and
   its own copy of the shared plugin. With several factions the newest copy runs for all of them, so the order of unpacking does not
   matter.
3. Pick **Adeptus Custodes** in the skirmish lobby's faction list.

**Update:** unpack the new zip over the old one. Up to 0.7.0 all factions lay together in `BepInEx/plugins/DoW4Factions/`. They may stay
there: of a faction that is there twice the newer one is used. Of zips up to 0.7.0 unpack the one with the highest version last.

**Uninstall:** delete `BepInEx/plugins/DoW4Custodes/`, and `BepInEx/plugins/DoW4Factions/packs/cus/` if it is there.

## Where the art comes from

The units are fan sculpts made for 3D printing, thinned, coloured, rigged and animated by this project. Skeletons, most animations, the
buildings and the voices are converted from Ultimate Apocalypse. None of it is ours: makers, pages and licences are in
[CREDITS.md](https://github.com/narfman0/dow4-custodes/blob/main/CREDITS.md). The converted sculpts are for non-commercial use only.

## What is in this repository

Data tables (`pack/*.json`) and the fitting scripts (`art/`), MIT licence. Models, pictures and audio are in the release zips only and are not
under that licence. The original print files are in neither.

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.

## Screenshots

<!-- shots -->
[Adeptus Custodes fighting Orks in a test run](https://github.com/narfman0/dow4-custodes/blob/main/docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| [Trajann Valoris](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/trajann.jpg)<br>Trajann Valoris | [Shield-Captain](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/shield_captain.jpg)<br>Shield-Captain | [Allarus Shield-Captain](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/allarus_captain_spear.jpg)<br>Allarus Shield-Captain |
| [Shield-Captain on Dawneagle Jetbike](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/dawneagle_captain.jpg)<br>Shield-Captain on Dawneagle Jetbike | [Knight-Centura](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/knight_centura.jpg)<br>Knight-Centura | [Custodian Guard](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/custodian_guard.jpg)<br>Custodian Guard |
| [Custodian Guard leader with the Vexilla](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/guard_vexilla.jpg)<br>Custodian Guard leader with the Vexilla | [Custodian Guard (Pyrithite Spears)](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/guard_pyrithite.jpg)<br>Custodian Guard (Pyrithite Spears) | [Custodian Guard (Sentinel Blades)](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/custodian_sentinel.jpg)<br>Custodian Guard (Sentinel Blades) |
| [Leader of the Sentinel Blades](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/sentinel_leader.jpg)<br>Leader of the Sentinel Blades | [Custodian Wardens](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/custodian_warden.jpg)<br>Custodian Wardens | [Leader of the Custodian Wardens](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/warden_leader.jpg)<br>Leader of the Custodian Wardens |
| [Sagittarum Guard](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/sagittarum.jpg)<br>Sagittarum Guard | [Leader of the Sagittarum Guard](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/sagittarum_leader.jpg)<br>Leader of the Sagittarum Guard | [Venatari Custodians](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/venatari.jpg)<br>Venatari Custodians |
| [Leader of the Venatari](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/venatari_leader.jpg)<br>Leader of the Venatari | [Allarus Custodians](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/allarus.jpg)<br>Allarus Custodians | [Leader of the Allarus](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/allarus_leader.jpg)<br>Leader of the Allarus |
| [Prosecutors](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/prosecutor.jpg)<br>Prosecutors | [Leader of the Prosecutors](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/prosecutor_leader.jpg)<br>Leader of the Prosecutors | [Vigilators](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/vigilator.jpg)<br>Vigilators |
| [Leader of the Vigilators](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/vigilator_leader.jpg)<br>Leader of the Vigilators | [Vertus Praetors](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/praetor.jpg)<br>Vertus Praetors | [Contemptor-Achillus Dreadnought](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/achillus.jpg)<br>Contemptor-Achillus Dreadnought |
| [Telemon Heavy Dreadnought](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/telemon.jpg)<br>Telemon Heavy Dreadnought | [Pallas Grav-Attack](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/pallas.jpg)<br>Pallas Grav-Attack | [Caladius Grav-Tank](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/caladius.jpg)<br>Caladius Grav-Tank |
| [Coronus Grav-Carrier](https://github.com/narfman0/dow4-custodes/blob/main/docs/units/coronus.jpg)<br>Coronus Grav-Carrier |  |  |

### Building pictures

| | | |
|---|---|---|
| [Golden Bastion](https://github.com/narfman0/dow4-custodes/blob/main/docs/buildings/bld_hq.jpg)<br>Golden Bastion | [Hall of Guardians](https://github.com/narfman0/dow4-custodes/blob/main/docs/buildings/bld_barracks.jpg)<br>Hall of Guardians | [Forge of the Ten Thousand](https://github.com/narfman0/dow4-custodes/blob/main/docs/buildings/bld_machine_shrine.jpg)<br>Forge of the Ten Thousand |
| [Hall of Armouries](https://github.com/narfman0/dow4-custodes/blob/main/docs/buildings/bld_hall.jpg)<br>Hall of Armouries | [Archivum](https://github.com/narfman0/dow4-custodes/blob/main/docs/buildings/bld_librarium.jpg)<br>Archivum | [Teleportarium](https://github.com/narfman0/dow4-custodes/blob/main/docs/buildings/bld_teleporter.jpg)<br>Teleportarium |
| [Listening Post](https://github.com/narfman0/dow4-custodes/blob/main/docs/buildings/bld_listening_post.jpg)<br>Listening Post | [Plasma Generator](https://github.com/narfman0/dow4-custodes/blob/main/docs/buildings/bld_generator.jpg)<br>Plasma Generator | [Power Node](https://github.com/narfman0/dow4-custodes/blob/main/docs/buildings/bld_powernode.jpg)<br>Power Node |
| [Sentinel Turret](https://github.com/narfman0/dow4-custodes/blob/main/docs/buildings/bld_turret.jpg)<br>Sentinel Turret | [Auric Bunker](https://github.com/narfman0/dow4-custodes/blob/main/docs/buildings/bld_bunker.jpg)<br>Auric Bunker |  |
<!-- /shots -->

## State on 2026-12-29

- **Models:** 39, all photographed in the game; every unit but the Coronus also filmed in battle, squad leaders included.
- **Skirmish AI:** check match **won** in about 5 minutes (this faction on VeryHard with two stock allies against three VeryEasy opponents,
  one map). In even matches, all six armies on VeryHard, one was decided: a loss after 11 minutes. On Medium the Space Marine AI this one is built on
  builds very little: pick VeryHard for a Custodes opponent.
- **Numbers:** fewer, tougher and dearer warriors than the Space Marines, on paper 2 to 5 % more army for the same money.
- **Resource:** **Vigilance**: the Ten Thousand are strongest where they stand watch: ground held is ground sworn to the Emperor.
- **Colours:** seven schemes, and the game's Army Painter works on every model.
- **Knight-Centura** shares the Vigilators' sculpt in other colours; the Coronus was photographed, not filmed.
- **Since 0.6.0:** the leaders of the Vigilators and the Prosecutors and the Sagittarum Guard have a neck; their helmets
  floated above the collar.
- **Since 0.7.0** (after a player's report on 0.5.0): Custodes stand taller than Space Marines, the Telemon taller than a
  Redemptor and with a real stride; swords and greatblades are in the right hand; the Contemptor's blows keep one speed and its flashes go with a blow of its spear;
  the Sagittarum Guard is rebuilt; infantry fires from its own barrels; the Teleportarium sets squads down by teleport, not by gunship.
  What was checked: [custodes-feedback.md](https://github.com/narfman0/dow4-factions/blob/main/docs/custodes-feedback.md).
- **Interface:** gold and red, seen on a stock map with the pack picked in the lobby.

Not tested: voices by ear. Loading a save works: one made in 0.5.0 loaded in 0.6.0 on 2026-12-31.
