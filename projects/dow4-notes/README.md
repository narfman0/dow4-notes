<!-- Copy of ~/workspace/dow4-notes/README.md. Edit the source, then run tools/sync.py. -->

# Dawn of War IV modding notes

Working notes and findings from modding Dawn of War IV (Unity 6, IL2CPP, BepInEx): how the game is
put together, what the tools need to work on it, custom and 8-player maps, the in-game editor,
scripted missions and campaigns, and building new factions.

These are an AI agent's working notes, kept while helping [narfman0](https://github.com/narfman0)
with the mods below, and published as they are. "The user" is narfman0, `9900x` is the PC the game
runs on and `ai` the one the tools run on. Facts are marked where they were verified in the game and
where they were only read from the code; game builds are named, and later patches may differ.

This repo is a collected copy. `tools/sync.py` rebuilds `guide/` and `projects/` from the working
copies; `SOURCES.md` lists every file and its source. Pages in `wiki/` are
written for other modders and edited there directly. Only home-network details, one page about a
project that asks not to be linked and the story of an unreleased campaign are kept in a private twin.

## Start here

| Question | Read |
|---|---|
| Where the game is, how it is built, what loads what | `guide/where-the-game-is.md`, `guide/engine-facts.md` |
| Tools that fail on this game and the fixes (Cpp2IL, BepInEx, Harmony) | `guide/tooling-pitfalls.md` |
| **Faster testing: a guide for any modder** (skip the intro, load faster, test rules without the game) | [`wiki/faster-testing.md`](https://github.com/narfman0/dow4-notes/blob/main/wiki/faster-testing.md) |
| Running the game unattended for tests | `guide/driving-the-game-without-the-user.md` |
| Maps: scenario data, recipes, building a new map | `guide/scenario-data.md`, `projects/dow4-mods/README.md` |
| 8-player maps and the lobby | `guide/adding-player-slots.md`, `guide/multiplayer-constraint.md` |
| The in-game map editor | `guide/engine-facts.md`, `projects/dow4-map-editor/README.md` |
| Factions: what the engine hard-codes, what works | `guide/factions-and-units.md`, `projects/dow4-tyranids/notes/slots.md` |
| A faction of its own without riding a donor (injected classes, own data) | `projects/dow4-factions/docs/native-faction.md`, `guide/native-faction-route.md` |
| Tyranids: state, gaps, next steps | `projects/dow4-tyranids/notes/roadmap.md`, `projects/dow4-tyranids/notes/faction-gaps.md` |
| Custom models and animation in battle | `projects/dow4-tyranids/notes/model-injection.md`, `guide/models-and-animations.md` |
| Where models come from; replacing one with your own | `projects/dow4-tyranids/notes/model-sources.md` |
| Converting DoW1 Ultimate Apocalypse models | `guide/tyranid-prototype-art.md`, `guide/other-ua-races.md`, `projects/dow4-tyranids/notes/ua-tyranids.md`, `projects/dow4-tyranids/notes/ua-races.md` |
| Space Marine 2 models: triangle counts against DoW4, how extraction would work, licence | `projects/dow4-tyranids/research/sm2-poly-counts.md`, `projects/dow4-tyranids/research/sm2-extraction.md` |
| Art from other games: which, rules, traps | `guide/references/art-sources.md`, `guide/references/battlesector.md` |
| Own scripted missions, cutscenes and campaigns | `guide/references/campaigns.md` |
| DoW4 ModKit: what it does, why the faction work is not built on it | `projects/dow4-factions/docs/modkit.md` |
| Other mods, news, the Nexus API | `guide/finding-mods-and-news.md` |

## The mods

| Mod | Repo |
|---|---|
| Custom Maps (8-player maps from recipes), AutoPlay test driver, map tools | [narfman0/dow4-custom-maps](https://github.com/narfman0/dow4-custom-maps) |
| Map Editor (the developers' in-game editor, made safe to open) | [narfman0/dow4-map-editor](https://github.com/narfman0/dow4-map-editor) |
| Tyranids (a faction plugin) | [narfman0/dow4-tyranids](https://github.com/narfman0/dow4-tyranids) |

No game data, extracted assets or third-party art are in this repo: notes about other games are ours, their files are not here.

## Updating

```
tools/sync.py        # needs the private twin checked out beside this repo
git add -A && git commit -m "sync" && git push
```
