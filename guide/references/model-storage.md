<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/model-storage.md. Edit the source, then run tools/sync.py. -->

# Where models are kept

Owner's rule: do this after ALL model work (new, converted, remade, repainted or rigged models, with their voices and pictures), without being asked,
and say in the report that it is done. Art never goes into a public repo, so without these steps it exists on one disk only.

1. **Original kits and downloads, unchanged, into the model library:** `Media/Art/Warhammer 40000/<faction>/<slot folder>/`, named
   `<unit> - <maker's title> [<maker>].<ext>`. Compare sha256 with the library first: most kits came from there. Check the copy's sha256.
   Only originals: a public index page lists the library every night (names, thumbnails), and it would pick up our `.blend` files.
2. **Everything we made, onto the asset server** (private, home network): `dow4-factions/tools/publish_viewer.sh [race ...]`, `--dry` lists only,
   `--no-files` sends only the models for the viewer. All packs when no race is named. It puts up:
   - `<race>/`: the models the game draws; `<race>-battlesector`, `-sm2`, `-dow3`, `-dow2`: local stand-ins
   - `_files/<race>/`: the pack's whole `out/` without test runs, films and logs (finished `.tyrm`, voices, pictures, `.blend`, textures)
   - `_files/_<name>/`: working folders outside a pack, from `EXTRA` in `~/.config/dow4-viewer.env`. Rigged a kit somewhere new: add its folder there
   - `_replaced/<date>/`: earlier versions of viewer models. `_files` keeps no earlier versions.
3. Kits and game files a model was converted from stay out of `_files`; converted models of other games are for our own machines only.

**Exception, "Own art" tasks (owner, 2027-01-01): nothing to S3, and unapproved work stays on `ryza`.** It lives in `~/workspace/dow4-own-art/<faction>/<unit>/`; do not publish it. On his yes the approved version goes to
`dow4_mods/<faction>/<unit>/<date>/` on the asset server (full path: `blender-away-helper.md` "Home addresses", private) (the owner's choice of name), checksums compared, older dates kept.
Copy with `rsync -rtL`: figures share motion files through links, which are dead on `srv` and which a checksum list made with `find -type f` skips. Afterwards `find . -type l` there must print nothing. Several models of one set (buildings): a folder per model, and one for the recipes, films and sheets they share. Then refresh the index by hand
(skill homelab-docker-services, its page on the asset server), else the viewer does not list them. Details: overview task 109.

No Gitea or other git server for art: the owner turned that down. The asset server's `cooked/` is not in the offsite backup; the rest of that private disk goes to S3 every week.
Finished faction not listed by the script: it needs a real `.git` folder, `pack/mapping.json` and `out/models`; worktrees are skipped on purpose.
