<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Driving the game without the user (works)

Reference only while the no-launch rule under "When to Use" stands: the user withdrew his permission for
self-driven runs. Should he lift it: the game opens on his monitor (KDE Wayland, 3440x1440), so keep
runs short and always let it quit.

- `AutoPlay` plugin: inert unless `BepInEx/autoplay/request.json` exists at
  launch (`{"scenario": id, "seconds": 75, "maxSeconds": 900,
  "shotEvery": 15}`); it renames the request, waits for the menu
  (`WaitForMainMenu`), runs `Start_Scenario`, then `Shutdown`. Output in
  `BepInEx/autoplay/`: `status.json`, `autoplay.log`, `shots/*.png`,
  `spawns.tsv` (every structure/unit spawn with slot and position: the way
  to check where bases land). Text files dropped in `autoplay/cmd/` run
  `shot`, `quit`, or `exec <DebugCommand> args`.
- Launch over ssh: write the request, copy `DISPLAY`, `WAYLAND_DISPLAY`,
  `XDG_RUNTIME_DIR`, `DBUS_SESSION_BUS_ADDRESS` from the running `steam`
  process's environ, then `setsid nohup steam steam://rungameid/2272360 &`.
  Steam may spend a minute on shader processing first. Timeline: ~60 s to
  menu, ~70 s scenario load. Poll `status.json`; do not assume.
- `Start_Scenario` puts the camera on slot 1 and has the built-in AI play
  every slot, slot 1 included, so a run needs no orders (untested: whether
  a full match reaches an outcome). Screenshots are 7 MB PNGs; downscale
  before viewing.
- One-command loop on `ai`: `DOW4_HOST=9900x tools/autorun.sh <scenario id>
  <seconds> <out dir> [shot interval]` copies `build/{CustomMaps,AutoPlay}`
  DLLs (run `tools/build.sh CustomMaps AutoPlay` first), syncs `recipes/` + `recipes-dev/` (and empties
  the remote `maps/`; `SYNC_PACKS=1` installs `packs/` instead), launches,
  waits for the game to exit and fetches results (incl. `built/` when
  Diagnostics is on). `tools/draw_map.py <pack dir | dump id> out.png
  [spawns.tsv]` draws walkable area, plots, resource points and spawned HQs;
  look at it before choosing positions. autorun.sh and the testrun wrappers
  exit 0 when the game died mid-load: a run counts only when `status.json`
  reached `Running`/`Quitting` and `spawns.tsv` has unit rows. `status.json`
  is rewritten at screenshots, so a `Starting` with the same `phaseSeconds`
  in every run is the last shot before the death, not a timeout. Start a new
  plugin's tests from the scenario and start mode of a run that passed
  recently (Tyranid lobby runs: `HiveCity_Manufactorum_Custom_OrkTest_6P`)
  and change one thing at a time.
