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
- Tyranids have no `art.tsv`; their list is `tools/convert_all.sh` in their own repo with its own converter.

## Testing: mostly WITHOUT the game

- `tools/paint_check.py <repo> <models>` runs the plugin's own C# on built models; then look at Blender sheets of every
  scheme. The mixing code is the same for every faction, so one or two matches prove it: the owner objects to
  a match per faction.
- `tools/boxmatch.sh ... SlotSchemes=2:taun` forces a scheme on a slot, `Colours.dae=<scheme id>` sets the player's config.

## Packs inside the game's Army Painter

Code: `plugin/Painter.cs`, test driver `plugin/PainterTest.cs`, worktree `~/workspace/dow4-factions-paint`. The design below
comes from reading the dumps and compiles; look for a `painter*` run in `dow4-factions/out/runs` before calling any of it
proven, and correct this section from that run.

- Faction list: `ArmyPainterViewModel.Prepare` builds the dropdown from the static `_armyPainterFactions` (a `ReadonlyList`
  over `_baseList`) and `FactionNameLocaKey`/`Icon`. Add the pack values to `_baseList` in a `Prepare` prefix, after
  `FactionList.Arm()`. `CurrentFaction` is that list at the dropdown's index, so both must keep the same order.
- Presets: the scheme lists filter `ArmyPainterSchemeService._builtInSchemes` by `Faction` only. Add copies of the donor's root
  scheme (`new ArmyPainterSchemeData(root)`) with own `Identifier`, `Title`, `Faction`, and `BasedOnScheme` = the root's id (the
  root config is looked up through it). Colours: `BaseValues.Primary/Secondary/TertiaryColor`, `OverrideActive` + `OverrideColor`.
- Models: `TryAddArchetype`'s `currentFaction` argument decides which models are listed; hand it the donor for a stand-in.
- Active scheme: the game stores it per faction value in the player's profile and uploads it. Pack values are given out at
  run time, so stop `UserProfileManager.SetArmyPainterScheme`, `RemoveArmyPainterScheme` and `UploadArmyPainterScheme` for them,
  answer the service's `SetActiveScheme`/`IsActiveScheme`/`ClearActiveScheme` from the plugin's config, and offer no pack in
  the painter unless every one of these hooks went in.
- Schemes the player makes are saved with the faction value in the file: keep an own record of scheme id -> pack id and set
  the value again on load, else they move to another faction when the numbers shift.
- Only the three main colours can carry over to pack models: decals, patterns and single-part painting have no counterpart.
- Test without a battle: `[Test] Painter=<pack id>` opens the painter and takes pictures; `tools/boxmatch.sh` takes request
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
