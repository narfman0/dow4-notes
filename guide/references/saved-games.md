<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/saved-games.md. Edit the source, then run tools/sync.py. -->

# Saved games

Packs survive loading and "restart": the slot's pack is read from its commander id (`dow4-factions/plugin/Saves.cs`, `docs/saved-games.md`).

- Test with `tools/save_test.sh <dke|gua|sob|load> <out dir>` (`SavedPacks=false` = old behaviour), read with `tools/save_compare.py <out dir>`.
- After a `load` order the old battle runs on for some seconds: orders must wait for the new one. The picture stays black for about 500 ticks after
  loading, so wait before photographing. Loading again within about 100 ticks hung the game once; give each load a longer stretch of play.
- The game's list of saves stays closed (stuck in `LoadingMenu`) when a save of a campaign that is not installed lies in the folder, as in the sandboxes:
  open it with the filter `Skirmish`, do not move other sessions' saves.
- `LoadSaveGameWindowViewModel.AddSaves` is async: a postfix on an async method runs before its work is done. Hook the row (`InitBattleData`) or the
  setter of `SelectedSaveGame`.
- Check that a run of the old behaviour really was one: it must show `PACK LOST` in `save_compare.py`.
