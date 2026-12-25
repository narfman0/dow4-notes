<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Faction packs plugin (dow4-factions)

`~/workspace/dow4-factions` (local git, plugin id `narfman0.dow4.factions`, DLL `DoW4Factions`) is the
Tyranid plugin generalised: any number of packs, each a lobby faction value (8-30; 7 is Tyranids) on a
donor faction. It installs beside `DoW4Tyranids`. Pack repos are siblings `~/workspace/dow4-<race>/pack/`
(`pack.json`, `units.json`, `names.json` with `names`/`prefixes`/`words`, `mapping.json`); art goes to
`<repo>/out/{models,cards}`, git-ignored. `tools/new_pack.py` starts one; `tools/testrun.sh <scenario>
<secs> <out> key=value...` installs plugin + every sibling pack (`PACKS=` overrides), runs AutoPlay,
fetches `factions/factions.log`, removes itself. Test keys: `Slots=1:eld` (donor-faction slot plays the
pack, no lobby), `LobbySlots=1:eld`, `HiveSkip=<kinds>`, `HiveTrace`, `Census`, `DumpFaction=SpaceMarine`.

- DoW4 ModKit 0.5.0 (source in scratch `modkit/src`) is not a base for this. Full comparison and the
  in-game check: `~/workspace/dow4-factions/docs/modkit.md` (`spikes/modkit_run.sh` repeats it). Run on Patch 2 it skipped every pack
  (default) and with `AllowUnknownBuild` its Guard pack failed to load. Every faction op needs an
  "audited" build (6938.118397 / 6968.118629; Patch 2 is 7153.120364, `AllowUnknownBuild` does not lift
  it), models ride stock avatars and clips (no own skeleton, no clip loading at all), added factions are
  values 6-9 only, no faction resource. It is ahead of us on team colours, normal/mask maps, LODs and
  an F7 menu, and suits humanoid races; re-check Nexus (mod 12) for a newer version before repeating
  any of this to the user.
- Run a baseline WITHOUT the plugin before bisecting plugin toggles: a lobby start of vanilla
  `HiveCity_Manufactorum_HiveCity_01_Skirmish_6P_01` died during load with only the user's usual
  plugins (2026-12-24), which cost six bisect runs. Lobby tests go on
  `HiveCity_Manufactorum_Custom_OrkTest_6P`; direct starts of vanilla Labyrinth work.
- A lobby slot switched to a faction value the game does not know reaches `BattleSetup.Slot` with empty
  `ModelVariantScheme`/`SubFactionOverride` (stock slots: `bloodravens`, `badmoons`, `szarekandynasty`,
  AdMech empty). Never call `FactionExtensions.GetFactionDefaultSubfaction` from the `SetupBattle`
  prefix to fill it: the game died on that call. Take the value from the pack.
- Proven in game (lobby starts, Patch 2): packs on SpaceMarine, Ork and AdeptusMechanicus donors, six
  packs in one match, two packs sharing a donor. A SpaceMarine-donor slot with an empty subfaction
  crashes natively ~16 s after `SetupBattle` when its first units spawn; Ork and AdMech slots run with
  it empty. Necron donor untested. Short runs never showed AI unit production for pack OR stock
  Space Marine slots: use a longer run before judging it.
- Repos are PUBLIC on GitHub since 2026-12-24 (user's call; history scanned first: no art, binaries,
  secrets or local paths; a `git ls-remote` right after the flip reports "repository is disabled" for
  ~20 s, then works): `narfman0/dow4-factions` plus one per pack (`dow4-eldar`,
  `dow4-dark-eldar`, `dow4-tau`, `dow4-sisters`, `dow4-inquisition`, `dow4-daemons`, `dow4-chaos`).
  `NOBUILD=1 tools/package.sh` packs the tested DLL + every sibling pack's JSON (refuses anything but
  dll/json/md); `tools/pack_readme.py <repo>` regenerates a pack README; `tools/pack_models.py <repo>`
  builds `out/models` from GLBs the user converted. v0.1.0 is a pre-release (names and commanders only).
- Pack extras proven in game: units.json `stats` (multipliers by donor id prefix, all three donors),
  names.json `words` (one pass, longest first), pack.json `hud` (hue-shift of the donor HUD; only the
  Ork HUD's sprite prefixes `ORK_`/`OKR_`/`WAAAGH` and band 10-70 are known; the HUD is read for the
  LOCAL slot only, so list SpaceMarine/AdMech sprite names with a Census run whose slot 1 rides that
  donor). A mapping.json naming unbuilt models is skipped quietly.
- Pack AIs on Ork and AdMech donors produce units within 7 min on OrkTest; SpaceMarine-donor packs and
  the stock SpaceMarine AI both sit on two squads there, so that map cannot judge them.
- Art is user-run, never by the agent, also when the user asks the agent to do it: `tools/pack_all.sh`
  (every pack; `DRY=1` only checks inputs: all 188 model jobs resolve) or per pack
  `tools/pack_convert.sh`, `pack_audio.py`, `pack_cards.sh <repo>`
  from `pack/sources.json` + `voices.json` (drafts via `draft_art.py`). Soulstorm (Steam app 9450, owned)
  installs on 9900x without a dialog via `steam +app_install 9450` sent to the running client (session
  env from the steam process); Steam suspends the download while a game runs. UA's speech folders for Eldar,
  Dark Eldar, Tau and Sisters hold only `.rat` files: the lines are in base Soulstorm's sound archive
  (`SPEECH_ROOTS=`); Inquisition, Daemons and Chaos speech is in UA itself.
- The terminal guard blocks long inline heredocs ("command parser limit"): edit with patch/write_file
  and keep shell commands short.
- The assistant does not run the UA art/voice/icon conversion for these packs; it supplies tooling and
  the user runs it on his copy. Repos and releases hold code and data tables only.
