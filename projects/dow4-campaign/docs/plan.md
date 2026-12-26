<!-- Copy of ~/workspace/dow4-campaign/docs/plan.md. Edit the source, then run tools/sync.py. -->

# Ashes of the Machine

Three missions, Adeptus Mechanicus, on maps the game ships with. Text and portraits, no voices.
Started from the game's own campaign screen.

## Story

A relay that has been silent for four thousand years calls a Skitarii cohort by name. A Marshal and a Magos follow the
signal from the relay to a foundry with the Marshal's own seal on it, and from there to what the first Marshal locked away.

| # | Mission | Map | Play | Cutscenes |
|---|---|---|---|---|
| 1 | Dead Signal | Barren Frontline (canvas `c02m02`) | Hold off scouts, then destroy the Ork headquarters. Side objective: the Mega-Kannon; while it stands, a raid comes every 2.5 minutes | intro, warboss, outro |
| 2 | The Foundry Gate | Manufactorum (canvas `c02m13`) | Hold the headquarters for 8 minutes against 7 waves from two gates. Side objective: burn two squig pens for resources and an Onager | intro, Gorkanaut, outro |
| 3 | The Sleeper | Necron Ruins (canvas `c02m06`) | Destroy three resonators in any order; each one lost brings reinforcements for you and a counter-attack. Then the Sleeper, a Void Dragon shard, wakes with its court | intro, awakening, outro |

## How it is built

- **Mission spec** (`missions/*.json`): our own words and numbers only: objectives, events, waves, dialogs, camera shots.
- **Compiler** (`tools/build_mission.py`): takes a shipped mission as canvas, removes its scripting, puts ours in. It
  refuses spawns on blocked ground, unknown units, and conditions the game would never fulfil.
- **Campaign file** (`campaigns/ashes.json`) and **plugin** (`plugin/`): adds the campaign to the campaign screen as a copy
  of the tutorial campaign's structure. Order, unlocking, autosaves and the result screen are the game's.
- Missions are loaded by the Custom Maps plugin (branch `campaign` of dow4-mods: own texts, dialog folders).
- `tools/package.sh` makes a zip to unpack into the game folder. It holds compiled missions, so game data: for our own
  machines only. To share the campaign, the compiler has to run inside the plugin on the player's own files.

## Open

1. **Play it.** Nobody has. Difficulty and pacing are guesses.
2. **Full install.** Everything ran in the sandbox on `ai`, which has two of the game's map sets. Untested: a click on Start
   Campaign (the tests start it from code), difficulties other than Normal, loading a campaign save, and removing the
   plugin with a save present.
3. **Voices.** The game looks for a clip named after the dialog line; text-to-speech could fill them. Not tried.
4. **Shareable form**, see above.
5. **More missions**: Schism (AdMech against AdMech, canvas `c02m11`) and a three-way finale (`c02m12`) were in the first plan.
