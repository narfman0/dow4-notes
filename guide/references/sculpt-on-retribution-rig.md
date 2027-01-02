<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/sculpt-on-retribution-rig.md. Edit the source, then run tools/sync.py. -->

# A sculpt's shape on a Retribution skeleton (no Blender, no foreign rig)

Tool: `dow4-factions/tools/dow2_sculpt.py`, called by `pack_dow2.py` for a model with a `"sculpt"` block in `tools/dow2.json`. If main lacks it, look at branch `norn08`.

- Takes only positions, normals, UVs and pictures of a finished GLB. Weights come from the shape: print kits fall into closed pieces (leg, arm, head, tail), each piece
  names a bone chain, each point goes to the stretch of the piece it lies on, measured over the surface. List pieces and their middles first.
- Choose the skeleton by joints, not by size: four arms and a tail need the Swarmlord's, and its sword joints come only with the bone sword mesh in `meshes`.
- Legs keep the skeleton's joints (`"joints": "rig"`), else the feet slide; arms and tail move the joints to the sculpt's own bends.
- A dark sculpt among bright Retribution units: give its own colours as `painted`, the pack's as `tint`. Judge in a row beside other units in the game, not in a render.
- A sculpt whose terms are unconfirmed stays out of zips: no `"ship": true` without the owner's word. The packer then builds the pack's zip without it, so it may be merged before he has answered. Terms, credit and wording: `art-sources.md` "Rights check before a release".
- **Next Tyranid, or any creature on a Retribution skeleton: use `~/workspace/dow4-own-art/tyranids/common/`** (steps, unit list and state in the README one folder up; worked examples `genestealer/`, `broodlord/`).
  About 30 minutes a unit once the Tripo model is good. Rules it holds:
  - Look at the raw Tripo model against today's signature shapes FIRST and order a second wording at once when one is wrong (30 credits); name the one thing that matters most at the top of the text.
  - Thin in two stages (evenly to three times the goal, then weighted): with one weighted pass a dense mouth ate the whole body.
  - Run `common/holes.py` after every bake: a patch that closes like a ring is squeezed to nothing and shows as a smooth dark blot. `build.py` cuts such patches again by itself.
  - Look from behind and above (the game's camera), not only from the front: a doubled row of spines and black pockets showed only there.
  - Parts that come in variants (blades or claws) from ONE body with whole hands: cut at the wrist by the weights, cover the cut with the blade's knuckle; `V=_name` builds the variant.
  - `common/film.py` + `film_cut.py`: today's and ours side by side in all clips without the game, 2 minutes a unit.
- **A one-skin Tripo model (no closed pieces)** as a denser mesh for near the camera: worked example with its README in `~/workspace/dow4-own-art/tyranids/hormagaunt/` (`src/`): voxel weights on
  the sculpt's OWN joints, then bend it into the skeleton's rest pose bone by bone (one affine per bone), only then thin and bake. Measure against today's mesh as a red wire over it.
  Prompt with the proportions of today's mesh in numbers; the first wording gave legs too long and a slim body. A missing limb segment can be a second copy of a neighbour.
  Second, better example: `.../tyranids/termagant/` (README there; copy its `src/`). What it does better:
  - Creature with EMPTY hands and its weapon as two Tripo jobs: nothing to saw, whole hands, sharper weapon. Ask for a compact body, a very large head and every limb "clear of the body".
  - Joints per side, each limb its own source line (`grid.py` prints point pictures with a metre grid per limb): a crooked Tripo pose, head turned 35 degrees, does not matter. Turn a hand about its axis with `twist`.
  - What Tripo gets wrong is made from the sculpt's own parts: crest = its back plates draped over the skull plus one spike repeated edge-on; hose = a stretch of its tail; flat back plates = relief over the smoothed back x 2.2.
  - Patches from `charts.py` instead of Blender's smart projection: 41 % of the picture used instead of 14 %. Print that number for every bake.
  - Darken by ambient occlusion inside an open rib cage, and compare colours only on what can be seen (AO > .33).
- Colours so that every scheme matches: take colour AND share from today's picture by brightness and kind of skin, then compare the mean per scheme with `pack_paint.recolour`
  (reached: 2.3 of 255). Painting it in the tint alone looked right in one scheme and wrong in Behemoth.
- **Own Tyranid sculpts stay out of the pack, approved ones too, until the whole faction has them (owner, 2027-01-01): a yes to the look is no yes to shipping one unit alone.** Keep each in `dow4-own-art/tyranids/<unit>/` with a `NOTES.md` and the patches that switch it on (pattern: `hormagaunt/NOTES.md`). `tools/test_levels_pack.py` fails while `RELEASED` there does not name it.
- Putting an approved one into the Tyranid pack, once that swap is ordered: copy the mesh folder (`low.npz`, `color`, `share`, `normal`, `orm.png`) to `~/.local/share/dow4-nids/<model>~near/`, add `"levels": {"near": {"above": 0.08, "sha256": "<dow2_level.checksum(folder)>"}}` to the model in `tools/dow2.json`, run `pack_dow2.py <repo> <game> <model>` and `dow2_cards.py <repo>` (the card comes from the dense mesh), then `tools/test_levels_pack.py <repo>`. The packer stops when a listed level is missing from `out/override`, so copy the files into the main checkout's `out/override` in the same minute as the push. Proof before the push: one computer match with `PlayerOrders=400 zoom 0.3`, and `tools/save_test.sh tyr`.
- Showing it: `"levels"` in mapping.json, `[General] CloseUpModels` (on), `tools/dow2_level.py`, `tools/levels_test.sh`, `tools/levels_film.py` ("film duo-name" shows both meshes by turns in one battle).
  Other unit: `TIMES=0 UNIT=termagant NTH=2 FIGHT=-27,-199 tools/levels_test.sh` (NTH=2: the player starts with a Termagant squad, without it the films follow that one and show empty ground); 4 min. Send its output to a file and grep it, it holds the whole match report.
  The packer stops while a level lies in `out/override`: work on a copy of the pack.
- Test from buying to falling in one run: `tools/norn_test.sh`, a pattern for Ork-rules packs on OrkTest. `UnitFilm` needs `SpawnUnits` set or films nothing. Film a fight twice: takes drift behind scenery.
