<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/test-speed.md. Edit the source, then run tools/sync.py. -->

# Faster test runs

Code: branch `fast`, worktree `~/workspace/dow4-mods-fast` (local). AutoPlay request fields `"fast"` / `"speed"`.

## Which machine for which test (the default way to test since 2026-12-25)

- Anything read from LOGS (what a pack's AI builds, resources, errors, texts, voices counted, crashes): the
  sandbox on `ai`, `dow4-factions/tools/boxmatch.sh <pack id> <out dir> [key=value...]`. Same arguments, same
  `match.md` as `matchrun.sh`. Measured: 6 min 20 s launch to closed game for a whole pack match (Tau, Chaos),
  ~140 s to the battle on a first run, game speed 5 really 2.0-1.7x late in a match. It needs nothing from
  9900x, so it runs BESIDE a 9900x queue: two machines halve a batch, and a fix can be tried the minute it
  compiles instead of waiting for the host.
- Anything judged by EYE (showcase photos, HUD art, screenshots for a README, model looks): 9900x,
  `showcase.sh` / `matchrun.sh`. The sandbox is 720p, low settings, no window.
- `boxmatch.sh` installs only the pack under test from local disk (packs stay in the sandbox and are rsynced:
  seconds), picks the slot by donor (OrkTest: Ork 1, AdeptusMechanicus 2, SpaceMarine 3), starts the isolated
  Steam when none runs and refuses when a Steam with a network runs. `PACKS_FROM=<snapshot dir>` takes packs from
  `pack_snapshot.py` copies; `PACKS=<repo>` for one outside the siblings (the Tyranid pack snapshot). With the
  pack on slot 2 or 3 there is no stock slot of its faction in the match: compare with an earlier run's control.
- A build in a worktree can be tested straight from that worktree (`cd <worktree> && tools/boxmatch.sh ...`): no
  merge to main first. Give an ABSOLUTE out dir under the main checkout's `out/runs/`: a worktree has no `out/`,
  (a relative path fails at once), and results written inside a worktree are deleted with it (one Tyranid match's
  logs were lost that way).
- One sandbox = one run at a time; `boxmatch.sh` waits for a running one. Queue several from a script file
  (`scratch/box_queue.sh` pattern: loop over pack ids, one digest per pack) with `background=true` + notify.
- Do not edit a script a queue is running (bash reads it as it goes): leave a worktree's `tools/` alone while a
  queue started from it runs, and merge it afterwards.
- 9900x fast: `FAST=1 SPEED=5 tools/matchrun.sh ...` (env passes through `testrun.sh` to `autorun.sh`) once
  dow4-mods main has the `fast` branch and its AutoPlay build.

## On ai, without a window (works)

    tools/steam-isolated.sh start          # Steam offline and without a network
    tools/boxrun.sh <name> '<request json>'  # results in ~/dow4-test/runs/<name>
    tools/steam-isolated.sh stop           # back to a normal, online Steam

Measured, Eldar pack match on OrkTest: 110 s launch to battle, 5 min 36 s launch to closed game (about 13 min for a
pack match on 9900x at normal speed). Sandbox: `~/dow4-test/box1`, own BepInEx, prefix, settings (720p, low).
Battle maps: only what is in `~/dow4-test/game/biomes`.

- NEVER have a normal Steam running on ai while tests run on 9900x. Steam there sees that ai has the game and answers
  each launch with a "Steam Remote Play: stream it from ai" prompt: nothing starts, the run ends `exit 1` after 5 min
  with no autoplay.log. Cost another session two matches. Remote Play off on ai does not stop the announcements;
  the network namespace does. A plain `steam -applaunch` misses the isolated Steam and starts a second, visible one:
  use `steam-isolated.sh launch`. Check: `ss -lnup | grep 27036` on ai must be empty.
- A stuck Steam prompt on 9900x clears with a Steam restart; look with a spectacle screenshot over ssh.
- Offline, the lobby makes its player rows only when the match starts, so the factions plugin's LobbySlots switch
  comes late and the slot keeps the old faction's clan: crash while loading. Use a slot whose recipe faction is the
  pack's donor (Space Marine donor: `LobbySlots = 3:eld`; Ork donor: slot 1).
- Eldar matches sometimes end without a result screen, at normal speed too (m03-eld); AutoPlay takes 25 s of ending
  sequence as finished.
- Speed 5 is about 3.8x early and 2x late in a match: one simulation tick per frame at most. The `speed:` lines in
  autoplay.log give the real figure.
- Steam's UI stalls at CreatingProcess while the monitor sleeps: `kscreen-doctor --dpms on` first.

## On 9900x

Steam's launch option there is `WINEDLLOVERRIDES="winhttp=n,b" $(ls ~/.local/share/dow4-test/steam-wrap.sh 2>/dev/null)
%command%`: normal game unless `~/.config/dow4-test/next` names a sandbox. Sandbox `~/dow4-test/box1` is set up.
`FAST=1 SPEED=5 tools/autorun.sh` and the sandbox have NOT been run there yet. At the player's settings the game fills
all 16 GB of VRAM, so two copies need low settings for both. `testrun.sh` resends ~415 MB of packs per run over Wi-Fi.

## Where a launch spends its time (9900x, ~190 s to the battle, not disk-bound)

- 43 s: BepInEx `PreloadIL2CPPInteropAssemblies = true`, slow under Proton. False in `BepInEx.cfg` is safe.
- 13 s: logos; `SplashScreenViewModel.Skip = true`.
- ~30 s: AutoPlay's fixed waits.
- 9 s: shader warmup; `ShaderWarmupControl._shouldPrewarmShaders`.
- Load tasks advance per frame, so the 60 fps cap slows them (`PrewarmPoolsTask` 2026 frames = 34.7 s).
- Per-task times: `grep -E '^[0-9]{6} ms' Player.log`; `tools/probe_start.py` adds wall-clock time per log line.
- `DawnOfWar4.exe` started directly asks Steam to launch it and quits: always start through Steam.
