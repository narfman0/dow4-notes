<!-- Copy of ~/workspace/dow4-tyranids/notes/model-sources.md. Edit the source, then run tools/sync.py. -->

# Where the models come from

> **The standalone Tyranid plugin was dropped on 2026-12-27.** This note was written before: `plugin/`, `data/` and the test and
> packaging scripts it names are in the history (last release: tag `v0.2.0`). The Tyranids now exist only as the pack in `pack/` for
> [dow4-factions](https://github.com/narfman0/dow4-factions), whose tools build and test them.

Decision (2026-12-24):

- **Default art is Ultimate Apocalypse / Tyranid Mod** (DoW1). Every model the faction needs exists there, and
  it is what a release is built from.
- **Better models come from the player's own games.** A converter per game turns files from the player's own
  install into stand-ins for the default models. Nothing converted from another game is ever part of a
  release or of this repository; only converter code is.

## Local overrides (in the plugin since this note)

```
BepInEx/plugins/DoW4Tyranids/
  models/<model>.tyrm              default (release)
  models/override/<model>.tyrm     the player's stand-in, used instead when present
  models/override/<model>.json     optional: what differs from mapping.json for this model
  cards/override/<model>.png       optional unit card for it
```

- `<model>` is a model name from `mapping.json` (`termagant`, `carnifex`, `bld_hq` ...).
- The `.json` takes the same fields as a `models` entry in `mapping.json`: `height` (metres; the model is
  scaled to it), `yaw`, `lift`, `moveSpeed`, and the clip lists `idle`, `move`, `melee`, `fire`, `die`.
  Fields left out keep the default model's values. With no `.json` the stand-in must carry the default
  model's clip names.
- A stand-in that cannot be read, or has none of its idle or none of its move clips, is refused and the default
  model is used; `debug/tyranids.log` says why. Other clip names it lacks are dropped (a state left with no
  clip plays idle). A file whose name is no model is ignored with a log line.
- Gameplay is untouched: only what is drawn changes.

Checked in game (runs o01, o02, Patch 2): a stand-in with its own clip names and height was drawn for Termagants; a
corrupt file and one with no matching clips both fell back to the default model; an unknown name was ignored.
Not checked: `cards/override/`.

## What a converter has to produce

A GLB per model, then `tools/make_override.py <model> <in.glb> [settings]` makes the `.tyrm` (and the `.json`
when a setting is given) in `out/override/models/`, and reports which clips matched.

- Skinned or rigid; any scale (the plugin scales to `height`); glTF axes (Y up).
- Clips as glTF animations. Either name them like the default model's clips, or pass the names with
  `--idle/--move/--melee/--fire/--die`. Several per state are picked from at random.
- Only the base colour texture of each material is used (no normal maps, no emission, no team colour).
  `--maxtex` caps texture size (default 2048 here).
- The plugin poses every joint on the CPU each frame and draws one level of detail. The default unit models
  have 12 to 117 joints and 700 to 4,400 vertices; nothing heavier has been tried, so a detailed model from a
  modern game is untested ground for frame rate.

`tools/install.sh` copies `out/override/` to the game host; `tools/package.sh` refuses to run if an
`override` folder sits inside the release art.

## Converters

| Source | State |
|---|---|
| DoW1 Ultimate Apocalypse / Tyranid Mod | `tools/ua_convert.py` (`notes/ua-tyranids.md`): the default art |
| Dawn of War IV's own models | extraction pipeline exists outside this repo; not wired to overrides |
| Other games | none yet |

Open: the faction-pack plugin (`dow4-factions`) was copied from this plugin before overrides existed and
needs the same change; unit portraits for stand-ins need a render step (`tools/render_portraits.py` works on
the UA GLBs today).
