<!-- Copy of ~/workspace/dow4-sm2/README.md. Edit the source, then run tools/sync.py. -->

# Space Marine 2 models as local stand-ins

Turns models, pictures and clips of your own Space Marine 2 into GLBs that `dow4-factions/tools/pack_override.py` takes for
a pack's model. The packs' own models stay the default.

**Private use only.** The game's licence does not allow taking its contents out (Focus EULA art. 3 and 11). Nothing of that game is
in this repository, and what the tools make must not be passed on.

## How it works

- `.pak` files are plain zips. `.tpl` models go through the converter in Saber's own Mod Tools (Steam app 3856330,
  `ModEditor/tools/bin/ModelConverter`), which reads the cooked format and runs under Linux with .NET 8. No Windows machine needed.
  The other copy, `ModelConverter/ModelConverter`, does not read `.tpl`.
- Clips (`.sani`, `.sani_data`) are read with `Saber.Format.FioSaveLoad.dll` from the same folder: inline and streamed clips,
  root motion and events. `sm2anim/` is a small program around it.
- `sm2.py` puts it together: detail level, parts, one skeleton, pictures (colour, normal, metal/roughness/occlusion), clips.

## Use

The converter moved to `dow4-factions` (branch `sm2`, worktree `~/workspace/dow4-factions-sm2`): `tools/sm2.py`, `tools/sm2anim/`,
`tools/pack_sm2.py`, `tools/sm2.json`. It goes public once a Tyranid Warrior squad works in DoW4 (user's decision, 2026-12-27).
This folder keeps `fetch.sh`, which stays private: single files of the game from Steam while `9900x` is down.

```bash
./fetch.sh list                # QR code, once; the login is then remembered (fetch.sh logout forgets it)
./fetch.sh core
./fetch.sh tex 'pct/ch_(tyranid|warrior)'
```

## Which detail level

| For | Level | Triangles |
|---|---|---|
| Swarms in a match | LOD2 | Hormagaunt 9,405 |
| Line marines in a match | LOD3 | about 18,000-21,000 |
| Heroes in a match | LOD2 | Titus 49,929 |
| Cutscenes, close up | LOD0 | Hormagaunt 34,578; Titus about 200,000 |

## State (2026-12-27)

Checked with the Mod Tools samples: Hormagaunt, Titus, bolt rifle, knife and barrel convert and look whole; a clip made on the
Hormagaunt with Saber's writer comes back within 0.03 mm and 0.05 degrees, inline and streamed; pictures decode to their source.
A made-up game folder went through index, find, keep and export with pictures.

**Not checked, needs the game's files:** any real `.tpl`, picture set or clip from the game; `fetch.sh` past its help text; the names and
places of the picture sizes; which way round real clips store rotations (`sm2.py` asks the bones that stand still and prints the
answer); a converted model inside Dawn of War IV, above all the frame time of the marine rigs (107-238 bones).
