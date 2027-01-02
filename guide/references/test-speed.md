<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/test-speed.md. Edit the source, then run tools/sync.py. -->

# Faster test runs

**A scripted run needs no timing by hand** (2026-12-30, `plugin/Pace.cs`): with `UnitFilm=`, or `HumanPlayer=true` and `PlayerOrders=`, `boxmatch.sh` plays at speed 5, drops to normal
speed only while something is filmed or a tooltip is read, and closes the game 20 s of game time after the last order. So no `SLOW`, no `SPEED=1`, no reckoned `SECS`; idle orders such as
`wait 1500` at the end only cost time. `Pace=false` for a run that has to play on. Measured on the Dark Eldar panels: launch to closed game 3 min 13 s instead of 6 min on `mars`,
all 93 pictures and 62 tooltips the same. A film of 18 abilities ends after 6 min of battle, not after the 640 s that were asked for. Needs a checkout from e57dd7a on.
- **First prove that the pack was in the match, then read `match.md`.** When the plugin refuses a pack, the match is played by the stock donor faction to a clean end, and `match.md` still says "plugin faults: 0" because nothing was hooked.
  `factions/factions.log` has to show the plugin version you meant, `pack <id> "..."` with its models, and `lobby: slot N switched to faction ...` (with a `LobbySlots` run); `packs: 0`, `no packs: nothing hooked` or a log of a few hundred bytes =
  nothing of ours was tested. Same check before calling a change to the test tools proven "with a pack".
- **Build the plugin in every new worktree (`DOW4_SCRATCH=~/.cache/dow4-dump tools/build.sh`), never copy `build/` from the main checkout:** nobody builds there, so its DLL can be several releases old and refuse today's packs. `build.txt` only
  gives a checksum; the version stands in `LogOutput.log` (`Loading [DoW4 Factions x.y.z]`).
- **Panels, menus and tooltips: `PICTURE="1920x1080 low"`.** Text and icons are as sharp as with `medium`, and two such runs fit side by side on `mars` (14.8 of 15.9 GB of graphics
  memory). `medium` only for looks: of those only one runs there at a time, and until 2026-12-30 that left the second place empty while seven runs waited.
- At speed 5 several orders fall into one frame. `PlayerOrders` therefore waits for the screen after `select`, `look` and `shot`; without that four pictures were missing and
  one tooltip was of the wrong unit. After speeding anything up compare the NUMBER of pictures and the tooltip texts with a slow run, not only the time.
- **Orders and the computer player in ONE match:** `LobbySlots=1:<id>,3:<id>` on `HiveCity_Manufactorum_HiveCity_01_Skirmish_6P_01` (packs on Space Marine rules), `HumanPlayer=true`,
  `ALLIES=4 ENEMIES=0`: slot 1 obeys `PlayerOrders`, slot 3 is played by the computer, and `foes <unit> x y 3` hands it squads (`... 4` = Orks to fight). Needed for abilities the
  computer player missed in a short match, because `HumanPlayer` holds for the whole match. On the two-player map slot 2 is Ork, a Space Marine pack cannot sit there.
- `raze <id>` destroys the FIRST building of that id slot 1 owns, usually a starting one, not the one you just `raise`d (`raze <id>#2` takes the second). Film the building that falls:
  compare the entity number in the log's `raze` line with `spawns.tsv`, and see it fall in the picture. A film of a banner that merely stood there was once handed in as proof.
- Orders after a `UnitFilm`: give their first tick later than the film's end (16 scenes: about 6700), else the film's clean-up removes the squads of the same kind (`W=`) you just spawned.
- **Memory:** `boxrun.sh` closes a game above 17 GB (`ryza`) or 20 GB (`mars`), log line `MEMORY: ...`. That is a finding: a stratagem whose data is missing filled 60 GB
  in half a minute and `mars` had to be restarted. Never go round the guard, `ryza` has half the memory and runs Hermes itself.
- "The game never started" on `ryza` and the last Steam line is `waiting for user response to ShowGameArgs`: Steam hung between two runs that followed each other closely. Not the pack's fault; the same run queued again played.
- A place that is `free` while runs end in "could not start" there: a leftover process keeps the service's name (`systemctl --user kill dow4-away.service` on mars). `box_away.sh` does that itself now.

## Steam: what it costs, and a run without it (DIRECT=1, works 2027-01-01)

**A test match needs no Steam client: `DIRECT=1` in the environment of `tools/boxrun.sh`, `boxmatch.sh` or `box_away.sh`** (owner's decision 2027-01-01: the game's own program is taken out of the wrapper for the sandboxes; no emulator). `DawnOfWar4.exe` is wrapped in Valve's DRM: its code section is encrypted and a stub starts in its place which only lets a process through that Steam launched (started by hand the game dies before Unity writes one line of `Player.log`; no file of the game imports `steam_api64.dll`, it is loaded at run time). `dow4-mods/tools/unwrap_dow4.py dump` copies the decrypted code section out of ANY Steam-started run on the machine (reads `/proc/<pid>/mem` only; one image per game build under `~/.cache/dow4-unwrap/<exe sha256>/`), `build` writes an exe that starts on its own (same file, code section from memory, entry point `0x1264` for build 27447005, wrapper section zeroed), and `boxrun.sh` with `DIRECT=1` puts it into the sandbox for the run and the shipped exe back afterwards. Started that way the game finds no Steam API, logs `InvalidOperationException: Steamworks is not initialized` once and plays: lobby runs reached `phase Running` and closed cleanly on `ryza` and `mars`.

- A new game build needs one dump more and its own entry point in `ENTRY` (the MSVC start thunk in the decrypted `.text`: `sub rsp,28h; call; add rsp,28h; jmp`, in `.pdata`, referred to by nothing). A wrong entry point hangs at Wine's process start (one thread, no `Player.log`), it does not crash. `box_away.sh` sends the dump to the other machine with the run.
- **The task pipeline ("the factory") runs without Steam since 2027-01-01, and so should every other session:** its rules (`~/.hermes/scripts/task-pipeline/dow4.md`) tell each worker to put `DIRECT=1` in front. The scripts themselves still take
  Steam when it is missing, and workers started before that evening do not know the rule. Before saying which way runs go, look (`tr '\0' '\n' </proc/<pid>/environ | grep ^DIRECT`). Back to Steam only for the online lobby, `RestartScenario`, and a game build that `unwrap_dow4.py` does not know yet.
  Proven with a pack in the match: Tyranids on `ryza` and on `mars`, the released Tau zip through `release_test.sh` on `mars`, each offline and with its results complete, those on `mars` beside a Steam run. It is as fast as with Steam: 6 to 7 fps late in a fast match is the map and the units, so compare a suspicious rate with a Steam run of the same pack, map, machine and minute of the match before blaming the way it was started.
  Only the Steam client goes: Proton and the Linux runtime from the Steam folder, and a graphics card, are still needed.
- **The dow4-mods checkout that the run uses needs `tools/no-net.sh` (464e174), the dow4-factions one bdb087f.** Older scripts break on `mars` or go online. What a run without Steam needs, and they lack:
  - the shipped exe from the folder that the sandbox's `DoW4Test_Data` link names, not from a fixed `~/dow4-test/game`: on `mars` the game lies in the Steam folder. Sign: exit 1 after some 12 s, `FileNotFoundError ... DawnOfWar4.exe` in the `.out` file;
  - no line in `~/.config/dow4-test/next`: a `steam-wrap.sh` at work for another sandbox reads it and would start the same sandbox a second time;
  - the unwrapped exe built straight into its own sandbox: two runs side by side would overwrite a shared copy;
  - no network (`no-net.sh`): only Steam's namespace kept the game offline. Without it the game calls Unity and Deep Silver at every start, and two games want the same debug port. Check: `Curl error 6: Could not resolve host` in `Player.log` is the good sign;
  - a guard in every script that starts Steam itself (`grep -ln steam-isolated tools/*.sh`), `release_test.sh` and `determinism.sh` among them.
- On `mars` gamescope crashes (exit 139 or 134, in its own `CVulkanDevice` clean-up) whenever its program has closed, without any game too: `boxrun.sh` shows `Segmentation fault` after `quit`, the results are whole. Since 91f6960 no core dump is kept of it, those of the game still are. Not seen on `ryza`.
- Judge frames a second only against a run through Steam of the same map, machine and minute: on `Custom_OrkTest_6P` both fall to 6-7 late in the match.
- The unwrapped exe is a modified copy of the game's program: it stays on the test machines and goes into no repository, zip or release.
- Not seen yet with DIRECT: `RestartScenario`, the online lobby tests, `determinism.sh`, two DIRECT games at the same time (graphics memory is the limit: 3.98 of 8.2 GB per run at 720p low on `ryza`). Two runs queued together usually play one AFTER the other, because each takes
  the first place that comes free: before calling "side by side" proven, compare the place and the `launch`/`quit` times of both in `matchrun.log`.
- **On `mars` gamescope crashes in its own clean-up each time a DIRECT run closes** (`Segmentation fault` in `matchrun.log`, `CVulkanDevice` destructor in `coredumpctl info`). The game has quit by then and the results are complete, so it is no finding about the pack. It happens with no game at all
  (`gamescope --backend headless -- sleep 1`). Each crash stores a dump of 5 to 15 MB unless the checkout's `boxrun.sh` has the `ulimit -S -c 0` / `prlimit --core=unlimited:` pair (`grep prlimit tools/boxrun.sh`): the limit is for gamescope only, the game below it must keep its dumps, they are needed for "The game is gone without a word".
- **Try a change to the launch chain without the game first:** `tools/no-net.sh gamescope --backend headless -W 1280 -H 720 -- sh -c 'echo $DISPLAY; sleep 4'` on the machine in question, two at once for clashes, takes seconds and no place in the line. Then ONE real match before pushing, because every worker uses the
  shared `dow4-mods` checkout.
- A direct start of the SHIPPED exe is not harmless: its relaunch request (`console_log.txt`: `ExecuteSteamURL "steam://run/2272360//<args>"`) parks the headless client on a `ShowGameArgs` dialog that nobody clicks, and every later `-applaunch` is ignored, so the whole queue stands. Sign: `LaunchApp waiting for user response to ShowGameArgs` and no game while waiters ask. Cure: `tools/steam-isolated.sh stop own` then `start` (about 16 s); a waiting `boxrun.sh` survives that if no 15 s ask falls into the gap.
- Memory: the client is 0.56 GB RSS idle and 0.59 GB while a game runs, 430 MB of it the `steamwebhelper` UI; there is no supported start without that UI. The game itself takes 4-10 GB: Steam is about 5 % of a run.
- Time: with the client up, 0-1 s from `-applaunch` to the game process (`GameAction ... DelayLaunch` to `CreatingProcess` in `console_log.txt`). A client started fresh needs 16-60 s, and its first launch waits about 26 s at `ShowInterstitials`/`ProcessingShaderCache`. `box_away` on `mars` starts and closes a client for every run, 45-90 s of a 5-6 min run: the only Steam cost worth removing, and keeping the client up there needs the owner's word, because his own Steam on `mars` wants it gone (`~/.steam/steam.pid`).
- The game's own way to the battle (25-40 s to the menu, 110-150 s to the scenario with `fast`) is four to ten times Steam's share: the lever for runtime is `RestartScenario` in a running game ("Without graphics"), not Steam.
- Graphics memory is the limit on a second game, not Steam: read `/sys/class/drm/card*/device/mem_info_vram_used` during a run before deciding (3.98 of 8.2 GB on `ryza` at 720p low, 1.5 min into a run; the 7.3 GB figure came from other settings).
- To copy a real launch (for a probe that must run outside `boxrun.sh`): the command stands in `logs/gameprocess_log.txt`, the variables in `/proc/<pid of the steam-wrap.sh process>/environ` while a game runs. Start such a probe under `systemd-run --user`, only after `. tools/box_wait.sh; box_wait` has given you the box, and leave `BepInEx/autoplay/` of a running game alone (deleting its `status.json`/`autoplay.log` there costs another session its run). Afterwards watch the next waiter's game come up (`ps -eo args | grep '^[A-Z]:.*DoW4Test'`) before you leave.

## A play version for the owner, before any release

`tools/playtest.sh [pack worktree ...]` (env `PLUGIN=<checkout>` for another build) puts the newest plugin and all packs beside his game on `mars`, seconds, no change to the game.
`INSTALL=1`, or `install.sh` in `~/.local/share/dow4-playtest` there, puts it in; `undo.sh` goes back. Only with his word, and never while he plays. Tell him what is in it, what no
match has shown yet, and what to look at. He wants to try things himself as early as possible (2026-12-30): offer it as soon as a build is merged and has survived ONE match,
not only when the pack is through its review. What he finds goes on the task as a comment.
Installing it, in this order:
1. Read `next/VERSION.txt` there NOW, not the version you offered: workers replace `next` at any time. If it differs, check that its plugin hash stands in the `build.txt` of a
   clean run (`grep -l <hash> out/runs/*/build.txt`) and tell him that he got a newer one. When `main` has a fix that he needs and `next` lacks, build in a worktree
   of `origin/main`, play one match, then `playtest.sh`. "Install pack X" can already be done: compare with the installed `VERSION.txt` first.
2. In that match's `match.md` read BOTH lines, "plugin faults" and "`<Error>` lines naming a `_<id>_` id", and report both. Judge an error by whether earlier runs of the
   pack and the stock unit or building log it too. Harmless: `Could not find Target Transform for VisualEffect Idle on bdg_<id>_production3` (brazier fires; the stock
   Space Marine building logs it as well).
3. **His Tyranids hold Retribution art only (owner's rule), the installed copy included.** Before carrying the installed `packs/tyr` over into `next/packs/tyr`, audit it
   (`references/art-sources.md`, "Auditing an installed copy"): copying it unseen brings withdrawn art back. Pack and plugin must fit each other: a pack with newer tables needs the
   newer plugin. Note in `VERSION.txt` which build it is, and compare a checksum of the folder before and after.
4. No game running, `install.sh`, then check the plugin hash, 15 packs, no broken links. Add a line to `~/.local/state/task-pipeline/batch/playtest.md`: what is installed, by whose word.

His installed game has no memory guard and stays at the build he got: name the orders or stratagems he should avoid because of a known fault, and when something is taken out
or repaired on `main` later, tell him in what way his play version still differs.

`mars` takes no runs while the owner's `~/.config/dow4/no-games` exists there (`box_away.sh --status` says "switched off there"): do not remove it
without his word, do not go round it with `testrun.sh`, `matchrun.sh` or `showcase.sh`. Read the file: a session can have set it too, and then it
says why and what has to be done first.

Start every match with `tools/box_away.sh <pack id> <out dir> [key=value...]` (same arguments and env as `boxmatch.sh`; `--status` = who is free,
what runs, who waits). It waits in line for both machines and takes the first free one: `ryza`, or `mars`, where runs are allowed ONLY without a
window (owner, 2026-12-29). Several packs stay on `ryza` unless `NOART=1` (tables only, donor looks: right for matches between computer players); `SPIKE` and `DOW4_BOX` stay on `ryza`.
TWO matches fit side by side on `mars` (places 1 and 2: sandboxes `box1`/`box2`, folders `away`/`away2`, services `dow4-away`/`dow4-away2`, one shared Steam that the
last one closes), measured 2026-12-30: both keep 5.0x, 177 s against 172 s alone; graphics memory 13.0 of 16.3 GB at 720p, 16.2 with two at 1080p medium, so only one
run with a `medium` `PICTURE` at a time. `ryza` (8 GB, 7.3 in use by one game) takes one.
`ONLY_AWAY=1` while the owner plays: the run keeps the first place in line, never uses `ryza`, and nobody behind it gets `ryza` either (27 min lost, 2026-12-31). Use it only when `--status` shows the desktop free.
What one more place needs, on any machine: x86 with Proton, about 7.3 GB of graphics memory of its own at low settings (cards do not pool: a second card means a second place, not a
bigger one), about 10 GB of RAM with peaks to 18, about 4.5 CPU cores, a sandbox on disk. `srv` has no GPU, so it can take builds and offline checks, not matches. Steam starts a game only once: a later copy is started by the running `steam-wrap.sh`, which
reads `~/.config/dow4-test/next` again. After a game update run `sandbox.sh setup` for BOTH boxes there, else place 2 stays shut ("another game build"). A run from a
checkout older than b5a997d has mars to itself. Testing these scripts: a queue of your own (`XDG_RUNTIME_DIR=<dir>`, `ONLY_AWAY=1`), or a pretended game stops workers' runs. There it uses the sandbox `~/dow4-test/box1` and a Steam without a
network that it closes after the run. Free = no Steam, no game, 20 GB of memory; `~/.config/dow4/no-games` there switches it off, a run in progress
too. When he opens Steam or a game the run stops and starts again on `ryza`, at its old place in the line. A lost connection does not end the run.
The run there is the user service `dow4-away`; `build.txt` in the results names the machine and the plugin's checksum. The GPUs differ: keep runs you
compare picture by picture, or for determinism, on one machine. A checkout whose `tools/box_wait.sh` has no `box_join` is older and jumps the line: rebase it.
**The owner works off `main`:** push a finished change that builds and passes the offline tests at once, then run the matches and repair on `main`. Worktrees only keep sessions apart, they are no place to hold work back.

**`testrun.sh` and `showcase.sh` delete the plugin folder with all packs of the INSTALLED game on `mars` first.** They are no sandbox runs, also when queued unattended. For pictures of a pack
use `box_away.sh <id> <out> Showcase=<id> ...` (arguments: `DRY=1 tools/showcase.sh`). `testrun.sh` refuses while `VERSION.txt` marks his own installation (a checkout without that guard does not: `grep -n REPLACE_INSTALLED tools/testrun.sh`); backups: `mars:~/.local/share/dow4-playtest`.
If his packs were wiped all the same: stop the queued runs that would do it again, move the damaged folder aside, restore plugin and packs from release zips whose digest matches GitHub and
private builds from the newest `before-*` backup, each into an EMPTY folder (copied onto an existing one, a pack ends up nested inside itself). Then compare every file with its source and tell him.
`mars` is the owner's own screen: runs WITH a window or in his installed game (`testrun.sh`, `matchrun.sh`, `showcase.sh`) only when he asks for
one; what is written about mars runs below applies to those. A sandbox that was never used lacks `plugins/DoW4AutoPlay/` and the DLL and
recipes of `DoW4CustomMaps` (sign: `scenario ... not found`); the script brings them. Film frames are GBs and come back over Wi-Fi.
It also takes a release test: `RELEASE_ZIP=<zip> RELEASE_REQ='<AutoPlay json>' PACKS=<pack copy> tools/box_away.sh <id> <out> LobbySlots=1:<id>`.
When he says he is done with `mars`, his idle Steam is usually what still keeps runs away. Check over ssh that no game, download or cloud sync
runs and that no other session tests there, close it with `ssh mars 'bash -s' < scripts/close_owner_steam.sh` (this skill; it takes only the Steam in the normal network, so the tests' own one stays, and refuses while
a game runs), confirm with `--status`, and tell him that you closed it and how to keep runs off. Without his word leave it open, but ask for that word as soon as `--status` shows "Steam is open there" with runs waiting:
it costs two of the three test places and, through `away_up.sh`, the extra workers.
Never close a Steam under somebody else's game: other sessions start the installed game through whatever Steam is open. First-time dialogs
(telemetry, painter tutorial) cover lobby and painter pictures there: judge those from the log or on `ryza`.
Deaths on film need a pack copy with tiny squad health and several enemy shooters; look for the body, not only for the log's "dying" count.

Code: dow4-mods main (the `fast` branch was merged and deleted; the helper scripts in `~/dow4-test/` point at
`~/workspace/dow4-mods`).
AutoPlay request fields `"fast"` / `"speed"`. Send `"seconds": 0` when a plugin or replay decides the end: left out it means 120 s and the
game quits early with exit 0 (`run time over` in autoplay.log).

## A machine without a desktop, or with few cores (phobos, 2027-01-01)

- `tools/screen-env.sh` (dow4-mods main, 6f83b04) gives Steam a small Xvfb screen `:50` when no plasmashell runs. Never hand an EMPTY `WAYLAND_DISPLAY` on: headless gamescope then dies with
  `Failed to connect to wayland socket: .`
- **Loading hangs for good on a 2-core CPU** (phase `Starting`, CPU 13 %, GPU 0 %, last line `[LoadScenarioTask] Loading scenario`): three of three runs hung, two of two went through with
  `export WINE_CPU_TOPOLOGY=8:0,1,0,1,0,1,0,1` in `~/.config/dow4-test/env` (read by `sandbox.sh`). `Logical Processors:` in Player.log shows what the game sees.
- New Steam on a machine: copy `steamapps/common` and the appmanifests with Steam closed, set the launch option, `DisableShaderCache` (else it loads 26 GB of shaders). The licence box
  (`ShowEula` in console_log.txt) blocks the start: carry over the `2272360_eula_0` line only when he has accepted the same version elsewhere. Sign-in: a page with the live QR code and its link.
- The `.bind` section of the exe is Steam's wrapper; such a machine needs no Steam emulator and no client:
  `DIRECT=1` on the exe without the wrapper ("Steam: what it costs" above).

## Without graphics: does the question need the game at all?

The game's own combat cannot run without the game: it is compiled into it, and `Game.SetupBattle` makes the battle and its view
together. What can run alone is everything AROUND the fight: rosters, injuries, experience, money, prices, who snowballs. Keep those
rules in a project with no reference to the game or Unity, and only start the game for what is left.

Worked example, public `narfman0/dow4-necromunda` (`core/`, from the repo folder):

    tools/core.sh test data/roster.json                 # the rules' own checks
    tools/core.sh balance data/roster.json 1000 12      # 1,000 campaigns of 12 fights, averages
    tools/core.sh new /tmp/c.json data/roster.json 7    # one campaign, seed 7 (same seed = same campaign)
    tools/core.sh play /tmp/c.json 3                    # three turns, told line by line
    tools/core.sh roster /tmp/c.json <roster.json>      # write the roster for the next fight in the game
    tools/core.sh apply /tmp/c.json <result.json>       # take over a fight that was played in the game

Numbers to tune: `core/rules.json`; no rebuild needed. It needs a .NET SDK, not the game.

Measured on `ryza`, 2026-12-27 (game: three sandbox runs of a 20-man fight at speed 1, 1080p medium):

| | Game | Rules only |
|---|---|---|
| Until something happens | 95-110 s launch to battle | 0.1 s |
| One fight | 155-172 s launch to closed game, 48 s of it the fight | 0.1 s, nearly all program start |
| One campaign of 12 fights | about 33 min, one launch per fight (reckoned) | 0.1 s |
| 1,000 campaigns (12,000 fights) | about 23 days (reckoned) | 1.4 s |
| After a code change | build, then a full run | 1.9 s, build and all checks |

Waiting for the shared sandbox comes on top for the game and does not exist for the rules.

The game column ALREADY has every start tweak below switched on (`"fast": true`, logos skipped, preload off: seen in the runs' logs). It does
not have game speed 5: those runs were at speed 1 for the pictures.

| Tweak | Switch | Cost without it |
|---|---|---|
| No intro logos | `"fast": true` in the AutoPlay request | 13 s |
| No shader warmup | same | 9 s |
| Short waits in AutoPlay's own steps | same | most of ~30 s |
| No 60 fps cap or vsync while loading | same | pool prewarm alone took 34.7 s with the cap |
| BepInEx does not preload the interop assemblies | `PreloadIL2CPPInteropAssemblies = false`; set in the sandbox, `FAST=1` in `autorun.sh` | 43 s |
| Game speed 5 | `"speed": 5`, `SPEED=5` | shortens the fight only: really about 3.8x early, 2x late |

The costs were measured on `mars` at a normal start (~190 s to the battle), the table above on `ryza`: do not subtract one from the other. A
same-machine run with and without the tweaks has not been made.

What the time does not buy: the fight in there (`QuickFight.cs`) is a stand-in. No map, cover, movement, ranges or real weapon numbers, and
it is not calibrated against the game. Use it to compare campaign rules with each other, never to say how a fight in the game will go.
Weapons, health, fight length, colours, names and crashes still need the game.

Where a launch to battle goes (two of those runs, from Player.log): scenario load 16 s, pool prewarm 14-17 s, systems 11 s, data 6 s, HUD 5 s.
Not built yet: a middle way that starts the game once and repeats fights in it. The code has `RestartScenario` / `RestartMission` (read, never
called by us). It would save the launch for every fight after the first, not the graphics.

## Which machine for which test (the default way to test)

- Anything read from LOGS (what a pack's AI builds, resources, errors, texts, voices counted, crashes): the
  sandbox on `ryza`, `dow4-factions/tools/boxmatch.sh <pack id> <out dir> [key=value...]`. Same arguments, same
  `match.md` as `matchrun.sh`. Measured: 6 min 20 s launch to closed game for a whole pack match (Tau, Chaos),
  ~140 s to the battle on a first run, game speed 5 really 2.0-1.7x late in a match. It needs nothing from
  mars, so it runs BESIDE a mars queue: two machines halve a batch, and a fix can be tried the minute it
  compiles instead of waiting for the host.
- Anything judged by EYE (showcase photos, screenshots for a README, model looks): the sandbox too, with
  `PICTURE="1920x1080 medium"` in front of `boxmatch.sh` / `release_test.sh` (default is 720p, low). For
  the HUD of a SpaceMarine-donor pack see `references/faction-packs.md` "Repos".
- `boxmatch.sh` installs only the pack under test from local disk (packs stay in the sandbox and are rsynced:
  seconds), picks the slot by donor (OrkTest: Ork 1, AdeptusMechanicus 2, SpaceMarine 3), starts the isolated
  Steam when none runs and refuses when a Steam with a network runs. `PACKS_FROM=<snapshot dir>` takes packs from
  `pack_snapshot.py` copies; `PACKS=<repo>` for one outside the siblings (the Tyranid pack snapshot). With the
  pack on slot 2 or 3 there is no stock slot of its faction in the match: compare with an earlier run's control.
- A worktree outside `~/workspace` (a reviewer's, under scratch) finds no sibling `dow4-mods`: export `DOW4_REF=~/workspace/dow4-mods/ref` and
  `DOW4_MODS=~/workspace/dow4-mods` first, else the build gives 1,650 errors and `box_away.sh` ends at once. Its pack worktree needs `out` as a link to the main checkout's.
- A build in a worktree can be tested straight from that worktree (`cd <worktree> && tools/boxmatch.sh ...`): no
  merge to main first. Give an ABSOLUTE out dir under the main checkout's `out/runs/`: a worktree has no `out/`,
  (a relative path fails at once), and results written inside a worktree are deleted with it (one Tyranid match's
  logs were lost that way).
- One sandbox = one run at a time (`ryza` has one, `mars` two); `boxmatch.sh` waits for a running one. Queue several with this skill's
  `scripts/box_queue.sh <checkout> <prefix> <pack id>...` (`background=true` + notify; one digest per pack).
  `boxmatch.sh` and `release_test.sh` take their turn through `tools/box_wait.sh` (look and claim in one step under
  `flock`), so several callers, other sessions included, can wait at once; a script that launches the sandbox any
  other way must call `box_wait` first or two runs install over each other. First come, first served (a ticket file per waiter, locked).
  A campaign session reserves the sandbox for whole batches (up to 90 min) and can win it again before you: check `ps` for
  `holds the sandbox` first, prepare and check everything offline, queue ALL the runs a question needs behind each other
  (`systemd-run --user`), start one `background=true` + notify waiter on them and end the turn with a status. Do not sit in
  foreground waits and fill none with a long `sleep` (the owner hates it): work beside the wait and check with one bounded
  poll that prints `--status`, the queue and the run's state; a wait that outlasts `box_wait`'s limit (2400 s when the line
  is held by batch after batch) needs a longer limit, not a second ticket. Never stop the other session's batch.
  Never start `boxmatch.sh` in a foreground call at all: the wait for the sandbox can outlast the call's time limit, and the
  timeout kills the run before it has started.
  `--status` says `here: busy` with NO `boxrun.sh` line under it while waiters pile up = a leftover test game: Steam can start the game a second time after a run has ended, and it then sits in
  the menu for good. `box_wait.sh` on main closes one after three minutes; a checkout from before that does not. By hand: make sure that no `boxrun.sh`, no `holds the sandbox` process and no
  `autoplay/request.json` is there and that autoplay.log ends in `closing the game`, then `dow4-mods/tools/sandbox.sh stop ~/dow4-test/box1 2>/dev/null` (without the redirect it prints
  hundreds of harmless `Permission denied` lines). The waiting runs keep their places; tell the running cards to restart nothing.
  Waiters but no game running: look for `holds the sandbox` (another session's download or batch, read its log) and for a
  `boxrun.sh (installing)` process whose script is gone. From an old checkout that mark is a `sleep 900`; the new one ends with its script.
  Third cause: a plain `rsync` of `~/dow4-test/` to another machine, which an older `tools/box_wait.sh` takes for a run being installed. Find it with `ps -eo pid,etime,args | grep '[r]sync.*dow4-test'`, and read the
  `box_wait.sh` in the WAITER's folder (`readlink /proc/<pid>/cwd`), not the one on `main`. Measure how long the copy still takes before acting: let it end when that is shorter than a restart, because `determinism.sh`
  started again records again. Never kill the copy, it is another session's.
- "Wait with tests until <time>": look whether the own run is waiting or already in the game, stop only a waiting one
  (`systemctl --user stop <unit>`), and set it for the time with `systemd-run --user --on-calendar='<date time> America/New_York' ...`. Launch
  nothing before that; work that needs no game may go on. Say that other sessions' runs are not affected.
- A run started with `subprocess.Popen` inside `execute_code` dies with that kernel after about 30 idle minutes, in the middle of the match (`stopping the run on mars` in its log, looks as if somebody had cancelled it). Start runs with `systemd-run --user --unit=<name> --working-directory=... --setenv=PATH="$PATH" -p StandardOutput=file:<log>` and wait with `systemctl --user is-active <name>`.
- Chain runs in ONE script file (`q.sh` with the runs one after the other) and start that in the background. Do not make a second waiter
  that polls `pgrep -f`/`ps | grep` for the first: the pattern also stands in the waiter's own command line, so it waits on itself for
  ever, and killing by the same pattern kills your own shell. To add runs, append a new script that waits on a PID or a result file
  (`match.md`). After queueing, check that the first run's log file exists.
- The plugin and packs are copied when a queued run gets its turn, not when it is queued: a rebuild in that worktree
  changes what the waiting runs test. Note which build a result belongs to before comparing two runs.
- `OVERRIDE=1` (where the checkout's `boxmatch.sh` has it; `testrun.sh` always) installs the local stand-in models too.
  Without it the sandbox shows the packaged models, not the ones the user plays with.
- Do not edit a script a queue is running (bash reads it as it goes): leave a worktree's `tools/` alone while a
  queue started from it runs, and merge it afterwards.
- AutoPlay is installed from `dow4-mods/build/AutoPlay` at the start of EVERY run on either machine (`autorun.sh`
  and `boxrun.sh` copy it; `boxmatch.sh` takes its tools from `../dow4-mods` when that has `boxrun.sh`). Rebuilding
  AutoPlay therefore changes what a running queue's next match gets: say so when reporting, or wait.
- mars fast: `FAST=1 SPEED=5 tools/matchrun.sh ...` (env passes through `testrun.sh` to `autorun.sh`; BepInEx's
  preload setting is switched off for the run and put back).
- A digest over several runs (one block per run: result, pack row, AI line, resource line, fault counts) goes in
  a script file, as `scripts/box_queue.sh` does at the end of each match. A long inline loop with nested quotes
  and command substitutions is refused by the terminal's command guard, and the refusal costs the turn. A refused background launch
  comes back as `BLOCKED` among the other results and queues nothing: read each launch's own result before telling the user it is queued.
- If the game host stops answering mid-run (`Connection closed`, then `No route to host`; the fetch rsync hangs:
  kill that one pid and the run script ends), the run could not clean up: the test plugin, its config with
  `LobbySlots`, and `PreloadIL2CPPInteropAssemblies = false` (FAST runs) stay on the
  host. Start `scripts/host_restore.sh` (background + notify; it waits for the host, never stops a running game)
  and TELL THE USER the host is not as he left it until it has run: his rule is that the game stays playable.
  The run's `match.md` then says "the game never started", which is false: rewrite it to what happened.
- After starting any background run, look once before telling the user it is running: the `launch HH:MM:SS` line
  in the run log and `status.json` with a phase. A start that dies in its first second (missing out dir, busy
  host, wrong path) otherwise gets reported as a run in progress.

## On ryza, without a window (works)

    tools/steam-isolated.sh start          # Steam offline and without a network (not with DIRECT=1: a run needs no client, see "Steam: what it costs")
    tools/boxrun.sh <name> '<request json>'  # results in ~/dow4-test/runs/<name>
    tools/steam-isolated.sh stop           # back to a normal, online Steam

Measured, Eldar pack match on OrkTest: 110 s launch to battle, 5 min 36 s launch to closed game (about 13 min for a
pack match on mars at normal speed). Sandbox: `~/dow4-test/box1`, own BepInEx, prefix, settings (720p, low).
Battle maps: only what is in `~/dow4-test/game/biomes`.

- `steam-isolated.sh stop` closes EVERY Steam of the user, `stop own` only the one without a network: on `mars` always `stop own`.
- NEVER have a normal Steam running on ryza while tests run on mars. Steam there sees that ryza has the game and answers
  each launch with a "Steam Remote Play: stream it from ai" prompt: nothing starts, the run ends `exit 1` after 5 min
  with no autoplay.log. Cost another session two matches. Remote Play off on ryza does not stop the announcements;
  the network namespace does. A plain `steam -applaunch` misses the isolated Steam and starts a second, visible one:
  use `steam-isolated.sh launch`. Check: `ss -lnup | grep 27036` on ryza must be empty.
- A run that ends with `the match did not start within 5 minutes`, 0 ticks, and `Could not open file ns:` lines in its `Player.log` (none in good runs): the game hung while loading, seen on `mars` four
  times, cause unknown, twice two games had started in the same seconds. The place stays taken for 30 minutes: look at `status.json` there after 7 minutes, send TERM to your own `box_away.sh` (it cleans up) and start again;
  `DOW4_BOX=$HOME/dow4-test/box1` keeps the repeat on `ryza`. Do not queue two runs of your own within seconds of each other.
- Queueing two own runs for `ryza` within seconds can also end one at once (`Steam is not running`).
- `determinism.sh`: `GRANT` and `ORDERS` are ONE list carried out strictly in turn. A late `GRANT` order holds back every `ORDERS` line behind it: keep the last `GRANT` tick before the first order.
- A stuck Steam prompt on mars clears with a Steam restart; look with a spectacle screenshot over ssh.
- After a FAST start the lobby makes its player rows only when the match starts, on BOTH machines (online mars
  too, so it is not Steam's offline mode): `lobby screen rows: 0` in autoplay.log right before `asked the lobby to
  start`, and the factions plugin's `lobby: slot N switched to faction ...` line comes ~3 s AFTER the start. The
  pack's faction pick happens when its row is made, so a slot of another faction keeps the old faction's clan and
  the game dies ~40 s into loading (run over after ~2 min, `match decided: NO`, Player.log just stops). Waiting
  does not help: AutoPlay was made to wait 30 s for the rows on mars and they never came (f02-csm; reverted).
  The way round: the pack on the slot whose recipe faction is its donor (OrkTest: Ork 1, AdeptusMechanicus 2,
  SpaceMarine 3). `boxmatch.sh` always does that and `matchrun.sh` does with `FAST=1` (`SLOT=<n>` overrides).
  Cost: with a fast start the pack is not the local player (no pack HUD in the shots) and a slot 2/3 pack has no
  stock slot of its own faction beside it. For HUD pictures use `SPEED=5` WITHOUT `FAST=1` on mars (normal start,
  pack on slot 1). Real fixes, neither done: the plugin picks the faction on the lobby setup instead of on row
  creation (`Lobby.cs`), or the fast start waits for the real main menu before it opens the lobby (the normal
  start, which waits for `main menu: ok`, gets its rows at once).
- A theory about WHY a run failed that rests on one machine's runs is a guess: before writing it down as a rule,
  reproduce it on the other machine or name it a guess (the "offline" reading stood as a rule for a day, and its
  replacement, "the rows come after 15 s, wait longer", was told to the user and refuted by the next run).
- A fast match can STALL late on: autoplay.log `speed: 0 s of game time in 30 s = 0.0x` with the frame rate falling
  (16, 12, 5 fps), the run ends at the real-time limit with `match decided: NO`, Player.log grows to 100,000+
  lines of one engine error (`[SpatialGrid] Rejected spatial-grid bounds outlier` 22,000 times, or `failed to mark
  Member ... already marked for death`). Seen in 2 of 12 fast matches on ryza (Eldar and Sisters, back to back) and
  probably once on mars; the same packs, build and speed ran clean on the rerun, and a speed-1 sandbox match had
  149 of the spatial-grid errors without stalling. Cause unknown (not tied to a pack, to resources or to the AI
  upgrade fix). Rule: a fast match without a result is rerun once before anything is read into it; count stalls
  (`scripts/box_queue.sh` prints a `STALLED` line). A run with `SPEED=1 MAXREAL=1500` is the normal-speed check.
- Eldar matches sometimes end without a result screen, at normal speed too (m03-eld); AutoPlay takes 25 s of ending
  sequence as finished.
- Speed 5 is about 4.3x early and 2.6x late in a match on `ryza` (2.7x and 1.7x before 2026-12-29), 5x to 3.4x on `mars`: a whole match takes 5.5 min
  and 3.5 to 4 min from launch to closed game, 2 min and 80 s of it the start. The `speed:`
  lines in autoplay.log give the real figure. The game cuts every frame down to one tick (`LocalCommandHandler.Update`); AutoPlay's `ticksPerFrame`
  (8 with `speed`) hands the rest back through `Game.Update` and poses the units once a frame (posing after every tick logs thousands of `Failed to update beam-target`). What is left is the simulation itself, 7 ms a tick early and 14 ms late.
  Low `fps` in the `speed:` lines (4 to 20) is normal now. `ticksPerFrame: 1` is the old way; `determinism.sh` records with it.
- `SPEED=1` for a whole match is a waste: 13 of 32 runs on 2026-12-29 did it for a few pictures. `SLOW="110-125 700-760"` plays only these seconds of
  game time at normal speed. `SPEED=1` only when the whole run is a film. Logs, orders at ticks and still pictures do not need it.
- Tried without gain, do not repeat: not drawing most frames (`OnDemandRendering`). Drawing is about 10 % of the main thread, loading did not get
  shorter. Not done on purpose: skipping `PrewarmPoolsTask` (20-30 s of loading), it is the players' own loading path and pack faults show there.
- What a unit or building costs a frame: orders `units <words>` / `buildings <words>` + `perf` (`plugin/SwarmPerf.cs`, `BuildPerf.cs`; `tools/swarm_cost.sh`, `docs/swarm-performance.md`). A "now" window between every two
  ways, 3 rounds; read the LONGEST frame too: the middle one hid a 45-100 ms stutter every 3 s (`Overlay.Scan`). Leave `wait 10` between `perf` and `measured`, else a window is lost or a `load` is ignored and the
  script stands still. At 1080p medium the processor is the limit: fewer triangles, thinner levels or no shadows gain nothing for swarms or buildings.
- **"We copy from donors" means two separate things; keep them apart in plans and answers.** Data (health, weapons, abilities, prices) cloned from a stock unit: writing them ourselves protects against other mods and patches,
  but saves no frame time. Looks: the game makes the stock unit, we hide it and draw ours over it. Only this second one is why the plugin has to hear of or search for every object, why a donor can show through and why we pose
  models each frame. It ends only when the game draws our own prefab (`docs/native-faction.md`): read from the files, so call it possible, not proven, until a unit has walked, fought and died that way.
- What the main thread does: `perf record -e cycles:u -F 299 -t <pid of DoW4Test.exe>`; names of `GameAssembly.dll` from `addrmap/addr.tsv`, of
  `UnityPlayer.dll` from Unity's symbol server (`http://symbolserver.unity3d.com/<pdb>/<GUID+age>/<pdb>`, both stand behind `RSDS` in the dll).
- Steam's UI stalls at CreatingProcess while the monitor sleeps: `kscreen-doctor --dpms on` first.

## The game is gone without a word

`status.json` still says `Running`, no result, well under boxrun's 900 s limit (compare `launch` and `quit` in `matchrun.log` FIRST: about 912 s apart =
`boxrun.sh` closed the game, whatever `MAXREAL` says; `status.json` then stops near 887 s. That is no crash):

1. The same match with `tools/release_test.sh <name> none '<json>'`, three times: does it need our plugin at all?
2. Catch it: write `+seh,+loaddll,+tid,+timestamp` to `~/dow4-test/box1/winedebug` once OUR boxrun has started (the next launch eats the file) and copy
   `box1/run.log` right after the run (each launch overwrites it). The last `c0000005`: `virtual_unwind backtrace` gives DLL + offset, the registers
   the arguments. An il2cpp invoker thunk (`GameAssembly+0x34....`) shows the argument types; search diffable-cs for that signature among the
   hooked methods.
   No trace run needed when `coredumpctl list` has the crash: unpack the core with zstd (scratch, ~5 GB), take the main thread's stack bounds from its
   TEB (gs base +8/+0x10), scan the stack for an EXCEPTION_RECORD (`05 00 00 c0`) and the CONTEXT whose RIP (+0xF8) is the fault address, then name the
   `GameAssembly` return addresses above its RSP with `~/.cache/dow4-dump/addrmap/addr.tsv`. The top frames systemd prints (Steam overlay, abort) are
   only the shutdown after the fault. Core dumps hold private data: delete the unpacked copy.
3. A LONG conditional jump (`je near`) in a function's first 14 bytes is copied unchanged into a hook and fatal once taken: `SpawnFragments`
   (`test rcx,rcx; je near`) killed about every second match of six VeryHard armies. `dow4-factions/tools/hook_check.py <factions.log>` lists doubtful
   hooks: run it after adding one. Cure: a prefix that returns false in the case where the jump is taken, and a log line that shows the case came up.

Even VeryHard matches (`ENEMIES=4`) reach rare code that a won check match against VeryEasy never does: run two before a release.
The line is first come, first served, whoever started the run; `tools/box_away.sh --status` shows it.

## A run takes the machine down

A test match normally peaks at 9 to 18 GB of memory, but a broken one can fill the whole machine within a minute or two and freeze the owner's desktop.
The 20 GB check in `box_away.sh` looks only before the start, so it does not protect against that. Before running orders that `save` and `load` in
a match, or new hooks in the simulation, check that the launcher has a working memory limit (`grep -n BOX_MEM tools/boxrun.sh` in the dow4-mods
checkout it uses) or cap the run's scope with `MemoryMax`. Test the limit with a dummy process: a quoting fault in it fails silently.

1. Stop new runs on that machine first (`~/.config/dow4/no-games` with who, when and why in it): the waiting ones start again right after the reboot.
2. The result never comes back (`no result from mars`), and the next run in that box overwrites the logs. Copy from `~/dow4-test/box<N>/` at once:
   `game/DawnOfWar4/BepInEx/LogOutput.log` (the head is enough when it is huge), `Player.log` in the prefix, and `run.log`.
3. Count repeated lines: `cut -c1-110 LogOutput.log | sed 's/[0-9]\+/N/g' | sort | uniq -c | sort -rn | head`. An exception thrown inside
   `Battle.ComputeTick` comes back on every tick, so thousands of copies are ONE fault; read the first one's stack. `KeyNotFoundException: The key '<id>'`
   there means that a twin or a donor id (force, projectile, ability) was never registered.
4. `LogOutput.log` has no times: it shows that a fault occurred, not that it used up the memory. Say so, and give the finding to the task that owns the run.

General steps for a frozen `mars`: skill `homelab-docker-services`, `references/fleet-overview.md`.

## Many approved models into their packs at once

56 in nine packs took 2.5 min a match. Scripts in `dow4-factions/out/passes/sheet/`: `match.py <pack id>` puts every model in a lane of its own, buys its weapon by order and logs what is
drawn and which weapons are on; `match_read.py <run>` sums it up; `clips.py` checks offline that every named clip is in the built file; `putin.sh` brings art and commit in.

- The log is enough proof for the owner (2026-12-30): one short match per pack, close looks only at what has never been in a match in its present form.
- Test on a worktree with its OWN copy of `out/` (`cp -a --reflink=auto`), else other sessions' waiting runs get half the change.
- The photo camera stands on the +y side: let the units walk 16 m towards it before the picture, or every picture shows backs.
- Files handed over for later must hold `glb`, `surface`, `paint` and their stamps, not only `models` and `cards`: without the surface file the next `pack_models.py` silently builds
  the plain model.
- "Seen in a match" and "seen fighting" are two things: count the states in the `photo` lines (Idle, Fire, Melee) per model before writing either.

## Disk space: old runs

A film run (`UnitFilm=`) leaves 7 to 12 GB of raw frames: make the film with `tools/ability_film.py` at once and delete your own run's `uf_*.rgbz`, else four packs
side by side fill the disk of `ryza`. `match.md` and the `.out` file are there minutes before the frames are: build the film only when the `box_away.sh` process has ended.
In order scripts a squad changes its id when it buys another weapon (`unit_x_eliminator_boltsniper_default` becomes `unit_x_eliminator_lasfusil`): address it by the new id
afterwards. The old one is waited for 800 ticks per order, and the enemies are dead before the script goes on.
Pictures and raw film frames (`.rgbz`) are about 96 % of a run's size. A timer deletes them from runs untouched for 24 hours (`~/.hermes/scripts/task-pipeline/clean_runs.py`, `--dry-run` lists;
skill `hermes-host-admin`, `references/disk-cleanup.md`). Logs, dumps, tables, JPGs and mp4 stay, so an old run folder WITHOUT pictures is normal. Need a run's pictures longer: put a file `.keep`
into its folder, or name the run in the open task, the card or a file under git. Make the film and the JPG sheet the same day. `pack_check.py` needs the `dump_<Faction>.txt` files in there: never remove whole folders.

The age limit does not protect a day with several film runs side by side (2 to 10 GB of `.rgbz` each), and a full disk on `ryza` also endangers Hermes and its workers:

1. Before a film run `df -h ~` has to show at least 40 GB free; else clear old frames first or film less.
2. Delete the frames of your own run as soon as its film is made, those of failed and repeated takes too.
3. Clearing other runs' frames: only where the finished film exists, is newer than its frames and decodes to the end (`ffmpeg -v error -i film.mp4 -f null -` prints nothing),
   and no process or running card uses the folder. Remove the `.rgbz` files only. Frames without a finished film stay: name them and their size to the owner.

## On mars

Steam's launch option there is `WINEDLLOVERRIDES="winhttp=n,b" $(ls ~/.local/share/dow4-test/steam-wrap.sh 2>/dev/null)
%command%`: normal game unless `~/.config/dow4-test/next` names a sandbox. Sandbox `~/dow4-test/box1` is set up.
`FAST=1 SPEED=5` through `matchrun.sh` starts there and reaches the match start about 45 s after the plugins
load. A whole fast match there is still UNSEEN after three tries: two died on the lobby-row fault above, the
third (pack on its donor's slot) was in the battle far longer than a fast match takes when the host dropped off
the network, so nothing was fetched. Do not quote a mars fast-match time until one has finished. The sandbox
has NOT been run there yet. At the player's settings the game fills
all 16 GB of VRAM, so two copies need low settings for both. `testrun.sh` resends ~415 MB of packs per run over Wi-Fi.

## Where a launch spends its time (mars, ~190 s to the battle, not disk-bound)

- 43 s: BepInEx `PreloadIL2CPPInteropAssemblies = true`, slow under Proton. False in `BepInEx.cfg` is safe.
- 13 s: logos; `SplashScreenViewModel.Skip = true`.
- ~30 s: AutoPlay's fixed waits.
- 9 s: shader warmup; `ShaderWarmupControl._shouldPrewarmShaders`.
- Load tasks advance per frame, so the 60 fps cap slows them (`PrewarmPoolsTask` 2026 frames = 34.7 s).
- Per-task times: `grep -E '^[0-9]{6} ms' Player.log`; `tools/probe_start.py` adds wall-clock time per log line.
- `DawnOfWar4.exe` started directly asks Steam to launch it and quits: a run goes through Steam, or with `DIRECT=1`
  on the exe without the wrapper (`dow4-mods/tools/unwrap_dow4.py`, "Steam: what it costs" at the top of this file).
- Checking which commit a run used (`build.txt`): the DLL's checksum depends on the commit AND on the checkout folder's path. Rebuild the commit in
  a worktree with the same path as the one the run was built in, else a right build looks wrong.
