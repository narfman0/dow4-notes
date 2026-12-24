<!-- Copy of ~/workspace/dow4-tyranids/notes/ua-races.md. Edit the source, then run tools/sync.py. -->

# The other Ultimate Apocalypse races in DoW4: survey (2026-12-23)

Question: what would it take to bring every UA race that DoW4 lacks into DoW4 the way the Tyranids
came in (`notes/roadmap.md`: own lobby faction on a donor faction's rules, UA models drawn over the
donor's units)? This note is the investigation only. Nothing was built into the plugin and the game
was not launched.

All art stays private (`src/`, `out/` git-ignored), same rule as the Tyranid set.

## Which races

UA 1.89.53 has 12 races (`attrib/racebps`). DoW4 plays four of them (Space Marines, Orks, Necrons;
Adeptus Mechanicus is not a UA race), has an Imperial Guard stub, and we have Tyranids in progress.
That leaves eight:

Chaos Space Marines, Chaos Daemons, Eldar, Dark Eldar, Tau, Sisters of Battle, Imperial Guard,
Inquisition Daemonhunters (Grey Knights).

## What was measured

Everything below comes from the portable UA install in `src/ua/install` (same archive as the
Tyranid work), read by three new tools:

- `tools/ua_roster.py`: reads the attrib `.rgd` files (own parser; key names recovered from the
  `.lua` sources that ship beside them) and walks each race: buildable structures -> squads they
  produce -> entities -> model file, with name, squad size, hit points, cost, armour class, weapons.
  Output `out/ua-survey/<race>.json`. Check: the Tyranid result (25 unit models, 16 structures)
  matches the hand-made table in `notes/ua-tyranids.md`.
- `tools/ua_probe.py`: loads every one of those models with blender_dow (no bake, no export, ~6 s
  each) and records bones, triangles, animation names, loader errors. 759 models probed (the 711
  the twelve rosters name plus 48 that only lend animations). Check: bone and animation counts of
  the Tyranid models equal the ones in `notes/ua-tyranids.md`.
- `tools/ua_survey_report.py`: joins the two. Tables in `out/ua-survey/report.md`, per-model rows in
  `report.json`, a draft `mapping.json`-style clip table per race in `out/ua-survey/automap/`.

| race | squads | inf / hero / monster / vehicle / air / titan | unit models (load ok) | clips fill by name | models using XREF clips | bones med / max | structure models (ok) | art from base game / mods |
|---|---|---|---|---|---|---|---|---|
| Chaos Space Marines | 43 | 15 / 9 / 5 / 12 / 1 / 0 | 46 (45) | 44 of 45 | 24 | 66 / 174 | 17 (17) | 23 / 40 |
| Chaos Daemons | 50 | 14 / 8 / 18 / 6 / 1 / 2 | 45 (45) | 39 of 45 | 3 | 63 / 136 | 13 (11) | 2 / 56 |
| Dark Eldar | 34 | 12 / 4 / 1 / 9 / 1 / 7 | 38 (38) | 35 of 38 | 4 | 58 / 386 | 15 (15) | 30 / 23 |
| Eldar | 49 | 16 / 5 / 2 / 21 / 1 / 4 | 55 (55) | 54 of 55 | 33 | 63 / 194 | 19 (18) | 23 / 50 |
| Imperial Guard | 56 | 15 / 9 / 0 / 29 / 3 / 0 | 51 (49) | 46 of 49 | 20 | 70 / 178 | 21 (21) | 22 / 50 |
| Inquisition Daemonhunters | 50 | 22 / 4 / 0 / 17 / 3 / 3 | 41 (40) | 37 of 40 | 8 | 78 / 240 | 19 (17) | 5 / 54 |
| Sisters of Battle | 35 | 11 / 9 / 6 / 7 / 2 / 0 | 38 (36) | 32 of 36 | 7 | 76 / 230 | 19 (18) | 1 / 56 |
| Tau Empire | 47 | 17 / 6 / 3 / 13 / 2 / 6 | 49 (47) | 43 of 47 | 14 | 68 / 258 | 20 (20) | 33 / 36 |
| (Tyranids, for scale) | 28 | 14 / 4 / 4 / 4 / 1 / 1 | 25 (24) | 23 of 24 | 0 | 74 / 201 | 16 (16) | 0 / 41 |

Reading the columns: "squads" counts every squad a structure of the race can produce, campaign
leftovers (`_sp`) included. "clips fill by name" = the five clip lists the overlay needs (idle,
move, melee, fire, die) can be picked from the animation names by pattern, no hand work; tanks,
skimmers and aircraft count as filled because they need no walk cycle. "art from base game" =
models that sit in the Soulstorm SGAs (Relic's own), the rest are loose files in UA or
Chaos_Daemons.

Totals for the eight: 363 unit models, 355 load; 143 structure models, 137 load; 330 of the 355
get their clips by name.

### Models that do not load (blender_dow parse errors)

Chaos Lord (`chaos_lord_tgd`), Commissar Cadet, Marauder Vigilant, Grey Knight Purifier
(`grey_knight_psyker`), Sisters Lightning Strike and Sentinel, Tau Stingray (`malo_gunship`) and
XV104 Riptide (`riptide`); structures: Daemons Infernal Lab (`sacrifice_slab`) and Maledictum,
Shrine to the Emperor (Sisters and Inquisition). Same two error kinds as the Tyranid gargoyle. Each
has a stand-in in the same race (other lord, other Riptide `xv-101_riptide`, ...). Two more
"missing" entries are data quirks, not race art (an Eldar campaign building that points at a Guard
model, the objective-point marker).

## Three converter problems found, two fixed

1. **Borrowed animations (XREF).** 113 unit models of the eight races keep few or no animations of
   their own: the `.whe` lists them as XREF to another model (Battle Sister `rt2` borrows all 76
   from `battle_sister` and `celestian`; the UA Fire Warrior, Guardian, Chaos Marine variants
   likewise). blender_dow skips them, so such a model converts with only its `vis_*` toggles.
   Fixed: `tools/whe_anims.py` reads the XREF table, `tools/xref_spec.py` turns it into a
   `--xref "src.whm=anim,...;..."` argument, and `tools/ua_convert.py --xref` feeds the source
   file's animation chunks to the model's own loader (keys are absolute bone transforms, matched by
   bone name). Battle Sister: 24 -> 100 animations, pose checked in `out/ua-survey/sheet_xref.png`.
   A borrowed clip must not decide which meshes show by default (it lists the lender's meshes: the
   Grey Knight Dreadnought and Hammerhead lost their hulls until that was excluded).
   Left open: 126 XREF clips across the eight races were not found in their source model (probably
   a second hop), and bones the borrower lacks are skipped.
2. **Black materials.** `ua_convert.py` baked one material at a time. On a mesh with several
   materials Blender also bakes the others into whatever image node is active in them, which can be
   their own diffuse texture; that texture is wiped and the material later bakes black and gets a
   false "has alpha" flag. About half of the first-pass samples had black parts (Crisis Suit torso,
   Grey Knight Dreadnought, Defiler hull, Bloodthirster wings, Falcon, Leman Russ front, Immolator,
   Penitent Engine ...). Fixed behind `--bake all` (every material gets its bake image first, one
   bake call). The default stays `--bake each` and gives a byte-identical termagant GLB, so the
   Tyranid files do not change; the Tyranid set may carry the same fault on multi-material models
   and is worth one look.
   Still open: the Wraithlord body and patches of the Hammerhead hull stay black with `--bake all`
   (`out/ua-survey/sheet_samples2.png`); not diagnosed.
3. **Weapon loadouts.** UA merges every wargear option into one model (Chaos Marine: 170 meshes,
   311 animations; Dark Eldar Raider: 275 meshes, 121k triangles with its passengers). The automatic
   "default look" gave up and exported every mesh on 11 of the 24 samples, so those show all weapons
   and a banner at once. Each unit needs a hand-picked `--vis` list, as the Tyranids did. This is
   the main per-unit hand work. Not fixed.

Also: conversion time is set by animation count because every clip is sampled for every bone.
Most samples took 7-200 s; the Chaos Marine took 16 min and the Raider 10 min. Exporting only the
~10 clips the mapping names would cut that; `ua_convert.py` has no such option yet.

## Samples

Three models per race (line infantry, a walker or monster, a vehicle) converted to GLB. First pass,
all 24, without the two fixes: `out/ua-survey/glb/`, sheet `sheet_samples.png` (front, side, one
animation frame). Second pass with `--bake all` and XREF clips: `glb2/`, `sheet_samples2.png`, 22
models (the Chaos Marine and the Raider were not repeated because of their run time). All 24
convert with skeleton and animations and pose without distortion. They still show every weapon
option at once where no loadout was picked.

## Other art that is there

- Voices: the Soulstorm speech archives hold professional lines for Tau (1769 files), Guard (1378),
  Eldar (1199), Dark Eldar (1132), Chaos Marines (1044), Sisters (991); UA adds Inquisition (1215)
  and Chaos_Daemons adds Daemons (1818). Same `.fda` format `tools/make_audio.py` already decodes.
- Unit and building icons: `art/ui/ingame/<race>_icons` in UA (116-355 files per race) and in the
  base SGAs. They can replace rendered cards.
- Eight team colour schemes per race (`art/team_colours/<race>_race/*.teamcolour`).
- Names and help texts: `.ucs` files, already resolved into the roster JSON (`name`).

## DoW4 side

What a UA race gets in DoW4 with today's method is the donor faction's shape: about 15 unit
types, about 10 buildings, 2-4 heroes, the donor's research and resource mechanic, with UA models,
names, numbers, voices and pictures on top. UA's own tech tree (35-56 squads, 14-28 structures per
race) does not come across; a subset has to be chosen per race.

Donor proposal (the user's call; only the first three are close fits):

| UA race | donor | fit |
|---|---|---|
| Chaos Space Marines | Space Marines | same unit classes one for one: marines, jump troops, terminators, dreadnought, predator, land raider, drop pod / Dreadclaw |
| Sisters of Battle | Space Marines | power armour infantry, jump Seraphim, Rhino-hull tanks, Penitent Engine as walker |
| Inquisition Daemonhunters | Space Marines | Grey Knights are marines: terminators, dreadnoughts, land raiders |
| Tau | Adeptus Mechanicus | ranged tech army; battlesuits on Kastelan/Kataphron, skimmers on Skorpius/Dunecrawler, Riptide on the Knight |
| Imperial Guard | Adeptus Mechanicus rules on enum value 5 | massed cheap infantry plus tanks; or adopt Nexus mod 13 instead (below) |
| Eldar | Necrons | elite infantry and hovering vehicles; Reanimation is the wrong flavour |
| Dark Eldar | Orks | fast melee raiders; the Waaagh meter (gained from damage) reads as Power from Pain |
| Chaos Daemons | Orks | melee horde with big monsters; shares the donor with Tyranids and Dark Eldar |

What the plugin needs before a second race (one-time work):

- It is written for one pair: all 18 source files name Tyranids and 15 name Orks (Hive.cs on 44
  and 26 lines, Lobby.cs on 43 and 21). It has to become a table of packs: faction id, lobby enum value (7, 8, 9, ...),
  donor faction, id infix (`_ork_` -> `_tyr_`), and per pack the mapping, units, names, cards, HUD
  skin and voices that are single files today.
- Every donor other than Ork is untested. The twin walker (`Graph.cs`) is generic, but the Ork twin
  needed its own fixes (spawn tags, stratagem registration, AI id translation, HUD prefab
  `InGameHud_ORK`, Waaagh broker); expect a similar tail for Space Marines (drop pods, command
  points), AdMech and Necrons (their base building differs most).
- Several packs on one donor in one match (Tyranids + Daemons + Dark Eldar on Orks) means the
  per-slot id translation must pick the pack, not just "is Tyranid".
- Tanks: the overlay has no turret aiming. UA tanks carry aim clips (`aim_horizontal_*`) that could
  be sampled by the donor turret's yaw. Without it turrets face forward while firing.
- Another session was changing `plugin/` while this survey ran (uncommitted edits, new Biomass.cs,
  Tint.cs, Voices.cs), so the refactor should start from that work once it lands.

Per race after that: choose ~15 units and ~10 buildings from the roster JSON, convert them
(machine time roughly 1-2 h per race, an estimate from the sample timings), pick loadouts by hand, generate `mapping.json` from
`automap/<race>.json` and `units.json` multipliers from the UA numbers against the donor's, names
from the roster, cards from the UA icons, voices through `make_audio.py`, one showcase run.

## Prior art (Nexus, checked 2026-12-23, 111 mods)

- No mod adds Chaos, Eldar, Dark Eldar, Tau, Sisters, Daemons or Grey Knights.
- Mod 13 "More Factions" (ToasterOven0714): the UA Imperial Guard, 46 units and a UA-built base,
  on the IG slot through DoW4 ModKit (mod 12). Its file is named "DoW4 UA FactionPacks", so the
  author has a UA pipeline and may do more races. Both were last updated 2026-12-01 and list the
  November build only; ModKit says packs are skipped after a game update. Whether they run on
  Patch 2 is not checked. Its infantry sit on DoW4 bodies and clips (better motion than DoW1
  clips, but humanoids only).
- Mod 119 Bastion Corps and mod 110 Blood Angels are new factions from DoW4 assets.

## Reproduce

```bash
cd ~/workspace/dow4-tyranids
S=~/.hermes/cache/scratch/ua; I=src/ua/install; P=$S/bres/extensions/user_default/blender_dow/sga.py
# base-game attrib + archive listings (roster needs them)
mkdir -p $S/survey && cd $S/survey
for a in W40k/W40kData-Whm-High W40k/W40kData W40k/W40kDataGOTY DXP2/DXP2Data-Whm-High \
         DXP2/DXP2Data-Whm-High-New DXP2/DXP2Data DXP2/DXP2Data-New; do
  python3 ~/workspace/dow4-tyranids/tools/sga_tool.py $P list ~/workspace/dow4-tyranids/$I/$a.sga > sga_$(basename $a).txt
done
python3 ~/workspace/dow4-tyranids/tools/sga_tool.py $P extract ~/workspace/dow4-tyranids/$I/DXP2/DXP2Data.sga base_attrib attrib/
python3 ~/workspace/dow4-tyranids/tools/sga_tool.py $P extract ~/workspace/dow4-tyranids/$I/DXP2/DXP2Data-New.sga base_attrib_new attrib/
python3 ~/workspace/dow4-tyranids/tools/sga_tool.py $P extract ~/workspace/dow4-tyranids/$I/W40k/W40kData.sga base_attrib_w40k attrib/
cd ~/workspace/dow4-tyranids
python3 tools/ua_roster.py $I $S/survey out/ua-survey           # rosters
# probe: job list = every model in the rosters (SGA ones extracted to $S/survey/sga_art first),
# blender -b --python tools/ua_probe.py -- $S/dowroot2/UltimateApocalypse_THB jobs.json
python3 tools/ua_survey_report.py out/ua-survey > out/ua-survey/report.md
# one model, any race (dowroot2 = dowroot + Chaos_Daemons, see convert_whm.sh):
tools/convert_whm.sh <file.whm> out/ua-survey/glb2/<name>.glb <scheme.teamcolour> --bake all \
  --xref "$(python3 tools/xref_spec.py out/ua-survey art/ebps/races/<race>/troops/<file>.whm)"
```

Parallel Blender runs need one `BLENDER_USER_RESOURCES` copy each (`bres_w0..5` in scratch): a
factory reset uninstalls blender_dow's Pillow wheel and enabling the addon reinstalls it, so workers
sharing one directory break each other ("cannot import name 'Image' from 'PIL'"). The probe
job-list and SGA extraction steps were run as inline scripts and are not a tool yet.
