<!-- Copy of ~/workspace/dow4-map-editor/README.md. Edit the source, then run tools/sync.py. -->

# DoW4 Map Editor

A BepInEx plugin for Warhammer 40,000: Dawn of War IV that opens the editor the developers left inside the game
(their in-game mission and map editor), and keeps that editor from writing to the game's files.

**Status: experimental.** Made and tested on one machine, on Linux (Proton), against game Patch 1
(build 27288060). Single-player only. See [What is and is not tested](#what-is-and-is-not-tested).

## What it does

- **Ctrl+Shift+E** during a single-player match opens the editor on the map you are playing. The match ends when
  it opens. The same key closes it; the map is loaded again and the match starts over.
- The editor saves by writing into the game's own config, and it does that by itself the moment it opens. This
  plugin catches every such write, deletion and new folder, and puts the files in
  `BepInEx/mapeditor/sessions/<start time>/` instead: `opened/` is the map as the editor found it, `saved/` is
  what a save wrote. Nothing in the game folder is changed.
- Until you quit the game, your saved version is what the game reads back, so closing the editor plays the map
  with your changes.
- If the plugin cannot install every one of its write hooks, it keeps the editor closed.

This plugin only unlocks and contains the editor. The editor itself is the developers' tool, as they left it:
there is no manual, and parts of it may not work in the retail game.

## Install

1. Install the **DoW4 BepInEx Pack** from Nexus Mods (the stock BepInEx build does not work with this game) and
   start the game once so it finishes its first-run setup.
2. Download the zip from this repository's Releases page and unpack it into the game folder, next to
   `DawnOfWar4.exe`. It adds one folder: `BepInEx/plugins/DoW4MapEditor/`.

On Linux/Proton the BepInEx pack needs the Steam launch option `WINEDLLOVERRIDES="winhttp=n,b" %command%`.

To remove the mod, delete `BepInEx/plugins/DoW4MapEditor/`. `BepInEx/mapeditor/` holds your sessions and the log.

## Things to know

- **Restart the game after using the editor**, before multiplayer or anything that should use the unedited maps.
  Opening the editor changes the map the game holds in memory.
- **Your edits last until you quit.** A saved session stays on disk, but the game does not load it again by itself.
  Turning a session into a map in the skirmish list is done with `tools/editor_import.py` from
  [DoW4 Custom Maps](https://github.com/narfman0/dow4-custom-maps), whose plugin then loads it. A saved session
  contains game data: keep it to yourself.
- **Do not use F5 or F9 as the hotkey.** They are the game's quick save and quick load, and the game acts on them
  too. The key is `Hotkey` in `BepInEx/config/narfman0.dow4.mapeditor.cfg`.
- **Maps from DoW4 Custom Maps** open and save, but the editor then refuses to close on them (its own check
  rejects the added players' colours and base blueprints). Quit the game instead; the save is kept.
- **Minimap pictures are off.** On save the editor wants to render one into the game folder; set `BakeMinimap`
  in the config file to allow it.
- The editor leaves its window layout in `imgui.ini` next to `DawnOfWar4.exe`. It is safe to delete.
- If the key does nothing, `BepInEx/mapeditor/mapeditor.log` says why. The game only opens its editor in a local
  match that is running, not in the menus, a replay or multiplayer.

## What is and is not tested

Tested:

- The hotkey opens the editor from a real key press, and the editor responds to the mouse.
- By script, on one of the game's own maps: what the editor writes on opening and on save is kept and not written,
  closing reads the saved files back, and the match starts again. The game folder was checked afterwards: only
  `imgui.ini` was new.
- By script, on a DoW4 Custom Maps map: it opens with the map's data and saves, and a saved change is what the game
  loads afterwards.

Not tested:

- **An edit made by hand, saved and played.** The scripted test changed one value in memory.
- **Most of the editor.** Zones, base layouts, playable area, scripting, undo: none of it has been tried.
- **Windows.** The game runs the same Windows build under Proton, so it should behave the same, but it has only
  been run on Linux.
- **Other game versions.** The plugin looks the game's methods up by name; if an update renames one of the write
  methods, the editor stays closed and the log says which hook is missing.

## Building from source

You need a .NET SDK (8 or newer) and a copy of the game's `BepInEx/core` and `BepInEx/interop` folders in `ref/`
(they appear once the game has been started with BepInEx installed).

```sh
tools/build.sh                                               # builds into build/MapEditor/
dotnet run --project tools/editorcheck -c Release -- "$PWD"  # checks the plugin's own logic outside the game
tools/package.sh                                             # builds and makes dist/DoW4MapEditor-<version>.zip
```

`tools/editorcheck` covers which paths the plugin guards, what it keeps and what it hands back. It cannot check
the hooks themselves or the editor; those need the game.

## License and credits

MIT, see [LICENSE](https://github.com/narfman0/dow4-map-editor/blob/main/LICENSE). Built on [BepInEx](https://github.com/BepInEx/BepInEx). Unofficial fan-made mod, not
affiliated with the game's developer or publisher.
