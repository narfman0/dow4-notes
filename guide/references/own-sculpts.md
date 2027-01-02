<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/own-sculpts.md. Edit the source, then run tools/sync.py. -->

# Own sculpts of leaders (original characters only)

Public packs get original leaders: own name, silhouette, colours, emblem and gear. New geometry does not make a likeness of an existing
character publishable, so do not sculpt named Games Workshop characters, and do not brief subagents to.

**Hero bodies, avatars and showpiece buildings: offer a Tripo model from a written description first (`tripo-avatars.md`), beside kits from his print library (`stl-models.md`, "Finding a kit in his library"; `print-kit-avatars.md`).** A rough draft
of our own only settles the idea of a building (he picks between ideas, Tripo makes the model). He turned down avatar drafts put together from
our own shapes, and later the look of our own belfry. This page still holds for props and plain buildings, and for rigging, clips, baking and packing whatever body is chosen.

- Place: `art/leaders/` in dow4-factions, on `main`. Design: `docs/avatars-plan.md`. `README.md` = how to use it,
  `build.sh <leader> sculpt|fast|anim|final|look`. Output in `~/.cache/dow4-build/leaders/<leader>/`.
- Rigs with clips and placeholder bodies: `heavy` (armoured biped), `serpent` (tail, wings), `floater` (wings, pole weapon). Copy, rename, write `recipe.py`.
- Path: `recipe.py` (monster-forge `tools/build/kit.py` shapes, weighted to the fixed bones) -> `hero.blend` -> `bake.py` (monster-forge's
  `export_game.py` with patched lines; it asserts that each line still exists once) -> `body.blend` -> `anim.py` -> GLB.
- Prove rig, bake and clips with a capsule on every bone before anyone sculpts: seconds, and it shows path faults early.
- Bake every part apart from the others, or plates take the colour of the trim lying on them.
- Clips were keyed for the first weapons: re-check floor and weapon collisions for each new weapon.
- Budget 50,000 triangles; the stock `spm_primarch_lion` has 54,000 and is the quality yardstick.
- The plugin plays only idle, move, melee, fire and die lists, but each list takes several clips: variety comes from idle_2, melee_3, die_2.
- Drafts to choose from come first (several shapes, close and at about 45 degrees beside pack models for size): `art/avatars/` (`parts.py` = cracked bell, chain,
  timber, twisted roots, moss, water, pit; `drafts.py`, `sheet.py`). Cycles through `tools/blender_away.py` runs on `srv`, 15 s a rough picture, and leaves `ryza` free.
  Copy monster-forge's `kit.py` under `~/.cache/dow4-build/`: the worker on `srv` does not see that repository. Look at every draft from the game's angle
  too: a hood or roof hides what the close picture shows.
- Four more packs' drafts (`chaos_drafts.py`, `chaos_parts.py`, one file per pack, `chaos_sheet.py`): `line` draws with the game's own camera (105 m, 48.5 mm lens, 45 degrees down,
  measured) on dark ground; one sheet per pack, suggestion framed, the avatar's back as an inset.
- Check every avatar with `VIEW=game,behind`. A ring, fan or wing that leans towards the camera is a thin line from behind, where the player often sees his own unit: keep it level or
  upright. A bowl, a level ring and a crown read from every side. Blades: turn the flat side to the camera, not the edge.
- AgX turns glowing red into salmon: `Khronos PBR Neutral`, emission about 1. A true mirror shows only grey sky: pearly glass with colour in it instead.
- Note each avatar's width on the sheet: the narrowest passages are 14 m.
- Nothing goes into a pack before the owner has seen it.

## Finished avatar and building: what worked (`last_toll`, `rotting_belfry` = copy their mechanics and tools, not their look)

- Path: draft shapes (`art/avatars/parts.py`) -> own rig folder in `art/leaders/` -> `build.sh <x> sculpt|fast|final` -> `tools/avatar_art.py <pack worktree> <avatar> <building>`
  (packs, cards, sounds; gives a worktree its own `out/` with links, so nothing unapproved lands in the main checkout's) -> `tools/avatar_film.sh` -> `tools/stage_film.py`.
- Tune clips on the unbaked fast sculpt with one Blender per clip (seconds), bake last. A chain is a bone per link, worked out as a rope the hand leads; the pose table only says where the weapon must be at the blow.
- A building that does things (goes up in pieces, water rises, bells ring, falls) is made with bones here, not in `tools/remake/`; `mapping.json` `"stages"`, `"cast"`, `"quiet"`: `plugin/Stages.cs`.
- Collapse with Blender's rigid bodies: pieces overlap from the start and blow apart, so give each its own collision layer (they meet only floor and rim).
- Water: roughness about 0.5. Smooth water mirrors the grey sky and turns milky in the game, though Blender shows it dark green.
- Building front: default rotation shows its -Y side away from the player's camera, `"yaw": 180` turns it round. Check with a screenshot of the game's camera, not the film camera.
- Donor leftovers under a building: `Light`, `LensFlareComponentSRP`; in its collapse the fires its timeline starts, which `FindObjectsOfType` does NOT return (search under the object itself).
- Sounds computed with numpy: check the share below 200 Hz (small loudspeakers have none); say that nobody has listened.

## Blender pictures before any match (owner's rule)

"No matches until you show me screenshots in blender! Make a super simple scene." For new or changed models: floor, one sun, Eevee, old beside new and one frame a move,
shown to him first. A match film only after he has said yes to those. `~/.cache/dow4-build/concepts/tripo/rig/stage.py` does it on the finished GLBs in 7 s
(`./b.sh stage.py <out dir> <new.glb> <old.glb>`; `REEL=1` = numbered frames of all clips); Cycles took 9 minutes for the same reel.

## Silhouette-first infantry blockouts

1. **Block out editable parts.** Branch from the static source for a shape pass, or start with a reusable mannequin. Keep helmet, hair, armour shells and hand props separate, with named left/right grip locators. Check hands relative to the character, not the camera. Build tapered plates as curved, closed shells with a return lip rather than beveling a flat block; overlap a crown underlayer and uneven swept locks for a mane instead of painting streaks on a solid crest. When sculpting a grip, build the palm, fingers and opposed thumb around the retained handle axis.
2. **Save before importing the benchmark.** Use a separate render scene or script for game art; the editable `.blend` should contain only the original sculpt. Freeze the reference at one idle frame: snapshot meshes with `bpy.data.meshes.new_from_object(evaluated_obj, depsgraph=depsgraph)` and retain their evaluated world transforms before fitting the group to height. Scaling the live hierarchy can be undone by root animation. Exclude imported `Icosphere*` bone-shape helpers from both the snapshot and its bounds. Check the visible height and framing on the rendered sheet as well as in world units.
3. **Compare shapes, then reopen the deliverable.** Hold pose, camera, lighting and scale fixed across original iterations; label pose differences against the game reference. Use neutral clay front and profile to judge the mask and crest, a colour close-up to show the form, and elevated front/rear views to see what survives at RTS scale. Show grip close-ups separately if the hands changed. Use headless `tools/blender_away.py -b <sculpt.blend> --python-exit-code 7 --python <check.py>` to reopen the saved source and assert the expected separate parts and grips and the absence of imported benchmark assets. Open the final sheet before delivery. A static render or a valid file header is not a reopen check, and an RTS-angle preview is not an in-game test.

For a cheap motion pass before skinning, attach the separate armour parts and props to temporary Blender controls. Let the pauldrons follow only part of the upper-arm swing; keep the weapon and glove on the same grip pivot. Scan evaluated mesh surfaces at every rendered frame, not just at pose keys: a transition can clip when both ends are clear. Report the tested pairs and distinguish a rigid-part motion study from production skinning, foot planting, and in-game validation.

For original infantry rig proof, use hard single-bone weights on ceramic plates and props and blend the soft undersuit where it bends. Pin a sole point in world space during stance and solve knee position from the two segment lengths; check sole drift and evaluated mesh height, not just the target. Export with surface modifiers applied so bevel and mane subdivision survive GLB, then reimport and compare animated bounds of boot, prop and mane against the Blender original. Split CPU-only rig/export from preview when ryza's art slot is busy: run `blender_away.py` from the shared asset directory (the worker rejects a home-directory cwd); small CPU Cycles previews work on the helper without opening a window.

## Design of a vehicle or walker: words, one picture, one draft, a mix (Defiler, `art/vehicles/defiler` in dow4-factions)

- One picture per design: main view three-quarter front over two thirds of the sheet, back and view from above small beside it. `design/cut.py` frees the views; the main view on white goes to `tripo_image_to_model`
  (HD v3.5, 2 minutes), which then keeps the design, leg count and ornament. Ask for legs and arms standing free and for no chain or cloth in front of them, else they fuse.
- Draft every design before showing the sheet: drafts show back and top, and parts of two drafts can be put together by place (`design/mix.py`). The mix was better than each design alone.
- Judge at game size on dark ground: a large glow reads first, a star or crown above the back gives the outline, thin stakes vanish. "Tusks" turn a walker into an elephant, "helm" into a knight.
- Upload and download without retyping signed links: `~/workspace/dow4-own-art/gsc/{put,fetch}.py`.

## From a Tripo sculpt to a rigged walker (Defiler, about 25 minutes, own skeleton and clips)

Scripts in `~/.cache/dow4-build/concepts/tripo/rig/`, run through `b.sh`: `prep.py` (scale, front to -Y) -> `views.py` + `grid.py` (parts in colour on a metre grid) ->
`build.py` (parts to bones, holes capped, 33k triangles, 2K bake from the uncut sculpt) -> `joints.py` -> `anim.py` (two-bone legs, eight clips, floor check) -> `tools/pack_override.py`.

- `tripo_segment_model` "detailed" cut it into 90 parts: thigh, shin, foot, forearm, turret, barrel apart. Only the claw jaws had to be split by place.
- Bake from the UNCUT export (4K maps); the cut one has only 64 to 512 px a part.
- Tripo's colours are too dark for the game (median 20 of 255) and too shiny (roughness 0.43): lamps turned black armour white. Lift the colours, roughness to about 0.75.
- Seen in a match: loads as an override, walks forward, turret on target (0 degrees off), fires from its own barrel. Own blows and death not seen in the game.

## Generated meshes (Tripo) as a credit-free art source: first two sculpts made

**Tanks, five ways compared** (sheets, GLBs, `seg.py` = parts in colour: `~/.cache/dow4-build/concepts/tripo/ua1/`; keys `ua-tank-20261231-*`):

- Smart Mesh (`Nexus-v2.0-20260801`, `face_limit` 25000, `quad` false) gives a textured model at game size (23-26k triangles) in about 1.5 minutes. From ONE picture it left
  the front plate open; from four views (`tripo_generate_multiview_images`, each downloaded and uploaded again) it came out closed and was the best ready-made one.
- HD v3.5 "detailed" geometry: 2.5 to 3.7 million triangles, 4 to 5 minutes, best shape. `tripo_smart_low_poly_model` with `do_bake` (P-v4.0) brings it to 23k, but melts track
  links into the picture and tore a hole in one hull side: look at the clay view, the textured one hides it. Own reduction and bake (`rig/build.py`) is the alternative.
- `tripo_segment_model` "balanced" on the HD tank: 36 parts, turret, barrel and both sponson guns apart, as aiming needs.
- A picture holds the design; words alone gave a good tank with another silhouette than the unit it should replace.
- **Cheap loop for tanks (owner: "prioritize cheap and fast iterations"; Blender first, a match only as the last check):** Smart Mesh tries (80 s, several at once, `texture_quality` standard) ->
  pick one on a sheet -> segment it (3 to 4 min) -> `seg.py` lists the parts -> a job JSON -> `tools/tankrig.py` in dow4-factions (25 s on a free machine, minutes on a busy one):
  own small skeleton with the pack's bone names, idle, fire, two deaths, GLB, six pictures, film. Worked examples: `ua1/predator.json`, `ua1/siege.json`.
- The cut file holds one picture PER PART (200+ materials): give the uncut export as `whole`, the script takes the bones from the cut one and mesh and picture from the uncut one.
- Check the barrel over the engine deck at 180 degrees; `shift` and `stretch` in the job cure deck height, turret height and a stubby barrel without another Tripo run.
- **Likeness first: a tank that must stay the same unit goes through the remake kit, not Tripo.** The owner saw at once that the Tripo "Predator" was a Land Raider (wraparound tracks, sunken hull,
  taken over from the concept picture). Three more tries from words: bland box, carrier with a hole in the deck, modern tank. The scripted Predator kept shape, emblems and size at 24,892
  triangles, final build about 14 minutes after the start. Tripo is for new designs. Name a wrong silhouette plainly on the first sheet, before rigging it.
- Words that gave the Leman Russ stance: "very short, very tall", length, width and height as numbers, "tall rhomboid track units all the way round the full height of the hull".
- `fetch.py` finds links of the running turn too, so export, `get_model_export`, fetch works in one go.
- Studio credits per job (public table, `pricing-credits`, before texture extras): Smart Mesh P2.0 (Nexus-v2.0) 100, Smart Mesh P1.0 35, HD v3.5 30, segmentation 40, smart low poly 35 (triangles) or 40 (quads),
  rig 20. Smart Mesh P2.0 is the fastest try but the dearest: where credits matter, settle the silhouette on HD v3.5 first.
- Open part segmentation, not tried here yet: SegviGen (MIT code, has a mode guided by a 2D part map, ComfyUI node `Aero-Ex/ComfyUI-SegviGen`) and GeoSAM2 (Apache-2.0, by Tripo's own lab, needs a prompt mask).
  Either could give parts OUR names, which Tripo's MCP segmentation cannot.

Defiler (from the Antigravity concept, one picture) and Land Raider (text only) with HD v3.5, `texture_quality` detailed, pbr: under 2 minutes each, far
above the pack's models. Files, shots: `~/.cache/dow4-build/concepts/tripo/`; `concepts/dev/shots.py` = same light and camera for any GLBs (its
`name=file:yaw`; Tripo models face +X, yaw -90 matches the packs), `concepts/dev/parts.py` = counts loose pieces.

- What comes out: ONE fused piece, 0.9 to 1.3 million triangles, no bones, three 4K maps. Turrets, legs, claws and sponsons must be cut
  (`tripo_segment_model`) before anything can move; then reduce to 15-35k and bake.
- Text-only ignores wheelbase: the Land Raider came half as wide as long (the pack's is 0.87). Give proportions in words or use a picture.
- Export answers at once; the GLB needs `EXT_meshopt_compression` (Blender 5.3.1 reads it). Links last a day.
- Other sessions use the same Tripo account (avatars, buildings): `list_*` answers with signed links are huge, ask with a small `page_size`.

The owner asked for a scalable way to replace every third-party model so that the Relic, UA and kit-maker credits can go.

- A generated mesh is clean only when its INPUT is ours: a written brief, then our own concept image. Image-to-3D from a render of a Relic, UA or
  print-kit model is a copy of that model, and Tripo's API terms say so themselves (rights to every input required; owning the output does not
  change existing rights in the source material). Say this first whenever "convert the current models" comes up.
- **One approved image to a static test mesh:** Get a `tripo_create_image_upload_grant` for the exact byte size and MIME type, then HTTPS PUT only that original image with all required headers. Submit `tripo_image_to_model` with the object key, a stable idempotency key and HD v3.5 with standard textures/PBR for a baseline. Save the task ID, not the signed URLs; check `tripo_get_model_task` before reporting success. Recover ambiguous submissions by the original idempotency key instead of paying for a retry. `tripo_get_model_asset` supplies the preview after success. The preview does not verify geometry: export, download and open the actual GLB when asked to inspect the mesh.
- **Test whether additional views help:** Keep the exact same rights-cleared front and generation settings in both jobs. For the second, inspect the proposed back and both sides before upload: generated views are a hypothesis, so check pose, silhouette and gear against the original, and discard the regenerated front. Export both GLBs and compare them in Blender at matching angles for mask depth, crest volume, limb clearance and gear placement. Count edge-connected components after welding duplicate vertices on a temporary import (UV seams otherwise look like separate parts); neither object count nor a static preview establishes whether weapons are fused. If both meshes repeat a design error or fuse the props, fix the brief/blockout or model the props separately before spending on another job. One comparison tests the design, not roster-wide reliability.
- A credit covers more than the mesh: skeleton and clips (DoW1/UA), voices, recoloured HUD sprites, buildings remade "after" the originals. A new
  mesh on a borrowed rig keeps the credit. Plan one own skeleton and clip set per body class and bind every generated mesh to it.
- A generated static mesh enters the pipeline where a one-piece print sculpt does (`stl-models.md`, role `fused`), so rig fit, bake, `glb2tyrm`,
  cards and films are the existing tools. monster-forge's local generator is the free alternative for the mesh stage.
- Reading Tripo's pages: the browser fails the Cloudflare check on `www.tripo3d.ai` and `studio.tripo3d.ai`, but `curl` with a browser user agent gets
  `www.tripo3d.ai/terms`, `/product-doc/studio/...` (plans and credit table: `getting-started/pricing-credits`; `mcp/mcp-guide`) and `/help/...`.
  The API side is `developers.tripo3d.ai/en/{terms,pricing}`. Web search here returns nothing: ask the home SearXNG (`/search?q=...&format=json`; address: `blender-away-helper.md` "Home addresses", private).
- Two separate purses. API: pay as you go, about 1 to 1.65 dollars a model through the whole chain. Studio subscription (Max: 25,000 credits a month,
  100 jobs at once, private models, commercial use): three to four times cheaper per model, and its credits are NOT API credits. The scripted way
  into the subscription is the Studio MCP server (`https://msapi.tripo3d.ai/mcp`, sign-in in his browser, no key); the Tripo CLI bills the API purse.
  Through MCP a retry costs full price, parts cannot be named for segmentation, plain remesh is missing, results do not show in the web library and
  download links run out: fetch every result at once. Texture and image credit costs are not in the public table.
- The Tripo server is connected in Hermes as `tripo` (40 tools, `mcp__tripo__tripo_*`; `tripo_list_model_assets` is the free check that it still
  answers). It has no text-to-image tool and no credit-balance tool: concept pictures come from elsewhere (his Studio web app, the local generator),
  then `tripo_generate_multiview_images` and `tripo_multiview_to_model`; he reads the balance on the Membership page. Signing in again from another
  computer: hermes-agent skill, `references/native-mcp.md` "OAuth when the browser is on another computer".
- Studio terms: rights in paid content belong to the user "or the person who lawfully holds" them and the service "does not itself change that
  ownership"; marks that say an output is AI-made may not be removed. So "no credits" still means saying the art is generated.
- "More detail from what we have" is clean only for sources that are ours (own building remakes, own leaders). For the rest give the image step our
  own class-rig mannequin for pose and proportions plus a written brief, not a render of the old model.
- Input pictures of our own drafts for a multiview generator: `~/.cache/dow4-build/avatars/tripo/` has a copy of `chaos_drafts.py` with front, left, rear, right and a
  transparent ground, and `pack.py` (white ground, sheet, zip). Four buildings take about 12 minutes on the helper; run them one by one, not in one call.
- **For Tripo, write a description instead of feeding rough drafts:** from four views of a blocky draft it returns the same blocky draft; from a written description with the
  same idea it returns a detailed model (HD v3.5, about 2 minutes, 15 to 30 credits). Words like "androgynous", "nudity" or "breasts", even in the negative prompt, can get a job refused.
- Tripo's GLB faces +X (turn by -90 degrees for our front), has up to a million triangles and meshopt compression, which Blender 5.3 reads. Scripts in `~/.cache/dow4-build/tripo/`:
  `fetch.py <dir> [prefix]` downloads exports by the links in the session store (never retype a signed link), `cmp.py` renders GLB or NPZ alike, also from the game camera.
- Tripo models of the owner's account are all private, his word of 2027-01-01 ("dont ask again"): no check and no question before one ships. The tools show neither plan nor credits.
- Library kits conflict with "no credits": say so whenever the owner picks a kit while he also wants third-party credits gone.
- The GW and KING Art trademark line and the NVorbis MIT notice stay whatever the art is.
