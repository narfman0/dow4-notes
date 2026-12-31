<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/task-board.md. Edit the source, then run tools/sync.py. -->

# Task board for DoW4 work

Open DoW4 work is in the `dow4` project (id 6) on the tasks server (Vikunja, tools `mcp__vikunja__*`): avatars, transports, multiplayer, donor words.
Read it when starting DoW4 modding work and when the user asks what is next.

- Kanban view 32, columns: Later 26 (approved or without questions, waits for something), Triage 27 (design questions still to be collected), Needs you 25, Ready 22, Doing 23, Done 24. Move with `task_bucket_update`, one task per
  `tool_call` (local tools cannot be batched). All open tasks with their column in one short answer: `mcp__vikunja__tasks_list` with `filter` `project = 6 && done = false`,
  `expand` `["buckets"]`, `fields` `["id","title","buckets.title"]`, `per_page` 100 (a plain `bucket_id` field reads 0). By board:
  `mcp__vikunja__do_action` with `action` `project_view_buckets_tasks_list` and its parameters under `arguments`, without a `fields` filter.
- "What's open?": a table of columns with counts, then what waits on him with the exact question of each. Read the "Needs you" tasks first.
  "Anything open here, or can we stop?" means this session: yes or no first, then uncommitted, unpushed and unseen work.
- Starting: read the task and its plan, check that no other session is on it, move it to Doing. A comment naming a kanban card (`t_...`) means a
  background worker has it: `hermes kanban show <card>` before touching it.
- **Ready means "the owner said go": a timer starts a worker on the top Ready task within a minute or two, as soon as one of the workers is free.** Never move or create a task there
  without his word. His yes in the chat is his word: comment it on the task and move it yourself, do not send him to the board. Order: highest
  priority first, then board position; tell him when you put one ahead of another. New tasks go to Triage when they hold choices that
  are his, to Later when they hold none but wait for another task, or to Needs you with the one question to answer.
- A task full of small choices (names, ability tables, icons) goes to him as ONE complete draft before it starts, so that it can run overnight without
  a stop: skill `hermes-host-admin`, `references/task-pipeline.md` "review it all at once". For names: `references/faction-packs.md` "Donor words".
- A change that repeats over many packs: all packs first with the offline checks, then one round of matches (one per donor's rules), not a run per pack.
  Same file, "Do all changes at once".
- Faction passes (abilities and icons, one task per pack): the proposal goes to `dow4-factions/docs/passes/<pack id>.md` and waits for his yes; read the
  sister files there first, because ability signs and names are shared between packs. Before the builds start, list the plugin additions the approved
  files share (which unit an ability calls, taking a research out of the menu, taking Stealth off a squad or giving it to one, a leader figure per squad,
  a squad that starts in melee with its guns silent, a name or picture changed for one pack on an upgrade other factions use too) and have ONE card
  build them first; Chaos Space Marines go before the four legions, which take over its names, signs and models.
  Files point at each other's decisions (the shared ability signs stand in `dke.md`, Stealth and the squad nobody can build in `csm.md`, melee squads in
  `dgu.md`): when he answers only some packs, or says no to one of these, name the other packs it changes before anything is built.
  What a proposal has to look for in every pack, because the donor brings it: guns the model does not carry, Stealth on loud or heavy units, a teleport
  home on a leader who would not flee, bought weapons that stay invisible, a leader figure of the wrong kind, a research without effect. A fault read
  from the data only is reported as likely, and the first test run shows it before anything is changed.
- Before a task with new or changed units, art or lobby choices goes to Ready, write into it that his yes covers the change, what stays out of
  the players' data (placeholders behind `[Test]`) and "no release". Look up what the change touches first: the default commander is the first entry
  of `heroes` in `pack.json`, so taking a hero off the lobby list changes the default too.
  The board's default column is Triage: a task made without `bucket_id` gets a triage card after five minutes. File with `board.py add <column>` of the skill
  `hermes-host-admin`, or pass `bucket_id` to `tasks_create`.
- Findings go to `dow4-notes` as well (`tools/sync.py`). It copies the WORKING TREE of the main checkout: fast-forward that first when it is clean,
  else an old plan is archived. Commit only the files of your own task; other sessions' pages show up as modified there too.
- Checking a result from its run folder (`dow4-factions/out/runs/<run>/`):
  - `factions/factions.log` names things by id, not by the name on screen. A swapped ability keeps the id made from the DONOR's
    (`abi_tyr_warbossuniq_bombthrow_attack` is Mind Shriek): look it up in the pack's `names.json` before saying that it was never used.
  - The `Ai.Canary` / `CompositionItem` exception at the start stands in every log and is no fault; count `FAULT` lines.
  - The build: checksum of the DLL (`build.txt`, `installed/`) against the commit named. After a rebase only the tested commit was in the game: say so.
  - "Works for the computer player", "by a scripted order" and "by a mouse click" are three different proofs. Name the one there is.
  - A fault found on one pack: work out from the donor which other packs share it (ten are on Space Marine rules, three on Ork, two on Mechanicus)
    and whether released versions have it, and write that reach into the new task.
- **What goes into which release** stands in `dow4-factions/docs/status.md`. Read it before moving a task to Ready, adding to a pack or proposing a release: a feature held
  back must not reach a pack's `main`, not even half-built. A new faction is a download of its own and may be built before the current release is out; its
  plugin changes must do nothing for the other packs. Work on transports or avatars changes packs people already have, so it waits for its release or his word.
  Splitting or deferring: skill `hermes-host-admin`, `references/task-pipeline.md` "I might defer it".
- Finishing: comment the test result, move it to Done. What it unblocked goes from Later to Ready when its comments hold his yes to start after this task,
  else to Needs you ("can start, shall it?").
- Running a task through a background worker: skill `hermes-host-admin`, `references/task-pipeline.md`. If you ARE that worker, leave this board
  alone, the card says who updates it.
- "Investigate and file a task" = find the cause with evidence, then file it in Needs you with the exact lines to change, the test and what counts
  as proof; change no code. When he then asks for the fix ("push fixes to 9900x" covers every fix found in the session), do it, comment what is
  installed, uncommitted and unseen, and move the task to Doing.
- "Add a task to investigate how we might add X" (unit, regiment, faction) = file it, do not do the investigation: a few minutes of leads (existing tasks, the pack's README, print
  kits on the file server, Ultimate Apocalypse file names, Nexus list), each marked as opened or only seen by name. Write the SMALLEST version (one unit in an existing building)
  as the first option and the wide ones (regiment, own faction) as alternatives: he often has one unit in mind. Tell him in the same reply how many units X has in the
  current rules and which are only Legends (`grimtable/data/wh40k-11e/*.json`), since that is what he judges the size by.
- A new unit for an existing pack: count first what the building already sells and how many entries its panel shows (`offers` in `units.json` come on top of the donor's),
  and wait for that pack's faction pass, which changes the same tables.
- An install on `9900x` while it is off: get his yes first, then leave a waiting user service on `ai` (`systemd-run --user --unit=<name> --collect`) that tries every
  2 minutes for a few days. The script checks `no-games`, a running game, the plugin folder and the checksum of the tested DLL, keeps the old DLL OUTSIDE the
  game folder (a second DLL below `plugins/` would load too), then reports to the room and closes the task. Try it on a local folder first; pattern:
  `~/.cache/dow4-build/heads/install_all.sh`. It ends when `ai` restarts: say so. All he has to do is switch the PC on.
- Tasks about the computer player cover the faction as a whole: own build order, every new unit, use of the new abilities, upgrades and stratagems. A task for one
  mechanic alone (loading transports) was too narrow for him. By default a pack's AI follows a copy of the donor's build order and never buys units the donor lacks.
- Squads and heroes have other names in each pack: read `names.json` or `docs/passes/<pack>.md` before naming one as an example for a faction.
- "Needs you" waits for the user's answer: do not start those.
- New work gets a task there. Design details stay in the repo (`dow4-factions/docs/`: `avatars-plan.md`, `transports-plan.md`,
  `multiplayer.md`); a task holds only the link, what done means, what blocks it and the decision needed.
- Before proposing a task for Ready, dry-run its command from the checkout it names and write any missing step (a plugin rebuild, a tool) into the task:
  whoever picks it up has not seen the session that wrote it.
- "Update the tasks" in DoW4 work means this board. Look here before proposing new tasks: another session may have written them already.
- A plan document goes to `main` as soon as it is worth reading, results so far included, even while its test code still sits on a branch
  (say in the document what is not on `main` yet). He asks whether the plan is checked in, and tasks link to the `main` copy.
  Push only the documents from a temporary worktree of `origin/main`, and commit the same text on the branch so the later merge is clean.
- "Compile findings and pause", in this order: wait for the queued runs, put the results and what stays unproven into the plan, merge the
  tested code to `main` (test modes off by default), comment and move the tasks, remove the branch and its worktrees, then say in a few lines
  what is proven, what is open and which task comes next. Start nothing new after that.
- A project made by the `hermes` account is invisible to the user until it is shared: `project_users_create`, `narfman0`, permission 2.
