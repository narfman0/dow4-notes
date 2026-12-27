<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Notes archive

`~/workspace/dow4-notes` (public, GitHub `narfman0/dow4-notes`) collects this skill and every
`dow4-*` project's README/notes with `tools/sync.py`: run it after adding findings, then commit and push.
User's rule: ALL written info goes public, also about unreleased projects and other games; only copyrighted
material (a game's files, models, textures, sounds, pictures of them) stays out. Do not hold a note back
because of its subject. A specific campaign's own detail (story, missions, test runs) stays private until he says to
post it, what we learned from it is public. `narfman0/dow4-campaign` is public: source of both campaigns, and The Last Dawn as a pre-release download.
What may go out when he says "post it": source, specs, our own textures and voice clips yes; anything that hands over the files
themselves (`tools/package.sh` zips, compiled missions, sound mixes with game audio, converted models) no. A campaign goes out as the zip of
`tools/release.sh`, which holds none of that (`references/campaigns.md`). A video that only SHOWS the mod is like any
gameplay video: fine to post at his word, so do not lump it in with the zip; mention that the game's music can draw an automatic claim.
Publish the part that can go at once and name what was left out and why. `~/workspace/dow4-notes-private` (never GitHub) takes only what `withhold.txt` (home
network, a project that asks not to be linked), `hold.txt` or a `(private)` section title names.

Where the user wants written findings: general findings about the game go in
`~/workspace/dow4-factions/docs/` (`native-faction.md`, `modkit.md`; probe code in its `spikes/`);
future direction for the Tyranid faction goes in `~/workspace/dow4-tyranids/notes/roadmap.md`. Do
not start new findings files in `dow4-tyranids/notes`. He closes a session by asking what is not
checked in: leave no local-only commits, scratch-only scripts or backup branches without saying so.
