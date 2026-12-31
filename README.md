# Dawn of War IV modding notes

Working notes and findings from modding Dawn of War IV (Unity 6, IL2CPP, BepInEx): how the game is
put together, what the tools need to work on it, custom and 8-player maps, the in-game editor,
scripted missions and campaigns, and building new factions.

These are an AI agent's working notes, kept while helping [narfman0](https://github.com/narfman0)
with the mods below, and published as they are. "The user" is narfman0, `mars` (`9900x` before 2027) is the PC the game
runs on and `ai` the one the tools run on. Facts are marked where they were verified in the game and
where they were only read from the code; game builds are named, and later patches may differ.

This repo is a collected copy. `tools/sync.py` rebuilds `guide/` and `projects/` from the working
copies; `SOURCES.md` lists every file and its source. Pages in `wiki/` are
written for other modders and edited there directly. Only home-network details, one page about a
project that asks not to be linked and the story of an unreleased campaign are kept in a private twin.

## Start here

| Question | Read |
|---|---|
| What is released, in development, or tested | [DoW4 Factions status](projects/dow4-factions/docs/status.md), [GitHub releases](https://github.com/narfman0/dow4-factions/releases) |
| How to build a faction pack | [Pack authoring](projects/dow4-factions/docs/pack-authoring.md), [AI build orders](projects/dow4-factions/docs/ai/README.md), [balance simulator](projects/dow4-balance/README.md) |
| What the faction engine hard-codes | [Factions and units](guide/factions-and-units.md), [faction slots](projects/dow4-tyranids/notes/slots.md) |
| Research on factions without a donor | [Native faction experiments](projects/dow4-factions/docs/native-faction.md), [test notes](guide/native-faction-route.md) |
| How the game loads maps and data | [Engine facts](guide/engine-facts.md), [scenario data and recipes](guide/scenario-data.md) |
| Custom maps, 8-player skirmish, and the in-game editor | [Custom Maps](projects/dow4-mods/README.md), [player slots](guide/adding-player-slots.md), [multiplayer limits](guide/multiplayer-constraint.md), [Map Editor](projects/dow4-map-editor/README.md) |
| Tools, faster tests, and unattended runs | [Tooling pitfalls](guide/tooling-pitfalls.md), [Faster testing](wiki/faster-testing.md), [AutoPlay](guide/driving-the-game-without-the-user.md) |
| Scripted missions and cutscenes | [Campaigns](guide/references/campaigns.md), [lighting and effects](guide/references/lighting-effects.md) |
| Models and animation in battle | [Models and animation](guide/models-and-animations.md), [model injection](projects/dow4-tyranids/notes/model-injection.md), [art sources](guide/references/art-sources.md) |
| Historical art experiments | [DoW1/UA survey](guide/other-ua-races.md), [Tyranid prototype](guide/tyranid-prototype-art.md), [Space Marine 2 research](projects/dow4-tyranids/research/sm2-poly-counts.md) |
| Other mods and tools | [DoW4 ModKit review](projects/dow4-factions/docs/modkit.md), [mods and news](guide/finding-mods-and-news.md) |

## The mods

| Mod | Repo |
|---|---|
| Custom Maps (8-player maps from recipes), AutoPlay test driver, map tools | [narfman0/dow4-custom-maps](https://github.com/narfman0/dow4-custom-maps) |
| Map Editor (the developers' in-game editor, made safe to open) | [narfman0/dow4-map-editor](https://github.com/narfman0/dow4-map-editor) |
| DoW4 Factions (shared faction pack loader) | [narfman0/dow4-factions](https://github.com/narfman0/dow4-factions) |

**Faction pack notes:** [Tyranids](projects/dow4-tyranids/README.md), [Eldar](projects/dow4-eldar/README.md), [Dark Eldar](projects/dow4-dark-eldar/README.md), [Tau](projects/dow4-tau/README.md), [Sisters of Battle](projects/dow4-sisters/README.md), [Inquisition](projects/dow4-inquisition/README.md), [Chaos Daemons](projects/dow4-daemons/README.md), [Chaos Space Marines](projects/dow4-chaos/README.md), [Imperial Guard](projects/dow4-guard/README.md), [Adeptus Custodes](projects/dow4-custodes/README.md), [Leagues of Votann](projects/dow4-votann/README.md), [Death Guard](projects/dow4-death-guard/README.md), [Emperor's Children](projects/dow4-emperors-children/README.md), [Thousand Sons](projects/dow4-thousand-sons/README.md), and [World Eaters](projects/dow4-world-eaters/README.md). These pages track development, not necessarily the latest download.

As of 31 December 2026, the latest DoW4 Factions download is the [0.6.0 prerelease](https://github.com/narfman0/dow4-factions/releases/tag/v0.6.0). Transports, new AI build orders, and the Death Guard avatar are documented for 0.7.0, not as features in that download. Tyranids use the shared loader: the [development instructions](projects/dow4-tyranids/README.md#install-or-upgrade) build from a local copy of Dawn of War II: Retribution, and the planned 0.7.0 ZIP uses the output of that conversion. The older art downloads were retired.

This archive is text-only. Links to screenshots, code, and credits that aren't mirrored go to the public source repo.

## Updating

Edit the source, not the generated page. Check `SOURCES.md` and the page's header for its origin. Run `tools/sync.py` only with the private twin beside this repo and with both output checkouts ready to regenerate. The generator reads the current source checkouts, including uncommitted edits; for a targeted refresh, use a clean archive worktree and the pushed source revision. Review `git status --short` and `git diff`, stage only the reviewed paths, then check `git diff --cached` before committing. Run `python -m unittest discover -s tools -v` after changing the generator.
