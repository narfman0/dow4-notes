<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/print-kit-avatars.md. Edit the source, then run tools/sync.py. -->

# Avatars from print kits

**The owner compared a finished kit avatar with a raw Tripo model and took Tripo for all five Chaos avatars and four buildings.** Models: `~/.local/share/dow4-archive/tripo-avatars-20261231/`. The steps below (surface, skeleton, clips, scheme colours, film) hold for a Tripo body too; for the next hero offer a Tripo model from a written description first.

Worked example: `art/leaders/plague_giant` in dow4-factions (branch `guo-avatar` until the owner's yes). Tools and lessons: `art/leaders/README.md`, "An avatar from a print kit", and `docs/avatars-plan.md`, "second body".

- Check whether the kit has one body in several poses with the same triangles per file: `poses.py` then finds skin weights by itself.
- Render the kit from all sides before planning clips; torn limbs are common. Mirror the good half as a distance field and make one new closed surface.
- Set the arms away from the flanks before making the surface, or they grow together.
- `.paint` shares must be as large as the model's picture, else the plugin logs `not recoloured: picture ... shares ...` and the scheme silently does nothing. Read that log line; the picture alone looks like a dull scheme.
- A skull or weight on a chain needs a floor height that depends on how it hangs, not one number.
- Film with `WHAT=avatar tools/avatar_film.sh`; film the death from the side (HEAD + 65), not from the feet.
- Leave plain pictures of the model alone (front, three quarters, game camera) beside the sheet: the owner compares versions.
- An avatar that was taken out of a release by a revert on the pack's `main` lives on its own branch. When that branch rebases onto or merges `main`, revert the revert there and check that the
  avatar's and the building's ids are still in `pack/units.json`: git drops the tables without a conflict. Before its files go into the main checkout's `out/`, check that no release is being packed
  (`art-sources.md`, "Taking a unit or building out of a release").
