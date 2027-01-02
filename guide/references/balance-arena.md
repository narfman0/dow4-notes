<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/balance-arena.md. Edit the source, then run tools/sync.py. -->

# Balance between factions: the simulator, and arena fights in the real game

## When a faction changes (do this every time, no game launch)

Owner's rule: a changed faction gets a simulator run, and the simulator is kept in step with the factions. All in `~/workspace/dow4-balance`
(`git pull` first). Use `/usr/bin/python3`: the shell's own `python3` has no numpy.

| what changed | do |
|---|---|
| numbers in a pack's `units.json` | BEFORE committing the pack: `/usr/bin/python3 sim/battle.py pack <id>` (~5 s) shows donor, last commit, now. After the commit the "last commit" row is gone. Put before -> after in the commit message or report |
| a new pack | the same command; it is found by itself as `../dow4-<name>/pack`. Add its row to the tables, real-fight columns empty |
| `units.json` in a worktree or another folder | `DOW4_PACKS=<folder holding pack.json, or a folder of packs>` in front |
| "left out: its units.json uses ..." or "does not know ..." | the plugin learned a key the simulator lacks: add it to `sim/packs.py` (mirror `Units.cs`/`Pack.cs`), then to `add()` in `sim/battle.py` if it changes fighting. Never report a pack that was left out as checked |
| plugin code that applies unit numbers (`Units.cs`, `Pack.cs`) | same change in `sim/packs.py`, then `battle.py check` |
| simulator code | `battle.py check` before and after: about 86 % winners, margin error 0.31; explain any drop |
| a game patch | `private/unitcards.json` again (arena mode, needs ONE game launch: ask the owner first) and then `tools/extract.py`; `config()` in it holds addresses of build 27447005 |
| new real fights | results into `data/fights/`, and the packs they were fought with frozen beside them: `check` and `pack_table.py` read one copy, `data/fights/packs`, so overwriting it breaks the older fights |

Published table: README of dow4-balance and section Balance of the dow4-factions README. `tools/pack_table.py` always uses the FROZEN packs of
29 December, so it does not show later changes. After a pack change is committed, take `all`/`early`/`late` of its `now` row from `battle.py pack <id>`,
put them in the simulator columns of both READMEs, and mark that row's real-fight numbers as measured with the old stats. Commit and push both.

Reading it: compare with the donor row, not with zero; under ~5 points means nothing; `vs nec` reads high. The run informs, the owner decides:
never change a pack's numbers on the result without his word.

## A pack's computer player: its build order (`pack/ai.json`)

Format, results and what is proven: `dow4-factions/docs/ai/README.md`. New unit, price or ability in a pack: put the unit into a list of `ai.json`, then in `dow4-balance`
`python3 tools/plan_fights.py --level hard --packs <id>` (also `medium`, `insane`; goal 40 to 60 %, not below the `donor` row), `$DOW4_PACKS` = folder of links to `pack/` folders.

- Two seeds differ by about 3 points, more than the printed error: compare variants with `--n 100` and the same seed.
- A computer player that is money-limited does not feel the wanted army size (`army`); insane does. Thresholds of `strength` set too high hold it in early phases: cheap squads,
  no upgraded buildings, no hero.
- After changing the lists run `dow4-factions/tools/ai_late.py <pack repo>`: it writes `wargear`, `research`, `stratagems` per late army. The simulator knows none of the three.
- `pack ... left out: its units.json uses ...` on stderr means the pack is MISSING from the table: count the rows (15 packs). New keys go into `sim/packs.py` (`NOFIGHT` only when they change no fight and no roster).
- The simulator gives Guard and Tau about a third more army at minute 10 than a match does (builders who walk, wait or die are not in it).
- A pack slot has only its donor's common stratagems (Space Marine rules 2, Ork and Mechanicus 3): the others hang on a commander of the game's own factions.
- A hook on a small game method (`EntityResearch.AddOption`) can install and never fire because the game inlined it: count its calls in the first run.
- On Mechanicus and Ork rules builders count as squads: "4 squads" on Mechanicus rules are two that fight.
- Does it buy everything? Matches without gifts end too early. Use `PlayerOrders="1440 gift 1 900 130|..."` for every slot every 480 ticks, `NOART=1` (then several packs in one match may
  run on `mars`), `AiLate=0|1|2` for the late army, and read it with `tools/ai_log.py`. `tools/ai_pages.py` makes the pages.
- Labyrinth of Steel cuts income by half (`buff_6p_collection`), few squads there prove nothing. Scarred Land (`DesertWasteland_BarrenFrontline_BarrenFrontline_Skirmish_6p`) does not.
- `determinism.sh` skips git worktrees: give it `PACKS_FROM` with real copies of the `pack/` folders beside links to `out`.

## Background

Code: `plugin/Arena.cs`, `plugin/UnitCards.cs`, `tools/arena*.{sh,py}` on dow4-factions `main` (merged 2026-12-29, off unless `[Test] Arena=true`). Results: main checkout `out/arena/`.
Owner's goal: numbers and confidence for EVERY matchup of all factions; he owns the balance of the packs.
Owner's rule: balance work runs in OUR simulator, not in the engine (no more arena batches unless he asks); it is to be built from the decompiled
combat code, not from tuned guesses. This holds for the strength of a computer player and its build orders too: do not propose batches of whole matches. When the
simulator lacks something (economy, build times), teach it that first, then let the armies a build order has at given minutes fight in it. Real matches only prove
that something works (it is bought, used, replays the same): as few as possible, several packs in each. What it cannot know (commanders, primarchs, avatars) may be
fought in the game once he has said yes for that task. Repo `~/workspace/dow4-balance` = public github.com/narfman0/dow4-balance; holds simulator, planner, reports, results (`data/fights/`, 1,275 real
fights = the check), `tools/extract.py` (run with DOW4_ASSETS=~/workspace/dow4-assets DOW4_CPP2IL=~/.cache/dow4-dump/cpp2il, UnityPy venv).
Never commit `private/`. Owner put off more real-game fights and the comparison until there is capacity: ask first. dow4-factions keeps only the arena mode (`plugin/Arena.cs`,
`tools/arena.sh`, `tools/arena_run.py`) and a README link. The game's code, specs and full unit data stay local (`private/`).
`sim/battle.{c,py}` = the simulator from the code (`battle.py check` compares with the real fights, 10 s). Lessons: a gap between simulator and game is a
missing RULE, never a factor: compare share of army alive over time (death times are in `out/runs/*/factions/arena_trail.txt`), then by unit, then read
the code. Abilities matter without a player: `Execution: Passive` ones run (Necron reinforcement is passive and free, one member per 14/20 s; Necron
machines repair 20/s in combat), `OnRegisterAbilityActions` can switch weapons off at spawn (Triarch Stalker's focused ray), bomb squigs do leap.
Balance loop: edit `pack/units.json`, `python3 sim/battle.py pack <id>` (~5 s, no game): donor row, last commit, now. `sim/packs.py` mirrors the plugin's
`Units.cs`/`Pack.cs` (rule order, float32 + half-to-even rounding): when the plugin learns a new units.json key, teach it there too (Guard's
`use`/`extra`/`offers` are in; its officers, which join a squad, are left out of armies like the heroes). Real fights are always judged with the frozen packs in `data/fights/packs`;
add a dated copy with every new real batch. `tools/pack_table.py` makes the README table (also copied into dow4-factions' README, section Balance).
Leave `stock1` out of strength percentages (uncalibrated budgets flatten the slope and inflate them). Compare simulator and real on the SAME
armies first (0.98); with ~40 real fights per pack the draw of armies alone moves a strength by ~5 points.
A correct fix can make the total score worse when two errors cancelled; keep the fix and look for the other error.
Readable C of the battle code (local only, never publish): `~/workspace/dow4-decomp` (`read.py Type::Method`, specs in `spec/`), made with
Ghidra from an address/type map: `~/.cache/dow4-dump/{addrmap,ghidra}`; `ghidra/dec.sh` decompiles more. Project paths must not hold a dot folder.
Member movement, charge, reactions, vehicles and the melee director are in Assembly-CSharp (`Assets.Code.Gameplay.*`), BattleLib only has their
interfaces. In the pseudo-C check every branch that decides a rule against the raw assembly: `if (find < 0) return` after an inlined ContainsKey
and inlined clamps read the wrong way round easily, and float arguments are lost. Decompile more only on a COPY of the Ghidra project, `-readOnly`.
Other sessions re-price packs: compare `unitcards.json` of the run with the plan's before scoring.
Fast path: `tools/sim/sim.py` (C + numpy, `/usr/bin/python3`, no game, no GPU) runs 100,000 squad fights in ~16 s. `fit` tunes it on real
arena fights, `check` compares with fights it never saw, `run` fights an `arena_plan.py` plan, `unseen.py` hides whole matchups. Pack units
take their donor's corrections. Take the stock rates from the simulator itself before a pack matrix. The report's interval covers chance
only: add the simulator's own error (first measured ~12 % of a budget per unseen matchup). The real arena tunes and confirms it.
No full engine of our own: the combat code is compiled into the game and a rebuilt one would have to be calibrated against it anyway. There is no
known mode without rendering, and it would gain little: the simulation tick itself caps the speed at about 4x.

## Order of work

1. Paper check, no game, seconds: `tools/balance_calc.py <unitcards.json> [out.md]`, pack unit against donor unit for the same money. Finds
   outliers; says nothing about speed, range, abilities. Change no numbers on it alone.
2. Smoke test with units of ALL four stock factions, vehicles and builders included: a few kinds miss crashes. Count a fight only when both
   sides appeared (`want` against the lists `a`/`b`): a wrong unit id looks like a won fight. Check this BEFORE reporting a clean run.
3. Stock exchange rates: `arena_plan.py <cards> <plan> --pairs stock --n 24 [--rates <last rates>] --seed <n>` -> `arena_run.py <plan>
   <results>` -> `arena_report.py rates <cards> <rates.json> <results>`. Repeat with the new rates and another seed until the fights are
   no longer one-sided (0 of 24 wins = the budgets were far off, and the margin saturates, so the rate is only a direction) and two rounds
   agree. `DEFAULT` in `arena_plan.py` is a rough guess: always pass `--rates` once there is a round.
4. All pairs: the same with `--pairs all --rates`, then `arena_report.py matrix` (table per matchup) and `units` (which unit pulls its faction
   up or down). Even = the whole 95 % interval inside +-10 %; close pairs need more fights than the first pass.
5. Propose stat changes, re-test them. `tools/arena_selftest.py <unitcards.json>` checks the statistics on made-up fights after any change to
   the report.

`arena_run.py` can be stopped and started again (finished fights are kept); a launch does up to ~220 fights in ~14 min and it gives the
shared sandbox free in between, so quote sandbox time and queue time apart. Plugin side: `[Test] Arena=true` + `arena.tsv`
(`plugin/Arena.cs`), 9 spots at once on OrkTest, slots 1 and 4, no AI, all packs' units made in one launch, no art; writes `arena.jsonl` and
`unitcards.json` (every unit's live numbers and prices).

## Unattended chains, pausing

- Run chains with `systemd-run --user --unit=arena-<x>`; a later step waits on the unit of the earlier one and checks its line count first.
- Before leaving a chain alone, run every step of it that does not start the game, in the same kind of shell, with outputs in scratch: a
  missing executable bit or file otherwise shows up only hours later, when the chain reaches that step.
- Pause = stop the units that are waiting, let a launch that is already playing finish (or ask AutoPlay to `quit`), look that nothing of
  ours queues for the sandbox any more, and leave other sessions' runs alone. Resume at a time: the same `systemd-run` with `--on-calendar=`
  and `--timer-property=AccuracySec=1s`; such a timer does not survive a reboot, say so.

## Reading the results

- Equal price is not equal strength between STOCK factions (9-10 Rangers 100 requisition, 5 Intercessors 400, Necrons pay Dominion): give a
  pack its donor's rate. This assumes the stock game is level; say so in every report.
- VeryHard-against-VeryEasy AI matches say nothing about balance.
- Swapping sides gives nearly the same fight (mirror fights often tie exactly), so repeats of one army pair add little: vary the armies.
- Read the margin (worth left standing), not only the winner, and offset the budgets at random: that gives "needs N % more to be even".
- Health can end above its start: a squad gains a veterancy level in the fight. Cap at 1.
- Results of a batch that kept crashing are biased to short fights: throw them away, do not top them up.
- `Hive.Translate` turns a pack's unit into the donor's on a stock slot; it is switched off while the arena is on.
- Not covered: commanders, abilities used by hand, upgrades, economy, map control, retreat and reinforcing.

## Primarchs

- From Medium up a computer slot saves for him and buys him (`plugin/Primarch.cs`), but only once it owns the upgraded third production building, which many
  slots never reach in a whole match. To see the purchase use `tools/primarch_test.sh gifts` (money every 30 s), not `ai`; `player` shows a person's side.
- A building set down by order (`raise`) must stand in slot 1's own base, on the six-player Manufactorum map at `-131.0 185.8`. At `102.8 -354.7` it is beside the
  enemy and gone within 20 s: the condition fails again and the run looks like a fault of the button. Name the commander the lobby gives (Death Guard: `unit_dgu_lord`).
- `offers` `"needs": "bdg_spm_production3_s2"` = a condition on the button: grey with a reason, not hidden. Only `HasStructure` conditions show a text of their own;
  the base class (`IsHeroUnspawned` and others) answers an empty string whatever `LocaOverride` says and leaves a blank coloured line in the tooltip.
- The skirmish AI buys the option worth most, and worth falls with the time needed to save (half at 40 s): anything much dearer than a squad is never bought
  unless its agent's `UtilityValue` is lifted.
- Test fights of one leader against an army of his price: `tools/primarch_fights.py plan|report` (real game; the simulator leaves heroes out). Set `abilities 1` and
  `hands 1` in the list, else nobody casts anything and a hero reads far too weak; check the `ability uses` lines of the first minutes before trusting a batch.
  Give each pack a run of its own: several packs in one arena run can only wait for `ryza`, single ones also go to `mars`.

## Avatars

- The simulator knows them: `dow4-balance/tools/avatar_calc.py even <pack> "hp=4 sweep.damage=800" ...` (~20 s a try) and `check` against real fights. Search numbers there. The owner allows real batches
  by count (one and one repeat per question): count the ones already fought before planning the next, broken ones included.
- 24 to 32 fights leave "even at" open by a third either way. Two batches of nearly equal numbers gave 1.23 and 1.03: judge by the simulator's trend, not by one batch.
- One giant with one health bar beats infantry far too easily through area damage and heavy troops not at all or the other way round: the share his blows do to heavy targets is the lever that
  separates "beats a mixed army" from "loses to anti-armour", health and damage move both together.

## The game dies without a message

1. Launches that end early with the same fights still open = a repeatable crash: put just those fights in a small list and replay it.
2. `boxmatch.sh` keeps the game's stderr as `game_stderr.log`; `WINEDBG='+seh,+loaddll,+tid'` in front adds the exception, registers and module
   load addresses. `factions/arena_trail.txt` = the arena's last actions.
3. Crash `addr` in an unknown module, called from `GameAssembly.dll` on the main thread = a detour whose opening jump was broken. The
   disassembly of the calling invoker shows the argument layout, which names the method's signature; then list all hooked methods whose first
   instructions hold a jump (ISIL dump).
4. If that jump is only a null check that returns, a prefix returning false on null keeps the hook safe (`SyncMoves.Fragments`:
   `SpawnFragments` opens with `test rcx,rcx; je`).
5. Proof = the replay list finishes completely, then a long batch. A hook that is on by default crashes players' matches too: say which
   branches, releases and zips have it, and check for a release being uploaded from an older build before calling the fix out.
