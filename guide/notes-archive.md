<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Notes archive

Audit published `dow4-notes`, not the local checkout. For targeted updates use a detached worktree of `origin/main` and pushed sources; `tools/sync.py` rewrites both archives and reads unfinished edits. Keep mirrors text-only and preserve private routing. Audit, sync, and publish: [Notes archive](references/notes-archive.md).

Publish written findings even about unreleased projects and other games, but not copyrighted game files, source art, or images of that art in the notes archive. Keep campaign story, missions and test-run details private until asked; publish general findings. For an authorized campaign release, use `tools/release.sh` (`references/campaigns.md`) for source, specs and original art/audio, not `tools/package.sh` or archives of game data, compiled missions, converted models or game-audio mixes. Gameplay video is separate and may draw music claims. Publish what can go out and name what was withheld and why. `dow4-notes-private` never goes to GitHub; use `withhold.txt`, `hold.txt` or `(private)` section titles to route notes there.

A page for other modders goes in the archive's `wiki/` (the sync leaves it alone; link it from the README). It must stand alone, without
our machine names or private tools. Compile its code samples against `dow4-mods/ref` before publishing and say what was never run.

Where the user wants written findings: general findings about the game go in
`~/workspace/dow4-factions/docs/` (`native-faction.md`, `modkit.md`; probe code in its `spikes/`);
future direction for the Tyranid faction goes in `~/workspace/dow4-tyranids/notes/roadmap.md`. Do
not start new findings files in `dow4-tyranids/notes`. He closes a session by asking what is not
checked in: plan documents go to `main` at once; leave no local-only commits, scratch-only scripts or backup branches unsaid.
