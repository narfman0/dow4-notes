<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Notes archive

`~/workspace/dow4-notes` (public, GitHub `narfman0/dow4-notes`) collects this skill and every
`dow4-*` repo's README/notes; `~/workspace/dow4-notes-private` (never GitHub) takes what must
not be published. `tools/sync.py` in the public one fills both: a skill section whose title ends
in `(private)`, guide files listed in the private repo's `hold.txt`, and project files not tracked in a repo that is PUBLIC on GitHub, go to
the private repo; the run
fails if a word from the private repo's `withhold.txt` shows up in the public guide. After adding
findings here or in a project's `notes/`, run it, then commit and push both. Write anything
unpublishable in the `(private)` section at the end of this file, never in the other sections.

Where the user wants written findings: general findings about the game go in
`~/workspace/dow4-factions/docs/` (`native-faction.md`, `modkit.md`; probe code in its `spikes/`);
future direction for the Tyranid faction goes in `~/workspace/dow4-tyranids/notes/roadmap.md`. Do
not start new findings files in `dow4-tyranids/notes`. He closes a session by asking what is not
checked in: leave no local-only commits, scratch-only scripts or backup branches without saying so.
