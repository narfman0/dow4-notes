<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/model-sizes.md. Edit the source, then run tools/sync.py. -->

# How big a model should be

The owner judges size by eye in a match: tanks must look right beside the game's tanks AND beside their own infantry (about 3 m high came out far too small).
Measure without the game first:

1. Every model of a pack: `/usr/bin/python3 tools/tank_sizes.py ../dow4-<race>...` in `dow4-factions` (width, height, length, donor footprint; seconds per pack).
   `--sheet <png> [--old <folder>]` draws a line-up at one scale without the game: show him that FIRST, he can choose from it. Read `height` from `origin/main`,
   the local checkouts lag behind.
2. The game's own: POSITION min/max of the accessors in `dow4-assets/out/glb/<faction>/<variant>.glb`. Metres, width x height x length, guns included:

   | Infantry | Height | Vehicle | Size |
   |---|---|---|---|
   | Intercessor | 2.6 | Gladiator | 7.2 x 7.9 x 11.5 |
   | Terminator | 2.8 | Repulsor Executioner | 8.4 x 8.6 x 14.6 |
   | Guardsman, Skitarii | 2.2 | Rogal Dorn | 8.2 x 6.6 x 11.3 |
   | Choppa Boy | 3.1 | Skorpius | 7.5 x 5.4 x 10.9 |
   | Necron Warrior | 2.5 | Redemptor Dreadnought | 6.8 x 8.5 x 5.0 |

3. Compare hull width and length, never `height` alone: masts, banners and raised weapons count in it, so hulls with the same `height` can differ a lot in length.
   Vehicles on one chassis (Rhino, Predator, Vindicator; Devilfish, Hammerhead) get the same hull size, weapon variants the factor of their sister. Measure the
   tracks, not the box: spikes and ploughs make the box of one longer. The owner chose equal chassis over the looser first try.
4. Change `height` in `mapping.json` and in the `mapping` block of `sources.json`. No model is built again and no rule changes, because the footprint stays the
   donor's. So larger hulls overlap more when crowded: tell him before he says yes.
5. Look at in a match: selection ring (`ring` in `mapping.json`), muzzles, smoke, leg speed of walkers, factory exit, narrow passages, boarding.
   `tools/size_drive.sh <pack repo> <out>` does all of it in one run of 3-4 minutes for any pack (factory, passage, rings, boarding, shots); `tools/size_pair.py` takes
   the same group at several sizes from one camera. With `height` also scale `lift` (hoverers), `moveSpeed` (legs, wheels), `ring` where the hull hides it, and the
   local stand-ins in `tools/battlesector.json` / `dow3.json`. Show him today beside new, with infantry and a stock tank in the picture,
   and wait for his yes before `main`.

Approved sizes and measurements: `dow4-factions/docs/tank-sizes.md`. Size and triangle count are separate questions: scaling a model adds no triangles.
