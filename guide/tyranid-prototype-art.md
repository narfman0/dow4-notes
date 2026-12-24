<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Tyranid prototype art (DoW1 Ultimate Apocalypse)

Repo `~/workspace/dow4-tyranids` on `ai` (`src/`, `out/` git-ignored, never publish);
full write-up and exact commands in `notes/ua-tyranids.md`.

- UA's Tyranid art is not in UA: it requires Tyranid Mod 0.5b3 (`Tyranids` +
  `Tyranids_Art` modules, loose `.whm/.whe/.rsh/.wtp`, no SGA). UA THB overrides the
  ebps and adds a few models (`races/ua_tyranids`, swarmlord, lictor_alpha, ...). Resolve
  a unit's model with `tools/ua_roster.py` (reads `entity_blueprint_ext.animator` from the
  `.rgd`; lookup order THB first, then Tyranids_Art, then the base SGAs), not `strings`.
- moddb.com downloads sit behind a Cloudflare human check for curl and the headless
  browser; Wayback has the file pages (size/MD5). archive.org item
  `dow-soulstorm-ultimate-apocalypse-mod-1.89.53.7z` is a full portable install incl.
  Soulstorm SGAs; its per-file 7z view returns 0 bytes, so fetch the whole 7.9 GB with
  `tools/segdl.py` (24 range connections, ~0.5 MB/s each).
- Convert with amorgun/blender_dow (release zip, Blender >= 5.1, installed under a scratch
  `BLENDER_USER_RESOURCES`): `tools/convert_one.sh` / `convert_all.sh` -> GLB + `.json`.
  `read_factory_settings` uninstalls the addon's Pillow wheel: re-enable the addon after
  every reset. `WhmLoader(root)` resolves textures through `.module` files in root's
  parent, keyed by folder name, one level of RequiredMod: point it at a scratch dir of
  symlinks + module files. Team colour + layers must be baked (Cycles DIFFUSE colour)
  before glTF export or textures are lost.
- DoW weapon/wargear meshes are chosen by `vis_*` animations; blender_dow's
  `force_invisible` means "not driven by this animation", not hidden. glTF cannot carry
  it: export one loadout plus `_allparts`, keep the per-animation table in JSON.
  Pure-visibility actions vanish from the GLB (no bone channels).
- Buildings: `convert_all.sh buildings` (17 `bld_*`), `render_sheet.py --buildings` sheet, `.tyrm`
  with one idle clip or none (`glb2tyrm.py --clips ""` = no clips; static/rigid GLBs handled).
  Pick the finished-look `vis_*` (sporechimney `vis_stage_3`, capillary vein `vis_normal`, HQ tier 1);
  `drop_building.whm` is an invisible marker, not a building. Table in `notes/ua-tyranids.md`.
