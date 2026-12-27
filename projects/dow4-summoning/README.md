<!-- Copy of ~/workspace/dow4-summoning/README.md. Edit the source, then run tools/sync.py. -->

# The Rite

A 68 second lighting demo that runs inside a live Dawn of War IV battle: a summoning from sunset to the daemon's arrival.
Own camera, own stage, own light; the game supplies the map, the sky presets and the renderer (Unity HDRP).

**Local only.** The figures and the gate come from another game's art, and the pictures show both. `assets/` and `out/` are not in git.

| Part | What it does |
|---|---|
| `demo/Rig.cs` | camera, post-processing volume, frame read-back |
| `demo/Parts.cs` | mesh builder, sprites, skinned figures, glow and stone materials, lamps |
| `demo/Show.cs` | the stage, fog volumes, lens flares, recorder, commands |
| `demo/Timeline.cs` | everything that moves, as a function of one clock; camera shots |
| `tools/textures.py`, `tools/music.py` | runes, vortexes, stone and the soundtrack, all generated |

## Run it
```
tools/live.sh <run> DesertWasteland_NecronRuins_mp_4p_01 7000 medium   # waits for the sandbox, holds it, puts it back after
tools/push.sh 25            # build and swap the demo into the running game
tools/look.sh sheet 3 4 30 60   # pictures of these seconds
tools/film.sh 60 && /usr/bin/python3 tools/music.py out/music.wav && tools/finish.sh
tools/stop.sh
```
Commands (`tools/shots.sh` reads them on stdin): `at <s>`, `run`, `rec <from> <to> <fps>`, `lab <fps>`, `shot <name>`,
`fx <volumetrics|shadows|bloom|flare|reflections|bolts|smoke> <on|off>`.

## Sound
`tools/arrival_mix.py` mixes the 20 s clip (`tools/arrival.sh` -> `out/the-arrival.mp4`) from the game's own effects and score plus the
packs' decoded speech, each placed on a picture event. `tools/extract_audio.py` pulls clips by name out of the installed game;
`tools/mixcheck.sh` renders the mix and reports loudness, the rise at each hit, and what a speech recogniser understands.
The full film still has the synthesised track of `tools/music.py`.
