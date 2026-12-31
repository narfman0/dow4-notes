<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/faction-packs.md. Edit the source, then run tools/sync.py. -->

# Faction packs: more races through one shared plugin

For the Ultimate Apocalypse races DoW4 lacks, after Tyranids. Read with
`~/workspace/dow4-factions/docs/faction-plan.md` (stages, who does what),
`~/workspace/dow4-tyranids/notes/ua-races.md` (survey, donor proposals) and
`~/workspace/dow4-factions/docs/native-faction.md`.

## User's plan

- Every remaining race becomes a complete faction documented in its own repo like the Tyranid
  one: own models and animations for every unit, commander and building, unit and lobby
  pictures, HUD colour, voices, names, numbers, README with in-game screenshots. Order: Eldar
  first, Chaos Space Marines last. Imperial Guard was skipped at first (a ModKit Guard pack exists on Nexus) and later ordered as a
  full pack of its own.
- One shared plugin, not a plugin copy per race: seven copies would be ~30,000 duplicated lines,
  every fix applied seven times, and seven sets of hooks on the same hot methods. A faction repo
  stays self-contained for a reader (its pack, docs, screenshots) and uses the shared plugin.
- Third-party art, pictures and voices stay out of git. Release zips do carry them (user's decision, see
  "README pictures and releases").
- Split of work: the agent and its workers write the plugin, pack tables and tooling, review
  results and run the game tests; the user starts the art build himself unless he tells you to start it.
  Do not silently change that arrangement.
- Before a pack borrows a stock unit (`units.json` `use`, plugin/Native.cs), look at its weapons in dow4-balance `private/sim_data.json`:
  `Triggerable` = fires only as an ability (the Rogal Dorn's cannon: a tank given it shoots machine guns only), and a `_moving` twin whose
  EnablingState is `Standing|Moving` fires together with the standing one (Cadian lasgun: double damage). Then run the simulator.
- Rules that stay the donor's and should be said so: weapons and ability mechanics, effects and
  weapon sounds, single player only. Pack models with `.paint` files take three-colour schemes, own presets and the game's
  Army Painter included, but no decals or patterns (`references/army-painter.md`). Turrets do aim (`Combat.cs`); do not repeat the old limit.

## Repos

- `~/workspace/dow4-factions`: shared plugin (`DoW4Factions.dll`, id `narfman0.dow4.factions`,
  config `narfman0.dow4.factions.cfg`), art and test tools, `docs/`. Sits beside the installed
  Tyranid plugin.
- `~/workspace/dow4-<race>` (`eldar`, `dark-eldar`, `tau`, `sisters`, `inquisition`, `daemons`,
  `chaos`): `pack/` holds the publishable JSON, `out/` the private built art.
- Chaos legions: `dow4-world-eaters` (`wea`), `dow4-death-guard` (`dgu`), `dow4-thousand-sons` (`tso`), `dow4-emperors-children` (`emc`), all on
  SpaceMarine. `dow4-custodes` (`cus`, SpaceMarine) has units from print kits, not from UA. Check `git remote` before calling one "pushed": without a remote, `origin/main..main` counts 0 unpushed commits.
- Pack ids and donors: `eld`, `sob`, `inq`, `csm` on SpaceMarine; `dke`, `dae` on Ork; `tau`, `gua` (`dow4-guard`, Imperial Guard) on
  AdeptusMechanicus; `tyr` (the pack in `dow4-tyranids/pack/`) on Ork.
- Lobby faction values are handed out at run time (`Packs.Assign`): pack.json `value` is a wish, 10-30
  (Eldar 30 down to Tyranids 23). Ceiling 30 because the game keeps faction sets as bits of an int
  (`FactionFlags`; stock 0-5, Destructibles on bit 6); the ModKit hands out 6-9. A pack moves off a value
  another mod's faction shows in the lobby list (our postfix on `GetAvailableFactionsAsList` runs
  `Priority.Last`); `[Test] ForeignFactionValues=30,29` simulates one. Never write a fixed faction number
  into code or docs as a pack's identity: read `factions.log` `pack <id>: lobby faction value N`.
- A pack's resource numbers live ONLY in its own `pack/pack.json` `resource` block (no table copy in
  dow4-factions). The user wants one authoritative value per thing and no parked branches: merge or drop.
- Resume point: `dow4-factions/docs/status.md` (done, seen in game, open in order). Update it at the end of a
  session instead of leaving state in chat; each pack repo's README carries its own "State on <date>" section
  (in-game captures are fine in git, source art is not). README pictures (`docs/base.jpg`, `match.jpg`, `units/`,
  `buildings/`, the marked README blocks) are built by `tools/readme_shots.py <pack repo>` from the picks in its
  `docs/shots.json`: look through ALL saved runs first (an older `s03-*` run often has the model a newer one hid
  behind a wall; `t03-*/shots` after ~180 s show the whole base), change the run name, rerun; no game needed.
  Pictures still missing are listed in `docs/status.md`. Pack
  READMEs are hand-edited since generation: do NOT rerun `tools/pack_readme.py` over them (it drops the
  "Better models" and state sections).
- Test runs, pictures included, go through `tools/box_away.sh` (`references/test-speed.md`): `PICTURE="1920x1080 medium"` before it, `boxmatch.sh` or
  `release_test.sh` gives shots good enough for the READMEs. Do not plan a step around `9900x` or report "waiting for 9900x" as progress.
  If a run there was ever cut off, `dow4-factions/tools/host_restore.sh` comes before anyone starts the game on it (a pending AutoPlay
  request would drive the game).
- HUD tint shift (`Hud.GameArt`): only images whose sprite texture starts `sactx-` (the game's atlases), is
  named in the pack's `hud.sprites`, or is the plugin's own; a sprite-less panel only inside the donor's own
  HUD object. So another mod's element keeps its colour. Cannot tell a mod element that reuses a game sprite.
  `[Test] HudForeign=true` plants three fake images and logs `hud foreign test: ... kept its colour`.
  Read `hud tint left alone:` lines (distinct images) to see whether a game image lost its tint; the
  tinted counter is per scan and grows with match length, so never compare it across runs.
- On OrkTest only Ork-donor packs sit on the local player's slot (slot 1), so HUD code runs there only for dke, dae, tyr. That is the map's
  doing, not the sandbox's: the scenario dumps give slot 1 to SpaceMarine on nearly every two-player map (`HiveCity_HighStratum_mp_2p_01`,
  `Iceland_FrozenTombs_mp_2p_01`). For a SpaceMarine-donor HUD run `boxmatch.sh` with `SLOT=1` and that `scenario` in `EXTRA`
  (`~/.cache/dow4-build/legions/hud.sh`). Seen to work for all five Chaos packs. For an AdeptusMechanicus-donor HUD (Guard, Tau) put the pack on
  slot 1 of `HiveCity_Manufactorum_HiveCity_01_Skirmish_6P_01` in lobby mode WITHOUT `fast` (seen with `release_test.sh`, `LobbySlots=1:gua`);
  the AI has a barracks there about 20 s into play. Look at every pack as its PLAYER once: the AI matches
  never showed that each building was in the build menu twice (`Whitelists.BuildMenu` now hides the donor's) or that the unit bar kept
  its gold eagle (one LayeredStateImage on its own atlas, `HudBar.cs`).
- `boxmatch.sh` refuses to start while an online Steam is open on `ai` (another session may have opened it to
  install a game): wait for it to close, never close a Steam you did not start.
- Tyranids are a pack like the others (standalone plugin dropped at the user's word, code at dow4-tyranids tag
  `v0.2.0`): `pack/`, id `tyr`, Ork donor, Biomass as a `resource` block, in every default pack list.
  The list of behaviours only the old plugin had (effect tint, hero selection circle, two HUD rules) in its
  `notes/pack-port.md`. Seen as a pack: showcase with every roster model drawn, purple frames and
  the BIOMASS art in place; one AI match won with a normal base (3 kinds of production building,
  upgrade stages, 17 squads) and Biomass granted from kills by the shared resource mechanism.
  The port of the remaining standalone-only behaviours is the next engine batch.

## Pack files (`pack/`)

- `pack.json`: `id`, `name`, `value`, `donor`, `heroes` [{`id` `unit_<id>_x`, `donor` stock hero
  unit id, `name`, `blurb`, `card` = a model name}], optional `subfaction`, optional `hud`
  {`sprites` name parts, `from` hue band, `to` hue, `sat`, `val`}. `//` comments allowed.
- `units.json`: `units` (commanders and other explicit twins; an explicit entry overrides a
  `stats` rule for that donor) and `stats`: donor unit id prefix -> multipliers `squad`, `hp`,
  `speed`, `damage`, `cost`, `time` (longest prefix wins).
- `names.json`: `names` (exact key -> text), `prefixes` (id prefix -> display name, matched
  against `<id>_name` and ability keys `tooltip_<id>_title`), `words` (donor word -> pack word in
  borrowed texts, one pass, longest first; `tools/pack_words.py` fills it from
  `tools/donor_names.json`, which lacks AdMech names).
- `sources.json` (art tools only): `race`, optional `speech`, `teamcolour`, `models`: name ->
  {`source` model basename, `donor` [donor model stems], `building`, `args` (converter options),
  `mapping` (hand corrections merged into the draft)}. `mapping.json` and `art.tsv` are GENERATED
  from it by `tools/draft_art.py <survey dir> <repo> --force`: never hand-edit them.
- `voices.json`: `ids` (part of a twin unit id -> voice set folders), `default`, `buildings`,
  `advisor`.
- `pack.json` `resource` (optional; `plugin/Resource.cs`, audit in `docs/resources.md`): `name`,
  `blurb`, `donorIncome` (false = the donor broker's income is skipped for this pack's slots
  only), `income` {`kill`/`loss` per `model`/`vehicle`/`structure`/`manable`/`hero`, `time`
  {`perMinute`, `perStructure` by twin stem}, `damage` {`per1000`}, `capture`}. It lives in the
  donor's resource slot (a new resource type stalls the simulation), so what it pays for stays
  the donor's. Say these limits whenever a resource is discussed: on SpaceMarine and
  AdeptusMechanicus donors the resource is command points (no meter; the rule changes how fast
  stratagems come); the Noosphere is a building network, not a resource, and no income rule
  feeds or renames it; the Ork meter's word WAAAGH! is sprites, so a pack shows its own word only
  with PNGs named after those sprites. The numbers live in ONE place, each pack repo's own `pack/pack.json`
  (`tools/resource_tables.json` is gone). They were scaled from AI matches so a pack lands where
  its donor does at ten minutes: a stock Ork slot shows ~40 of 70, a stock SpaceMarine slot holds
  ~7.5 command points; retune from the `resource stock slot` census line and the pack's `meter`.
  Chaos Space Marines' values were unmeasured when committed. `tools/pack_snapshot.py <dest>
  <repos>` makes test copies (`--tables <json>` only for trying other numbers).
  `[Test] Resources=false` for the comparison run.
- `pack/hud/<sprite name>.png`: replacement HUD sprites (own frame art, meter word), read with or
  without a `hud` recolour block. `testrun.sh` installs `pack/` only, so a test snapshot copies
  the art into its `pack/hud/`; art derived from game sprites stays out of the public repos.
- Lobby `value` must be 8-30: the loader refuses lower ones.

## Own icons (upgrades, research, stratagems)

Plan, state per pack and style: `dow4-factions/docs/icons-plan.md`. The owner approved the style for ALL packs: do not ask again per pack.

- Table `pack/icons.json`, pictures `pack/icons/` (own drawings, so they may go into the repo, unlike cards and models). Check `git ls-files pack/icons`: most packs'
  `.gitignore` has `*.png`, so a commit "80 icons" held none of them until `!pack/icons/*.png` was added; the worktree would have taken them with it.
- `icon_check.py` alone believes the table. Run it again with `--census <run>/factions/imagekeys.tsv`: that names pictures the match still took from the donor.
  A building without a card gets its build-menu picture by `con_...` id (style `card` of `draw_icons.py`).
- `tools/icons/draw_icons.py <repo> [names] --out <scratch>` then `tools/icons/sheet.py`: judge the 56-pixel copy, not the large one. What
  failed there: many small parts, a subject as bright as its ground, glowing dots that read as eyes, stage marks and chevron shapes together.
- The research signs (`sign_*`) are general: a new pack needs a palette and the table, then sculpts for weapons, points, bonuses, stratagems.
- `tools/icon_check.py ... --census <run>/factions/imagekeys.tsv` compares the rules with what a match asked for. ALWAYS run it: the check alone
  called ten Ork buildings in the build menu "own". Look at the build menu too (`SelectShots=<builder>:closed`; an open wargear menu dims it).
- Ability signs `abi_*` (15, style `ability`) are general too: a pack needs its palette and table rows. Key abilities by id, the pack's own `abi_<pack>_*`
  included, and give the upgrade that brings one the same picture under its own id: two abilities can share one stock picture.
- To see every ability button: spawn one copy of a commander per ability of his equipment place (it holds one), buy by order, photograph the panels.
  Example to adapt: `dow4-factions/out/passes/tyr-abilities/panels-run.py` and `panels-page.py`.
- The unit panel draws five places; a sixth is missing or lies over a stance button. Check that before giving a unit with five an ability.
- A pack worktree has no `out/`: link the main checkout's `out` into it before a run, and check that the link exists. Without it the match runs without
  a complaint and shows the donor's units. Remove the link before removing the worktree.
- The stratagem bar holds three, chosen by the commander: `[Test] Stratagems=<donor ids>` shows the others.
- In `Hive.FixUp` a clone's `SimulationData` is still empty for fields that `Register()` fills from other assets: read them from the source (`it.Src`).

## Stock units of another faction

`plugin/Native.cs` (branch `guard` until merged; key table in the README, "Units of a faction that is not the donor") lets a pack use
units the game ships without a skirmish faction, with their own models, weapons, animations and voices. Example: `dow4-guard/pack/units.json`.

1. Dump the unit, model, weapon and projectile assets of BOTH factions with UnityPy (`index.jsonl` in `dow4-assets` names the bundles). Model
   ids in the data drop `md_`/`vehicle_` (`imp_guardsman_lasgun`).
   An upgrade that logs "no conditions" can still be unbuyable: with `AvailableIfAnyEffectCanExecute` the game also asks whether its effect can run.
   `ReplaceModelInUnit` with a filled `ReplaceableModelDatas` (Ork `shootaboy_bigshoota`, `choppaboy_burna`) wants a squad member with that model id,
   and pack squads have cloned ids. `plugin/Wargear.cs` puts the copies on those lists and makes the new member a copy with the pack's numbers (bought in
   matches on Ork and Space Marine rules); `pack_check.py` section 8 lists upgrades that still name a stock model. Compare the wargear "+" with the stock
   donor: yellow = open, grey = not. The new member looks like the rest of the squad until the pack maps a model of its own for it. Test:
   `tools/wargear_test.sh`, facts: `dow4-factions/docs/weapon-upgrades.md`.
   Abilities of borrowed units and upgrades: check two things in the data before calling one working. A buff with `ApplyToTags` (`Faction_ImperialGuard`
   on `buff_imp_commander_battlecry`) reaches no pack squad, because twins and `extra` units carry the DONOR's faction. `useUpgrades` changes an
   upgrade for every unit that shares it, so a `TriggerWeapon` ability can land on a vehicle without that weapon (Basilisk with the Rogal Dorn's shot).
   `drop: ["*"]` also removes a slot that `abilities.give` has just added: name the upgrades instead. (Read from code and data, not seen in a match.)
2. `use`: donor model id -> stock model with multipliers. Cover the leader and every weapon-upgrade model of the donor unit too, or an upgrade
   brings the donor's look back. `looks` = card, icon, voice name; `icons`/`useUpgrades` = upgrades; `drop` = upgrades that make no sense.
3. `extra` + `offers`: units beyond the donor's roster and the building that sells them. The skirmish AI plans in the donor's roster and never
   buys these: say so in the README and the report.
   A unit NO stock building sells: `references/unsold-units.md` first.
   Check the stock unit's pictures first: `CardIdentifier` and `CardSquareIdentifier` in its asset (UnityPy) against `m_PackedSpriteNamesToIndex`
   of the `UnitCards` atlas (bundle `1ec1cc23...`). Campaign units can have an empty key or one that names no sprite (`unit_imp_commander`), and
   the build menu and unit bar then draw a white box without any log line. Cure: `card` (a pack model's picture, which also replaces the moving
   portrait in the unit panel) or `cardFrom` (a stock unit's two cards; ships no game art and keeps the portrait; needs a plugin newer than
   0.4.5, so release the pack together with the plugin). `[Test] SelectShots=<id prefix>,...` selects the local player's first unit or building
   of each id and saves the screen (`debug/select_<id>.png`), which shows a build menu or a card in the unit bar.
4. `"game"` as the voice in `voices.json` keeps the unit's own lines.
5. Choose `damage` from damage per minute, not from the raw `Damage` field: add weapon, blast AND projectile impact, divide by cooldown + charge +
   shoot time, use the skirmish override where there is one. Campaign units have none of the skirmish tuning, and raw fields mislead badly
   (much of a cannon's damage sits in its projectile). Then read the `native md_...` lines in `factions.log`.
6. The pack's colour schemes do not reach stock models: they keep the colours they ship with. Tell the user before he picks a scheme.
7. They have no overlay, so the showcase never lists them. How to picture them: "Showcase run" below.

## Test runs

FASTEST FIRST: for anything read from logs use `tools/box_away.sh <pack id> <out dir>` (sandbox, no
window, speed 5, ~6 min a match, runs beside a 9900x queue); 9900x only when pictures matter. Rules, limits and
the Steam trap: `references/test-speed.md`. A launch that "never started" (no autoplay.log, exit 1 after 5 min)
is a Steam matter, not the mod: a Steam with a network open on `ai`, or Steam restarting.

`tools/testrun.sh <scenario id> <seconds> <out dir> key=value...` installs the DLL and packs,
runs AutoPlay, fetches `debug/` into `<out>/factions/`, removes only its own plugin.

- env `PACKS="<pack repo> ..."` (default every `../dow4-*/pack/pack.json`), `EXTRA` (AutoPlay
  fields, e.g. `{"mode": "lobby"}`), `WAIT`, `KEEP=1`, `OVERRIDE=1`.
- keys: `LobbySlots=1:eld,4:eld`, `Slots=3:eld` (a donor-faction slot plays the pack, no lobby),
  `HiveTrace=true`, `HiveSkip=<kinds>`, `DumpFaction=SpaceMarine` (writes `debug/dump_<faction>.txt`:
  read it for donor model ids and text keys before mapping a pack; only the SpaceMarine dump
  exists so far), `Census=true` (twin table `debug/twins_<id>.tsv`, text/image keys, HUD sprite
  names of the LOCAL slot's donor, object sizes).
- Test from a snapshot, not the live repo, whenever a build or a worker may touch the pack: copy
  `pack/` to a scratch dir and symlink `out` beside it (`scratch/packs-art/dow4-<race>`), or copy
  `pack/` alone for an art-free run (`scratch/packs-noart/`), and pass it in `PACKS`. The run
  rsyncs the pack at start, and a half-written model or a regenerated mapping without its rebuilt
  models makes the result meaningless.
- A unit's production by the pack AI shows in `Player.log` (`Trying to spawn Unit ... Identifier:`).
- The host is shared with the user's other sessions. Their runs show as `autorun.sh ... diag/runNN`
  (dow4-mods) or `testrun.sh` from `dow4-factions-engine`. `tools/testrun.sh` waits for the host
  itself (`WAIT` seconds) and exits 3 with `host busy again` when another launch won the gap: a
  queued run that ends with no `factions.log` and that line in `showcase.log` lost a race, it is
  not a game fault.
- Queue runs from a script file, never an inline guard: an inline `ps | grep "[s]howcase.sh"`
  matches the launching shell's own command line and always says busy (use `pgrep -f` in a file).
  The queue loop: wait until no `autorun.sh`/`testrun.sh` on `ai` and no `DawnOfWar4.exe` on
  9900x, sleep 25-45 s more, look again, launch with a short `WAIT`, retry on exit 3. That way
  the other session always goes first. Tell the user the host is contested and how much host
  time is needed instead of waiting silently. That loop is `scripts/showcase_queue.sh <prefix>
  <pack id>...` and `scripts/match_queue.sh <prefix> <pack id>...` in this skill (start with
  `background=true` + notify; `MAXWAIT` minutes per pack).
- AI-vs-AI matches that end: one team VeryHard, the other VeryEasy (lobby `difficulty` per slot,
  `untilFinished`). SpaceMarine-donor packs need VeryHard to build an army at all; Medium sits
  on two squads.
- Before reporting any run, prove it is THIS run: `autoplay.log` exists and `request.taken.json`
  carries the run's start time. `autorun.sh` copies `Player.log` from the host whether or not the
  game started, so a launch that never happened leaves the PREVIOUS match's log in the folder and
  a summary of it reads like a result (same line numbers and ids of another pack give it away).
  `matchrun.sh` now exits 4 and writes "the game never started" in that case; retry once.
- A launch Steam swallows: `console_log.txt` shows `ExecuteSteamURL: steam://rungameid/...` with
  no `GameAction ... LaunchApp` after it. Cause when it happened: another session had a normal
  Steam open on `ai`, so 9900x answered each launch with a "stream it from ai" prompt, and that
  session then restarted Steam on 9900x to clear it (the restart also installed a pending client
  update, which is all the Steam logs show). It is not a plugin fault; run again once no Steam
  with a network runs on `ai` (`ss -lnup | grep 27036` empty there).
- Before telling the user WHY a run failed, look at what else was using the machines: `ps` on
  `ai` and 9900x, and the user's other sessions (`session_search`; they also write into this
  skill's references). A cause read from one log is a guess and is reported as one: "Steam
  updated itself" was said with confidence and was wrong.
- Say a batch is "done" only after its output files are newer than its start: a job that waited on itself left
  five packs' cards untouched and was reported as finished.
- Say a run is "running" only after seeing it start (run log has its launch line, `status.json`
  has a phase). Starting a background command is not evidence.
- The match result is the `player_match_outcome` line with the LATEST `MissionGameTime`. The game
  also writes one at ~0.06 s that always says `loss`: reading the first one reported every won
  match as lost. A VeryHard team "losing" to VeryEasy is a reason to recheck the reading.
- Run logs live in git-ignored `out/runs/` of whichever checkout ran them. Before
  `git worktree remove --force` on a worker's worktree, move its `out/runs/<name>` into the main
  checkout: the remove deletes the only evidence of a run you have already reported.

## Judging a pack's AI

A pack is not playable against the computer until its AI builds a normal base. Check it with a full
match, not a showcase and not a unit count.

Rules learned while fixing it (details: `dow4-factions/docs/ai-ids.md`, "Batch 7"):

- Change a by-value argument in a Harmony prefix with `ref <type> __N` only. HarmonyX (the
  game's BepInEx) copies `object[] __args` back for by-ref parameters alone, so `__args[i] = x`
  on a by-value parameter changes nothing and no error says so.
- Do not hook a method whose `out`/`ref` parameter is a struct with a text field
  (`PurchaseOption<T>`, `CompositionItem`): the interop layer hands those out boxed. Read or
  write such structs in a list through the list's array memory with offsets from the dump.
- A ghost building that never gets built on a builder faction (AdeptusMechanicus, Necron) means
  the AI's build request was not confirmed: `ConstructionScheduler.HandleStructureSpawned`
  compares the request's construction option's structure id with the spawned structure's id.
  The census fields `build requests` and `build sites confirmed` show it.
- A slot stuck in its first phase with `production buildings N (0 upgraded)` or `noosphere 0`
  is an id mismatch between the phase data (donor ids) and the slot's options (pack ids), not a
  balance problem. Compare with the stock slot's census line of the same match first.
- Run `tools/match_summary.py` only from the repo that owns the run folder: it rewrites the
  run's `match.md`.

1. `tools/matchrun.sh <pack id> <out dir>` (or `scripts/match_queue.sh`): pack on slot 1 with two
   stock allies on VeryHard against VeryEasy, about 10-12 minutes, writes `<out dir>/match.md`.
2. Count what the pack's slot asked for, per id: `Trying to spawn Structure ... Identifier:` and
   `Trying to spawn Unit ...` in `Player.log` (the queue script prints both). A stock ally of the
   same donor in that match is the control: a VeryHard stock AI builds listening posts, upgrades
   them, several production buildings and research.
3. One building repeated (10 to 49 of `bdg_<id>_production1_s1`) with a handful of squads, and a
   VeryHard team losing to VeryEasy, means the AI cannot see what it owns:
   - The AI plans in donor ids and the plugin translates at the spawn and in the blackboard's
     question methods. But `Blackboard._ownedStructureIdentifiers` (0xA8), `_ownedUnitIdentifiers`
     (0x88) and the two `EntityConversion` lists are filled from the spawned entities, so on a pack
     slot they hold twin ids, and the buying agents do not ask the blackboard: they read those
     tables themselves with the donor id of the option they are weighing
     (`ProductionBuildingAgent.ComputeUtilityValue`: `GetValueOrDefault([blackboard+168], option id)`,
     then `TryFindConvertedEntity` for the upgraded tier). The answer is always 0.
   - Fix (`Units.cs` `Book*` postfixes): `AddToOwnedStructuresIdentifiers(string)`,
     `RemoveFromOwnedStructureIdentifiers`, `AddToOwnedUnitIdentifiers(string)`,
     `RemoveFromOwnedUnitIdentifiers`, `AddToConversions`, `RemoveFromConversions` file every twin
     entry of a pack slot under the donor id as well (the int overloads and the message handlers
     call the string ones, so those six are enough). Compiled when written; the building count of
     the next match is the proof. Both keys in one table is the least change; if an AI total ever
     reads double, move the books to donor ids only and drop the `OwnsUnit`/`OwnsStructure`
     argument translation (mind `OwnsUnit`'s active-production check, which compares with ids
     posted through translated calls).
   - The Tyranid plugin translates the same way: run the same count there.
4. How to find such a reader: in the agent's ISIL look for `CollectionExtensions.GetValueOrDefault`
   or enumerator calls whose first argument is loaded from a blackboard offset, and match the
   offset against `//Field offset` in the diffable-cs `Blackboard.cs`. A prefix on a blackboard
   METHOD cannot catch a field read.
5. A pack slot that never upgrades anything (no listening post stage 2/3, no power generator, no
   `production*_s2`, no unit upgrade) is NOT an AI fault: check the scenario's per-slot
   `UpgradesWhitelist` first. `UpgradeSystem..ctor` registers for a slot exactly the listed upgrades
   when the list is not empty (all shipped skirmish maps list 425 stock ids), and
   `RegisterUpgradeOptionsOnSlot` skips what is not registered, so copies (twins) have no upgrade
   options, for a human player too. The construction / research / production lists only set a
   status; a missing id is allowed (`Could not find Whitelist entry for con_...` is only a warning,
   twice per twin when a stock donor slot is in the match). Fix: add an entry per twin to the pack
   slot's lists in the `Game.SetupBattle` prefix (`__1` = ScenarioConfig; `Battle` keeps
   `scenarioConfig.BattleSlotsConfig` as it is). `plugin/Whitelists.cs` in both plugins. Proven in
   matches: pack slots then upgrade listening posts and build generators like the stock ally
   (Chaos 8 upgrade stages against the control's 2; before the fix every pack had 0).
6. Engine batch 6 tries to move a pack slot's AI to the pack's own ids
   instead of translating: copies of the donor's `GamePhaseSimulationData` swapped into each
   `GamePhase._config` (postfix on `Blackboard.SetupGamePhases`), registered copies of the army
   compositions, plot options rewritten after `PurchaseScheduler.SetupTemplate`, twin keys in the
   unit settings, the id constants answered (`NoosphereNetworkAgent.WantToBuild`, stratagem agent
   lists, fortification exclude list). Audit table, what the old hooks got wrong and the log lines
   that prove it: `dow4-factions/docs/ai-ids.md`. Switches: `AiPhases=false`, `Whitelists=false`.
   In every match so far it did NOT switch on: its read-back check fails (`the phase data could not
   be copied (... a CompositionItem put into a list reads back x0 priority 0)`) and the pack stays
   on the fallback (donor ids, books under both ids). That fallback plus the whitelist fix is what
   plays today: packs on all three donors and the Tyranids build a normal base and win;
   what still lags the control is production-building upgrades (0-1 against 3) and unit variety.
   When judging a match, grep that line first so a result is credited to the right mechanism.
7. Reading AI code: `tools/isil.py <Type> <method>` (calls named from a LibCpp2IL address list)
   and `tools/isil_calls.py <dir>` (per method the calls and id constants) in dow4-factions. Id
   compares are inlined string equality (`0x1804F6CA0`), so a prefix on a method rarely catches
   them; `grep` the ISIL for `"bdg_`/`"strat_` literals to list the constants compiled into the AI.
8. Never run `tools/matchrun.sh` or `testrun.sh` to "see the command" without `DRY=1`: without it
   they install the plugin on the game host and launch the game. Only `matchrun.sh` (and
   `pack_all.sh` / `pack_convert.sh`) read `DRY`: `showcase.sh` and `testrun.sh`
   ignore it and launch the game even with `DRY=1`. Tell workers "never
   run them at all", not "never without DRY=1". A later engine branch teaches `testrun.sh` and
   `showcase.sh` to stop on `DRY=1` and makes the default pack list skip worktrees: `grep -n DRY
   tools/testrun.sh` in the checkout you run from before relying on either.
9. The default `PACKS` (and `pack_all.sh`'s default repo list) is a glob over `../dow4-*/pack/`:
   a sibling WORKTREE with a `pack/` folder (`dow4-tyranids-pack`) is installed into every run
   that does not set `PACKS`, without its art, under its pack id. Pass `PACKS` explicitly while
   such a worktree exists. A pack only makes twins when a slot plays it, so an unused one adds
   just a lobby entry.
10. Pack `tyr` must never run beside an old `DoW4Tyranids` plugin: both make `_tyr_` ids. `testrun.sh` refuses to start
   when the host still has it. What a pack cannot ask for yet: dow4-tyranids `notes/pack-port.md`.

The match camera: `Follow=<pack id>` keeps the game camera on the pack's army so models get
drawn and screenshots show them. Early in a battle the simulation's positions throw (`SystemActors
are not ready yet`): ask again at the next look, never give up on the first refusal; and when
falling back to puppets in the scene, drop positions beyond a few thousand metres (pooled puppets
are parked at x = -100,000,000 and drag the camera off the map).

## Parity check (one pack against the others)

1. `/usr/bin/python3 scripts/pack_parity.py [race ...]` (this skill): commanders, models, clips, cards, schemes, voices, names, triangles side
   by side. Compare with packs on the SAME donor first; then read the tables behind each number that stands out.
2. From the tools checkout, for the pack and two siblings: `pack_check.py ../dow4-<race>` (with `SPEECH_ROOTS`), `aim_check.py ../dow4-<race>`,
   `die_check.py ../dow4-<race>`, `sync_check.py <race>` (a bare name). A sibling with the same warning shows whether it is a fault or normal.
3. Turrets: `aim_check.py` also catches a gun modelled facing backwards, which is easy to miss in still pictures. Settle it with a
   front/side/top render, then `"front": 180` in that `aim` entry, in `sources.json` as well as `mapping.json`, or the next redraft drops it.
   A whole model that walks tail first: pose its `.tyrm` and read where head and tail lie (`load`/`pose` in `tools/remake/tyrm.py`; import only
   the part above its last loop, which expects tank joints). Head at +Z = already right, so no `yaw`; compare with a model known to be right.
   Correct `yaw` in `mapping.json` AND `sources.json`, in every pack that borrowed the model. The census line `facing ... moves BACKWARDS`
   compares the holder, `yaw` included, with the travel direction and never looks at the mesh: `yaw` 180 always reads about -1 and 0 about +1,
   so it neither finds a backwards source nor proves a fix. Showcase photos follow the holder too and look right on a wrongly turned model.
   Proof = the unit seen moving.
4. Texts: compare `names.json` `prefixes` with a sibling's after replacing the pack id by a placeholder: keys only the sibling has, and names
   still identical to the pack it was copied from.
5. In-game half from existing logs, no new run: `decided` matches in `out/runs/*/match.md` (squads and kinds against same-donor packs with the
   same enemy level), `STRIKE` lines with and without `SyncParent` (paired kills), `voices <id>: lines played`.
   0 voice lines in one run is not a fault yet: see which units were on the field (some are mute on purpose) and read the pack's other runs.
6. Only what no log answers gets a run, usually a commander's fall (`references/unit-film.md`, the tiny `hp` rule).
7. Usual gaps of a new pack: leaders and weapon variants sharing the trooper's model, few voice sets, research and hero upgrade names, listening
   post stages. Report them as gaps with the others' range; a fault found in ANOTHER released pack is reported, not changed on the side.

## Donor words left in a pack's texts

- `/usr/bin/python3 tools/text_check.py [<texts.tsv>] <pack repo>... --list` (dow4-factions; finds the newest dump beside the checkout by itself) lists every name and description that is still the donor's,
  without the game; its prediction matched all 279 logged texts it was compared with. `texts.tsv` = every English text of the game,
  `dow4-mods/dumps/build-<n>/texts.tsv`, made by `dow4-mods/tools/textdump.sh` (~2 min in the sandbox; again after a game patch). Use it instead of Census
  runs: an AI match asks for few tooltips, so commander abilities and upgrades never show there.
- Order for a pack: `prefixes` and `weapons` in names.json, then `tools/pack_words.py` (pairs from `tools/donor_names.json`, all three donors), then `text_check.py --list`
  until it is empty, then `--all` once and READ the swapped names: a swap can be right word by word and still be nonsense. Leave the donor's resource out of
  `words`: the name in pack.json stands in for it by itself.
- Names for many packs at once: group the `--list` output by TEXT, not by key and pack. Hundreds of leftovers shrink to about fifty texts, because sister
  packs share a donor and one name sits on several keys. Then, in this order:
  1. A tooltip (`tooltip_abi_<donor>_X_title`) takes the name the pack already gave its upgrade (`upg_<id>_X` in `prefixes`). This settles more than half;
     the ids differ in places (`global_offense` = `strategist`, `solo_sniper` = `bettersniper`), so map them by hand.
  2. Neutral names ("Lightning Deployment") stay and go on the pack's `keep` list; so do texts no commander of the pack can reach.
  3. Only the rest gets a new name. Read the effect in `texts.tsv` (`..._content`, `..._description`) first and name what it DOES, in the pack's voice.
  4. Weapon names follow the model that is drawn: check it before the name goes in.
  Lobby blurbs lose the donor note ("(Chaplain rules)"). The owner wants all names of a batch in one document for approval, old name, effect and new name
  side by side (`dow4-factions/docs/donor-names.md` is the pattern), not pack by pack.
- `tools/package_pack.py` runs this check first and packs nothing while it finds something: a new unit, research or upgrade name is part of the change.
  A donor name that suits the pack goes on `keep` in names.json, never into a loosened check.
- Keys without a faction in them slip through both the plugin's swap and the check (Mechanicus `noosphere` network tooltips, `condition_override_spm_...`).
  Only a tooltip run on that donor's rules shows them: do one per donor, read every line of the log, then teach `Names.FactionText` and the check together.
- A script that rewrites names.json keeps the file's own indentation (the packs differ), else the diff hides the change and collides with other sessions.
- Check pushed tables from detached worktrees of each pack's `origin/main`, not from the main checkouts: those hold other sessions' edits.
- `Names.cs` and `text_check.py` hold the same swap rules: change both, then compare with a Census run (`--census <run>/factions/lockeys.tsv`, 0 may differ).
- Texts that state the donor's income rule are wrong for a pack with `donorIncome: false`: write own ones.
- A Mechanicus pack on the LOCAL slot needs `HiveCity_Manufactorum_Custom_AdmTest_6P` (OrkTest with slot 1 = Mechanicus; local in `dow4-mods/packs`).
  Test squads must be spawned beside slot 1's own base, whose place differs per map: put into an enemy base they end the match in two minutes.
- Tooltips in the game without a mouse: `[Test] PlayerOrders` verbs `select`, `selectfoe`, `tips <name>` log and photograph every tooltip on the screen
  (`plugin/TipTour.cs`; SPEED=2, FOLLOW=0). It found a bare text key that the text dump could not show. Its log has a line per PLACE: subtract the
  `nothing shown` ones (or count `tip_*.png`) before calling a number "tooltips", and look per tour name that build menu, research and equipment opened.
- Ork meter word and emblems are pictures: `tools/make_hud.py` (`"word"`, 7 letters, in pack.json `hud`) writes `out/hud/<id>/`; the test scripts install it.
  The letter overlay is a see-through face with a dark side: drawn opaque it hides the fill. Look at the meter half full, not only empty.
- The local player sits in slot 1: to see a Space Marine pack's HUD or result screen use a map whose slot 1 is Space Marine
  (`SLOT=1 EXTRA='{"scenario":"HiveCity_HighStratum_mp_2p_01","difficulty":{"1":4,"2":0}}'`), not OrkTest.
- Findings and order of work: `dow4-factions/docs/donor-text-plan.md`.

## Commanders and sister packs (the Chaos legions)

- A won match does not prove the commander works: count `Trying to spawn Unit` lines with the chosen hero's id in `Player.log`.
  `scripts/leader_match.sh <id>:<repo>...` does it (`OVR=1` puts the pack's `out/override` models in too, through a copy made of links).
- "Can never be made" is read from the census lines `ai slot N (<id>): hero ...`: they name every condition of the build option and
  which one FAILS. A condition that still names a donor id = the id rewrite did not reach that object.
- The id rewrite (`Graph.cs`) sees only classes whose assembly .NET has loaded; anything else is walked as its base class and its own
  fields are passed over without an error. `Graph.LoadData` loads `Dow4.Data.*`. Suspect this first for any id left unrenamed.
- `unit_spm_primarch_lion` is a campaign unit no building makes: `Hive.OfferHeroes` copies another commander's build option.
- `"primarch": true` on a hero in `pack.json` (the five Chaos packs): off the lobby's list, buyable on a person's slot beside the commander, never
  for the two easy computer levels. How to see a computer player buy him, the `needs` condition: `references/balance-arena.md` "Primarchs".
- Limit of one for a unit that is no listed hero: `units.json` `"limit": 1` (the game's condition `IsLimitedUnitSpawnable`, counts production too). `IsHeroUnspawned`
  always fails for such a unit. `population` and `upkeep` are keys there too; stock commanders carry no population entry, the plugin adds one.
  Read them back in a battle with the PlayerOrders verb `unit <id>`; worked example `tools/avatar_test.sh` (test copy of a pack by `tools/avatar_pack.py`).
- Every donor vehicle (Squighog, Outriders and commanders that are vehicles in the data included) keeps its entity 2-16 s after death for its own wreck.
  So a dying body must start at `VehicleVisualPuppet.StartDestruction`, not when the entity goes; `Overlay.cs` does that and hides the donor's wreck, which
  stays an obstacle. Off camera the donor's wreck still shows. A model that ends upright has such a `die` clip: look at the clip before the plugin.
  Test: `tools/death_test.sh`, then `tools/death_sheet.py`; table per vehicle and open points: `dow4-factions/docs/vehicle-deaths.md`.
- Is a person playing the slot? Ask `BattleSetup.OperatorsConfig` (`HumanOperatorConfig`), not `Slot.AIType`: that says `Skirmish` for the player too.
- A building's build menu is filled on selection, purchase and finished production, not when a hero falls. Before a picture select something
  else, then the building; a simulation condition that says "can be bought" does not prove the button is there.
- A slot can only buy heroes that stand in `BattleSetup.Slot.ChosenHeroIdentifiers` (a list, limit one of each): any other hero has a build
  option whose `IsHeroUnspawned` always fails. The lobby writes one name; adding a second in the `SetupBattle` prefix fields both. A fallen
  hero counts as unspawned: buying him again revives him, same unit id. Run: `tools/two_heroes.sh`, results in `docs/avatars-plan.md`.
- A mapping key that is a twin's whole name (`csm_abaddon`) wins over the donor key: use it when two looks share a donor.
- Sister pack from an existing one: full tables of its own, buildings with `tools/remake_colours.py <from> <to>`; a borrowed model
  of another race names its `"race"` in `sources.json`. Look at every roster picture after recolouring: a source team colour with
  black as main colour (Emperor's Children) gives a black army, and `shoulder_undivided_03_d2` ignores team colours (`_01_d2` takes them).
- An ability whose id names a campaign mission (`_c04m14_`) can sit on a skirmish unit: the Lion's `boost_allies` buffs the whole army of his
  slot, without range or end. `Hive.DropCampaign` takes such abilities off every twin. After giving a pack a new donor unit read its
  abilities in a `DumpFaction` dump, and rerun the match: a win with a hidden buff proves nothing about balance.
- `remake_colours.py` must read the colour map, never the preview picture: a preview as source gives washed-out, glowing buildings. Judge
  recolours in a base picture from the game, not only on the roster board.
- See every leader walk, fight AND fall before calling him done: `references/unit-film.md`. A won match shows none of that.
- See every leader's card in the unit bar too, on the player's own slot: `~/.cache/dow4-build/legions/leadhud.sh` (`SLOT=1`, `Census=true`, the leader
  spawned at slot 1) and look for `card shown (tall) <id>_card_tall/<model>`; 0 such lines means another picture is shown. The card must come from
  `pack.json` `heroes`: taken from the donor's name, a leader sharing a donor stem with another model (Abaddon, `primarch`) gets the wrong one, in
  battle only, while the lobby looks right. `legions/herocards.py` lists such mismatches for all packs without the game.
- Two pictures per unit: `CardSquareIdentifier` (square) and `CardIdentifier` (unit bar, slot 122 x 224, top tenth under the health bar).
  `TallCard.cs` makes the tall one from `cards/cut/<model>.png` on a ground in the pack's HUD hue (`wash.to`, else `to`); without a cut-out the square
  one is shown. Judge crops first with `legions/tallprev.py`, the same maths outside the game.
- A dark part on a dark army (black helmet in a black collar) looks missing: brighten a close crop, and compare a pack with the same recipe in
  another colour, before calling a model broken.
- A fallen commander is a new entity and object (`DownedHero`), which lies there until revived: `Overlay.GoDown` plays his `die` clip once
  and holds it, `TyrModel.RestOnFloor` lifts or lowers the body to the floor (demons fall through it in their source clips). Without a `die`
  clip he stands in idle. Run `tools/die_check.py <pack repo>...` after every new commander: `NONE` needs a clip; `UNDER`/`STANDS` need a
  look at the last pose, since the plugin cures the height but not a body that sinks upright.
- A missing clip can come from a sibling model with the same bone names: `"args": "--borrow <sibling model>=<clip>"` in `sources.json`
  (keys are absolute bone transforms matched by name, so differing rest poses do not matter).
- After giving a commander numbers in `units.json` read his health in the battle, not only the `stats ... hp a->b` line: the Terminator Captain
  (`unit_spm_termcptuniq_default`) spawns with the donor's vehicle and full health although his copy was scaled.
- A flat one-colour silhouette where scenery hides a unit is the game's own outline, not a missing texture.
- Space Marine 2 bosses: glow meshes (`stuff_magic`, `stuff_stave`) turn into black slabs, so `"hide"` them; a weapon that is part of the body
  model gets no `weapons` entry, or the export stops with StopIteration; a low `"tris"` picks a coarse level that breaks thin parts such as
  staffs, so raise it (85000 for one commander) and render the GLB before queuing a game run.
- Paired kills of a new pack: `tools/sync_check.py <folder name>`, then `tools/sync_fight.sh`; for deaths a copy of the pack with infantry at
  0.2 hp. No `close combat` in the log = the armies never met, run it again. New skeleton families go in `SyncMoves.cs` and `sync_check.py`.
- Do not rebuild a pack's art while a queued run still has to copy it.
- Card for ONE new model: `pack_cards.sh <repo> <model>` renders one portrait but writes every card again. Run it on a scratch folder that links the
  repo's `pack`, `out/glb` and `out/surface` (own `out/portraits`, `out/cards`), look, then copy that model's portrait, card and `cut/` picture over.
- One match for a merged pack: computer player on slot 1, one of each unit (`SpawnUnits`), the commanders' equipment by order, foes at 80 s,
  `AbilityLog=true`; the `ability uses: slot 1` lines show in 4 minutes whether every ability still works. Example: `out/passes/dke/merged.sh`.

## Squad size, walls and garrisons

- A larger `squad` needs more places behind low walls and in garrisons (`UnitData.CoverConfigurations`, a list per kind of wall: 7 for a squad of 5,
  12 for 10, 25 in garrisons). `plugin/Cover.cs` swaps in the game's longer list. Too few places = models left outside and a wall that is never
  free again; once the squad is dead `Player.log` gets `We have a unit that does not exist anymore!` every tick. No such line proves nothing while the
  squad lives: use `[Test] CoverWatch=true` ("held by a squad that is gone", "more models than places") and `already full` in `Player.log`.
- `tools/cover_test.sh match|stock|staged`, facts: `dow4-factions/docs/garrisons.md`. The Labyrinth of Steel and OrkTest have 14 low walls and no garrison;
  High Stratum has both (`Covers`, `Garrisons` in the battlefield dump).
- `SpawnUnits` spawned 21 of a squad of 29; larger squads cannot be staged that way.
- PlayerOrders `fell <unit id>` kills ALL units of that id one after the other when it is no hero; the slot's starting squad is `#1` of its id.

## Showcase run

    PACKS=<repo> PICTURE="1920x1080 high" SPEED=1 FOLLOW=0 SECS=240 SHOT=0 tools/boxmatch.sh <id> <out dir> Showcase=<id> SpawnSlot=<pack's slot>

- `SpawnSlot` is the slot `boxmatch.sh` gives the donor (Ork 1, AdeptusMechanicus 2, SpaceMarine 3). All photos are taken within about 200 s of
  play; a longer `SECS` only holds the shared sandbox.
- It covers one unit per PACK model on the donor's roster. `extra` units, delivery buildings and stock units of another faction are left out:
  picture those in a run of their own with `SpawnUnits`.
- `ShowcaseNoAI` works only with `Showcase` set. With `SpawnUnits` alone the slot's AI walks the units off before any camera arrives and the
  shots show empty ground; `GroupShot` and `UnitFilm` switch that AI off as well. `GroupShot` finds and frames pack models only.
- Queue the showcase, the close-ups and the matches in one script as soon as the art is built, and cancel own waiting runs that predate it.

## Showcase with no photos

Read `Player.log` before blaming the camera: find the first `-- Battle Disposed --` and read the
`<Error>` lines just above it. After a disposal nothing of any slot is in the scene, and the log
says `3s after the spawn 0 of N structures have an entity` and `NOTHING of slot 1`.

- With a `SimulationException`: a structure spawned finished that has no finished phase (an
  AdeptusMechanicus construction site that drops a unit). The showcase leaves those out.
- Without one: a view-side exception. Seen: weapon copies made for a `damage`/`ap` stat kept
  `WeaponSharedData.SharedAimBoneWeaponSharedData` pointing at the DONOR's sibling weapon (the
  AdMech Skorpius' cannon and artillery mode aim through each other). The game looks the sibling
  up by id among the weapons of the same entity, logs `failed to find its SharedAimBoneWeapon`,
  the weapon view throws `Index was out of range` in `SimulationBasedVisualWeaponAimModule.Init`,
  and the match ends a second after that unit spawns. It would do the same in a normal match the
  moment anyone builds the unit. `Units.CloneWeapons` re-points each copy at its sibling's copy
  and sets `SharedAimBoneWeaponIdentifier` (confirmed: the unit then spawns, the match goes on and
  the run returns its photos).
- Rule for any copied asset family: grep its diffable-cs class for fields of its own type and
  `*Identifier` strings that name a sibling, and remap each. Short AI runs never build the rare
  units that carry such links; only a showcase, which spawns every unit, finds them.

## Coordinating workers

The user wants subagents per faction and one engine worker, with the coordinator owning `9900x`.

1. Give every worker the plan file, this skill's path, its repo, its stage and a hard rule list:
   work only in its own repo (engine worker: only the worktree), no game, no ssh to `9900x`, no
   conversion/render/audio decode of source art, commit locally with explicit paths, never push,
   no releases. Workers inherit the coordinator's model unless `delegation.model` is set.
2. Faction workers run in parallel (tables need no game) and BEFORE that race's first art build: a
   race converted from the drafted table needed a full rebuild (unmatched keys, wrong sizes,
   props in the scale box), while a race converted after its worker set explicit part lists came
   out with one loadout per model on the first pass. Do not start a faction's worker while
   that pack's art build is running: the build reads `art.tsv` line by line and `mapping.json` at
   the end.
3. The engine worker edits `~/workspace/dow4-factions-engine` (branch `engine`), never the main
   checkout: builds and runs use the main checkout's scripts and DLL, and bash dies on a script
   edited mid-run. The user's art builds run from a third, frozen worktree
   `~/workspace/dow4-factions-build` for the same reason. A running worker takes added tasks
   through `delegate_task` `steer`: send it new findings as they appear instead of waiting for its
   report and starting another batch.
4. A worker's report is a claim. Before pushing its commit check: every `pack/*.json` parses (strip `//` comment
   lines first: `pack.json` may carry them and a strict `json.load` then reports a false failure),
   `git ls-files` holds no art, no home paths in tracked files, `DRY=1 tools/pack_convert.sh
   <repo>` reports every job ready. Then push and collect its tool/plugin requests for the next
   engine batch.
5. Merge `engine` to main, rebuild, syntax-check the scripts, and only then start runs that need
   it. Fast-forward the worktree to main before the next engine batch.
6. Game runs: one at a time, merged across factions (six packs per lobby run), started with
   `background=true` + notify; put a `tail --pid=<build pid> -f /dev/null; <summary>` watcher on
   the user's build the same way instead of polling.
7. Workers commit to `main` in small steps (`git pull --rebase`, self-test, push), each with its own set of files; no branch per
   worker (the user's rule, see SKILL.md). Two workers that need the same file run one after the other. Fan
   out in waves: eight workers at once, with another session also working, used up the account's
   rate limit and killed a worker mid-task.
8. A worker that dies (rate limit, stop) leaves commits plus a dirty tree in its worktree. Read
   `git log main..<branch>`, the pending diff (its `docs/requests.md` rows say what it found) and
   the tail of its transcript; run the self-test and build; commit and merge it yourself rather
   than dispatching the task again.
9. A worker's branch that finishes while a queue of runs is using the main checkout: merge
   main INTO the worker's worktree, resolve, build and self-test there, and merge it to main
   (then rebuild) only when the queue has ended. The check costs no host time, and the runs
   in the queue stay on one DLL and one set of scripts, so their results compare.
10. When a new mechanism lands while confirmation runs are still queued, fold its first test into
   those runs (snapshot packs with the feature on) and keep its off-switch for one comparison
   run if a match breaks, rather than running every race twice.
11. Another session's unmerged commits sit on branch `engine` with the test they want in
   `docs/requests.md`. Merge them before editing the same file on main (a fix on main to code
   that branch rewrote conflicts), and say in the report that unproven work rode along.

Worker requests that recur and are worth checking before a new race: mesh or clip names with
spaces cannot go in `args` (split on whitespace); a 'no clips' export; `_shadow` mesh copies on
base-game buildings; `tls_` (Last Stand) ids and `_wreck` puppets in key matching; voice sets
that live under another race's speech folder.

## Art build and review loop

1. Tables ready and dry-checked, then the user (or you, once he says so: `background=true` + notify) runs
   `export SPEECH_ROOTS=$HOME/soulstorm-speech; tools/vgmstream_setup.sh; tools/pack_all.sh <repo>` (steps `models`,
   `sheet`, `audio`, `cards`; logs in `<repo>/out/build-<step>.log`). Without `SPEECH_ROOTS` most voice sets can be "not found" and the step
   still says ok: read `dry-audio.log` first. The decoder lies in scratch, which is pruned, so the setup step belongs in every command.
   36 models took under 20 minutes in all with `9900x` helping. The tools take `/usr/bin/python3` first (numpy, Pillow). A second pass over a built race only converts stale models.
2. Read `build-models.log` (`ok <model> <bones> <tris> <clips>`, then `built N, missing GLB,
   failed`), each `out/glb/<model>.log`, and look at `out/cards/*.png` and the sheets: success
   lines say nothing about missing parts, doubled wargear or black materials. Checks that caught
   real faults on the first builds:
   - clip count inside each `.tyrm` against the mapping: the model builder matched clip names
     case-sensitively and dropped the rest while logging the count it was asked for;
   - visible against total triangles in the per-model conversion report: it shows whether a
     part list took effect or the automatic look (everything at once) was exported;
   - black parts. Causes measured on the built GLBs: faces whose UVs lie outside the texture's
     0..1 square (tiled or offset coordinates; the bake never wrote them), a hidden mesh that the
     last animation fades baked over a shown one, one faceless mesh failing the whole bake, a
     material with no source picture. (Missing heads or a gap at the neck: `tools/head_check.py <out dir> [repo]`, then LOOK at its pages, no
     number shows a floating helmet; before calling a head missing look from the front and at the whole figure, a hood, a hunched pose or the crop hides it.)
     `tools/glb_black.py <repo>` lists affected models by shown
     surface (the converter's own warning used to count image pixels and missed most), and
     `tools/pack_rebake.sh <repo>...` reconverts only those. The new bake has run on a made-up
     Blender scene only until a real re-bake is reviewed. Dark is not always a bake fault: a weak
     team-colour mask under a dark pack colour gives near-black bodies (per-model `teamcolour`);
   - the bind-pose box used for scaling: with a banner pole or a dropped prop in it the model is
     drawn at half or double size.
   Contact sheets are ~1800 px wide and 10,000+ px tall and the image tool loads one file at
   most three times: review from the three-row pages (`out/sheet-units-01.png`, ...) or
   `out/portraits/<model>.png`, never the tall sheet.
3. Fix through `sources.json` only, redraft, dry-check, and hand the user the rebuild command (or run it, if he had you start the build) for
   the changed models (`tools/pack_convert.sh <repo> <model> ...`; it is incremental, `ADOPT=1`
   once for GLBs built before stamps existed).
4. Game check with `tools/showcase.sh <pack id> <out dir>` from a snapshot; then heights/`fit`,
   facing, lift and clip choices from the photos. Before showing the user anything, look at the
   photos yourself (sharp, subject filling the frame) and check `factions.log` for models that
   were never drawn: a run that photographs most of a roster still is not a presentable
   screenshot set. `scripts/photo_pages.py <run dir>...` makes labelled 4x3 pages, so a pack is
   3-4 images instead of 40. After EVERY plugin merge compare each pack's `photographed N of M`
   and `never drawn [...]` with the previous batch (the queue script prints them): a merge that
   changed key lookup dropped every squad-leader model in six packs, and only that comparison
   showed it.

## Raising model quality

When the user asks which faction needs art work, or wants new sculpts, go in this order:

1. Measure, do not guess: `tris_visible`, `materials_baked` sizes and `clips_exported` in each
   `out/glb/<model>.json`, `tools/glb_black.py <repo>`, then a montage of `out/portraits/*.png` for the eye.
   Yardstick: DoW4's own infantry is ~15,000-17,000 triangles with normal and mask maps (Space Marine
   median 23,000). Packs, unit median: Tau 2,500, Dark Eldar 2,800, Daemons 3,200, Chaos 3,200, Eldar
   3,250, Inquisition 3,350, Sisters 4,300; mostly 512 px colour maps. Weakest single models are
   Daemons: Lost Soul (356 triangles, 128 px), Screamer, Plaguebearer and the Horrors (~1,000-1,200;
   Horrors 256 px).
2. Look for a mod that already covers the faction, then for better art in games the user owns (Battlesector:
   `references/battlesector.md`, with the units it already replaces), and only then propose sculpting: a sculpt
   proposed first was rejected as duplicate work.
3. Normal and mask maps work: `glb2tyrm.py` takes them from the GLB's normal,
   metallic-roughness and occlusion textures. `HDRP/Lit` in the game lacks those shader variants for units (maps are
   ignored without any error, `_Metallic` 1 then draws a near-black unit), so `TyrModel.UseUnitShader` clones the
   donor's own `DoW/Models` material (`_BaseColorMap`, `_NormalMap`, `_MaskMap`). Normal maps go in as (1, y, y, x);
   plain RGB loses an axis. A map that seems to work proves nothing: test with an exaggerated one (big bumps, full
   metal) on one model beside a colour-only copy, in the game.
   Converted UA models get theirs from `tools/pack_surface.py <repo>` (last step of `pack_convert.sh`; README "Surface
   maps"): one layout per model, normals from hard edges and painted relief, metal/shine/glow from the source's `.rsh`
   channels (1 specular, 3 self-illumination; the colour-only bake drops them), traced occlusion, holes. Whole pack
   3-5 min on `ai`; the agent may run it (the user said "you run it all" for this work). Raise `SURFACE_VERSION` when
   its result changes, and judge a change with an old/new showcase pair in the SAME sandbox settings (photos from
   9900x are lit differently). Facts it rests on:
   - `DoW/Models` mask map: R metal, G occlusion, B GLOW (tinted by the base colour), A smoothness. `_ALPHATEST_ON`
     cuts holes from the base colour's alpha (variant is in the build). Buildings can use a unit material taken from
     memory (`Mat.AnyUnitMaterial`).
   - The game's own unit colours: 5/50/95 % brightness about 50/80/140 of 255; smoothness middle 0.35; painted units
     6 % metal, Necrons 60-90 %. Above ~180 burns out, below ~40 is a hole.
   - Most UA glow maps are not glow: grey all over, made to keep armour bright. Only sparse maps or strongly coloured
     spots count, else white armour shines like a lamp.
   - Skin and brown brick look like gold to a hue test: ask for saturation over 0.5.
   - Blender's `uv.pack_islands`: CONVEX/CONCAVE take minutes on 400+ islands, AABB a second for ~20 % less room.
   - `dow4-tyranids` is covered too: run `pack_surface.py` on it, then its own `tools/make_models.py`, which prefers
     `out/surface`. Its plugin holds a COPY of `TyrModel.cs` and `glb2tyrm.py`: carry changes over by hand.
   - Render unit pictures again after a surface change (`tools/pack_cards.sh`) and check their brightness: a renderer
     that takes the last picture in the GLB instead of the colour map draws black cards.
   - A flat bright sheet or missing part in a photo: compare the GLB before and after (`out/glb` against `out/surface`:
     boxes, largest triangles) and the same ground in another pack's run before blaming the bake; check too that the
     suspect mesh is in the shipped `<model>.glb` and not only in `<model>_allparts.glb`.
   - Guns that aim: the main gun's target leads (`Combat.cs` `Steady`). A tank's small guns change target up to 15 times
     a second; following them left the turret half way. The first Ranged weapon in the list is the main gun.
   - Remaking a building's SHAPE does show at the game camera. Kit, limits measured from the stock buildings (no LODs
     there either), worker briefs, review list and traps: `references/building-remakes.md`.
   - Upscaling the old colour pictures (`tools/upscale.py`, Real-ESRGAN, now only with `UPSCALE=1`) was built
     for all eight packs and compared in the game: no visible gain at the game camera or in close-ups, also at
     3440x1440 high, for about 60 % more texture data. The 1024 atlas already holds more points than the screen shows;
     what looks dated is the shape (facets, flat roofs). Do not propose it again; put the work into geometry.
   - Compare a texture change with `basepics.sh` runs of old and new at the same settings: `factions/photo_*` have the
     same camera per model, `shots/base_*` the game camera. Keep the old `out/surface` WITH its `.stamp` files and
     `out/models` first: `pack_models.py` silently builds the plain model when a stamp is missing, and a copy whose
     `out/glb` is a symlink overwrites the real pack's `.tyrm.stamp` records.
   - Long builds on `ai`: `systemd-run --user` with `taskset -c 0-3,5-15,17-23` (core 4 is faulty and resets the box;
     a chat session's background job dies with it). After a reset look for empty files in `out/`.
4. Reuse a rig instead of making one. Marine-shaped units: weight new armour to a DoW4 donor skeleton
   (`dow4-assets/out/glb/spacemarines/spm_asintercessor_chainswd.glb`: 117 joints, 440 clips). Other bodies:
   fit the new mesh to the pack model's own skeleton and clips, which exist already; only a body with
   neither needs a new rig.
5. One test unit, beside the current model and then in the game, before any batch.

Tool: when he says "blender mcp", scripted headless Blender on `ai` (the monster-forge build kits) is the
default, and say so; the MCP server needs an open Blender window, so it pays only when he wants to watch and
adjust live on `9900x`.

## Facts about the source data

- Khorne / World Eaters material in UA (no pack of its own; `dow4-chaos` uses the first three, in Black
  Legion colours): `khorne_bezerker` (sic), `berzerker_champion`, `chaos_lord_khorne`,
  `khorne_terminator_codex`, `bezerker_terminator`, `brass_scorpion`; from Daemons `demon_primarch_angron`
  (16,400 triangles, 29 clips), `daemon_prince_khorne`, `daemon_juggernaut`, `daemon_bloodthirster`,
  `daemon_flesh_hound`; colours `chaos_marine_race/world_eaters.teamcolour`. No Eightbound or Jakhals.
  `dow4-chaos` already has the `worldeaters` colour scheme (`[Colours] csm = worldeaters`); its pads keep the
  eight-pointed star. Speech: `chaos_marines/berzerker` (57 lines, base Soulstorm, not used by the Chaos pack's
  Berzerkers), `chaos_marines/lord_khorne` (92, UA), `daemons/angron` (40) and `daemons/Primarch_Angron` (36).
  Angron's clips are named `id`, `id2`, `walk*`, `mel1`, `mel2`, `die`: name matching reports none, so map by hand.
  Donor for a melee army: the Ork AI buys mostly choppa squads and works on Medium, the SpaceMarine one stalls there
  and brings five shooting infantry kinds; only SpaceMarine has a `primarch` unit.

- A table drafted from names is wrong in predictable ways: fly clips as idle, grenade clips as
  fire, per-part idle clips on vehicles, a draft naming clips the lender does not have (nested
  borrowing). Check every mapped clip against the model's or lender's probe.
- Squad leaders are separate donor models (`*sgt`, `*alpha`); weapon upgrades are separate donor
  models too (`intercessor_pyreblaster`, `skivanguard_plasmacaliv`): one source model with
  different loadouts serves them.
- Tau has two commanders: the third AdMech commander is not in the skirmish roster.
  `adm_servoskull_base` is the infoslave skull's puppet, not a unit.
- Source models that fail to load (use a sibling): sisters `sentinel`, `lightning_strike`; tau
  `riptide`, `malo_gunship`; inquisition `grey_knight_psyker`, `shrine_to_the_emperor`; daemons
  `sacrifice_slab`, `maledictum`; chaos `chaos_lord_tgd`.
- UA-added races keep team colour files in their own module folder (`inquisition_daemonhunt_race`,
  `deamons_race` (sic)), not with the base game's.
- Roster hit points and costs give relative stats only; keep multipliers within 0.5-2.0 and raise
  damage where squad size falls so squad output stays level. Splash has no falloff (every model in
  the blast takes full damage), so more models at lower HP is weaker against blast weapons than the
  totals suggest; armour is additive (0-10), not a multiplier. Math: `dow4-factions/docs/game-mechanics.md`.

## State of evidence

- Proven in game: all seven packs load and play AI matches from the lobby (six in one match);
  stats on all three donors; word swaps; HUD recolour on the Ork donor; a pack's own models
  load and replace the donor's (Eldar: ranger, platform, HQ, aspect portal) with no load failure.
- Art is built for all seven packs (about 260 models, voices decoded for every race), then
  re-baked for black parts: 30 of 36 flagged models came out fixed; the rest are small parts
  (a banner, a back icon, a hammer, gate pieces). Converter fixes confirmed by real builds: clip
  names matched without case, the borrowed-camera crash, speech files without a FileBurnInfo
  chunk, `show`/`hide`/`clips` arrays, the bake of faces outside the 0..1 square.
- Showcase, all seven packs: every spawned unit and building gets its model's picture, no load
  failure, no early end. Seen working there: squad-leader and upgrade entries, spawn spots inside
  slot 1's yard, `ShowcaseNoAI`, the hero-with-escort fix and `"none"` for the escort, the
  Noosphere effect removed, no photo from inside a neighbour's box (two units spawned against the
  yard wall still show the map edge), projectile damage scaling in the `stats` lines.
- Full match: every pack's match runs to its result without a crash and is won; voices play (47
  lines over five sets in one match; shouts with no line are mostly clips still decoding or
  events a set lacks); every pack text key asked was answered; the SpaceMarine HUD takes a
  pack's hue. With the ledger and whitelist fixes the AI of Eldar, Inquisition, Chaos, Daemons
  and the Tyranids builds a normal base (upgrades, three production buildings, research, squad
  counts in the control's range). The Follow camera works since the axis fix (lands within ~25 m
  of its aim; screenshots show the pack's army and HUD).
- The AdeptusMechanicus-donor pack (Tau) plays since the slot-lookup and build-confirm fixes
  (one fast match: Late Game phase, network level 9, 45 structures, three kinds of production
  building, 12 squads of 6 kinds; `build sites confirmed 20 ..., 6 not` and the six are
  unexplained). Production-building upgrades by pack AIs work only in part (Chaos 1 of 3
  upgraded against the stock AI's 3 of 3).
- Everything together (AI fixes and resources in one build), one fast sandbox match per pack: all
  seven packs and the Tyranid pack won with no plugin fault; unit variety on the Ork-donor packs
  rose from 4 kinds to 6-7. Two of those matches stalled on the first try and ran clean on the
  rerun (`references/test-speed.md`).
- Resource per pack, seen in matches on all three donors: Ork (Dark Eldar, Daemons, Tyranid pack),
  SpaceMarine (Sisters, Eldar, Inquisition) and AdeptusMechanicus (Tau, from time and buildings)
  grant by their tables with the donor's income skipped and no plugin fault. Reading the numbers: a command point grant is
  multiplied by the skirmish bonus (meter = grants x 1.6, measured), and the Ork meter rises
  about twice as fast as the grants (cause not found; the data-driven grants such as banners
  are not cut). Retune tables from the meter, not from the grant totals.
- Model overrides proven in the game (11 Battlesector Tyranids in the sandbox showcase; `boxmatch.sh` runs a showcase
  when given `Showcase=<id>` with `FOLLOW=0 SPEED=1`; it does not install `out/override`, so put the files in a
  snapshot's `out/models/override/`). Sandbox photos are good enough to judge materials.
- Not yet proven: HUD recolour on the
  AdMech donor, unit card pictures in the HUD (the summary's picture check reported nothing),
  stratagem and ability names on screen, objective texts (an Eldar match still said "Build a
  Thunderhawk Relay"), unit `cost`/`time` on build options, animations judged in motion.
- `tools/ua_convert.py` options `--show`, `--hide`, `--clips` and the clipless-building export:
  went through a 36-model build (Dark Eldar) with no failure and clean contact sheets.
  `--allparts 0` is in the tables and still unexercised.

## The donor's look comes back

Symptom: a building shows the donor's graphics after the camera was away, then turns into the pack model by itself. Read from the game's code
and from a player's log:

- `StructureVisualInstance.Hide` switches the building's root object off (a power node: its children one by one), `Show` switches the same
  object on. Neither goes through `ModelInstance.OnRetrieveInstance` / `RefreshID`. An overlay that is dropped when its donor is inactive gives
  the donor its meshes back, and only the scene scan (every 3 s) notices the return. A click that "cures" it is most likely just the scan's turn.
- Same gap: an object handed out while switched off (a building finished or upgraded out of view), and a pooled object that gets a new entity
  while an old overlay still holds its key.
- Sign in `factions.log`: `scan finds N` in the `status:` line climbs through the match (7 to 87 in ten minutes). The hooks should find nearly all.
- Rule for the overlay: switched off, same parent transform, same `EntityId`, entity still alive = keep it, donor stays hidden. Another parent
  (`ModelInstance.Disable` reparents into the pool), another entity or a dead one = let go. Never judge by `activeInHierarchy` alone.
- Code: `Overlay.IsParked`, `Wait`/`TickWaiting`; `[Test] KeepParked=false` brings the old behaviour back, `[Test] DonorWatch=true` logs each time
  a donor is drawn where a pack model belongs, with its length (`donor watch:` lines). Written and compiled in the worktree
  `dow4-factions-culled`; look for it on main and for the runs `out/runs/culled-old` and `culled-new` before calling it proven or released.
- Comparison run: `SPEED=1 SECS=270 tools/boxmatch.sh <id> <out> KeepParked=<bool> DonorWatch=true FollowEvery=4` (the Follow camera leaves the
  base and returns). A clean result counts only when `came back into view` is well above 0.

## Effects, escorts, key lookup

- Buildings and vehicles that leave the camera's view are NOT pooled: `StructureVisualInstance.Hide()`/`Show()` (and
  `VehicleVisualPuppet`'s) switch the same root object off and on, and neither `OnRetrieveInstance` nor `RefreshID` fires on the
  return. Treat "inactive" as gone only when the parent changed (`ModelInstance.Disable` reparents to the pool), the EntityId
  changed or the entity is dead (`Overlay.IsParked`); else the donor shows until the 3 s scan. An object can also be handed out
  while switched off (finished out of view): keep it waiting, do not drop it. Infantry is pooled. `[Test] DonorWatch=true` logs
  every time a donor is drawn, `KeepParked=false` is the old way (owner confirmed the fix by playing; the watch was never run).
- Before copying a plugin DLL to 9900x compare the installed DLL's hash with every `dow4-factions*/build` DLL: other sessions install there too,
  and a build without their uncommitted change silently undoes it. No match: copy it here, decompile it and the nearest build with `ilspycmd`
  and diff (the informational version names its base commit). Build on that commit plus that session's `git diff`, and diff again: only your
  lines may differ. The install command itself must stop when the hash is no longer the one you compared (another session can install within
  minutes), check that no game runs, and back up each replaced file. Compare the pack tables there with the repo's HEAD the same way.
  When the installed DLL is a plain release (its decompiled source equals a clean build of the commit it names), put your patch on THAT commit in a
  fresh detached worktree and install that build: your topic worktree may be older than the release he plays, and main may hold untested features.
  Leave a worktree alone while queued runs still have to copy its build. `ilspycmd` lies in `~/.cache/dow4-dump/ilspy/` (`DOTNET_ROLL_FORWARD=Major`).
  When the "game runs" check stops the install, list the matching processes first: a pattern can match the install command itself.
- "Animations look jerky": measure the pose rate before touching clips. The game camera stands 105-155 m from the units, so any distance step on the
  pose update hits nearly everything in view (up to 0.4.6 82-100 % of models were posed every 3rd frame). Since 0.4.7 (`Overlay.Smooth`): every frame,
  curves between the 30 fps keys, live blends (`Leave`). The log line `poses smooth: ...` gives models on screen, share skipped, camera distance;
  `[Test] Smooth=false` is the old way. Costs ~0.4 ms a frame for 55 models on the owner's machine. Clip loops are closed (one exception: Trygon walk).
- Checking over ssh for a running game: the pattern matches the ssh command itself; send the script on stdin (`bash -s < file`).
- Key lookup order for a clone's puppet: the DONOR model's keys decide. The clone's own name
  (`md_<pack>_<unit stem>...`, a squad leader is `..._1`) is looked at first only to say `"none"`,
  and otherwise last. Unit-stem keys (`<pack>_<stem>*`, which `draft_art.py` writes for every model)
  match a leader's clone name, so trying them first hands every leader the trooper's model before
  its own donor key (`spm_intercessorsgt*`) is read. Hand-written puppet keys go in `sources.json`
  top-level `"units": {"<key>": "<model>" | "none"}` (mapping.json is generated).
- A status effect can be ONE shared VFX graph under the effect pool that is handed every model's
  target-bone position (`VisualEffectPooledVFX` texture / single-instance binding), so hiding the donor
  never hides it. The AdMech Noosphere buff is one (`StatusEffectType.NoosphereBuff` 16, cyan glyph column
  at `spline03_JNT`; on infantry the entry is misnamed `StatusEffect_Anihilith_Corrupted`: match by
  status, not name). Take such entries off `_effectConfigs`: pack.json `hideEffects` / `keepEffects`,
  per-donor defaults in `DonorEffects.cs`. To name an effect from pictures, compare models whose effect
  lists differ (a model with three entries, a model without the status).
- The blue dome around AdMech shield buildings is the game's own `ShieldedAreaData.VisualEffect`
  (`ShieldingSystemService`), not a pack mesh: run `whm_info.py` and read the GLB's mesh list before
  blaming a model.
- An escort stands inside a wide commander model: see "Members of a squad stand inside each other" below. A hook that changes the simulation gets a
  recording and its replay (`tools/determinism.sh` step H; `GRANT="20 grant 3000 2000"` pays for what the test has to buy). Mapping value `"none"` hides a puppet; escort clone puppets are `md_<unit stem>_escort`.
- A photo camera test that skips boxes containing the camera ("a shell") puts the camera inside
  neighbouring buildings: count it as the worst fault instead.
- In a lobby start on OrkTest slot 1 has a skirmish AI and takes a difficulty (run43), so
  `tools/matchrun.sh <pack> <out>` puts the pack on slot 1 (VeryHard team against VeryEasy, `untilFinished`).
  AutoPlay logs no `finished:` line there: read `screen: InGame -> IngameSequence at N s of play` and
  `phase Quitting: the match is over`.
- Simulation positions without puppets: `EntityService.GetBattleSlotEntities(slot, type)` plus
  `es.SpatialService.TryGetFloorPosition(id, out Vector3)` (compiles against the interop set).
- SM and AdMech HUD frames are grey (stone with pale gold trim / steel): a hue band shifts little, hence
  `hud.wash`. Tint shifts hit EVERY image under the HUD root, so keep bands off hue 182 (HP bar) and 356
  (warnings).

## Bought weapons as models of their own: keys and hand-held banners

- Key such a model by `spm_<stem>*`, `mod_spm_<stem>*` and `<pack>_wg_<stem>*`, never by `<pack>_<stem>*`: in the twins' tables a plain squad's
  model can carry an upgrade's name (`md_<pack>_intercessor_auxgrenade` is the plain bolt rifle).
- New box, same size: height = today's height x (new built height / today's built height), both from `pack_models.height_of(<glb>)`.
- A Dawn of War 1 banner is often held level in the hand and lifted only by clips the pack does not use. Turn its meshes upright in the GLB
  and hang them on the spine: `dow4-factions/out/passes/inq/models/banner_up.py`, after the conversion, then `pack_convert.sh` again.

## A bought weapon in hand without a new conversion

`out/glb/<model>_allparts.glb` holds every weapon of the source model, painted and animated. Cut the wanted meshes out of it
(`dow4-factions/out/passes/sob/models/from_allparts.py <allparts> <out.glb> <meshes>`), then `pack_surface.py`, `pack_models.py`, `pack_paint.py`, `pack_cards.sh`
on a copy of the pack: no `.whm`, no team colours needed for the conversion (`pack_paint.py` still wants the `.teamcolour`, `TC_ROOT=`).
- Print-kit figures have no `_allparts.glb` and the kits may be on no machine you can reach: `dow4-custodes/art/swap_arm.py <body.glb> <arm.glb> <out.glb> --paint ...` puts
  the arm and weapon of one finished figure on another (same rig: whole arm, re-bound; other rig: `--weapon-only --scale`). Look at idle, run, melee and fire after it.
- `pack_paint.py` writes `pack/schemes.json` anew from the source's colour folder and drops schemes that came from elsewhere (Thousand Sons in the Chaos pack): leave that
  file out of the patch.
- Bringing approved models in with one match: computer player on slot 1, weapons bought by order, `members` pictures before and in the fight. Example:
  `dow4-factions/out/passes/csm/last.sh`. "NO PACK MODEL" for a member far from the camera only means that it is not drawn; `models <id>: drawn` settles it.
- A trial pack whose `out/` holds links to the real files: never run `pack_cards.sh` or `pack_paint.py` on it, they write through the links into the real pack.
- Compare the built box height with the base's: a raised sword counts, so another weapon changes the figure's size. New `height` = old height x new box / old box.
- `pack_check.py` may call the key of such a figure dead (`spm_intercessorsgt_hmrplasma*`): its list lacks figures only an upgrade brings in. Look in the
  upgrade's data before removing the key.

## A part the game camera does not show

- `tools/turn_shots.sh <pack copy> <unit id> <out> SlotSchemes=1:<scheme>` (Ork-donor packs) photographs a unit from the game camera: running and standing to
  four sides, then firing at enemies on the camera's side. Only the firing shots show faces: a squad that has arrived mostly turns its back.
  Run it for the old and the new model with the same orders and put the crops side by side; `MODEL=<model>` adds close pictures for a README.
- Dark part under a dark hood: `"surface": {"lighten": "<joint pattern>:<times>:<plus of 255>"}` in `sources.json`, or `"lighten"` in `battlesector.json` /
  `dow2.json` for stand-ins. Then `pack_surface.py`, `pack_models.py`, `pack_paint.py`, cards. Stand-ins with pale skin burn out near 1.9; 1.5 was enough.
- `pack_paint.py` on `dow4-tyranids`: models made by that repo's own `tools/convert_all.sh` need `pack/art.tsv` moved aside first, else the colour shares
  come from a conversion with another picture layout and are wrong in every scheme but the first, without an error. After any repaint compare the
  share picture with the old one outside the part you changed. The right way takes about 5 min for one model.

## Plugin and tool features

- Members of a squad stand inside each other: measure first (player order `track <unit> <seconds>` logs metres from the vehicle to each model, once a
  second), separately for appearing, resting and walking. `SpawnUtil` places models in a ring without a look at the vehicle's size; on the first steps
  they spread by themselves. So widen the ring (units.json `spacing`, `plugin/Escort.cs`).
  At rest the game packs a squad's infantry around its middle (`RunAndGunSystem.ConsolidateGroup`) and leaves a vehicle in the squad out of it, so a big
  commander ends up with models inside him once he JOINS a squad: test joined, by his own ability, not only alone (`WHAT=joins`, then
  `tools/escort_rests.py <log>`; `StockEscort=true` is the old way). A case that failed once is run again in the same setup before the report, and named in it. Raising `BodyToSpacing` widens the squad circle too: the
  escort trails 5-9 m behind and narrow places are given up. Test with `tools/escort_test.sh` (`WHAT=gaps|stops|joins|dies`), always against a copy of the
  pack without the key. In scripted orders `unit-id` means the FIRST such squad on the map: write `#2` for the one you spawned.
- The Marshal's (Tau Commander's) weapon upgrades replace the whole vehicle, so numbers on the pack's vehicle copy are gone at once.
- "The factions are missing from the dropdown": scroll it first. The game's list was four rows tall; since 0.4.5 `FactionList.Shown` (postfix
  on `SingleSelectDropdown.Show`) makes it up to 10.5. `[Test] FactionLists=true` opens every row's list and saves `debug/list_N.png`; run it in
  the sandbox with AutoPlay `"start": false` and without `fast` (fast makes no rows). Object names can hold a slash (`Faction/HeroSelection` is
  ONE object), so recognise UI by its content, not by a path read from a dump.
- Compare the DLL's sha256 before saying which build he plays on `9900x` (installing there: "Effects, escorts, key lookup"). When he says he
  tests it himself, install only, launch nothing there. Before taking a session of his as the test, read in that `factions.log` which packs
  were played (`slot N plays ...`): he may have run the new build with factions the fix does not touch. Then name the faction and the click.

Status per request, with cause and commit: `dow4-factions/docs/requests.md`. Usage: its README.

- Plugin: `Showcase=<pack id>` + `tools/showcase.sh <pack id> <out dir>` (commanders, one unit per
  pack model incl. leaders and upgrade weapons, every building, at slot 1's base on OrkTest, one
  photo each; `showcase ...` lines in `factions.log` say what was spawned, drawn, photographed and
  why not); `packs/<id>/models/override/` + `cards/override/` (`tools/pack_override.py`);
  `HideDonorEffects` plus pack.json `hideEffects`/`keepEffects`; model size = the donor's measured
  height x mapping `fit` unless `height` is given; donor faction icon when `cards/faction.png` is
  absent; mapping value `"none"`; `Follow=<pack id>`; pack.json `hud` with `wash`/`minSat`.
- Tables: `sources.json` model entries take `show`/`hide`/`vis`/`clips` JSON arrays (whole names,
  spaces and commas fine; `draft_art.py` writes `pack/art/<model>.json` and passes `--job`), `keys`
  (raw mapping keys for that model), `teamcolour` (per model), top-level `cards` and `units`; clips
  are derived from the mapping when not listed, `"clips": []` = no animation.
- Converter: `pack_convert.sh` is incremental (`.job` stamps carrying `CONVERTER_VERSION`; `ADOPT=1`
  once for GLBs made before stamps, `FORCE=1`); `ua_convert.py` leaves out `<mesh>_shadow` copies
  and prints `UA_CONVERT_WARN` lines (bad names, empty selections, the export-everything fallback,
  black bakes); `DRY=1 pack_all.sh` logs to `out/dry-<step>.log`, never over a running build's log.
- Checks without Blender or the game: `tools/whm_info.py <whm>` (meshes, bounds, cameras,
  per-animation visibility), `tools/pack_check.py <repo>` (tables against
  `out/runs/*/factions/dump_<Donor>.txt` and `twins_<id>.tsv`; set `SPEECH_ROOTS` for the voice
  check), `tools/glb_black.py`, `tools/selftest.py`.
- blender_dow makes the `<mesh>_shadow` objects from each mesh's shadow volume (they are not meshes
  of the `.whm`), while some real parts are named `non_shadow` / `generator_no_shadow`. Building
  overlays only ever get idle: attack states come from a unit's `VisualPuppetController`.
  `mod_<word>_*` UnitData are one-model test squads and never get `stats`.

## How the user wants results kept

- One authoritative value in one place, merged: he asked for "one good authoritative value thats good and
  balanced, not a bunch of branches". Tuned numbers go into the pack's own `pack/pack.json` and are pushed:
  no parallel table file, no values that exist only in test copies, no finished work left parked on a branch.
  Calibrate from match logs against the stock donor, say which values are measured and which are not.
- "Are the factions all in / finalized?" is answered from git, per repo, never from memory or `docs/status.md`:
  1. `git fetch`, then for the nine repos: `git rev-list --left-right --count main...origin/main`, `git status --short`, `git worktree list`,
     and per branch `git rev-list --count origin/main..<branch>` (a worktree's branch is where finished work gets parked).
  2. Built art against tables: every `mapping.json` model has its `.tyrm`, and none is older than its accepted remake.
  3. Merge the open branches together in a side worktree first (`git merge-tree --write-tree main <branch>` shows conflicts without
     touching anything), build, `tools/selftest.py`, then one `boxmatch.sh` per donor (Ork, AdeptusMechanicus, SpaceMarine).
  4. Fast-forward main, push, compare the sha with `git ls-remote`, and run step 1 AGAIN: another session can commit to a branch or
     drop new files in the pack repos while the tests run. Leave its uncommitted files alone and say what is still open there.
  "Did we update each faction? Should we?" has four layers, answered apart: the pack repos, the shared plugin (one change
  serves all packs), the public release, and the full zips in `dist/local`. Compare each with main (`git describe --tags`,
  `gh release list`, zip dates), then recommend an order; a release waits for his word.
  Say apart what "in main" does not cover: release zips older than main, code that does nothing until its art exists, known faults,
  nobody having played by hand. If he says push before the matches are done, push and say they are still running.
- Status on request goes in ONE paste (paste skill): status, repo links, in-game screenshots (pictures
  committed under `img/<topic>/` of the scratchpad repo and linked by their Pages URL), open items. No host
  names or addresses in it.

## Other modders' shared rules

There is a shared rule set between DoW4 modders, and a pull request of ours in it. Its link is not to be
published: everything about it is in `references/shared-mod-rules.md`, which the notes sync keeps private.

## DoW4 ModKit 0.5.0 (Nexus 12)

Not the runtime for this work: its faction ops are locked to two older game builds, models ride
stock avatars and clips (no own skeleton or clips), and added factions are values 6-9 only with
no faction resource. Use it as a hook map and pack-format reference. Full comparison and the
in-game check: `~/workspace/dow4-factions/docs/modkit.md`.

## README pictures and releases

Pictures:

1. `scripts/basepics.sh <id>:<repo>...` (~4.5 min a pack) places a pack's whole base and army around slot 1, puts Orks
   next to them at 75 s, and saves sharp `base_NN.png` views to `out/runs/bs4-<id>`; views 02/05/09 suit the base
   picture, 19-21 the fight. Its close-ups are clearer than a plain showcase's, so run it first.
2. `scripts/photo_pages.py <run>` and look; what is still behind scenery goes to `scripts/retakes.sh "<repo> <id>
   <model,...>"`, which reuses spots that had a clear view in run `sf4-<id>` (`model=unit_id` when it knows no id; `FROM=`/`TO=` name other
   run prefixes). A retake also photographs neighbours, often blocked: take ONLY the models it was made for and keep the tour's picture
   for the rest. "Newest run wins" put walls into READMEs that had been clean.
   Pictures for a README come from runs without local stand-ins: `grep -c '(override)' factions.log` must be 0.
3. Write the picks into each `docs/shots.json` (a third field per model names another run; `base`/`match` take a shot
   name and `crop`; `"staged": true` when Orks were spawned beside the pack, so the caption does not call it a match),
   run `tools/readme_shots.py`, then LOOK at every generated picture (one contact sheet of `docs/units/*.jpg` per pack): a photo that is all
   wall counts as taken. Read the captions too: a weapon variant's model (`intercessor_pyreblaster`) belongs to another unit (`infernus`), so a
   label looked up by model stem names the wrong squad.
   The Tyranid README has its own gallery (`tools/docs_tables.py`).
- `PICTURE=` runs switch off edge scrolling: the idle pointer otherwise scrolls the camera into the fog.

Any release with changed unit numbers: the simulator run and the table rows come first (`references/balance-arena.md` "When a faction changes").

First release of a new pack, before the steps below:

- `pack_all.sh` does not make the colour files: run `tools/pack_paint.py <repo>` as well (~10 min for 36 models), else every scheme is a name that
  changes nothing. `paint 0` in the parity table shows it.
- `names.json` `words` needs every donor unit and building name (compare with a pack of the same donor; Guard has the Mechanicus list), or hints
  and tooltips say "War Cohort Altar". Look at the objectives corner of a lobby match as the player's slot.
- A photo counted by the showcase may be all wall: look at each one before writing "seen in the game".
- Order of checks: weapon data and simulator first, then one match, one showcase, the zip test. AI matches end before late units appear; do not
  repeat them for balance (the owner asked what they were for).

- Scan the repo AND its history (`git log -p --all`) for host names, home paths, share paths, secrets and art files. Build scripts take the build
  machine and the kit folder from the environment (`KITHOST`, `KIT_ARCHIVES`), never as a default in the code.
- Ship the plugin DLL that is already public: `git fetch --tags`, look at the newest `dow4-factions` release (another session may be publishing
  one right now), merge that tag, and when `git diff --quiet <tag> -- plugin` holds run `package_pack.py --dll <the released build> ../dow4-<race>`.
  Every faction zip brings the shared plugin, so a different DLL would replace the one the player's other factions run on.
- Run the parity check, fix what it finds, then test the final zip; any table change after the test means packing and testing again.
- `gh repo create narfman0/dow4-<race> --public --source . --remote origin --push`, then fetch one picture by its raw URL.
- Do not push `dow4-factions` main along with it when it holds other sessions' commits: name the missing README and credits entry instead.
- Notes name the known gaps, the sculpt licences and the kits without one, with an offer to credit or remove.

Release on GitHub, in this order (README text rides in the zips, so commit it first; the Nexus set has zips without the plugin,
`references/nexus.md`):

1. Build once, then `tools/package_pack.py --all` (never builds): one zip per faction WITH the plugin, models, cards,
   voices and HUD pictures. The user decided this ("Include everything"), told that 37 of 176 units and about half the voices
   come straight from Relic's Soulstorm files. `CREDITS.md` and the notes name the sources. Still never packed: `override`
   stand-ins from Space Marine 2, Battlesector and Dawn of War III; check `out/models` for them first. STL sculpts only where the
   user said so (the four Tyranid units; `references/stl-models.md`). `--tables` makes zips without art, for tests.
   Published (user's decision): the faction zips, each in its own repo, and `DoW4Factions-<version>.zip`, the plugin alone with links
   to them, in `dow4-factions`. The `-all.zip` is for the tests only and never uploaded: GitHub takes less than 2 GiB a file.
   Publish scripts to copy: `~/.cache/dow4-build/release040.py` for all packs (`dow4-factions` last), `release_cus.py` for a single pack
   (`notes` prints, `go` checks clean and pushed, uploads, downloads again and compares).
   Another session may still be changing a pack's art: check `find out -newermt` and its commits before the final build.
   Tyranid notes must say:
   delete the old `plugins/DoW4Tyranids/` first, the two clash. Bump the version (csproj and `Plugin.cs`) before building, else new zips
   look like the old release.
2. Test the zips with `tools/release_test.sh <run> <zip> '<AutoPlay json>' key=value...`: a lobby start on a stock map
   with a pack actually picked (`LobbySlots=1:csm,4:csm`) and `Follow=<id>`, else the pictures show empty ground. It counts only with
   `phase Running`, a non-empty `dll.sha256` and `debug/<plugin>.log` showing the slots switched.
   `release_test.sh` takes one zip: to test several, or one pack without art beside others with it, merge them into one file
   and fail on any path whose content differs between them.
3. After any repackaging compare the zip file by file with the tested one: only README text may differ.
4. Notes say what the zip holds (art and voices included, with credits), what is new, what was
   tested and what was not. Read each claim against the logs: the AI phase-data copy still falls back, so do not write
   that the AI plans in the pack's own ids. Search the READMEs for known problems the release fixes.
5. Push main, `gh release create vX.Y.Z <zip> --prerelease --target <head>` in every repo, download each asset again
   and `cmp` it, then update `docs/status.md`.
   When the push is refused, read what came in: README or docs only = rebase, pack again (the README rides in the zips), tests still count;
   anything under `plugin/` = build and test again.
   Changing the notes of an existing release: read the current body from GitHub and edit that. Other sessions add paragraphs and assets, and
   notes written from an own file wipe them.

Asked "time for a patch release?": `git fetch` in every repo, list the commits since each repo's newest GitHub release (`gh release list`; local tags
can be missing), and answer yes or no first, then what would ship, which zips, and which open tasks do not block it. Everything on `main` rides along,
other sessions' features too: read what each does by default and put a risky default to him as the ONE question, with a recommendation.

Patch release (only the plugin, or the plugin and some packs, changed): release just those zips, not all of them again.

- When the owner has played the change himself, that IS the test (his rule): run no match and no zip test, release at once. Be sure he played it: his
  `factions.log` shows the build and the feature running, or he says so. Only cheap checks remain: the release DLL decompiled equals the build he
  played apart from the version, the zip's file list equals the last release's, the download is identical. The notes say what he played.
- Commit the version BEFORE the build that is packed: the DLL carries its commit, and every zip must hold the same DLL.
- When another session's change to the same files was merged after a feature's test, repeat that test on the release build.
- Correct README lines the release makes untrue ("single-player only") in the released packs before packing.
- The shared `dow4-mods` checkout can lag behind its `main` or hold someone's edits: use a detached worktree of `origin/main`, link `ref` into it and
  build `AutoPlay CustomMaps` there, since `boxrun.sh` installs AutoPlay from its own checkout.
- Plugin and several packs: `~/.cache/dow4-build/pack046.py` packs them and compares each with its last release (ran, right). `test046.sh` (pretended
  online lobby, then a six-pack match from the zips over links to the other packs) and `release046.py` (`notes`/`go`) belong to it: look in
  `test046.log` and `gh release list` whether they went through before copying them.

1. Raise the version, build, one full AI match of the changed pack and one of another; push the code when both pass.
2. `~/.cache/dow4-build/pack041.py` (plugin alone) or `pack042.py` (plugin and one pack) makes the zips, compares the pack with its last release (only
   the intended files may differ) and builds a test zip: the last `-all` zip with the new files over it. Keep that `-all` zip for this.
   Plugin alone, newest and simplest: `pack045.py`, `zip045.sh` (unpacks the zip over all 15 packs linked from the repos, no `-all` zip needed; a
   six-pack match takes 11 min) and `release045.py`; build in a detached worktree of the version commit. `git fetch --tags` fails on an old local
   `v0.4.0` tag, so never chain the publish step behind it with `&&`; push "published" to `status.md` only after `gh release list` shows it.
3. `release_test.sh` with the test zip and six packs in the lobby; choose packs whose HUD or cards have not been looked at yet.
4. Publish with a copy of `release041.py` (plugin alone; `release042.py` extends it to a pack). Notes say to unpack the plugin zip LAST, since every
   faction zip brings its own older plugin; put a "Newer:" line on top of the notes of the release it replaces.
5. Copy the DLL to `9900x` when no game runs there; otherwise tell him it is still the old one.
