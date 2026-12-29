<!-- Copy of ~/workspace/dow4-tyranids/notes/pack-port.md. Edit the source, then run tools/sync.py. -->

# The Tyranids as a pack of dow4-factions

> **The standalone Tyranid plugin was dropped on 2026-12-27.** This note was written before: `plugin/`, `data/` and the test and
> packaging scripts it names are in the history (last release: tag `v0.2.0`). The Tyranids now exist only as the pack in `pack/` for
> [dow4-factions](https://github.com/narfman0/dow4-factions), whose tools build and test them.

Owner's decision (2026-12-25): the Tyranids become a faction pack of the shared plugin
[dow4-factions](https://github.com/narfman0/dow4-factions), keeping this repository, its art, README and
screenshots, so that they and the seven other packs are at the same level and can share a match. The standalone
plugin (`plugin/`, `data/`, the 0.1.0 download) stays as it is until he says otherwise. Plan:
dow4-factions `docs/parity-plan.md`, sections 1 and 3.

**State: tables written and checked without the game. Nothing of the pack has run in the game.** Branch `pack`.

## 1. The pack files and what each one reproduces

| file | from | what it holds |
|---|---|---|
| `pack/pack.json` | `plugin/Pack.cs`, `Lobby.cs` (`Heroes`), `Hud.cs` (`Purple`), `Tint.cs` (`WaaaghTypes`), `Biomass.cs` | id `tyr`, donor Ork, lobby value **15** (see 5.1), four commanders with name, blurb and card, the `hud` recolour (hue 10-70 to 285, saturation x0.85, value x0.8: the numbers of `Hud.Purple`), `hideEffects` (the three Waaagh statuses), `resource` = Biomass |
| `pack/units.json` | `data/units.json` | the 14 units with ids of their own, every multiplier as it was (`squad`, `hp`, `speed`, `damage`, `cost`, `time`, `card`), `buildings` 0.85 / 0.9 / 0.8. New: section 2 |
| `pack/names.json` | `data/names.json`, `plugin/Names.cs` (`Words`, `FactionText`) | all 98 entries of the standalone table (92 Ork keys, 6 Tyranid keys), the 25 word swaps in the same order, plus `prefixes` and a few exact keys (section 2) |
| `pack/sources.json` | `data/mapping.json`, `tools/convert_all.sh` | the 32 built models: source model, donor stems, extra keys, the loadout (`vis`) each was converted with, and the standalone mapping entry as `mapping` corrections; `cards` = the 24 card words plus the four stratagem icons of `Cards.ModelFor` |
| `pack/mapping.json` | GENERATED from `sources.json` | `tools/pack_draft.py` (wrapper around dow4-factions `tools/draft_art.py`) writes it and compares it with `data/mapping.json`: 0 differences in height, yaw, lift, moveSpeed and the five clip lists of all 32 models, in the 36 puppet keys and the 24 card words. Pack-only: 40 secondary keys `mod_ork_<stem>*` / `tyr_<stem>*` that `draft_art.py` writes for every donor stem (donor keys are tried first, so they change nothing) and the 4 stratagem icon words |
| `pack/voices.json` | `plugin/Voices.cs` (`VoiceOfModel`, `HiveMind`, `AnyBuildingEvent`, `ModelKey`) | voice sets per unit, `advisor` = the Hive Tyrant sets, `buildings` with the 8 events, `default` = Termagant |
| `pack/art.tsv`, `pack/art/` | generated, git-ignored (they hold local paths) | conversion jobs for a future rebuild through the shared art tools; never run |

Not moved because the pack format has no place for it: section 5.

`"hero": true` of `data/units.json` is dropped: neither plugin reads it (commanders are `pack.json` `heroes`).

### Voices: by unit id instead of by model

The standalone plugin picks a voice by the model a unit is drawn as; a pack picks it by a part of the unit id
(longest part first). The rules give every roster unit the same sets in the same order: donor stems
(`_shootaboy`, `_bbosssquig`, ...) for the twins that keep the donor's name and the 14 own ids (`_termagant`,
`_swarmlord`, ...). Differences: a unit id that fits no rule gets the Termagant sets (standalone: Carnifex sets
when the id contains `vehicle`; no roster unit is in that case); the unused entries `uberfex` and `hierophant` are
left out. `zoanthrope` is named first as in `Voices.cs` although the built `out/audio/index.json` only has
`zoanthrope_2` (a set that is not there is skipped).

## 2. Numbers and texts that are new, not moved

Remove these and the tables are the standalone plugin's, number for number.

- `units.json` `stats`: the 14 units' multipliers for every other state of the same donor unit
  (`unit_ork_shootaboy_mixed-a`, `_nob`, `_shoota_big_shoota`, a commander's weapon upgrades ...). Those are unit
  ids of their own in the game; the standalone plugin gives numbers to the `_default` id only, so a brood that
  takes its upgrade falls back to Ork numbers. Same numbers, wider reach.
- `"tag": "Monster"` on Carnifex and Trygon (`unit_tyr_carnifex`, `unit_tyr_trygon` and their `stats` rules).
  Basis: roadmap "Stat flavour" (`tag` = Monster for Carnifex-sized bugs); the UA roster has the Trygon as
  `tp_monster_high`. The commanders keep the donor's Hero class.
- `"melee": true` on Hormagaunts, Genestealers and the Broodlord. Basis: roadmap "Stat flavour" (melee
  specialist); their UA roster entries carry melee weapons only.
- Left out for want of a number in the notes: `armor`, `invuln`, `ap`, and `concealed` for the Lictor (which
  stands on the Ork builder).
- `names.json` `prefixes` (38): every twin of a donor unit or building family gets the Tyranid name, not only the
  listed states. `unit_tyr_<own id>_name` for the 11 own units the standalone table names through an alias.
  `unit_tyr_neurothrope_role`. `tooltip_resource_waaagh_content` and `_title` (the `_title` key is a guess) with
  a text of ours that says what Biomass really comes from; the standalone plugin shows the Ork sentence with the
  words swapped ("Build Synapse Spires or deal damage ..."), which is wrong for Biomass. `faction_ork_name` =
  "Tyranids" (the standalone plugin rewords that key for the local player; the shared plugin would not).
- Commander names lose the "(Tyranids)" suffix and the blurbs the "Plays the Tyranids." opening: in the
  standalone lobby they also sit in the Ork commander list, in a pack they are listed under the faction.
- What the shared plugin does with the same numbers (engine, not tables): `damage` also scales blast damage,
  damage per second and projectiles; `cost` and `time` act on the build options; the AI's rating of a unit is
  scaled with squad, hp and damage. The standalone plugin scales `WeaponSharedData.Damage` only and leaves the
  rating alone (roadmap "Todo, `plugin/Units.cs`").

## 3. Art: usable as it is

No conversion, render or decode is needed for the pack.

| art | standalone place | pack loader reads | verdict |
|---|---|---|---|
| models | `out/tyrm/<model>.tyrm` | `packs/tyr/models/<model>.tyrm` (tools take `<repo>/out/models/`) | same files. `plugin/TyrModel.cs` is byte for byte the shared plugin's (`diff` after the namespace line: none); both accept only version 1 of the gzipped format, and the headers of all 32 files say `TYRM` version 1 (as do the other packs' models). Every model has a `height`, so both plugins scale it the same way (`height` / the file's own bind-pose height). The shared `tools/glb2tyrm.py` (`TYRM_VERSION` 2) differs from ours in what it writes (clip names matched without case, bounds from the vertices triangles use), not in the format: files of either load |
| unit pictures | `out/cards/<model>.png`, `faction.png` | `packs/tyr/cards/` | same names, same 256 px PNGs, same loader code (`Cards.Get`) |
| portraits | `out/portraits/` | not installed by either | nothing to do |
| voices | `out/audio/index.json` (`speech`, `sfx`) + `speech/`, `sfx/` | `packs/tyr/audio/index.json` `speech` | same layout and paths; the shared loader reads `speech` and ignores `sfx` (the standalone plugin does not play `sfx` either) |
| HUD sprites | `out/hud/tyr/<sprite>.png` (86) | `packs/tyr/hud/<sprite>.png` (`Hud.Get` in dow4-factions main reads it already) | same files; the shared tools do not install them yet (5.3) |

Only the folder names differ. For the main checkout one link is enough: `ln -s tyrm out/models` (inside the
git-ignored `out/`); the HUD sprites need a copy step until the tools install `out/hud`.

A rebuild is NOT needed. If the owner ever wants the models rebuilt with the shared art tools (part lists,
black-bake check, sheets): `tools/pack_draft.py` (writes `pack/art.tsv` for his paths), then
`STEPS="models sheet cards" ../dow4-factions/tools/pack_all.sh <this repository>`. That is a different converter
recipe from the one the models were made with (`--bake all`, the shared converter's default look, bounds by
triangles) and has never been run for the Tyranids; `DRY=1` reports 32 jobs ready, 0 with missing inputs.

### Snapshot for a test run

`ART` = the checkout that holds `out/` (the main one; a worktree has none), `PACK` = the checkout with `pack/`.

```sh
S=<scratch>/packs-art/dow4-tyranids
rm -rf "$S" && mkdir -p "$S/out"
cp -r "$PACK/pack" "$S/pack" && rm -rf "$S/pack/art" "$S/pack/art.tsv"
cp -r "$ART/out/hud/tyr" "$S/pack/hud"        # copied, not linked: the test tool rsyncs pack/ with links as links
ln -s "$ART/out/tyrm"  "$S/out/models"
ln -s "$ART/out/cards" "$S/out/cards"
ln -s "$ART/out/audio" "$S/out/audio"
```

Then, with the standalone plugin set aside on the game host (both plugins make `_tyr_` identifiers, answer
`_tyr_` text keys and `tyr_card_` picture keys, hook the same methods, and each adds a "Tyranids" lobby entry:
value 7 and value 15). dow4-factions `tools/testrun.sh` only removes its own plugin folder, so wrap the run in
this repository's `tools/aside.sh`, which moves `plugins/DoW4Tyranids` and its config aside and puts them back
(it changes directory, so every path absolute):

```sh
PACKS=$S "$ART/tools/aside.sh" <dow4-factions>/tools/showcase.sh tyr <abs out dir>/tyr-showcase
PACKS=$S "$ART/tools/aside.sh" <dow4-factions>/tools/matchrun.sh tyr <abs out dir>/tyr-match
```

`PACKS=$S` also keeps the other seven packs out of the run. Without `PACKS` the test tools take every
`../dow4-*/pack/pack.json`, which now includes this worktree (`dow4-tyranids-pack`, no art) and after a merge the
main checkout too.

## 4. Checks run (no game)

- `tools/pack_draft.py`: 32 models, 76 keys, 32 jobs; against `data/mapping.json` 0 differences.
- dow4-factions `tools/pack_check.py <repo>` (donor dump of run `h02`): donor unit models without a key 0 of 47,
  building twins without a key 0 of 25, dead keys 0, cards and commanders 0 faults, voice sets not found 0 of 27,
  `units.json` problems 0. Reported and expected: 10 secondary `mod_ork_*` keys match nothing ("harmless"),
  3 models no key uses (`bld_drop`, `bld_hive_nest_big`: built but never mapped, as in `data/mapping.json`;
  `bld_tyranid_base`: only its picture is used, as the Mycetic Spore Drop icon). Name prefixes not checked: no
  twin list of a `tyr` run exists yet.
- `DRY=1 ../dow4-factions/tools/pack_all.sh <repo>`: models 32 jobs ready, 0 missing inputs; audio all 27 sets
  found; sheet and cards skipped in a dry run.
- every `pack/*.json` parses as strict JSON (notes are `_comment` / `_<key>` entries, which the loader ignores).

## 5. What the standalone plugin does that a pack cannot ask for yet

Ordered by what a player notices first. "eng8" = the resource batch being written for dow4-factions
(`docs/parity-plan.md` section 2: `resource` block, the resource's label, HUD sprites from the pack).

| # | Behaviour | Where it lives here | In dow4-factions today | A pack option for it | Size | eng8 |
|---|---|---|---|---|---|---|
| 1 | Lobby value 7 | `Faction7.cs` (`Tyranids = 7`), `Pack.cs` | loader refuses: `Pack.cs` `Packs.Load` "value must be 8..30", `Packs.ForFaction` returns null below 8 | accept 7 when the standalone plugin is not loaded (or always, and refuse to load beside it) | 2 lines + the check | no |
| 2 | Biomass: Ork income off, kills fill the meter | `Biomass.cs`: `Install` (prefixes on `OrkResourceBroker.Plan`, `FinalizeTick`, `OnEntitySpawned`, `OnVeterancyLevelGained`, `OnBattleSlotChanged`; postfix `StatisticSystem.OnEntityRemoved`), `Plan`, `OrkOnly`, `Removed`, `Status` | nothing: a pack slot has the donor's income | `pack.json` `resource` (written, section 6) | the eng8 batch | yes |
| 3 | Own HUD frame art, the BIOMASS meter letters, the faction badge | `Hud.cs` `Get` (reads `hud/<sprite>.png`), `tools/make_hud.py`, `out/hud/tyr` | `Hud.Get` reads `packs/<id>/hud/<sprite>.png` already and it wins over the recolour; never exercised (no pack has pictures). `tools/testrun.sh` and the install path do not copy them | tools: `<repo>/out/hud/` (or a `hud.art` folder name; ours is `out/hud/tyr/`) to `packs/<id>/hud/` beside models, cards, audio | 1-2 lines in `testrun.sh` | yes (as "pack/hud") |
| 4 | Resource texts for the local player: every text whose key contains `waaagh` is reworded, and `faction_ork_name` | `Names.cs` `FactionText`, `Localize` | `Names.FactionText` only takes keys with the donor's word (`_ork`): `tooltip_resource_waaagh_content`, `tooltip_scenario_modifiers_modifier_startingwaaagh_content` / `_waaaghincome_content` stay Ork | pack side: exact `names` entries (done for the tooltip; works today). Engine: `FactionText` also matches the donor's resource word; `resource.name` answers the meter's label keys | small | yes (label) |
| 5 | Shots and effects of Tyranid units in hive colours | `Tint.cs`: `ProjectileInit` (postfix `ProjectileVisualPuppet.Init`), `Set` / `Apply` / `Restore` (particle start colours, VFX colour properties, material colours of pooled effects, put back when the object serves another owner), `Shift`: hues 11-180 with saturation above 0.15 become hue 284, saturation x0.9 (red stays: blood) | nothing | `pack.json` `"effects": { "tint": { "from": [11, 180], "to": 284, "sat": 0.9, "minSat": 0.15 } }` | medium (about 200 of the 433 lines) | no |
| 6 | Hero selection circle in the faction colour | `Tint.cs` `DecalTick`, `Purple`, `PurpleTexture`, `RestoreShared` (material `DecalMaterial_HeroCircle_ORK`, texture swapped while the local player is Tyranid) | nothing | `hud.decals`: material name parts, recoloured with the `hud` numbers | small-medium (60 lines) | no |
| 7 | Unit bar: RawImage textures named `ork` or `unitbar` recoloured; the `Background` sprite of the `UnitBar` image | `Hud.cs` `Scan`, `RecolorWhole` | `Hud.Scan` recolours RawImages only when a `hud.sprites` part is in the texture name; no rule for one named image | `hud.raw`: texture name parts; `hud.images`: `"UnitBar/Background"` | small | no |
| 8 | Stratagem icons (4) | `Cards.cs` `ModelFor` (hard-coded keys) | expressible now: `mapping.json` `cards` words are matched against every picture key of the local player (`Cards.For` -> `Mapping.ModelForText`); written in `sources.json`, unverified. Missing guard: the standalone only looks at keys containing `ork`, the shared plugin at every key, so the 3-letter word `nob` can hit an unrelated key | `Cards.For`: only keys that carry the donor's word, or whole-word matching | tiny | no |
| 9 | Stratagem names | `Names.cs` `Words` | expressible now: twin keys `tooltip_strat_tyr_*` are reworded by `words` (the key form was seen for `dke` in pack runs); unverified on screen | none | none | no |
| 10 | Advisor voice | `Voices.cs` `NotePlay`, `HiveMind` | `voices.json` `advisor` exists; this pack is its first user | none. Two details differ: a notification or shout id containing `waaagh` (`waaagh_threshold_early`) played an ability line here and plays a selection line there; `Voices.Warm` decoded a model's voice when the model first appeared, the shared plugin starts at the first shout (the first lines of a unit kind are silent) | tiny each | no |
| 11 | Buff stratagem's screen effect replaced | `Hive.cs` `SwapStratagemVfx`, config `SurgeVfx` (`vfx_statuseffect_electromancer`); no visible result was ever seen | nothing | `pack.json` `"stratagemVfx": { "<donor effect id>": "<effect id or empty>" }` | small | no |
| 12 | Waaagh / overcharge / banner entries taken off a unit copy's `ModelData.VFXAssignments` | `Units.cs` `StatusVfx` | `DonorEffects` removes the three Waaagh statuses and names containing `waaagh` from the live effect list of every pack model; `overcharge` / `banner` names are not covered | `hideEffects` takes effect names: add them if a `donor effects:` line of a run shows one left | none or 2 words | no |
| 13 | Tyranid commanders also in the Ork commander list (picking one makes the slot Tyranid) | `Lobby.cs` `RefreshFactionHeroes`, `OnFactionHeroChanged` | a pack's commanders are listed under the pack's faction only | none wanted (it predates the lobby faction) | - | no |
| 14 | Fire every stratagem in a test run | `Probe.cs` `Stratagems` (`[Test] Probe`) | the showcase does not use stratagems, so 8, 9 and 11 need a hand-played or longer run to be seen | showcase key `FireStratagems=true` | small | no |
| 15 | Install for play, art included | `tools/install.sh`, `tools/package.sh` (private zip) | `tools/testrun.sh` with `KEEP=1` is the only way to leave a pack with art on the host; `tools/package.sh` refuses art | `tools/install_pack.sh <repo>` | small | no |

Asked about and found equal or absent in both:

- **Faction value 7 through the battle**: the standalone plugin does not have it either. `Lobby.SetupBattle` turns 7
  into Ork before the battle exists (roadmap Direction 1 is still open), exactly as the shared plugin turns a
  pack's value into its donor.
- **`Overlay.cs`** (death ghost, corpse hiding, building overlays): the shared `Overlay.cs` has every method of
  ours (compared by name: none is standalone-only) plus donor-fit heights, `"none"`, fallback keys and effect
  hiding. With a `height` on all 32 models, sizes, lift and facing are computed by the same lines.
- **`Mapping.cs`**: same key rules (exact, then longest prefix, `md_` / `vehicle_` off). The shared one adds
  wreck and Last Stand handling and tries a clone's donor model before its own name.
- **`SpawnTest.cs`**: no standalone-only method; `PhotoGallery` exists in both.
- **Team colours**: neither plugin has them. `Tint.cs` is effect tinting (rows 5 and 6), not a team tint.
- **Lobby start on stock maps**: crashes with the standalone plugin installed, works with the shared one.

### Tool request: source models the survey does not resolve

`draft_art.py` finds a model's file through the survey, and the survey resolves a name as the game does. Our
gargoyle is the Tyranid Mod's file, shadowed by a UA file of the same name that does not load, and
`Hive_nest_big` was never surveyed. `tools/pack_draft.py` works around it with a scratch copy of the survey;
the request is a `"whm": "<path under the install>"` field on a `sources.json` model (already written in ours).

## 6. What was assumed about formats that are not final

- `resource`: the sketch of `parity-plan.md` section 2 word for word: `name`, `donorIncome` (false), `income`
  with `kill` per entity kind `model` / `vehicle` / `structure` / `manable` / `hero`, and `loss`, `time`,
  `damage`, `capture` at zero (shape only). Assumed semantics, from `Biomass.cs`: a kill counts when the removal
  type is `FatalDamage`, the attacker's slot plays the pack, and attacker and victim slots are both above 0 and
  differ (so neutral and destructible things give nothing, an ally's unit killed by the pack would); `hero` is
  entity type `DownedHero`, `manable` is `ManableStructure`; the grant goes to the donor's resource slot with
  `ResourceChangeReason.Kill`. If the engine's key names differ, `pack.json` follows.
- `hud`: the block as dow4-factions main reads it; own pictures in `packs/tyr/hud/<sprite name>.png` with the
  sprite's own name and pixel size (what `Hud.Get` on main expects).
- `value`: 15 until the loader takes 7.
- `voices.json` `advisor`: a list of voice sets, as `Voices.Load` on main reads it.
- The `StatusEffectType` names in `hideEffects` are spelled as the dow4-modding notes give them; they are
  removed by default on an Ork donor whatever the list says.

## 7. Unverified until a game run

Everything in the game: that the pack loads; commanders and pictures in the lobby; models, sizes and clips in a
showcase; names and word swaps on screen; stratagem icons and names; voices and the advisor; the HUD pictures and
recolour through the shared `Hud.cs`; `tag` and `melee` in the `stats` lines; `stats` rules on upgraded squads;
the AI's build; Biomass (needs eng8); and that the standalone plugin must be absent from the run.
