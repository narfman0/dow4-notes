<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/ua-art.md. Edit the source, then run tools/sync.py. -->

# Converting DoW1 Ultimate Apocalypse art (Tyranid prototype)

Repo `~/workspace/dow4-tyranids` on `ryza` (`src/`, `out/` git-ignored, never publish);
full write-up and exact commands in `notes/ua-tyranids.md`. Other races: SKILL.md "Other UA races".

- Public credits name both the Tyranid Mod team and Ultimate Apocalypse for this art (`references/nexus.md` "Page text"). For a rebuild:
  UA's Tyranid art is not in UA: it requires Tyranid Mod 0.5b3 (`Tyranids` +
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
- Which `vis_*` belong to a model: the `vis` motions of its `.whe` that no condition asks for (`whe_data.motion_anims` in `out/ua/<unit>.json`), often
  several (`vis_base` + `vis_head1` + `vis_w_claws`). The automatic choice takes ONE, so a model can come out without its head while every log line
  says OK. Read `hidden_in_idle` in that json after each conversion: only other weapons, tiers and damage stages may stand there.
- A small see-through part (a horn's skirt) is drawn black: the surface step cuts holes only above 2 % of the picture, and in a showcase on Ork
  rules a model marked for holes was still drawn solid (seen once, cause not looked into; the unit material there carries `_PACKEDTEXTURES`).
  Cure without the shader: `"surface": {"trim": 0.5}` in the model's `sources.json` entry leaves those triangles out.
- Scratch `ua/` pruned? Copy `out/paint/work/bres0` of dow4-tyranids to `ua/bres` (blender_dow installed) and make `ua/dowroot` + `dowroot2` as in
  `notes/ua-tyranids.md` step 3. `draft_art.py` drops the sculpts and the gargoyle there (no probe): use `--out` and take single files from it.
- Rebuild one model: a pack worktree with `cp -a --reflink=auto` of the main `out/`, links in `out/glb` made local, then copy only that model's files
  back. `pack_cards.sh <repo> <model>` rewrites EVERY card: put the others back.
- Buildings: `convert_all.sh buildings` (17 `bld_*`), `render_sheet.py --buildings` sheet, `.tyrm`
  with one idle clip or none (`glb2tyrm.py --clips ""` = no clips; static/rigid GLBs handled).
  Pick the finished-look `vis_*` (sporechimney `vis_stage_3`, capillary vein `vis_normal`, HQ tier 1);
  `drop_building.whm` is an invisible marker, not a building. Table in `notes/ua-tyranids.md`.
