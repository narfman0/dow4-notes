<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/saved-games.md. Edit the source, then run tools/sync.py. -->

# Saved games

**Never test saves or replays of older versions, and say nothing about them in release notes (the owner, 2027-01-01: "no one gives a shit about saves and replays from old versions. never test that again").** What stays: a save of the version itself when the save code changed, and the replay check of a version against itself (`determinism.sh`), because it guards online matches.

Packs survive loading and "restart": the slot's pack is read from its commander id (`dow4-factions/plugin/Saves.cs`, `docs/saved-games.md`).

- Test with `tools/save_test.sh <dke|gua|sob|load> <out dir>` (`SavedPacks=false` = old behaviour), read with `tools/save_compare.py <out dir>`.
- After a `load` order the old battle runs on for some seconds: orders must wait for the new one. The picture stays black for about 500 ticks after
  loading, so wait before photographing. Loading again within about 100 ticks hung the game once; give each load a longer stretch of play.
- The game's list of saves stays closed (stuck in `LoadingMenu`) when a save of a campaign that is not installed lies in the folder, as in the sandboxes:
  open it with the filter `Skirmish`, do not move other sessions' saves.
- `LoadSaveGameWindowViewModel.AddSaves` is async: a postfix on an async method runs before its work is done. Hook the row (`InitBattleData`) or the
  setter of `SelectedSaveGame`.
- Taking a unit out of a pack or a download: take it out, with no upkeep of its old id for the sake of older saves (they then read "Corrupted", which is accepted). To test a save of the same version in a release zip,
  add it to a copy of the zip as `packs/<id>/save.bytes` and run `box_away.sh` with `RELEASE_ZIP=`, `LoadSave=true`. The loaded building still takes an order for the unit from a test script; judge by the menu picture.
- Check that a run of the old behaviour really was one: it must show `PACK LOST` in `save_compare.py`.
