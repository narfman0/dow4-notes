<!-- Copy of ~/workspace/dow4-chaos/README.md. Edit the source, then run tools/sync.py. -->

# Chaos Space Marines for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Chaos Space Marines** as its own entry in the
skirmish lobby, playing on the Space Marines rules. Single-player skirmish only.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches; nobody has played it by hand yet. Its models have normal, metal, glow and occlusion maps since 0.2.0. See [State on 2026-12-25](#state-on-2026-12-25).

<!-- base -->
[Chaos Space Marines: units and buildings in the game](https://github.com/narfman0/dow4-chaos/blob/main/docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Chaos Lord | `unit_spm_termcptuniq_default` | Warlord of the traitor legions. |
| Sorcerer | `unit_spm_chflibruniq_default` | Master of the warp. |
| Icon Bearer | `unit_spm_chaplainuniq_default` | Carries the warband's icon into battle. |
| Aspiring Champion | `unit_spm_phoboscptuniq_default` | Raider captain. |

### Abaddon the Despoiler: bought during the match

Warmaster of Chaos, with the Talon of Horus and Drach'nyen (Primarch rules, `unit_spm_primarch_lion`).

He is not on the lobby's commander list. Pick one of the commanders above; in the match your headquarters, the Desecrated Stronghold,
sells Abaddon too, so you can have both on the field, one of each. His button is there from the start but stays grey until you own an
**upgraded Daemon Pit**; its text says so. He costs 1200 requisition and 150 power, takes 45 seconds, and while he lives he takes 20
population and 90 requisition a minute. If he falls, you can buy him again for the same price (is the headquarters still selected, select
something else first, or his button may stay grey). Computer players save for him and buy him too, from Medium up; Easy and Very Easy
do not get him.

This is so since 0.6.0. In 0.5.0 he cost 700 requisition and 60 power, could be bought from the start, and computer players did not
get him.

## Units

| Chaos Space Marines | Space Marines unit it is a twin of |
|---|---|
| Cultists | `unit_spm_infiltrat*` |
| Chaos Space Marines | `unit_spm_intercessor*` |
| Plague Marines | `unit_spm_infernus*` |
| Khorne Berzerkers | `unit_spm_asintercessor*` |
| Raptors | `unit_spm_asintjumppack*` |
| Possessed Marines | `unit_spm_bladeguard*` |
| Noise Marines | `unit_spm_eliminator*` |
| Havocs | `unit_spm_eradic*` |
| Chaos Terminators | `unit_spm_terminator*` |
| Chaos Bikers | `unit_spm_outrider*` |
| Chaos Dreadnought | `unit_spm_dreadnoughtrdm*` |
| Defiler | `unit_spm_invictor*` |
| Chaos Predator | `unit_spm_gladiator_reaper*` |
| Chaos Vindicator | `unit_spm_gladiator_valiant*` |
| Chaos Land Raider (carries two squads) | `unit_spm_repulsorexec*` |
| Chaos Rhino (carries two squads) | extra unit, on sale in the first vehicle building |
| Daemon Prince | `unit_spm_primarch*` |
| Abaddon the Despoiler | bought in the match, `unit_spm_primarch_lion` |
| Chaos Lord | `unit_spm_termcptuniq*` |
| Sorcerer | `unit_spm_chflibruniq*` |
| Icon Bearer | `unit_spm_chaplainuniq*` |
| Aspiring Champion | `unit_spm_phoboscptuniq*` |

**Not in 0.6.0:** Plague Marines are on sale, in the Chaos Temple beside the Chaos Space Marines: 320 requisition, no power, 15 seconds. They burn whole squads from close by and have nothing to buy; commanders can join them. Up to 0.6.0 no building made
them. Computer players do not buy them yet. It needs a shared plugin newer than 0.6.0.

## Transports

Not in 0.6.0. The Chaos Land Raider carries two squads, commanders on foot included. Select infantry and right-click on the transport to board; its button
"Unload" lets everybody out. A squad inside keeps its card in the unit bar, grey, and nobody shoots from inside. When the transport is destroyed,
its passengers are thrown out with 40 % less health. Vehicles, walkers, Chaos Bikers stay outside. The computer player
does not load its transports.

New beside it: the **Chaos Rhino**, 280 requisition, 20 power, 20 seconds, from the first vehicle building, without its upgrade. It carries two squads, is faster than the
tanks and lightly armoured, and has only a combi-bolter against infantry. The computer player does not buy it. It needs a shared plugin newer than 0.6.0.

## Abilities

*New in 0.6.0; it needs the shared plugin 0.6.0, so update both together. Tested in matches on 2026-12-30.* Every unit has abilities that fit the Traitor Legions, and Chaos buys
power at a price: some of them make the unit easier to hurt. They are built from abilities of the stock game (all factions) with own numbers, names
and texts; their effects and sounds are stock. **New** ones are in bold.

| Who | Ability |
|---|---|
| Cultists | Shroud of Shadow (unseen from a distance); equipment: Praise the Dark Gods (more Dark Glory) or Fresh Converts (lost members come back) |
| Chaos Space Marines | Frag Grenades; **Dark Bargain**: +30 % damage and more armour penetration for 8 s, but 15 % more damage taken |
| Plague Marines (not in 0.6.0) | Frag Grenades; **Unfeeling March**: 30 % less damage taken for 10 s, but 30 % slower |
| Khorne Berzerkers | **Blood Rage**: +25 % damage and 25 % faster for 8 s |
| Raptors | Jump Pack Assault |
| Possessed Marines | **Warp-Knit Flesh** (always on): badly hurt, the squad heals |
| Noise Marines | **Wall of Noise**: enemies within 45 m are slower and deal less damage for 8 s. They are no longer invisible from a distance |
| Havocs | **Braced Fire**: 35 % faster fire and more armour penetration for 10 s, but much slower on their feet |
| Chaos Terminators | **Warp Step**: gone, and there again within 45 m |
| Chaos Bikers | **Run Them Down** (always on): +50 % damage to retreating enemies |
| Chaos Dreadnought | Frag Launcher or Plasma Cannon: Overcharge; **Fire Frenzy**: 50 % faster attacks for 8 s, but 20 % more damage taken |
| Defiler | Frag Launcher; **Claw Rush**: a charge of up to 35 m that knocks enemies down |
| Chaos Predator, Chaos Vindicator | **Smoke Launchers**: 35 % less damage taken for 8 s |
| Chaos Land Raider | Frag Launcher, Plasma Destroyer Overcharge |
| Abaddon the Despoiler | Warmaster's Command, Despoiler's Onslaught; **Warmaster's Will** (always on): Chaos units near him deal 10 % more and take 10 % less damage |
| Chaos Lord | Call to Slaughter; equipment: Dread Presence, Warp Withdrawal, Fire Overwatch with the autocannon |
| Sorcerer | Doombolt; equipment: Warp Lightning, Chains of Torment, Warp Shield |
| Icon Bearer | Icon of the Dark Gods (always on); equipment: **Gather the Faithful** (calls a squad of Cultists), Dark Sermon, Litany of Endurance |
| Aspiring Champion | Killing Shot, Shroud of Shadow; equipment: Blight Charge |

Upgrades, research, stratagems and abilities have pictures of the pack's own; none of the Space Marines' is left.

A bought weapon is seen on the model: the Terminators' autocannon and heavy flamer, the Dreadnought's plasma cannon, the Chaos Lord's daemon maul
and autocannon.

[Chaos units and commanders with their ability buttons](https://github.com/narfman0/dow4-chaos/blob/main/docs/abilities.jpg)

*From a test match, 2026-12-30.*

## Buildings

| Chaos Space Marines | Space Marines building it is a twin of |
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

## Screenshots

<!-- shots -->
[Chaos Space Marines fighting Orks in a test run](https://github.com/narfman0/dow4-chaos/blob/main/docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| [Abaddon the Despoiler](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/abaddon.jpg)<br>Abaddon the Despoiler | [Chaos Lord](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/lord.jpg)<br>Chaos Lord | [Sorcerer](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/sorcerer.jpg)<br>Sorcerer |
| [Aspiring Champion](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/champion.jpg)<br>Aspiring Champion | [Daemon Prince](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/daemon_prince.jpg)<br>Daemon Prince | [Cultists](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/cultist.jpg)<br>Cultists |
| [Chaos Space Marines](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/chaos_marine.jpg)<br>Chaos Space Marines | [Squad champion](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/aspiring_champion.jpg)<br>Squad champion | [Plague Marines](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/plague_marine.jpg)<br>Plague Marines |
| [Khorne Berzerkers](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/berzerker.jpg)<br>Khorne Berzerkers | [Berzerker champion](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/berzerker_champion.jpg)<br>Berzerker champion | [Noise Marines](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/noise_marine.jpg)<br>Noise Marines |
| [Havocs](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/havoc.jpg)<br>Havocs | [Possessed Marines](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/possessed.jpg)<br>Possessed Marines | [Raptors](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/raptor.jpg)<br>Raptors |
| [Chaos Terminators](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/terminator.jpg)<br>Chaos Terminators | [Chaos Bikers](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/biker.jpg)<br>Chaos Bikers | [Chaos Dreadnought](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/dreadnought.jpg)<br>Chaos Dreadnought |
| [Defiler](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/defiler.jpg)<br>Defiler | [Chaos Predator](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/predator.jpg)<br>Chaos Predator | [Chaos Land Raider](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/land_raider.jpg)<br>Chaos Land Raider |
| [Chaos Vindicator](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/vindicator.jpg)<br>Chaos Vindicator | [Icon Bearer](https://github.com/narfman0/dow4-chaos/blob/main/docs/units/apostle.jpg)<br>Icon Bearer |  |

### Building pictures

| | | |
|---|---|---|
| [Desecrated Stronghold](https://github.com/narfman0/dow4-chaos/blob/main/docs/buildings/bld_hq.jpg)<br>Desecrated Stronghold | [Chaos Temple](https://github.com/narfman0/dow4-chaos/blob/main/docs/buildings/bld_temple.jpg)<br>Chaos Temple | [Machine Pit](https://github.com/narfman0/dow4-chaos/blob/main/docs/buildings/bld_machine_pit.jpg)<br>Machine Pit |
| [Daemon Pit](https://github.com/narfman0/dow4-chaos/blob/main/docs/buildings/bld_daemon_pit.jpg)<br>Daemon Pit | [Sacrificial Circle](https://github.com/narfman0/dow4-chaos/blob/main/docs/buildings/bld_circle.jpg)<br>Sacrificial Circle | [Warp Gate](https://github.com/narfman0/dow4-chaos/blob/main/docs/buildings/bld_warpgate.jpg)<br>Warp Gate |
| [Dreadclaw](https://github.com/narfman0/dow4-chaos/blob/main/docs/buildings/bld_dreadclaw.jpg)<br>Dreadclaw | [Listening Post](https://github.com/narfman0/dow4-chaos/blob/main/docs/buildings/bld_listening_post.jpg)<br>Listening Post | [Listening Post (fully upgraded)](https://github.com/narfman0/dow4-chaos/blob/main/docs/buildings/bld_listening_post_3.jpg)<br>Listening Post (fully upgraded) |
| [Plasma Generator](https://github.com/narfman0/dow4-chaos/blob/main/docs/buildings/bld_generator.jpg)<br>Plasma Generator | [Power Node](https://github.com/narfman0/dow4-chaos/blob/main/docs/buildings/bld_power_node.jpg)<br>Power Node | [Heavy Bolter Turret](https://github.com/narfman0/dow4-chaos/blob/main/docs/buildings/bld_turret.jpg)<br>Heavy Bolter Turret |
| [Hellfire Tower](https://github.com/narfman0/dow4-chaos/blob/main/docs/buildings/bld_tower.jpg)<br>Hellfire Tower |  |  |
<!-- /shots -->

## State on 2026-12-25

- **Models:** 40; all 24 unit models photographed on 2026-12-28, the 15 buildings and the rest on 2026-12-26.
- **Abaddon** (since 2026-12-28): one AI match won with him. Since 0.6.0 computer players from Medium up buy him too.
  He is a 3D-print sculpt by **Alexander Domenech Muñoz**. Changed by this project: reduced for the game, coloured, given a skeleton and
  animations. The sculpt stays Alexander Domenech Muñoz's and is not under this repository's licence: ask the maker before using it for anything else.
  In the Army Painter he keeps his own colours in every scheme.
- **Skirmish AI:** last test match **won** (the pack on VeryHard with two stock allies against three VeryEasy opponents, one map, about ten minutes): 16 structures, 3 production buildings, 2 upgrade stages, 9 units of 5 kinds.
- **Resource:** **Dark Glory** (in the command point slot; pays for stratagems). Earned from kills and ground taken: per kill 0.03 a model, 0.2 a vehicle, 0.15 a building, 0.05 a manned building, 0.4 a hero; 0.4 for each point captured. The donor's own income is off for this faction. The numbers live in `pack/pack.json` (`resource`) and nowhere else. They were scaled so the faction lands where its donor does after ten minutes; the last check match ended at 5.3 command points. One match is a range check, not proof of balance.
- **Lobby number:** `value` in `pack/pack.json` is a wish. The plugin hands the numbers out when the game starts and moves the faction to a free one if another mod holds it.

Open:

- Nobody has played this faction by hand yet: everything here is from AI matches and showcase runs.
- Black parts on: `bld_warpgate`.
- The match picture is from before the last AI fixes.
- The AI upgrades its production buildings only in some matches, which thins its unit variety.
- Not judged yet: animations in motion, voices by ear, unit pictures in the HUD, stratagem and ability names on screen.

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4Chaos-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. It holds the shared plugin and this pack (`BepInEx/plugins/DoW4Factions/packs/csm/`). The zips of
   several factions go over each other; unpack the one with the highest version last, because each brings its own plugin.
3. Pick **Chaos Space Marines** in the skirmish lobby's faction list.

The download brings the faction's models, unit pictures and voices since 0.3.1 (0.3.0 and older hold code and tables only, so
the faction looks and sounds like the one whose rules it uses). They are converted from Ultimate Apocalypse, the mods it carries
and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## Better models, if you own Battlesector or Space Marine 2

`python better_models.py` makes better models from your own copy of these games:

| Your game | Units |
|---|---|
| Warhammer 40,000: Space Marine 2 | 8: Chaos Marine, Havoc, Berzerker, Raptor, Terminator, Dreadnought, Sorcerer, Cultist |
| Warhammer 40,000: Battlesector with its Daemons of Khorne DLC | 1: Daemon Prince |

They are painted in this pack's black and gold. The Terminator, Dreadnought and Sorcerer are Thousand Sons there, so
their shapes stay Egyptian. Squad leaders and all other units keep the pack's models. The conversion takes about seven
minutes.

The script finds the games through Steam, asks before it does anything, and puts the models into this pack's
`models/override/` folder in the game. `--check` only looks, `--remove` brings the pack's own models back, `--without
sm2` or `--without battlesector` leaves a game out. It needs Python 3 and
[dow4-factions](https://github.com/narfman0/dow4-factions) cloned next to this repository. Space Marine 2 also needs its
free Mod Tools (in Steam under Tools) and the .NET 8 SDK.

Nothing of either game is in this repository. Their licences (Battlesector: section 3.4 of the End Users Agreement in
its folder; Space Marine 2: its EULA in Steam) do not allow copying or reusing their content, so using this is your
decision; do not pass the converted models on.

## What is in this repository

Data tables (identifiers, donor links, names and numbers, `pack/*.json`) and one script, MIT licence. Models, pictures and audio are in
the release zips only and are not under that licence (the screenshots in `docs/` are captures of the running game).
`mapping.json` and `voices.json` describe which model and voice set go with which unit; the DoW4 Factions tools build the files
([dow4-factions, Art](https://github.com/narfman0/dow4-factions#art)).

Unofficial fan project. Warhammer 40,000 and Dawn of War are trademarks of Games Workshop; Dawn of War IV
is by KING Art Games.
