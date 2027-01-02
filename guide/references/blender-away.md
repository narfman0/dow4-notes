<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/blender-away.md. Edit the source, then run tools/sync.py. -->

# Blender jobs on mars

Switched off by the owner while `~/.config/dow4/no-blender` exists on `mars` (`no-games` does the same for test runs): everything runs on `ryza`,
the tools fall back by themselves. Remove the files only at his word.

Owner's decision: `ryza` is the bottleneck (one game sandbox, Blender beside it), so Blender and conversion work runs on `mars` when he is not
gaming there. Game runs stay on `ryza`.

`~/workspace/dow4-factions/tools/blender_away.py` takes blender's arguments and stands in for it. Default of `convert_whm.sh`, `pack_cards.sh`,
`pack_sheet.sh`, `remake/build.sh`, `surface_glb.py` (so `pack_surface.py`, `pack_paint.py`). The host name is in `~/.config/dow4/blender-host`.

- Where would a job go: `tools/blender_away.py --away-status`. Where did it run: the `away:` lines in its log.
- Own headless wrappers (the packs' `art/b.sh` pattern) have the Blender path written in: point them at `blender_away.py` instead of the
  binary. Do not copy the script: a copy misses later fixes.
- Runs on `ryza` instead when: a game runs there, it does not answer, all 5 slots (all sessions together) are taken, under 14 GB free, or a path
  among the arguments is outside `~/workspace`, `~/.cache`, the Hermes scratch, `/tmp`. Paths written INSIDE a script are not seen by that
  check: a script that reads `~/dow4-test` or `~/soulstorm-speech` needs `BLENDER_HOST=local`.
- A game started there stops the job, which starts again from zero on `ryza`; so does a lost connection. A job must be fit to run twice.
- Force local: `BLENDER_HOST=local`. Switch off from his side: `touch ~/.config/dow4/no-blender` on `mars`.
- A second helper machine without a graphics card takes jobs too: `references/blender-away-helper.md`.
- Files stay on `ryza` (sshfs in a bwrap sandbox, same paths). sshfs traps: newer versions refuse absolute symlinks (`no_contain_symlinks`), and
  Blender's add-on wheel reinstall breaks the user folder over the network, so that folder goes along as a throwaway copy.
- Measured: a final building remake 114-127 s there, 152 s on `ryza`, files byte for byte the same; about 1 s extra per start.
- Trying a remake recipe without touching the real result: `build.sh` starts Blender with `env -i` and does NOT pass `DOW4_WS` on, so the GLB still lands in the real
  `out/remake/<model>/` (seen 2026-12-31) while only the picture goes to the scratch folder. Use a model name that has no accepted build, or call Blender yourself with
  `DOW4_WS=<scratch workspace>` set. The recipe then writes to
  `$DOW4_WS/dow4-<race>/out/remake/`, wherever the recipe file itself lies; without it a `fast` test overwrites the accepted final build.
  Accepted finals are also on the asset server (`cooked/dow4-factions/<race>-remake/`).
