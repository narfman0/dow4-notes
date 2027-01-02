<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/weapon-effects.md. Edit the source, then run tools/sync.py. -->

# Shots, colours and effects of a pack's own

Plan, tables, budget, open points: `dow4-factions/docs/effects-plan.md`. Code: `plugin/Shots.cs`, `EffectColour.cs`, `Extras.cs`, `EffectTest.cs`; pack file `pack/effects.json`.
All 15 packs have a table on `main`; section 6 of the plan says per pack what has its own look, what keeps the game's, and the measured frame times (limit: 1 ms on average, 2 ms in the busiest seconds).
For the owner join the before/after clips into ONE film with the faction's name on each part, and add the still sheet: the colours show better there.

## How it works

- A gun's look comes from the `WeaponData` handed to `VisualPuppetWeaponFactory.CreateVisualWeapon`; its sound from `CombatSoundModule.TryGetWeaponData`. Hand both a copy that names another
  weapon's look. Never change the shared object: the stock faction and the simulation read it.
- Recolour through an asset id of its own that resolves to the same effect: the game then fills a separate pool, coloured once when made. Tinting a pooled effect in place colours the stock
  factions too.
- Smoke, steam and fog are drawn in grey and stay pale whatever colour they get, until the colour says `greys=1` (`"#86e040 greys=1 light=3.3"`). Layers add up: name a paler colour than you want.
- The game's `Stop()` takes an effect off the screen in one picture. To let it fade: `ParticleSystem.Stop(false, StopEmitting)` on each system and the game's Stop some seconds later. On a dying unit
  also hang it BESIDE the model: the donor is switched off at the moment of death.
- Effects are made only for what is on the PLAYER's screen; a film camera elsewhere shows units without theirs. Only an `aura` is made everywhere.
- Lights of a particle system are no `Light` in the scene: with the renderer off they still light the whole screen (a wreck's explosion). `EffectColour.Shine`.
- A hue painted into a texture does not change (bolter tracer, red core of the plasma hit). Take another effect.
- Another size (`hitSize`): scale start size, start speed and shape of every particle system once when the pool makes it. The object's own scale is reset by the game at every start.
- `damage` places count from the model's lowest point: the hull of a skimmer hangs 2 m above its ground, places counted from the ground sit under it.
- Black smoke on the dark maps only reads when it is dense: `Smoke_Damage_Building` at 0.2 to 0.45 of its size. Exhaust smoke made larger only gets thinner.
  Dense smoke turns into a round black ball that hides a walker's upper body: set the size per body shape (hull, walker, building) and judge it on a walker from the game camera, not only on a tank.
- A config switch read after the setting that depends on it does nothing: `OwnEffects = false` left glow and fire on. Prove a switch by the counters (`effects: N started`) of a run with it off.
- A figure's health is not in `ModelInstanceVfxController` for hidden donors (always 1). Ask `CombatSystem` on the simulation thread: member id first, then the damage model.
- Hidden abilities (`AbilityExecution.Hidden`: healing, repairs) also send start messages: leave them out, else half the army glows.

## Tools

- `tools/effect_sheet.py orders|sheets`: any looks and effects side by side in one run. `~#rrggbb` behind a name shows it recoloured.
- `tools/effect_cost.py orders|read`: one saved battle, loaded again with effects off, shots, on. Compare windows of the SAME launch in pairs; single windows differ by up to 5 ms.
- `tools/effect_film.py orders|make`: before and after from the game's own camera. Wait until `box_away.sh` has ended before `make`: the frames are copied last, and a half-copied set gives a short film.

- Trying effects on real models: a pack copy with `effects_<x>.json` tables and the orders `own table <x>`, `health <unit> <share>`, `shot`: a dozen variants in one launch of 3 min. Sizes side by side:
  `fx <id>~#rrggbb~x0.5`, filmed with `screen n name seconds`, because a burst is gone before a `shot` comes.

## Cost

- Find what costs the time WITHOUT a battle first: `tools/effect_price.py orders <list>` shows ten of one look or effect over empty ground, one kind after the other, two rounds, empty windows between.
  Empty windows agree to 0.1 ms, battle windows differ by 1 to 5. One launch of 10 min settled what six battle runs did not. Compare the best round with the best empty window.
- Measured that way: the LIGHT a fire on a vehicle throws 0.2 ms each (`"form": "light=0"`: flames look the same, cost nothing), the lascannon's burst as the hit of a beam 2.4 ms for 14 guns (take
  `weapon_beam_eyezofmork` as `hit`: 0.1), smoke 0.05 each, glow 0.02. The game's own guns are often dearer: ten zzap guns 10 ms, ten snazzguns 2.4.
- Then prove it in battles on the OTHER machine (`mars`, one pack per run so that `box_away.sh` may go there, `effect_fights.py cost 4:tyr tyr-spm 4`): four pairs there spread 0.5 to 1 ms. On `ryza` Blender jobs of
  other workers move a window by 5 ms. The Tyranids without their art are refused there (`NOART=1`): look at a picture that both armies stand there before believing a number.
- Two to four packs WITH their models in one run on `mars`: `NOART=1` lets `box_away.sh` take several packs there; in a frozen copy of the checkout link each pack's `out/models` as `pack/models` and let `boxmatch.sh`
  take `$repo/pack/models` when it is there. Three pairs for two battles take about 10 min. A window far above its neighbours (60 ms instead of 23) = the run landed on `ryza` beside Blender or your own ffmpeg: repeat it.
- A large orange flash every 5 s and yellow columns in the films are the game's own: count on the before side too before blaming a table.
- In a battle the frame time is the main thread's (graphics card 45 % busy on `ryza`).
- `own on` after `own table x` keeps table x: give the full table a name of its own when comparing several.
- `"light": 0` on a shot (or `light=0` in a `form`) takes the light off its bolts and hits; that light was about half of the cost.
- The Kustom Mega-Blasta's spit as a look for many guns is far over the limit (about +5 ms with 26 Tyranid units). Cheap shots that take any colour: `weapon_plasma_gun_Imp` (dart), `weapon_pistol_slugga` (round blob, good
  for spit), both with `"hit": "weapon_rifle_lasgun"`. `weapon_phosphor_blaster` is as cheap but its trail stays light blue.
- Log the CPU load of other programs beside the windows and drop disturbed ones: Blender or ffmpeg on the machine doubles frame times. At least three clean pairs; one pair has shown "no cost" by luck.
- `tools/effect_fights.py cost <slots> <pairs> <rounds> off,<table>,...` compares several tables (`pack/effects_<name>.json`) in one launch: the way to find WHICH pack costs the time.

- **Large soft smoke is dear**: its price is the number of layers over each other (particles alive x area), not the effect's name. 19 clouds of the fog `a5384b1d...` at `rate=0.5 size=7` took 5 ms on `mars`, 17 on `ryza`; `rate=0.036
  size=9 alpha=2.9` at 15 places looks alike and takes 1. So raise `alpha`, lower `rate`, and MEASURE before choosing by looks. Small steam puffs are cheap and look like puffs at any setting.

## Signs of abilities (status effects)

- The flames or arrows on those an ability hits are an entry in the VICTIM's model (`ModelInstanceVfxController`), one for everybody's abilities; the message names no caster. Colour them with `"marks"` in `effects.json`
  (`plugin/Marks.cs`): signs near a recent use count as his. `Debuff` = red flames with a bright second beat (graph colour `Main_Color`), `IngrainedSuperiority` = thin red arrows.
- A passive every 5 s comes every 5.4 to 8 s in truth and reaches men about 10 m beyond its range (whole squads): give radius and seconds room, else single signs stay in the game's colour.
- The hook is `IsEffectVisible`: what comes before and after is inlined or takes a struct.

## Traps

- A fault that lasts one picture in a film: look at the player's own screen first (`turns <name> <s> <pictures>`). Film cameras draw by themselves and mix frames; several "flashes" were theirs only.
- After `load` the screen is black for about 100 ticks at speed 5: start `turns` later or take 100 pictures.

- Psychic bolts (Smite) are projectiles (`prjctl_spm_chflibruniq_*`), not guns: colour them under `flying`, `blasts` and `bursts`.
- Health orders of a replay test go about 60 ticks after the spawns, else they land a tick apart and the replay differs.

- `determinism.sh` runs at low quality, where the packs' effects are off by design, and without a picture setting the camera drifts into a map corner (edge scrolling). Give
  `PICTURE="1920x1080 medium"` and `look` orders in `GRANT`, else SAME proves nothing. Before believing SAME read the recording's `shots: N guns ..., sound asked N` and `effects: N started`.
- `health` and `fell` are no commands, a replay lacks them. In `determinism.sh` put `health` into `GRANT`, sorted by tick, and leave out orders that wait (`move` of a squad in a fight held the script
  up for 1800 ticks): the health must be written at the SAME tick in recording and replay, else DIVERGED is the test's own fault. Compare `tick N (planned N)` in both logs.
- Stopping your own queued run with a pattern that also stands in your command line kills your shell: put the steps in a script file first.
