<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/nexus.md. Edit the source, then run tools/sync.py. -->

# Nexus Mods pages and announcements

Uploads go out under the owner's login (`narfman00`) and only at his word for that version. By default prepare everything so that he pastes and drops files, and nothing
has to be worked out on the page. GitHub zips keep the plugin inside; the Nexus set does not.

**When he orders the upload through his Firefox on `9900x`:** do it from the chat session, never as a pipeline task.

1. Read the state of every page through GraphQL first. The plugin's page has to be up and gets its new version BEFORE the factions: they need the plugin of the same version, and a player
   would otherwise be told to update to something the site does not have. Plugin page down: hold the factions and ask him.
2. `scripts/nexus_login_check.py` (`ssh 9900x 'python3 -' < ...`) opens one page in his own profile through `--marionette`, prints whether his name is in the header, closes Firefox and puts his
   session file back. It refuses while his Firefox is open: ask him to close it, never kill it. Reading a page this way works, without a Cloudflare wall; filling the upload form is untried.
3. GitHub first, then Nexus with the set made from the same tested zips. Afterwards compare version and file size of every page with the set.

## Layout

- One page for the plugin ("DoW4 Factions", mod 140) and one page per faction, whose zip holds only `packs/<id>/`. Why: an old faction zip can
  otherwise overwrite a newer DLL, a plugin fix is one small upload instead of 15 large ones, and a takedown hits one page.
- Upload the plugin together with at least one faction: Nexus forbids pages without working content.
- Each pack folder carries `needs-plugin.txt`; `plugin/NeedsPlugin.cs` logs it and shows one popup in the lobby when the plugin is older (seen in
  the game). It is not JSON on purpose: the online codes are made from a pack's `*.json`.
- His choices on the live pages: name `<Faction> Faction`, category Customisation, tags Gameplay and AI-Generated Content, file name
  `DoW4<Race> <version>`. `tools/nexus_pages.py` writes these; `--changelog` adds a changelog per page, `--without tyranids` leaves factions out.
  Newest full release to copy (GitHub and Nexus): `~/.cache/dow4-build/release060.py` and `rel060/`: `pack060.py` packs and compares with the last
  release, `zips060.sh` tests (old zips and a save, new zips over them, lobby matches of six, both saves loaded), `check060.py` gives the verdict,
  `nexus_set.py` makes the set. Freeze first: a detached worktree per repo plus a reflink copy of its `out/{models,cards,audio,hud}`.
  An exception in `Player.log` that looks new: run the OLD release in the same match before calling it a regression.

## Making the set

1. Work in a detached worktree of `dow4-factions` `origin/main`; raise the version (csproj and `Plugin.cs`), commit, build once.
2. `~/.cache/dow4-build/nexus/pack.sh` snapshots every pack's `origin/main` tables plus the built art and runs `package_pack.py --split`. Commit and
   push README and CREDITS changes first: they ride in the zips.
3. `compare.py` there lists what differs from the last GitHub zips; explain every changed file before going on.
4. `test.sh` there: all zips unpacked over each other, a six-pack lobby match, then the popup. Put `Follow = <id>` and `FollowEvery = 10` in the
   `[Test]` block, or the camera stays on empty ground and the pictures prove no model.
5. `tools/nexus_pages.py <zips> <out> --notes notes.json` writes a folder per page (zip, description in BBCode, summary, settings, pictures) and
   `START-HERE.html` with copy buttons. Reminders for the uploader go in `notes.json`, never in the page text.
6. `ship.sh` copies the folder to `~/Desktop` on `9900x` and compares checksums. Say plainly at the top of the page and in the report whether the
   set may be uploaded yet: he starts uploading as soon as the folder is there.

- After the test, text changes only, with the SAME DLL: pack again without building and compare with the tested zips by CRC.
- Other sessions put new art into the set and the desktop folder too: compare CRCs and times again before calling the set "the tested one".
- After changing the folder, tell him to reload `START-HERE.html`: an open tab keeps handing out the old text.

- GitHub zips of the same version: `github_zips.py` there makes them from the finished Nexus zips (plugin and repository README added), so both
  places carry the same tested files; `ghcheck.py` compares. Publish with a copy of `~/.cache/dow4-build/release050.py` (`notes`, then `go`), tagging
  the commit the DLL was built from, not today's main. Its uploads take ~1 min a pack: run it in the background and wait on the job. A
  `pgrep -f` loop matches its own command line and never ends.

## Page text

Keep the shared plugin README, Nexus description and ZIP loader-only: short install steps and links to the pack pages, not rosters, screenshots, conversion instructions or pack credits. Put authoring details in the developer docs. The pack ZIPs carry their own credits, with `docs/pack-credits.md` as fallback. Inspect the actual plugin ZIP and its bundled README before reporting what a release ships.

- Summary at most 350 characters. Install steps, known limits, what was tested and where, credits, AI disclosure, fan-project line.
- Claims must match the logs: online play is experimental and unplayed, saving is untested, Windows is untested.
- Credits: Ultimate Apocalypse "with their permission" (the owner has it). The Tyranid pack also names the Tyranid Mod team
  (v0.5b3: most units, and voices) on the page, in README and in CREDITS, by the owner's decision, which replaces an earlier one against it.
  Never write "with their permission" for that team unless he has it.
- Nexus wants the makers' permission, credit does not replace it. (Looking for complaints: mod descriptions are readable through GraphQL, but its `searchComments` returns 0 even for
  "tyranids", so a zero there proves nothing; Nexus pages, Reddit and ModDB block the browser, and Steam's forum search blocks after about ten quick searches.) List who has not been asked (Relic, Chaos Daemons mod, sculptors) for him, per
  page, and leave the decision with him.
- Ultimate Apocalypse is a collection: its permission does not settle the work of the mods inside it. Its own credits (`UltimateApocalypse_THB/Locale/English/
  Apocalypse- Credits.ucs`) name the makers. Three of them matter most: the Tyranid Mod team (a separate required mod, refused Unification the right to bundle it),
  the Chaos Daemons and Inquisition Daemonhunters mods (finished or made by people of Team Thudmeizer, who make the Unification mod), and Kekoulis
  (Unification's modeller, earlier on UA). Check those before any page says "with their permission".
- Who exported a DoW1 model stands in its file: chunk `DATAFBIF` of `.whm`/`.whe` holds user name and date. That is the last exporter, not proof of authorship.
  Table for every shipped 0.5.0 model: `~/.cache/dow4-build/nexus/provenance-0.5.0.tsv`.
- AI policy: code or assets made mostly by AI need the tag "AI-Generated Content"; ask him to check the disclosure wording.
  Rules: help.nexusmods.com articles 28 (file submission) and 180 (AI).

## After he uploaded

Read the live pages through GraphQL (`mod(modId, gameId: 10934){name summary description status tags{name}}`, `modFiles`) and compare with the
set: text, version, file size. A difference is either a stale paste or his own edit: report it, never overwrite it unasked, and carry his edits
back into the generator. `modRequirements` shows only the old page-level list, so an empty one does not prove that requirements per file are missing.

## Takedowns and appeals

- Permission, as the owner states it (this replaces the doubts under "Page text"): he has a message from the Ultimate Apocalypse team giving the OK, and UA had
  the Tyranid Mod team's OK. Treat that as settled and do not reopen it. Nothing was taken from Unification itself, and a maker who also worked on
  Unification does not make a model Unification's: never present such a link as a claim it has on our packs.

- Tyranids (owner, 2026-12-30): released on GitHub like every pack, NOT updated on Nexus, their page there stays hidden. ONLY the Tyranids pack drops the Tyranid Mod's models, buildings and voices, in the release that `dow4-factions/docs/status.md` names (Vikunja #68); art from Ultimate Apocalypse and the old games stays in all packs. Do not widen this again: Daemons, Death Guard and Emperor's Children (Fulgrim and Mortarion included) are settled too, so do not raise their art or permissions in reports.
- He waits for Nexus to answer his appeal (2026-12-31): do not bring Nexus up in reports, questions or reminders until he does.
- Appeals go by email to support@nexusmods.com (Community Management), not by DM to the moderator: help.nexusmods.com article 27, sections
  "Complaints Regarding Moderation" and "File Moderation". The owner has to supply evidence; Nexus may delete without notice.
- Never dispute it in public (comments, forum, Discord): that alone can bring a warning or ban. A misleading appeal counts as a severe infraction, so claim
  only what the zip's file list proves and do not write "false takedown" about packs that hold third-party art.
- The plugin zip holds code and texts only, no art: appeal that page by itself.
- Page state: GraphQL `mod(...)` answers `NOT_FOUND` for a page taken down; it does not tell deleted from hidden.

## Fewer clicks

He finds the page forms tedious. What the official v3 API offers (`https://api.nexusmods.com/openapi.yaml`; read, not used yet):

- With his personal key (header `apikey`): new files by multipart upload (`/uploads/multipart`, finalise, `POST /mod-files`), new versions
  (`POST /mod-files/{id}/versions`, also the `Nexus-Mods/upload-action` GitHub action), summary and description (`PATCH /mods/{id}`), changelogs,
  requirements per file (`PUT /mod-file-versions/{id}/dependencies/ranges`).
- No call creates a page or sets pictures, tags or permissions: that needs the website in his logged-in browser. Updates of existing pages can
  therefore be scripted whole, first uploads only in part.
- The key is his secret: have him store it, never ask for it in chat, and do not copy his browser's cookies.

## Discord post

- Check first which pages are live and at which version (GraphQL, `gh release list`): link only those, name the rest as on the way, and say so above
  the post. A version he names may exist on Nexus and not on GitHub.
- One code block to copy, under 2000 characters: bold title, what it is in two sentences, what to install first (BepInEx pack, plugin), the
  factions as a list, one line on unpacking, one on its limits. Links as `[Name](<url>)`: the angle brackets stop a preview per link.
