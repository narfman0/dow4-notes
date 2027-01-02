<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/zip-layout.md. Edit the source, then run tools/sync.py. -->

# Faction zips: one folder each, the newest copy of the plugin runs

From 0.8.0 on a GitHub faction zip unpacks to `BepInEx/plugins/DoW4Eldar/` (name of the zip): a copy of the plugin and `packs/eld/`. All copies have the
same plugin id. BepInEx runs the highest version only (log: `Skipping [...] because a newer version exists`, seen with both folder orders) and that copy
loads the packs of all folders. Code: `plugin/PackFolders.cs`; its rules without the game: `tools/pack_folders_check.sh`.

- **How BepInEx picks the copy:** it reads id, name and version from the `[BepInPlugin(...)]` attribute inside each DLL (metadata only, nothing is run), groups by id and loads the highest
  version. File name, folder and the DLL's file version do not count, so the constant in `Plugin.cs` is the one that decides. Within one release all copies are the same DLL, so it does not matter which runs.
- A pack found twice: higher `needs-plugin.txt`, then beside the running DLL, then first folder by name; the log says `found twice`.
- `plugins/DoW4Factions/` is the plugin alone, packs without a DLL (Nexus set `--split`, our test scripts, everything up to 0.7.0) and ALL files the
  plugin writes or reads for tests, whichever copy runs. `factions.log` has a line `running from <folder>`.
- **Never ship a pack from `main` with an older plugin than its tables were written for.** An unknown value in `effects.json` (a new `"when"`, for example) makes the older plugin drop the pack's WHOLE file, not only that
  line, so every effect is gone without a crash. A pack that is meant to go out on the published plugin is tested with that very DLL, compared by checksum; new keys in the other packs go on the next release task as "needs the
  newer plugin". With several factions installed the newest copy runs, so only the zip's own DLL matters.
- Stand-ins in `DoW4Factions/packs/<id>/*/override` stay in use for a pack that lies elsewhere without an `override` folder of its own (not Tyranids).

**Trap:** `main` keeps the last release's version number. A leftover faction folder in a sandbox or in the owner's game can therefore run IN PLACE of the
DLL under test, and nothing looks wrong but the checksum. `boxmatch.sh`, `determinism.sh`, `online_lobby.sh` and `release_test.sh` clear such folders
(`clear_factions` in `tools/box_wait.sh`), `testrun.sh` refuses beside them, `playtest.sh` puts them aside and `undo.sh` brings them back. A new script
that installs the plugin has to do one of these. Checkouts from before 2027-01-01 do not.

**Texts:** a faction zip needs only BepInEx, on Nexus too (default form there: `references/nexus.md`); only the split set needs the plugin beside it. New unit sections in a pack README must not say "needs the shared plugin X" or
"update both together": that contradicts the install section and sends players looking for a second download. Before a release:
`git grep -n -i 'needs the shared plugin\|update both together' origin/main -- README.md` in every pack repo.

## Staging a release for the owner's own test

"Staged" means that he can play it and that publishing is one word away. Staging is not publishing. After the zip tests and BEFORE the hand-in for review, so that the reviewer covers it; repeat a step when a zip changes:

1. **Install** the exact final zips in the installed game on `mars`, his personal computer, or on the machine he names for it (`ryza` at times; then say that `mars` keeps its version), no game running there, compared file by file with the zips.
   A play version lies there as ONE folder `DoW4Factions/`, the zips bring a folder per faction: put the old folder aside as `~/.local/share/dow4-playtest/before-<YYYYmmdd-HHMMSS>/`, never leave it beside the new ones. `undo.sh`
   refuses while new folders lie there, so write the command that really brings the old state back, try it on a made-up folder and give it to him. Settings, saves and his other plugins stay.
   Look first what is in `BepInEx/plugins` and, on `ryza`, whether the Steam folder is a link into `~/dow4-test` (then make sure that no sandbox run picks the files up or clears them). Do not start
   the installed game for him.
2. **GitHub drafts** in every repo: zips and notes, pre-release, target = the frozen commit, each asset downloaded again and compared. A draft makes no tag and only he sees it. The publish script then
   only turns drafts into releases, on his word.
3. **Nexus set**, when he asks for it, on the desktop of `mars` unless he names another (`references/nexus.md`), with every faction.
4. Check `df -h ~` first: zips, drafts and set together take about 9 GB.
   Pack code and tables from `origin/main`, never from what lies in the main checkouts: workers push from worktrees, so those are dozens of commits behind and new units are missing from their tables without an error.
   Only the built art (`out/`, for the Tyranids `out/override`) comes from the main checkouts, since it is in no repository.
5. Report "ready to publish". First sentence: it is installed on `mars` and he can test it now. Then the one word that publishes it, two or three things worth a look in a short test, what no match has shown, and for Nexus
   the folder to use and that factions can go up one by one. Left out, each of these comes back as a question of his. Until he has tested, keep that machine free (skill `hermes-host-admin`,
   `references/task-pipeline.md` "The owner tests on a machine the workers use").

## Publishing at his word, and what follows

1. Before it: read ALL comments on the release card (other workers leave findings there) and the log of his own test match. A known fault that the release ships is told to him before publishing, with
   the pick "publish, repair in the next version" and one phrase that holds the release. Do not slip an untested repair into the build he tested.
2. Card approved and no word against it since: run the script's `check`, then `publish`. Then look from outside, without login, that every repo has the release, its zip and the pre-release mark.
3. Put a known fault into the notes' "Known limits" AFTER publishing, because the script refuses a draft whose text differs. Verify the edit with `gh release view --json body`: the public API can still show
   the old text right after the edit.
   GitHub repo descriptions carry no version number and no release state ("no release yet"): they are set by hand (`gh repo edit <repo> -d`) and go stale unseen. Every released faction reads
   `<Faction> faction for Dawn of War IV skirmish (DoW4 Factions pack; the release zip holds plugin, models and voices)`; change a pack's description to that at its first release.
4. `docs/status.md` on `main` from "staged" to "published", with the known fault and its task; release task to Done with what was seen.
5. Comment on EVERY running card that the freeze of `main` is over, that the next version begins, and which machine is free again. Cards told "push nothing until it is published" do not notice it by themselves.
6. Remove the release worktrees one by one with `git worktree remove` (no `--force`) after checking that nothing in them is unpushed. The folder also holds a symlink to the real `dow4-mods`: delete the
   link only, never the folder recursively. `cd` out of it first, or later commands start in a folder that is gone.
7. Report: the link, what passed, what is not proven, the known fault, and which version lies on each of his machines.

## Releasing one faction on a new plugin version, the others stay

The other factions keep their version on GitHub and Nexus, but whoever has them beside the new one runs them on the NEW plugin, because the highest version wins. So this is a small upload, not a small test:

1. Two zips: the faction with the new plugin inside, and the plugin alone for `dow4-factions`, so that source and DLL match and players without that faction get the repair too.
2. Test the faction alone, and beside the PUBLISHED zips of all others (not their `main`): each once in the lobby and once in a match, 0 plugin faults.
3. Notes: what the new plugin repairs reaches the player's other factions as well; online both sides need the same plugin version, so both install the new faction or neither does.
4. Unfinished `plugin/` work of other tasks stays on a branch until this build has frozen `main`; tell those cards at once. Otherwise freeze the last reviewed commit.
5. Nexus: only that faction's page. New pictures need his Firefox (`references/nexus.md`), so ask for that in the same message as the go.

## A preview in his own game before the zips exist

When he wants to play before the release build is through ("install it now"), offer and use `tools/playtest.sh` (to `mars`), in two steps so that it can be checked in between:

1. **Plugin:** set `PLUGIN=<checkout>` to the one the release worker built, and compare the DLL's sha256 with the `build.txt` of a run that passed. `build/` in the main checkout can be a day old, and the
   version number does not show it, because `main` keeps the last release's.
2. Run it WITHOUT `INSTALL=1`. It fills `~/.local/share/dow4-playtest/next` and never sends `override` folders, so the Tyranids keep the art of his last install and a new creature has none:
   `rsync -aL --delete ~/workspace/dow4-tyranids/out/override/<kind>/ mars:.local/share/dow4-playtest/next/packs/tyr/<kind>/override/` for `models`, `cards`, `audio` and `hud`.
   The same holds for his local stand-ins in the other packs (Hammerhead, Immolator, Exorcist, Soul Grinder, Falcon, Fire Prism): after a change of sizes or tables copy their `out/override` files over as well,
   else these vehicles keep the old size in his game. They never go into a zip.
3. Check that what he wants to see is there. In every pack with an avatar the files are called `avatar.tyrm` and `belfry.tyrm`, whatever the unit's name is; the Norn is `norn_emissary`.
   A check that reports 0 names looked at has checked nothing.
4. `bash ~/.local/share/dow4-playtest/install.sh` there (it refuses while a game runs). Then look that the newest `before-*` folder holds the version he had: the script keeps only the last three by NAME, so a
   name without the year sorts wrong after New Year and the fresh backup is the one deleted. A lost backup can be made again from the release zips, compared with their `SHA256`.
5. A `DawnOfWar4.exe` on `mars` is not proof that he plays: a sandbox run has `gamescope --backend headless`, `dow4-away` or `~/dow4-test` in its process tree. His own game writes
   `BepInEx/LogOutput.log` in the Steam folder; look at its time before you say that the game started or the preview loaded.
6. Tell him what runs there by itself and gives way when he opens Steam, what the final zips will change against the preview, two or three things worth a look, and the way back (`undo.sh`).

## A player says a faction does not start

"Clean an install and verify" means: the PUBLIC zip, installed the way a player does it, in a sandbox. Never clean or start the owner's own game for it.

1. **The download first, no game needed:** fetch the zip without login from the public API (`api.github.com/repos/narfman0/dow4-<race>/releases/tags/<v>`), compare its digest, compare the size with the Nexus file
   (GraphQL `modFiles`), and look for what only Windows minds: path length, forbidden characters, names that differ only in case. Strict JSON parsers reject `effects.json` because of its comments; the plugin allows them.
2. **Start it as he does.** Every stock map has Space Marines on slot 1, so picking a faction there is a change of donor: `LobbySlots= LobbyClicks=1:<id>` on a STOCK map (`HiveCity_HighStratum_mp_2p_01`,
   `Iceland_FrozenTombs_mp_2p_01`), `HumanPlayer=true`, request with `"mode":"lobby","holdLobby":30` and without `"fast"`. Without `holdLobby` the match starts 4 s after the lobby opens, before the clicks are through.
   Proof: `lobby clicks: row 1 picks ...` in `factions.log`, then `phase Running`, then `census` lines with `pack <id> model ...`. A release run with `LobbySlots=` on OrkTest proves none of this.
3. **Leftovers a player can have**, each as an overlay zip before the public one in `RELEASE_ZIP`: the layout of the last version that was on NEXUS (its players skip the GitHub versions in between), and for Tyranids the
   standalone plugin up to 0.2.0, which has the same folder name `DoW4Tyranids` as the new zip, so unpacking over it mixes two plugins. Withdrawn zips: tables from the tag (`git archive <tag> pack`) plus the plugin zip of that version;
   old plugins lie in `mars:~/dow4-old-plugins-*`.
4. **A BepInEx that has never run** needs a sandbox of its own: `sandbox.sh setup ~/dow4-test/<box> ~/dow4-test/game`, take out `BepInEx/{interop,unity-libs,cache,config,plugins}`, make `config` and `plugins/DoW4AutoPlay` again, copy
   the `prefix` of `box1` and delete the game's own folders in it (`LocalLow/KingArt GmbH`, `Documents/DawnOfWar4`), then `DOW4_BOX=<it> DIRECT=1`. The other sandboxes hold finished `interop` files and the map plugin, so "clean
   BepInEx" in release notes does not mean a first start. Recipe written down before such a run had finished: check the result before relying on it.
5. Meanwhile give him a text to send to the player: delete the faction's folder and its old one under `DoW4Factions/packs/`, unpack again; if it still fails, `BepInEx/LogOutput.log`, `plugins/DoW4Factions/debug/factions.log` and WHERE it stops
   (not in the list, hangs while loading, crash). Say that our runs are on Linux, so a fault of Windows alone stays unseen, and keep a suspected cause apart from a proven one.

## Testing zips

- While a release check waits in the line, look at it every few minutes: "waiting for the sandbox" with `--status` showing the machine free is a fault, not a queue (`references/test-speed.md`, "Waiters but no game running").
  The frozen release checkout keeps its OLD queue scripts, so a repair of them on `main` does not reach it.
- Update test = the new zips unpacked over the last version, each faction listed once; the lobby list is enough, no match, no old saves. People wait for a release: run the replay check early, and drafts, texts and the Nexus set beside the tests.
- A forced end of a game in the sandbox can leave `winedevice.exe` and a `steam-runtime-supervisor` of `box1`; Steam then answers every launch with `AppError_16` ("never started"). Check that they belong to your own run, end the supervisor, start again.
- The Nexus set needs `package_pack.py --split --out <dir> <14 pack worktrees>` first, plus the GitHub plugin zip in the same folder.
- The order `mouse` in a script needs the transport drawn and the camera at rest: wait a second after `look` and `spawn`. `mouse: #... is not drawn` in the log = the test's fault, not the plugin's.

- Draft first with the script that also publishes, and give it a read-only `check` that runs the same conditions: a publish step that was never tried fails at the worst moment.
- A save test that ends in the last loaded battle runs on to `maxSeconds`: set that close to the script's length, other sessions wait for the box.
- "Is the installed game running on `ryza`?": look for `^[A-Z]:.*DawnOfWar4.exe` without `box1` in it. Steam's wrapper processes carry the installed path for sandbox runs too.
- `hurt` on a building lasts ~10 s before it heals past 0.5: hurt it again before every picture of its fire. A flame rises ~2 m, so measure a fire's place against the model over that height.
- `RELEASE_ZIP="<a.zip> <b.zip> ..."` with `box_away.sh` / `release_test.sh` unpacks several in that order: releases of two versions, or an overlay zip with a
  save (`BepInEx/plugins/<folder>/packs/<id>/save.bytes`, `LoadSave=true`). The save has to lie in the copy of the pack that is used.
- The run folder holds `zips.txt`, `dll.sha256` (every copy), `installed.txt` (packs with versions); `LogOutput.log` says which copy ran.
- All 15 factions are gigabytes: `DOW4_BOX=~/dow4-test/box1` keeps that run on `ryza`.
- Throwaway versions: copy the tree, change the version in the csproj AND `Plugin.cs`, build, run `package_pack.py` from the copy with a `dow4-mods` link
  beside it (text check). Never raise the version on `main` for a test.
- The zip's name comes from the repository folder's name: pack worktrees must be called `dow4-<race>` (put them into a folder of their own).
- In runs of release zips the game's telemetry dialog covers the lobby pictures (both machines); the opened faction lists (`FactionLists=true`) lie above it.
