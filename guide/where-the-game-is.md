<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Where the game is

- Two installs: host `mars` (= `9900x`; Fedora, Proton; the owner's personal computer) and a test copy on `ryza` (= `ai`; `~/dow4-test`, see
  `references/test-speed.md`). **What is meant for him (files on "the desktop", a version to play) goes to `mars`** unless he names another machine:
  only what he will use, in ONE form, one folder per page or faction. Take alternative sets, old versions and leftover folders away instead of warning about them.
  Tests never touch his mods: each test copy has its own plugins, settings and saves, and shares only the big game files (links) and Steam.
  `mars` can drop off the network: check that it answers before using it for files. Every `mars` path or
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
  online.
