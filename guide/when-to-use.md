<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# When to Use

**Test runs and pictures: `dow4-factions/tools/box_away.sh`, without a window, on `ai` or `9900x`, whichever is free first.** Nothing with a window and
nothing in the installed game on `9900x` unless he asks for it: he works and plays on that screen. Copying files or tidying plugins there over ssh is fine
while no game runs. When a check seems to need it, look for a way on `ai` first (another map, slot or start mode). Before every launch check that no other session's run
is going. Which test where: `references/test-speed.md`. Faction numbers, pack or `units.json` key changed: run/update the simulator, `references/balance-arena.md`.

**`9900x` is OFF for mod work while `~/.config/dow4/no-games` is there: no runs, Blender or installs, all on `ai`, whatever stands below.
Only the owner lifts it.** Else: `references/blender-away.md`.

Any question about DoW4 mods, maps or game files. Transports, altars: `references/transports.md`. Scripted missions, campaigns, single-fighter squads with a carried-over roster, pausing with orders, own menu screens: read `references/campaigns.md`. Lighting, time of day, sun: `references/lighting.md`; own lights, camera, fog, flares, filming, and the draft/tune/sweep order for mission cutscenes: `references/lighting-effects.md` (read it before writing or relighting any film). Sound, voices, score for cutscenes: `references/cutscene-audio.md`. 3D-print sculpts as units, the owner's local Tyranid pack: `references/stl-models.md`; own Blender sculpts of original leaders: `references/own-sculpts.md`; upgrades that swap a unit: `references/unit-upgrades.md`; unsold ones: `references/unsold-units.md`; abilities per unit: `references/unit-abilities.md`; video proof, melee strikes, unit panel picture, sliding feet, jerky animation: `references/unit-film.md`.

Goal the user is working toward: new 6-player skirmish maps designed so they
can grow to 8 players, plus general mods.

**Model work is not finished until (owner's rule): original kits are in `Media/Art`, and `tools/publish_viewer.sh` has run: `references/model-storage.md`.**

Open work, closing or pausing a session: `references/task-board.md` (`dow4` project on the tasks server).
