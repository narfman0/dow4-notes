<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Where the game is

- Two installs: host `9900x` (Fedora, Proton; the player's machine) and a test copy on `ai` (`~/dow4-test`, see
  `references/test-speed.md`). `9900x` is off the network and the owner does not expect it back: check that it
  answers before planning anything on it, and do the work on `ai` instead of waiting for it. Every `9900x` path or
  recipe below assumes it is up.
- Game root: `~/.local/share/Steam/steamapps/common/DawnOfWar4` (Steam app 2272360);
  the exe, `GameAssembly.dll` and `DawnOfWar4_Data/il2cpp_data/Metadata/global-metadata.dat`
  sit one level down in `DawnOfWar4/DawnOfWar4/`. Scratch prunes the patched Cpp2IL
  build: re-clone, patch, `dotnet build Cpp2IL/Cpp2IL.csproj -c Release -f net9.0`
  (~5 s), run `dotnet .../Cpp2IL.dll ... --output-to <dir>`.
- Proton prefix: `~/.local/share/Steam/steamapps/compatdata/2272360/pfx/drive_c/users/steamuser/`
  - `AppData/LocalLow/KingArt GmbH/DawnOfWar4/Player.log` logs every scenario load
    (`Starting scenario: <id>`, each ECS SubScene). Read it before guessing.
  - `Documents/DawnOfWar4/` holds saves, settings, replays.
- Treat the install as read-only unless the user says otherwise: he plays
  online, and installing BepInEx changes the game folder.
