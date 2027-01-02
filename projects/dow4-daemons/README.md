<!-- Copy of ~/workspace/dow4-daemons/README.md. Edit the source, then run tools/sync.py. -->

# Chaos Daemons for Dawn of War IV

A faction pack for [DoW4 Factions](https://github.com/narfman0/dow4-factions): **Chaos Daemons** as its own entry in the
skirmish lobby, playing on the Orks rules. Skirmish; online play is experimental, read [the warnings](https://github.com/narfman0/dow4-factions#multiplayer-experimental-read-this-first) first.

**Status:** experimental. It loads, shows its own models, and its AI plays whole matches. Its models have normal, metal, glow and occlusion maps since 0.2.0. See [State on 2026-12-25](#state-on-2026-12-25).

<!-- base -->
[Chaos Daemons: units and buildings in the game](https://github.com/narfman0/dow4-daemons/blob/main/docs/base.jpg)
<!-- /base -->

## Commanders

| Commander | Rules of | |
|---|---|---|
| Bloodthirster | `unit_ork_warbossuniq_default` | Greater daemon of war (Warboss rules). |
| Herald of Slaanesh | `unit_ork_bbossuniq_default` | Leads the lesser daemons (Beastboss rules). |
| Lord of Change | `unit_ork_wurrboyuniq_default` | Greater daemon of sorcery (Weirdboy rules). |
| Herald on Juggernaut | `unit_ork_bbosssquiguniq_default` | Mounted herald (Beastboss on Squigosaur rules). |

## Units

| Chaos Daemons | Orks unit it is a twin of |
|---|---|
| Nurglings | `unit_ork_gretchin*` |
| Pink Horrors | `unit_ork_shootaboy*` |
| Bloodletters | `unit_ork_choppaboy*` |
| Furies | `unit_ork_stormboy*` |
| Plaguebearers | `unit_ork_meganob*` |
| Blue Horrors | `unit_ork_flashgitz*` |
| Flesh Hounds | `unit_ork_beastboy*` |
| Fiends | `unit_ork_squighogboy*` |
| Brimstone Horrors | `unit_ork_bombsquig*` |
| Lost Soul | `unit_ork_mekboy*` |
| Herald of Tzeentch | `unit_ork_wurrboy*` |
| Soul Grinder | `unit_ork_deffdread*` |
| Blight Drones | `unit_ork_deffkopta*` |
| Blood Slaughterer | `unit_ork_gunwagon*` |
| Brass Scorpion | `unit_ork_gorkanaut*` |
| Bloodthirster | `unit_ork_warbossuniq*` |
| Herald of Slaanesh | `unit_ork_bbossuniq*` |
| Lord of Change | `unit_ork_wurrboyuniq*` |
| Herald on Juggernaut | `unit_ork_bbosssquiguniq*` |
| Alpha Flesh Hound | `unit_ork_alphasquiguniq*` |
| Screamer | `unit_ork_wurrboyjaw*` |
| Target Dummy | `unit_ork_targetdummy*` |

## Abilities

*New in 0.6.0. Tested in matches on 2026-12-30.* Every unit has abilities that fit the Daemons. All of them were tested in
matches on 2026-12-30, and the computer player uses them. They are built from abilities of the stock game (all factions) with own numbers, names and texts; their sounds and most of their effects are stock. Since 0.8.0 a unit glows while one of them runs, the faction's shots and hits have colours of their own, and damaged vehicles and buildings smoke and burn (`OwnEffects = false` in the plugin's config turns this off).

| Who | Ability |
|---|---|
| Nurglings, Lost Soul | Soul Mending: repairs vehicles and buildings, the Lost Soul faster |
| Pink Horrors | **Splitting Flesh** (always on): lost members come back one by one, free; Brimstone Bomb with their leader |
| Bloodletters | **Hunger for Skulls** with their leader: +25 % damage and more armour penetration for 8 s |
| Furies | Swoop |
| Plaguebearers | **Creeping Rot** (always on): enemies within 15 m keep losing health and armour |
| Blue Horrors | **Fires of Spite**: 35 % faster fire for 8 s |
| Flesh Hounds | **Pounce**: a jump of up to 25 m onto the enemy |
| Fiends | **Stupefying Musk**: enemies within 25 m are slower and deal less damage for 8 s |
| Herald of Tzeentch | Loose a Screamer: it flies at the enemy and bursts |
| Soul Grinder | **Grind Souls**: kills one enemy near it and heals itself |
| Blight Drones | **Corroding Fog**: enemies within 50 m take 15 % more damage and lose armour for 8 s |
| Blood Slaughterer | **Wards of Blood**: takes 35 % less damage for 8 s |
| Brass Scorpion | Scorpion Charge; Engine Fury: triple fire at the cost of its own health |
| Bloodthirster | **Descent of Wrath**: dives up to 40 m onto the enemy; **Blind Rage** (equipment): +50 % damage for 30 s, and for the first 12 s he takes no orders; Axe of Khorne, Cinder Storm |
| Herald of Slaanesh | **Chaos Cry**: more damage around her; Summon Brimstone Horrors, Rending Strike, Sweeping Claws |
| Lord of Change | **Bolt of Change**: area damage at up to 50 m; **Veil of Fate** (always on): Daemons near him take 10 % less damage |
| Herald on Juggernaut | **Rage of Khorne**: more damage around him; **Loose the Hounds**: calls a pack of Flesh Hounds; Brass Trample, Daunting Roar |

[Build menu, equipment of the Bloodthirster and of the Herald, research](https://github.com/narfman0/dow4-daemons/blob/main/docs/panels.jpg)

Upgrades, research, stratagems and abilities have pictures of the pack's own, and so has the build menu; none of the Orks' is left. The research *Gathering Storm*, which did
nothing for this faction, is off the menu.

The Bloodletters are led by a Bloodreaper and the Pink Horrors by an Iridescent Horror, each a larger figure of its own squad.

## Buildings

| Chaos Daemons | Orks building it is a twin of |
|---|---|
| Warp Rift | `bdg_ork_hq*` |
| Daemon Gate | `bdg_ork_production1*` |
| Blood Pit | `bdg_ork_production2*` |
| Warp Arch | `bdg_ork_production3*` |
| Eye of Terror | `bdg_ork_banner*` |
| Garden Shrine | `bdg_ork_healingpost*` |
| Warp Beacon | `bdg_ork_listeningpost*` |
| Claw Obelisk | `bdg_ork_mekgun*` |
| Warp Conduit | `bdg_ork_powergenerator*` |
| Power Node | `bdg_ork_powernode*` |
| Obelisk Rows | `bdg_ork_squighut*` |
| Ritual Circle | `bdg_ork_workshop*` |
| Star Gateway | `bdg_ork_gorkanaut*` |
| Obelisk Wall | `bdg_ork_cover*` |
| Brass Gate | `bdg_ork_gate*` |

## Screenshots

<!-- shots -->
[Chaos Daemons fighting Orks in a test run](https://github.com/narfman0/dow4-daemons/blob/main/docs/match.jpg)

*All pictures are from test runs that place the faction's units and buildings on the map at once; in the one above Orks were put next to them.*

### Unit pictures

| | | |
|---|---|---|
| [Bloodthirster](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/bloodthirster.jpg)<br>Bloodthirster | [Lord of Change](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/changer.jpg)<br>Lord of Change | [Herald](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/herald.jpg)<br>Herald of Slaanesh |
| [Herald on Juggernaut](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/juggernaut.jpg)<br>Herald on Juggernaut | [Herald of Tzeentch](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/tzeentch_herald.jpg)<br>Herald of Tzeentch | [Nurglings](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/nurgling.jpg)<br>Nurglings |
| [Pink Horrors](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/horror.jpg)<br>Pink Horrors | [Blue Horrors](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/blue_horror.jpg)<br>Blue Horrors | [Brimstone Horrors](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/brimstone.jpg)<br>Brimstone Horrors |
| [Bloodletters](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/bloodletter.jpg)<br>Bloodletters | [Furies](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/fury.jpg)<br>Furies | [Flesh Hounds](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/flesh_hound.jpg)<br>Flesh Hounds |
| [Alpha Flesh Hound](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/alpha_hound.jpg)<br>Alpha Flesh Hound | [Fiends](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/fiend.jpg)<br>Fiends | [Lost Soul](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/lost_soul.jpg)<br>Lost Soul |
| [Blight Drone](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/blight_drone.jpg)<br>Blight Drones | [Blood Slaughterer](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/slaughterer.jpg)<br>Blood Slaughterer | [Brass Scorpion](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/brass_scorpion.jpg)<br>Brass Scorpion |
| [Soul Grinder](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/soul_grinder.jpg)<br>Soul Grinder | [Plaguebearers](https://github.com/narfman0/dow4-daemons/blob/main/docs/units/plaguebearer.jpg)<br>Plaguebearers |  |

### Building pictures

| | | |
|---|---|---|
| [Warp Rift](https://github.com/narfman0/dow4-daemons/blob/main/docs/buildings/bld_hq.jpg)<br>Warp Rift | [Daemon Gate](https://github.com/narfman0/dow4-daemons/blob/main/docs/buildings/bld_lesser_portal.jpg)<br>Daemon Gate | [Blood Pit](https://github.com/narfman0/dow4-daemons/blob/main/docs/buildings/bld_doom_pit.jpg)<br>Blood Pit |
| [Warp Arch](https://github.com/narfman0/dow4-daemons/blob/main/docs/buildings/bld_warpgate.jpg)<br>Warp Arch | [Eye of Terror](https://github.com/narfman0/dow4-daemons/blob/main/docs/buildings/bld_eye.jpg)<br>Eye of Terror | [Ritual Circle](https://github.com/narfman0/dow4-daemons/blob/main/docs/buildings/bld_circle.jpg)<br>Ritual Circle |
| [Obelisk Rows](https://github.com/narfman0/dow4-daemons/blob/main/docs/buildings/bld_obelisks.jpg)<br>Obelisk Rows | [Warp Beacon](https://github.com/narfman0/dow4-daemons/blob/main/docs/buildings/bld_listening_post.jpg)<br>Warp Beacon | [Claw Obelisk](https://github.com/narfman0/dow4-daemons/blob/main/docs/buildings/bld_turret.jpg)<br>Claw Obelisk |
| [Warp Conduit](https://github.com/narfman0/dow4-daemons/blob/main/docs/buildings/bld_icon.jpg)<br>Warp Conduit |  |  |
<!-- /shots -->

## State on 2026-12-25

- **Models:** 31 of 33 shown in the last showcase run (never drawn: `bld_gateway`).
- **Skirmish AI:** last test match **won** (the pack on VeryHard with two stock allies against three VeryEasy opponents, one map, about ten minutes): 28 structures, 3 production buildings, 4 upgrade stages, 15 units of 4 kinds.
- **Resource:** **Warp Favour** (in the Ork meter's slot; its levels work as the Ork meter's do). Earned from enemies killed and from the pack's own losses: per kill 0.09 a model, 0.6 a vehicle, 0.6 a building, 0.2 a manned building, 1.2 a hero; per loss 0.09 a model, 0.6 a vehicle, 1.2 a hero. The donor's own income is off for this faction. The numbers live in `pack/pack.json` (`resource`) and nowhere else. They were scaled so the faction lands where its donor does after ten minutes; the last check match ended at 40 of 70. One match is a range check, not proof of balance.
- **Lobby number:** `value` in `pack/pack.json` is a wish. The plugin hands the numbers out when the game starts and moves the faction to a free one if another mod holds it.

Open:

- Black parts on: `bld_icon`.
- The meter's word is a picture and still reads "WAAAGH!", in the pack's colours.
- The building `bld_gateway` never appears in the game, and some Daemons buildings have no donor building to stand on.
- The AI upgrades its production buildings only in some matches, which thins its unit variety.
- Not judged yet: animations in motion, voices by ear, unit pictures in the HUD, stratagem and ability names on screen.

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods and start the game once.
2. Download `DoW4Daemons-<version>.zip` from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. Nothing else is needed: from 0.8.0 on the zip adds one folder, `BepInEx/plugins/DoW4Daemons/`, with the faction and
   its own copy of the shared plugin. With several factions the newest copy runs for all of them, so the order of unpacking does not
   matter.
3. Pick **Chaos Daemons** in the skirmish lobby's faction list.

**Update:** unpack the new zip over the old one. Up to 0.7.0 all factions lay together in `BepInEx/plugins/DoW4Factions/`. They may stay
there: of a faction that is there twice the newer one is used. Of zips up to 0.7.0 unpack the one with the highest version last.

**Uninstall:** delete `BepInEx/plugins/DoW4Daemons/`, and `BepInEx/plugins/DoW4Factions/packs/dae/` if it is there.

The download brings the faction's models, unit pictures and voices since 0.3.1 (0.3.0 and older hold code and tables only, so
the faction looks and sounds like the one whose rules it uses). They are converted from Ultimate Apocalypse, the mods it carries
and Dawn of War: Soulstorm, and are not ours: see
[dow4-factions, Credits](https://github.com/narfman0/dow4-factions/blob/main/CREDITS.md).

## Better models, if you own Battlesector or Space Marine 2

`python better_models.py` makes better models from your own copy of these games:

| Your game | Units |
|---|---|
| Warhammer 40,000: Space Marine 2 | 1: Changer of Ways (its Lord of Change) |
| Warhammer 40,000: Battlesector with its Daemons of Khorne DLC | 6: Bloodletter, Flesh Hound, Alpha Hound, Juggernaut, Soul Grinder, Bloodthirster |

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
