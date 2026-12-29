<!-- Copy of ~/workspace/dow4-necromunda/README.md. Edit the source, then run tools/sync.py. -->

# Gang campaign for Dawn of War IV

An unofficial, single-player fan mod in progress: a crew of named fighters, one unit each, whose wounds, experience, money
and deaths carry from one fight to the next. Lead one of four gangs of our own making, the other three are your rivals:

| Gang | Style |
|---|---|
| The Lantern Marsh | fast and toxic |
| Kiln Nine | big and brutal |
| The Quiet Meridian | high-tech shooters |
| The Ninth Bell | tough all-rounders |

**State: proof of concept.** Gang choice, hiring, gear, levels, fights and their aftermath work in the game, tested by script and not
yet by hand. `tools/release.sh <version>` builds the zip. The plan, with what has been seen in the game and what is still a guess, is
in [docs/plan.md](docs/plan.md).

| Folder | What |
|---|---|
| `core/` | the campaign rules without the game: rosters, injuries, experience, money. Runs in milliseconds, has its own tests |
| `plugin/` | BepInEx plugin: a unit per fighter from the roster, crew colours, writes down who fell |
| `data/` | the test roster |
| `tools/` | builds a fight on one of the game's maps and runs it in a windowless test copy of the game |

The rules, numbers, names and story are our own. No game files, artwork or rulebook text are in this repository: the tools
read them from your own installed copy, and what they build from it stays on your machine. The tools expect the sibling
repositories `dow4-campaign`, `dow4-custom-maps` (checked out as `dow4-mods`) and `dow4-factions`.

Not affiliated with or endorsed by Games Workshop, KING Art or Deep Silver. Names belong to their owners. Code: MIT.
