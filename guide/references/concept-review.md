<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/concept-review.md. Edit the source, then run tools/sync.py. -->

# Concept review app (generated concept pictures for own art)

The owner reviews concept pictures one at a time in the web app. Approved designs normally get four views before the mesh stage (`own-sculpts.md`, "Generated meshes"); an explicitly requested single-image baseline can go straight to a static test mesh.

- Code: `dow4-factions/tools/concepts/` (`server.py`, `engines.py`, `index.html`, README). Public; pictures never enter a repo.
- Briefs: `<pack>/art/concepts.json` (our own descriptions, pack colour line, `reference_credit`). Seeded: Chaos (19 units) and Votann (16 units);
  read `state.json` for which are switched on and what waits for a vote. A new pack: write its file, add `--pack` to the unit.
- Data: `~/.cache/dow4-build/concepts/<pack>/` on `ryza` (`state.json`, `img/`, `thumb/`), `current.txt` = pack being drawn. Edit a
  `state.json` only with the service stopped. `dev/` there holds `concept_probe2.py` (detail pass and depth-held redraw trials for Chaos)
  and `fake_comfy.py` (a stand-in server for logic tests without a GPU; second argument makes it refuse the detail pass).
- Running: user units `dow4-concepts` (port 8790, `http://ryza:8790`) and `dow4-concepts-tunnel` (ssh forward of ComfyUI on `mars`,
  `127.0.0.1:18188`) on `ryza`; `~/.config/dow4-concepts/gpu-start.sh` and `gpu-busy.sh` are the two commands it is given.

## The GPU box is his desk machine

He stopped ComfyUI and started a game while the first batch was waiting. Since then, built in:

- The app never starts ComfyUI. Off = a "Start the GPU box" button in the header; the click is refused while a game runs.
- `gpu-busy.sh` (`pgrep -f '[S]teamLaunch AppId='` on `mars`) is asked every 20 s: while a game runs the job is interrupted, the models
  are unloaded and drawing waits; it goes on afterwards if ComfyUI is still up.
- Trials of your own (probe scripts) follow the same rule: run `gpu-busy.sh` first (exit 0 = a game runs: wait), and never
  `systemctl --user start comfyui` on `mars` yourself while he plays. Beam needs his go-ahead before the first call.
- ComfyUI on `mars` is the user unit `comfyui`, bound to 127.0.0.1 there (hence the tunnel).

## Measured on the 5070 Ti

- JuggernautXL image-to-image over the grey dummy, strength 0.84 to 0.92: 6 s a picture, keeps build, front A-pose and white ground.
  Text only gives normal human proportions and a turned pose.
- Qwen-Image-Edit 2509 over the dummy keeps pose and build but draws smooth, toy-like figures: not for first concepts. It is the model for
  variants ("More"), the four views and redraws of a current model: about 90 s each, 15 s more after a model swap.
- Views of a figure came out consistent in design and colour on the first try.

## His verdict on the first batch (Votann), and what followed

"OK but not nearly as good as Greeble's": vehicles generic, humanoid proportions odd, every figure masked. Causes found: the first dummy
was a box with ball hands (the model follows that outline at this strength), the briefs all named helmets, vehicles came from text alone.

- Pilot moved to Chaos at his suggestion: its art is low-poly game models (about 3,000 triangles), so the bar is lower and the gain larger
  than against print sculpts. Do not pilot generated art against a pack of good kit sculpts.
- Dummy redrawn with a waist, neck and limbs of the right length (`BUILDS` in `engines.py`); look at a new build as a picture before use.
- Detail pass added (enlarge 1.5 times, sample again at 0.4) with a fall-back when the server refuses it. **Written and logic-tested
  against the stand-in, not yet seen on the GPU**: judge the first real pictures before telling him it helps.
- "Draw beside a game" (header tick, `share.txt` in the data folder): on his word the app draws while a game or another session's
  headless test match runs on `mars`, fast model only, no detail pass, 9 s a picture; VRAM free fell to about 3 of 15.5 GB and the match
  went on. The slow model (redraws, variants, views) still waits for a free box. "The game" there is often another session's release
  test under `gamescope --backend headless`, not him playing: look before saying he plays.

## What the fast model needs (three Chaos rounds, looked at each)

- Order of the prompt: frame words first (`HEAD`), then the brief, then colours. With the style ending last, vehicles came cropped and
  on grey; with colours before the brief, armour turned into gold plate.
- Objects over a plain grey lump (`engines.blob`, strength 0.9 to 0.95): whole and centred on white every time. Text alone crops.
- "Ancient baroque power armour" and "horned helmet" draw medieval knights. Say "massive science fiction powered battle armour",
  "super-soldier", "backpack power unit", and take the `heavy` build for armoured giants.
- A colour it ignores can be pressed: `(matte black armour plates:1.3) with thin ... trim` gave black with gold where the plain
  words gave gold.
- Still weak after that: held guns and backpacks on figures (blades instead), sponsons on tanks, leg count on walkers. Expect him to
  pick one in several; this model does not reach kit-sculpt quality.
- His verdict on round three: "pretty bad and generic too", "we need tighter artistic direction". The fast model from words is the
  ceiling; do not send him further rounds of own-brief pictures as progress.
- Tightest so far: the fast model over the pack's CURRENT model (`redraw` source, strength 0.55 to 0.68, 9 s, runs beside a game): the
  unit stays recognisable because the game model already is; above 0.7 turrets and held guns get lost. It keeps the portrait's pose
  and camera, so a figure still needs a front A-pose view afterwards. Credit stays with the model's makers.
- The setting's name before the unit title (`setting` in the brief file) pulls figures towards the known look; it does nothing for
  vehicles (a named Predator came out as a gold modern tank, a named Defiler with four legs).
- Render front, back and both sides of the current GLB for the local visual benchmark (`dow3.md`, "Blender reference shots"). For mesh input, take matching views of rights-cleared original art instead; extra angles do not confer rights or guarantee rig fit.

## Games Workshop pictures as input: asked, declined for published packs

He asked to take GW's painted-miniature photos, cut the background and feed them in. Answer given: not for anything published. A photo
turned into a mesh is a copy of that sculpt (his own standing rule: no sculpted copies of official miniatures), copies of miniatures are
what GW acts against, the packs are public under his name, and Tripo wants rights to every input. Offered instead: GW pictures as a
board he and the agent LOOK at to write direction (colours, trim, proportions, silhouette), never as generator or mesh input. The same
rights term applies to renders of the Relic and UA models when they go to Tripo: say so once at that step.
- Redraws of the current model now cut the portrait to its subject first (it filled a quarter of the frame before).
- Not tried yet: an SDXL redraw held by a depth map (`concept_probe2.py ref`), which may beat Qwen for "what we have, more detailed".

## Image source now: Google Antigravity (he likes it: "much better"; 6 pictures a week on the free plan)

- **Quota:** pictures have their own, NOT shown by `agy usage` (that one still said 70%). The free plan ("Antigravity Starter Quota") gave 6 pictures,
  the 7th answered 429 "quota will reset after 167h". `agy` still ends with SUCCESS: only the missing file and the answer's text tell.
- The app draws Chaos with it (`"engine": "antigravity"`, `look` in the brief file; `tools/concepts/antigravity.py`, called through
  `~/.config/dow4-concepts/agy.sh`): one waiting picture a unit, "No" and "Change" ask for words, used-up quota kept in
  `~/.cache/dow4-build/concepts/agy-empty-until.txt`. "Copy prompt" / "Add a picture" bring in pictures made elsewhere (Tripo Studio: 20 a day free).
  "Change" (edit of a picture) is logic-tested only: the one real try met the empty quota.
- Logic test without quota: `~/.cache/dow4-build/concepts/dev/test_agy.py`. Never test on the real quota.
- His direction so far: grimdark, bulky, little gold, no eyes on machines. Round two (`agy/round2/`) follows it.

He called the redraws "still bad" too (the Defiler "bug eyed and gross") and asked for Antigravity: the local SDXL model is finished as a
concept source, do not tune it further. The three Antigravity trials (marine, Defiler, Predator) are far better: right leg count, sponsons,
rifle in hand, clean front A-pose, whole on white.

- `agy` (Antigravity CLI) is at `~/.local/bin/agy` on `ryza`, signed in. Its image tool draws with Nano Banana Pro. **Call it as
  `ssh -o BatchMode=yes localhost '.local/bin/agy ...'`**: started straight from the agent's shell or a service it says "not signed in", because
  it looks for the file with the sign-in only in an SSH session. Signing in again is his: `ssh -t ryza .local/bin/agy login --no-browser`.
- Trial script with the prompts that worked: `~/.cache/dow4-build/concepts/agy/make.py <marine|defiler|predator>`: 31 to 36 s a picture, one
  picture a call, about 25,000 tokens a call; default permissions were enough to save into the current folder. Sizes 864x1152 to 1344x756.
- Prompt: "use your image generation tool once, save as X.png, no web search, no reference pictures", then subject, then one shared LOOK text.
  Say what must not be there ("narrow vision slits instead of eyes", "a machine, not an animal", "not a modern tank").
- LOOK of round two fixed the mixed drawing styles and the faded far legs: "realistic 3D render of a finished game model, no ink outlines, every
  part equally solid, far parts as clear as near ones".
- Terms (`antigravity.google/terms`): headless mode and calling the unmodified CLI as a tool are allowed. Using its sign-in token in other
  software, or the CLI as a raw model proxy, is not: only ever run `agy -p`, never lift the token.
- Headless: `agy -p "..." --output-format json --print-timeout 10m`; a tool it may not use is refused silently with exit 0, so check that the
  picture file exists. Give it narrow `permissions.allow` rules instead of `--dangerously-skip-permissions`.
- Limits: weekly on the free plan, every 5 hours on paid Google AI plans; the pages name no number of pictures.
- Other ways to the same model: Tripo Studio's web app (Max: 20 pictures a day free, all image tools; not reachable through its MCP server),
  or the Gemini API (no free tier for image models; Nano Banana Pro 0.134 dollars a picture at 1K/2K, Nano Banana 3 0.034 at 1K).

## Gemini API key (verified with the live review app)

- He sets it himself: `ssh -t ryza .config/dow4-concepts/set-key.sh` (hidden input, checked with a free call, saved as `gemini.key`, mode 600; `--remove` forgets it).
  Never print or read that file. While it exists the app draws with `gemini-3-pro-image` (`tools/concepts/gemini.py`), without a restart; else Antigravity.
- Own limit 15 dollars a month since 2027-01-01 (two places: `--gemini-limit` in the user unit `dow4-concepts`, `art/infantry/design/draw.py`), counted at 0.14 a picture in `concepts/gemini-spend.json`.
- Logic test without cost: `concepts/dev/test_gemini.py`. `gemini-nano-banana-3` costs a quarter (0.034 to 0.05): compare once the key works.

## Keeping the tabletop look: our shape first, then a paint-over (picture approved: "Yes 4 is what i want!")

His complaint about Tripo: "doesnt maintain the style or games workshop vibe". Shape and look are the goal, not pipeline speed: do not answer it with segmentation or rigging.

- Cause: generic words in, generic model out. Never let the generator choose the outline of a known unit: the scripted remake holds it.
- Render the scripted remake, then have `gemini-3-pro-image` EDIT that render (0.14 dollars): "keep the camera, outline, proportions and position of every part, change only the surface", then the
  paint words (near-black armour, thin cold edge highlights, dark panel lines, gold raised borders with brown shading, rivets, small skulls). It kept the Predator's shape and gave the look at the first try.
  No Games Workshop picture went in.
- `~/.cache/dow4-build/concepts/style/`: `target.py` (that call, books into the spend file), `paint.py <blend> <out> black|red` (the same paint by rule in Blender: AO lines, two bevel-node edge
  highlights, trim; 35 s, not baked yet), `look_test.jpg` (Tripo, remake, scripted paint, target).
- The paint rule alone lacks the sculpted ornament: build skulls, engraved borders and the nose star as geometry from the kit, with the picture as the brief.
- **Picture to 3D, done on the Predator (about 15 minutes):** `style/build/` = frozen copies of `predator.py` and `common_chaos_vehicles.py` plus `minipaint.py` (`mini_materials(K, "black"|"red")` instead of the
  recipe's `materials()`, bakes through the kit as usual). Ornament helpers in the common copy: `border` (gold strip inside a plate's outline), `mini_skull`, `seal`, nested window frames, engraved nose plaque.
  `b2.sh fast|final [scheme]` builds and photographs (fast 50 s, final 4.5 min), `poses.py` + `psheet.py` show turret, fire and both wrecks, `cmp.py <name>.jpg` sets it beside the picture.
  Result 29,918 triangles (the plain remake 24,972), same bones and clips, 2048 px.
- Judge edge lines only in a final bake: fast ones are patchy at 1536 px. Glaze upward faces with a lighter NEUTRAL tone, never with the blue edge colour, or the whole coat turns blue.
- Read crops of the picture for the ornament list (nose, turret and side apart); an overlay plate has to stand clear of the lip it covers or the lip pokes through.
- Open: median brightness 42 of 255, and the game swallows what is under 40: lift the coat after the first look in a match. Army colours (paint zones) are not mapped yet.

## "Sculpt pipeline" (the name the owner was given for the whole flow) and its "red team" step

Use original geometry, whether refreshing an existing roster slot or designing a new unit explicitly requested by the owner. For a replacement, read `pack/mapping.json` and `pack/sources.json` for the exact model variant, loadout and handedness before writing the brief. Compare with the actual current or requested game model locally; translate its recognizable silhouette and shapes into new art direction, not an instruction to trace. Specify full body, boots, clear joints and grips, and each weapon hand in subject and viewer coordinates.

1. Brief, then one concept picture (Gemini key, about 0.14 dollars). Add its pack to the concept service while idle, select it with `/api/control`, and activate only one unit; switch that unit back off once its first job starts, so a provider error cannot keep retrying unattended. Verify one pending record and its served PNG, not just that the job ran. One change a picture; the owner approves each before the next.
2. Red team: give the shape designer, art director, painter and rigger the full draft, the labelled current-model comparison and 96/64/40 px subject crops, three faults each at most. Check the cutout matte before judging contrast. Call the downscale a frontal size check, not an overhead gameplay test. Cross-examine disagreements with `delegate_task(action="continue")`: each picks one edit and drops one nonblocking point. Separate design faults from mesh blockers and props that can be corrected at assembly. Show the evidence, recommend one next edit and leave the candidate pending.
3. Check front, back and both sides of the same original design: consistent pose, proportions, limb count, gear and handedness. If the owner requests a single-image baseline, send the existing original draft only, not a silent redraw or the side-by-side reference sheet.
4. Route the next pass by what needs fixing. For shape feedback, iterate the editable Blender blockout first (`own-sculpts.md`, "Silhouette-first infantry blockouts") and show the matched static comparison. If the mesh proceeds toward integration, inspect it, separate and bake as needed, then fit and check the existing rig and clips. Show a Blender comparison before asking to test it in a match.

- Asking for two changes at once made the generator skip one. Painted-in light is wrong: the game lights the model.
- Seed new units unticked because ticking a unit can spend money. Keep superseded concepts in the archive rather than the active review queue.

## Rules built in

- Every picture records its origin (`source`, `derived_from`); variants and views inherit it. "Current model, redrawn" marks the picture
  "after <reference_credit>": that unit keeps the maker's credit. Only pictures from our own words may drop it. He asked twice for
  concepts "from what we have": offer both kinds side by side ("both in turn") rather than arguing; the tag carries the consequence.
- Approvals are the owner's. After testing with votes of your own, set them back (`/api/vote` with `pending`) and reset `views_state`.
- `GET /api/export` = approved pictures whose views he accepted: the hand-over list for the mesh step.
- Not yet stored on the asset server: add the data folder to `EXTRA` in `~/.config/dow4-viewer.env` once approved concepts exist.
