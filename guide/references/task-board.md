<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/task-board.md. Edit the source, then run tools/sync.py. -->

# Task board for DoW4 work

Open DoW4 work is in the `dow4` project (id 6) on the tasks server (Vikunja, tools `mcp__vikunja__*`): avatars, transports, multiplayer.
Read it when starting DoW4 modding work and when the user asks what is next.

- Kanban view 32, columns: Later 26 (blocked), Needs you 25, Ready 22, Doing 23, Done 24. Move with `task_bucket_update`, one task per
  `tool_call` (local tools cannot be batched).
- Starting: read the task and its plan, check that no other session is on it, move it to Doing.
- Finishing: comment the test result, move it to Done, move what it unblocked from Later to Ready.
- "Needs you" waits for the user's answer: do not start those.
- New work gets a task there. Design details stay in the repo (`dow4-factions/docs/`: `avatars-plan.md`, `transports-plan.md`,
  `multiplayer.md`); a task holds only the link, what done means, what blocks it and the decision needed.
- "Update the tasks" in DoW4 work means this board. Look here before proposing new tasks: another session may have written them already.
- A plan document goes to `main` as soon as it is worth reading, results so far included, even while its test code still sits on a branch
  (say in the document what is not on `main` yet). He asks whether the plan is checked in, and tasks link to the `main` copy.
  Push only the documents from a temporary worktree of `origin/main`, and commit the same text on the branch so the later merge is clean.
- "Compile findings and pause", in this order: wait for the queued runs, put the results and what stays unproven into the plan, merge the
  tested code to `main` (test modes off by default), comment and move the tasks, remove the branch and its worktrees, then say in a few lines
  what is proven, what is open and which task comes next. Start nothing new after that.
- A project made by the `hermes` account is invisible to the user until it is shared: `project_users_create`, `narfman0`, permission 2.
