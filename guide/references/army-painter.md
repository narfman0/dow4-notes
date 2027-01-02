<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/army-painter.md. Edit the source, then run tools/sync.py. -->

# Colour schemes on pack models

What the owner wants, all three together:

1. Every custom faction is drawn in its OWN race's preset schemes, on by default, never in the paint of the donor faction.
2. The player picks a preset for that faction inside the game. A config file entry is a fallback, not the feature.
3. The game's Army Painter works for the new factions too: the faction is listed there, its presets are the built-in
   schemes, a scheme made there colours its army, and the donor faction keeps its own.

Do not read the DONOR's active painter scheme for a pack slot. That breaks 1, and is not what 3 asks for.

On `dow4-factions` main; the first trial (`tools/paint_maps.py`, game shader) is gone. Proven in matches: Tau by forced
scheme, Daemons by the player's config.

## How it works (`dow4-factions`: `plugin/Paint.cs`, `Recolour.cs`, `tools/pack_paint.py`)

- `pack/schemes.json`: from the source's team colour files; first = the look the models were converted in = default.
- `<model>.paint` beside the `.tyrm`: share of primary/secondary/trim per point. New picture = old picture + share x colour
  difference, mixed on the CPU into DXT blocks when a model is first drawn (10-80 ms). Default scheme = nothing done.
- Player's choice: `[Colours] <pack id> = mine, theirs` in the plugin's config.

## Making the shares

- Converted unit: the source's team colour maths is linear (blender_dow ApplyTeamcolor: OVERLAY then ADD), so two more
  conversions (pure red/green/blue, and black) differ by exactly the shares. Better than any mask: worn edges stay right.
- Remade building: `pack/paint.json` maps Blender material names to 0/1/2. To choose them, ask the OLD building: nearest
  old surface point in 3D and colour votes for its zone. Do not guess from names. Needs the `.blend` beside the GLB.
- Cap a share at what the picture holds of the default colour, else a pale scheme over a red default turns cyan.
- For Retribution use `tools/pack_dow2.py`, not the DoW1 bake. Pack all materials into one power-of-two atlas and remap UVs: `Paint.cs` recolours only the first texture. Use native team masks; explicitly log and visually review diffuse/alpha estimates for scenery without masks. Write matching `.tyrm`, `.paint` and JSON with `paintedIn` in `out/override/models/`. Check dimensions and mip counts, then exercise `Recolour.cs` with a contrasting scheme at delivery resolution: small DXT textures exaggerate colour error. See `art-sources.md` for conversion and tests.
- For `pack_convert.sh` builds, `pack_paint.py` identifies them by `out/glb/<model>.job` and refuses shares that do not reproduce the original picture (limit 8 %).
- A tint in grey schemes (teal on red armour, brown on blue): shares scaled wrongly. Scale by the factor the light step put on the colour (`times.npy` of `surface_glb.py --keep`),
  never by the change in brightness: that step also adds a little grey. Repaired in World Eaters, Thousand Sons, Emperor's Children, Inquisition, the Daemons' Plaguebearer and Blight Drone; the Custodes never had it.
  First ask whether the tint is in the source's fixed part (black conversion): Rubric Marines and Plague Marines stay coloured in every scheme.
- `pack/art.tsv` in a checkout can be older than the models (`FAILED ... does not name it`, `other materials`): `draft_art.py <survey> <copy of the repo> --out <dir>` and
  measure from that copy, its `out` a link to the real one. Team colour files of Thousand Sons, Emperor's Children (`pack/*.teamcolour`) and Custodes are not in the
  scratch folder: copy `team_colours` elsewhere, add them under `chaos_marine_race/`, set `TC_ROOT`.
- Blotches (blue and gold, dark patches) in every scheme but the first = the `.paint` does not lie on the model's picture: the figure was rebuilt and
  the file is the old one, or it is upside down. The DDS inside is stored bottom up: `pack_paint.write` turns it, `shares_in` does NOT turn it back, so
  `[::-1]` after every read. Custodes figures: `art/install.py --paint <model> <share.npy>` in dow4-custodes, never `pack_paint.py --force`.
- Check of a grey scheme on a pack without one: add Iron Warriors' colours as an extra scheme to `schemes.json` of a test copy, name that copy in `PACKS`.
- Pictures of all units in several schemes, one run of 6 min (32 units x 3 schemes: 8 min, `seconds` 660, `maxSeconds` 800): `EXTRA='{"scenario":"","mode":"","seconds":560,"maxSeconds":700,"untilFinished":false}' tools/box_away.sh wea <out>
  Painter=full:wea@worldeaters+ironwarriors+blacklegion`. `factions.log` has each model's box on the screen for cropping.
- After a change to the tool: `pack_paint.py <repo> --compare <dir> [model ...]` makes the shares afresh beside the shipped ones. About
  50 s a model, 1.6 GB, all packs over an hour: run it as a `systemd-run --user` unit (a child of the code kernel dies with it).
- A model converted in a colour file of its own (`sources.json` "teamcolour"; the legions' daemons) needs `"paintedIn": [nine numbers]` in its
  `mapping.json` entry AND in the `mapping` block of `sources.json` (a redraft keeps only that): the plugin counts its schemes from those, not from
  the pack's first scheme. `pack_paint.py` checks the entry. Entry and shares measured with the same colours belong together; one alone stays off.
- See schemes in ONE match: `PlayerOrders` `colours <scheme id>`, then `spawn`; what stands already keeps its colours, so one row per scheme, and
  `members <unit>#<n> <name>` takes the close picture. Models whose clip lifts them (Screamers) fall out of that picture: crop them from `shot`.

## Testing: mostly WITHOUT the game

- `tools/paint_check.py <repo> <models>` runs the plugin's own C# on built models; then look at Blender sheets of every
  scheme. The mixing code is the same for every faction, so one or two matches prove it: the owner objects to
  a match per faction.
- `tools/boxmatch.sh ... SlotSchemes=2:taun` forces a scheme on a slot, `Colours.dae=<scheme id>` sets the player's config.

## Packs inside the game's Army Painter

Code: `plugin/Painter.cs` (list, presets, choice), `Preview.cs` (stage), test driver `PainterTest.cs`. Seen working in the test
copy with all eight packs; the real stage and its light were NOT seen, the test copy lacks that scene (see testing below).

- Faction list: `ArmyPainterViewModel.Prepare` builds the dropdown from the static `_armyPainterFactions` (a `ReadonlyList`
  over `_baseList`) and `FactionNameLocaKey`/`Icon`. Add the pack values to `_baseList` in a `Prepare` prefix, after
  `FactionList.Arm()`. `CurrentFaction` is that list at the dropdown's index, so both must keep the same order.
- Offer a pack only when at least one unit AND one building with a `.paint` file are installed (`Painter.Paintable`). A pack
  without art would open on an empty model list and its colours would do nothing in battle. Test with one
  pack from a `package_pack.py --tables` zip beside packs with art (`Painter=all`): the first must be missing, the others listed.
- Presets: the scheme lists filter `ArmyPainterSchemeService._builtInSchemes` by `Faction` only. Add copies of the donor's root
  scheme (`new ArmyPainterSchemeData(root)`) with own `Identifier`, `Title`, `Faction`, and `BasedOnScheme` = the root's id (the
  root config is looked up through it). Colours: `BaseValues.Primary/Secondary/TertiaryColor`, `OverrideActive` + `OverrideColor`.
  The override hides what the painter edits (it writes to the linked paint): copy each edit into the override too.
- A scheme with `BasedOnScheme` counts as the player's own (Edit/Delete offered): set `SelectedPresetIsRoot` for presets before
  `RefreshButtonVisibility`.
- Models: `TryAddArchetype` is called per donor archetype. For a pack, replace the first call by one copy of that archetype per
  pack model (`LocalizationKeyOverride` = name, `UseSimplePaintMode` = three colour slots). Distance about 5 x height + 4.
- Stage: hide the donor's `ArmyPainterSceneManager.Model` and stand the pack model on it (`Overlay.Stand`). All copies share one
  donor puppet, so the game reloads nothing when another model is picked: call `RefreshSubModel` yourself.
- Texts `painter_<faction number>_*` do not exist for pack values: ask with the donor's number.
- Check the active `models/override/` directory for the model's own `.paint` before diagnosing a fixed colour. A base model's mask does not match the override's UVs; test a non-default scheme because the default bypasses recolouring.
- Active scheme: the game stores it per faction value in the player's profile and uploads it. Pack values are given out at
  run time, so stop `UserProfileManager.SetArmyPainterScheme`, `RemoveArmyPainterScheme` and `UploadArmyPainterScheme` for them,
  answer the service's `SetActiveScheme`/`IsActiveScheme`/`ClearActiveScheme` from the plugin's config, and offer no pack in
  the painter unless every one of these hooks went in.
- Schemes the player makes are saved with the faction value in the file. The game names them after the scheme they were copied
  from, so the id prefix `fac-<pack>-` tells the pack: set the value again after `RefreshSavedSchemes`.
- Only the three main colours can carry over to pack models: decals, patterns and single-part painting have no counterpart.
- The painter's scenes `AP_Common`/`AP_Highland_master` are in the `Highlands` biome. The test copy on `ryza` has all biomes since
  2026-12-27 (`~/dow4-test/complete.sh`: online Steam, `steam://validate/2272360`; sent while Steam's shader download runs, the
  request skips the game). Without them `PainterTest` uses stand-ins: do not judge light or framing from those.
- All painter pictures black: the painter was opened too soon after the title screen and its scenery never loads (`ECS SubScene loaded`
  must appear 3 times in Player.log). `PainterTest` waits until 180 s after the start for that reason.
- Framing: the game frames only when it loads another puppet, so a pack's models all kept the first one's distance. `Preview.Frame`
  measures the posed mesh (`BakeMesh`; renderer bounds are far too large for some models) and calls `ApplyFraming`.
- `Painter=full:tau,tyr` photographs and measures every model of those packs, then `~/.cache/dow4-paint/views.py <run>...` lists what
  is cut off. `boxrun.sh` ends any run after 15 minutes: at most four packs per run. A red glow at the right is the stage's own.
- `[Colours] <pack>` counts for the LOCAL player's slot only: in `boxmatch.sh` that is slot 1 (Ork donors: dke, dae, tyr). Test a
  chosen scheme with one of those, or force it with `SlotSchemes`.
- Test without a battle: `[Test] Painter=<pack id>` (or `all`) opens the painter and takes pictures; `tools/boxmatch.sh` takes request
  overrides as JSON in `EXTRA` (`"scenario":"","mode":""` leaves AutoPlay in the menu).

Other people's paint mods: Uriel1339's `dow4painter-ingame` (Nexus 37) and `dow4-schemepicker` (scheme column in the skirmish
lobby), both MIT with source on GitHub. Neither is needed for the above. Scheme Picker lists schemes by faction from the game's
service, so presets registered there should show in it as well (not tried together). Before changing our faction values read
`references/shared-mod-rules.md`.

## Drawing pack models with the game's painter shader (tried, dropped)

- Buildings: shader `DoW/GPBuilding`, `_ArmyPainter` mask, `_Color_Primary/_Secondary/_Tertiary`;
  `ArmyPainterSimpleColors.TryGet(new ModelSchemeID((BattleSlotId)slot, ""), true, out c)` gives a slot's colours.
  `ModelInstance` is a pool wrapper, not a component. It works on pack models but gives the donor faction's scheme and
  other brightness than `DoW/Models`.
- Flat cyan patches near units in photos are older than any of this. Cause unknown.
