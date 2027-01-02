<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/nexus.md. Edit the source, then run tools/sync.py. -->

# Nexus Mods pages and announcements

Uploads go out under the owner's login (`narfman00`) and only at his word for that version. By default prepare everything so that he pastes and drops files, and nothing
has to be worked out on the page.

**The only form he gets: every faction zip with the plugin inside, the same files as on GitHub.** The player needs one download per faction plus the BepInEx pack, each page stands alone,
and the owner can upload one faction, pause as long as he likes, and go on in any order. Price: a plugin fix means uploading faction zips again, though one updated faction already brings a player's others
onto the new plugin. The split set (plugin on its own page) is the older form; make it only when he asks for it.

**Folder on `mars`, `~/Desktop/DoW4 Nexus <version>/`:** one `START-HERE.html` on top and one folder per faction (`15 Tyranids/`) with everything for that page: the zip, `description.txt`, `summary.txt`,
`changelog.txt`, `pictures/`. No `--split` zips, no folder for the plugin alone, no second START-HERE, no subfolder named after a form. Why: with two sets side by side he cannot tell which one is meant, and a level
that only told two forms apart is clutter once there is one.

- `rel090/nexus_set_all.py` still writes the older layout (split zips in the numbered folders, the right ones in `with-plugin-inside/`). Rearrange BEFORE copying to `mars`: drop the split zips and their texts,
  move each zip and its texts into its faction's folder, put the plugin-inside START-HERE on top, and take the `../` out of its `src` and `href` paths, since it moved up one level.
- Removing or moving something there later: finish the whole layout in the same step instead of leaving the empty shell of the old one. Stop first if a process has one of the zips open (he may be uploading it).
- Check afterwards on `mars`: one zip per pack, `DoW4Factions.dll` in each, every checksum equal to the published one, no missing picture link. Tell him to close the old START-HERE tab, because its file is gone.

**When he orders the upload through his Firefox on `mars`:** do it from the chat session, never as a pipeline task.

1. Read the state of every page through GraphQL first. Only with the split set: the plugin's page has to be up and gets its new version BEFORE the factions, because they need the plugin of the same version and a
   player would otherwise be told to update to something the site does not have.
2. `scripts/nexus_login_check.py` (`ssh mars 'python3 -' < ...`) opens one page in his own profile through `--marionette`, prints whether his name is in the header, closes Firefox and puts his
   session file back. It refuses while his Firefox is open: ask him to close it, never kill it. Reading a page this way works, without a Cloudflare wall; filling the upload form is untried.
3. GitHub first, then Nexus with the set made from the same tested zips. Afterwards compare version and file size of every page with the set.

## Layout of the split set

- One page for the plugin ("DoW4 Factions", mod 140) and one page per faction, whose zip holds only `packs/<id>/`. Why: an old faction zip can
  otherwise overwrite a newer DLL, a plugin fix is one small upload instead of 15 large ones, and a takedown hits one page.
- Upload the plugin together with at least one faction: Nexus forbids pages without working content.
- Each pack folder carries `needs-plugin.txt`; `plugin/NeedsPlugin.cs` logs it and shows one popup in the lobby when the plugin is older (seen in
  the game). It is not JSON on purpose: the online codes are made from a pack's `*.json`.
- His choices on the live pages: name `<Faction> Faction`, category Customisation, tags Gameplay and AI-Generated Content, file name
  `DoW4<Race> <version>`. `tools/nexus_pages.py` writes these; `--changelog` adds a changelog per page, `--without tyranids` leaves factions out.
  Newest full release to copy: `~/.cache/dow4-build/rel080/`: `texts.py` READMEs, `pack080.py` packs, checks every file against its source and compares with the last release, `run080.sh` zip tests
  (one zip alone, all factions, over the old install, saves), `det.sh` replay from the zips, `tested.py` the "Tested" sentences out of the logs, `release080.py notes|draft|check|publish`,
  `install_ryza.sh`, `nexus_set.py` (set plus changelog since the version on the pages). One before it: `rel070/` (`pack070.py` packs and checks every file against its source, `art070.py`
  checks art that is not in git, `run070f.sh` matches, painter and hull, `loads.sh` old saves, `detf.sh` replay, `release070.py` notes/go). Rules learnt there:
  - **After the freeze never `git rebase origin/main` a pack for a small fix:** it pulls in tables that need a newer plugin. Commit on the frozen commit, merge that
    into `main` with `-s ours` when main already holds the fix, tag the frozen one, and diff every release commit against the first freeze.
  - Leave `loads.sh` and the save steps of these older scripts out: saves and replays of older versions are never tested or mentioned (SKILL.md). What stays: new zips over the last release, each faction once, and the
    replay of the new build against itself.
  - Read the READMEs and notes against what computer players bought in the runs (`spawns.tsv`) and against `ai.json`; "does not buy it yet" goes stale unseen.
  - Look at names in the Army Painter after units were renamed (`"title"` in `mapping.json`).
  - Pictures taken in the first ~10 s of a battle or right after a load are black: `wait` longer before `shot`.
  Older full release with the Nexus set: `~/.cache/dow4-build/release060.py` and `~/.local/share/dow4-archive/releases/0.6.0/` (README one level up: which
  paths to change in a copy; also for `rel070/`, whose load tests still look for `rel060/saves/m060.bytes`, now in `0.6.0/saves/` there): `pack060.py` packs and compares with the last
  release, `zips060.sh` tests (old zips and a save, new zips over them, lobby matches of six, both saves loaded), `check060.py` gives the verdict,
  `nexus_set.py` makes the set. Freeze first: a detached worktree per repo plus a reflink copy of its `out/{models,cards,audio,hud}`.
  An exception in `Player.log` that looks new: run the OLD release in the same match before calling it a regression.

## Making the set

Steps 2 to 5 describe the split set. For the default form take the tested GitHub zips as they are and make only texts, pictures and the copy page (`rel090/nexus_set_all.py`, and the copy-page rule below).

1. Work in a detached worktree of `dow4-factions` `origin/main`; raise the version (csproj and `Plugin.cs`), commit, build once.
2. `~/.local/share/dow4-archive/releases/0.5.0-nexus/pack.sh` (copy it and the scripts named below to a new folder, change the paths) snapshots every pack's `origin/main` tables plus the built art and runs `package_pack.py --split`. Commit and
   push README and CREDITS changes first: they ride in the zips.
3. `compare.py` there lists what differs from the last GitHub zips; explain every changed file before going on.
4. `test.sh` there: all zips unpacked over each other, a six-pack lobby match, then the popup. Put `Follow = <id>` and `FollowEvery = 10` in the
   `[Test]` block, or the camera stays on empty ground and the pictures prove no model.
5. `tools/nexus_pages.py <zips> <out> --notes notes.json` writes a folder per page (zip, description in BBCode, summary, settings, pictures) and
   `START-HERE.html` with copy buttons. Reminders for the uploader go in `notes.json`, never in the page text.
6. `ship.sh` copies the folder to `~/Desktop` on `mars`, his personal computer, and compares checksums. Another machine's desktop only when he names it for that set; remove an older set of ours from wherever it lies. Say plainly at the top of the page and in the report whether the
   set may be uploaded yet: he starts uploading as soon as the folder is there.

- **The page with the copy buttons belongs to the form he is told to upload.** `nexus_pages.py` writes `START-HERE.html` for the split set only, and its texts tell players to install the plugin separately.
  For the zips with the plugin inside replace it with one of its own (model: `~/.cache/dow4-build/rel090/START-HERE-plugin-inside.html`): the faction he wants first on top, then per faction
  name, short text, description and changelog with a button each, settings with the SHA-256 of THAT zip, the pictures, and the link to the page that exists already. Check on `mars` that every picture path resolves,
  that there is one block per pack, and that no text asks for the separate plugin.
- **Pages that are up already, when they change to the plugin-inside form:** remove "DoW4 Factions" from their requirements, leave the BepInEx pack (mod 2) as the only one, and replace the old description, which
  still sends players to the plugin page. Write this into the page's settings block, not only into the chat.
- **Uploading one faction at a time:** the other pages still hold an older version, so a player who uses several needs to know where the new ones are. Offer one line for the description that points to GitHub, and say that
  it holds only once that version is public there.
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
- Claims must match the logs of that release: online play is experimental, players report that it works and we measured none; Windows is untested.
- Credits: Ultimate Apocalypse "with their permission" (the owner has it). The Tyranid pack also names the Tyranid Mod team
  (v0.5b3: most units, and voices) on the page, in README and in CREDITS, by the owner's decision, which replaces an earlier one against it.
  Never write "with their permission" for that team unless he has it.
- Nexus wants the makers' permission, credit does not replace it. List who has not been asked (Relic, Chaos Daemons mod, sculptors) for him, per page, and leave the decision with him.
- For Posts triage, distinguish mod metadata from post access: GraphQL `mod` reads metadata but exposes no comment-thread field. `commentThread` IDs are not mod IDs (154 returned unrelated content for mod 154, and its mod UID returned `NOT_FOUND`). Public `searchComments` can return results for a single word (`Magnus`), but known text from the Posts tab was not found (`Connection Error 32` returned zero); don't treat zero as no posts or assume the index covers mod Posts. Check against a known comment before scheduling any poll. If a clean browser is Cloudflare-challenged, use the user's attached page capture for manual triage and verify a notification or other authorized intake before offering unattended monitoring.
- Ultimate Apocalypse is a collection: its permission does not settle the work of the mods inside it. Its own credits (`UltimateApocalypse_THB/Locale/English/
  Apocalypse- Credits.ucs`) name the makers. Three of them matter most: the Tyranid Mod team (a separate required mod, refused Unification the right to bundle it),
  the Chaos Daemons and Inquisition Daemonhunters mods (finished or made by people of Team Thudmeizer, who make the Unification mod), and Kekoulis
  (Unification's modeller, earlier on UA). Check those before any page says "with their permission".
- Who exported a DoW1 model stands in its file: chunk `DATAFBIF` of `.whm`/`.whe` holds user name and date. That is the last exporter, not proof of authorship.
  Table for every shipped 0.5.0 model: `~/.local/share/dow4-archive/releases/0.5.0-nexus/provenance-0.5.0.tsv`.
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

- The Nexus set holds EVERY faction, Tyranids included, each with texts and pictures. Before handing it over compare its folders with the list of packs: a faction missing without a word is a fault.
- The plugin's takedown: he deals with support himself and publishes as he sees fit. Do not bring it up or advise against publishing.
- Art in the packs: ONLY the Tyranids pack drops the Tyranid Mod's models, buildings and voices, in the release that `dow4-factions/docs/status.md` names (Vikunja #68); art from Ultimate Apocalypse and the old games stays in all packs. Do not widen this again: Daemons, Death Guard and Emperor's Children (Fulgrim and Mortarion included) are settled too, so do not raise their art or permissions in reports.
- Do not bring Nexus up in reports, questions or reminders of your own accord. When he asks for the Nexus files of a version, make the set and name it in that
  report only: it is an order for the files, the upload is his. Script for the whole set: `~/.cache/dow4-build/rel090/nexus_set_all.py`; it also writes the texts for zips with the plugin inside.
  What may lie in the folder and how: "Folder on `mars`" at the top of this file.
- "Are the zips ready?", "is X there?": list the folder on `mars` by NAME and compare with the release files, then answer yes or no first. A count of zips does not show that a given faction is among them.
- Appeals go by email to support@nexusmods.com (Community Management), not by DM to the moderator: help.nexusmods.com article 27, sections
  "Complaints Regarding Moderation" and "File Moderation". The owner has to supply evidence; Nexus may delete without notice.
- Never dispute it in public (comments, forum, Discord): that alone can bring a warning or ban. A misleading appeal counts as a severe infraction, so claim
  only what the zip's file list proves and do not write "false takedown" about packs that hold third-party art.
- The plugin zip holds code and texts only, no art: appeal that page by itself.
- Page state: GraphQL `mod(...)` answers `NOT_FOUND` for a page taken down; it does not tell deleted from hidden.
- **"Should I upload version X?"** Only when he asks. Check first, then answer yes or no in the first sentence: 1. Is a newer version due within a day, or does X have a known fault that the next one repairs? Then suggest waiting,
  since every upload means all pages by hand. 2. Is that version public on GitHub, where the descriptions point? 3. Name the faction's folder (`15 Tyranids`) and say that the order is free;
  only the split set needs the plugin's page first.
  Once he has said that he publishes, the question is closed: hand over the files. To list the live pages use the game filter alone and page with `offset`: one answer holds fewer entries than `totalCount`, whatever `count` says.

## Fewer clicks

He finds the page forms tedious. **Updates of pages that exist go through the official v3 API, at his word for that version** (`https://api.nexusmods.com/openapi.yaml`; done for 0.9.0, 14 pages in six minutes, no error):

- `scripts/nexus_upload.py <mod number> ...`, run ON `mars` beside the set (it has the key `~/.config/dow4/nexus.key` and the line: about 20 MB/s). Change `V`, `SET`, `ST` and give it a fresh `sha.json`
  ({zip name: sha256 of the published zip}). Per page: upload in parts, new version of the EXISTING main file (old one archived, page version follows), BepInEx pack as the only requirement, summary,
  description, changelog. Finished steps are noted in `~/.cache/dow4-nexus/`, so a restart repeats nothing; it stops at the first error.
- One page first, compare it from outside (GraphQL: version, file size, texts), then the others. Look at a page he made himself before that and copy its settings.
- The changelog call only ever ADDS text: send each version once, and only versions the page does not have yet (`GET /mods/{id}/changelogs`).
- New files read "unverified" until Nexus has scanned them (minutes to longer); wait for "cleared" before calling it finished.
- `requests` is on `mars`; the id in the API is not the number in the address (`GET /games/warhammer40000dawnofwariv/mods/<number>` gives it).
- **Pictures:** the API cannot change them; the page `/games/<game>/mods/<n>/edit/media` in his Firefox can (`scripts/nexus_gallery.py`, done for five pages of 0.9.0). Needs his word, because his Firefox has to be closed and
  started again with `--marionette` (close its window through KWin, leave the separate `google-messages` Firefox alone, note the open tabs, afterwards quit it and start it normally with those tabs).
  - Uploads and deletions count AT ONCE, the Save button plays no part. Back up the old pictures first. Delete with the checkboxes and "Delete selected", and wait for the `media/save` request:
    single deletions in quick succession vanish from view and mostly never reach the server.
  - Two files go up at a time, so neighbours can swap places; harmless, his own pages have that too. So check a finished gallery by picture CONTENT (small grey copies against the files), not by position, and look which
    picture became the thumbnail.
  - One page takes one to two minutes: start a row of pages as a background job, not in an `execute_code` cell (cut off after 300 s). When a call is cut off, the script on `mars` goes on by itself: wait for it and read the
    state of each page before starting anything again, or two runs work on one gallery.
  - **Compare new with online pictures BEFORE promising new ones:** for 0.9.0 nine of fourteen sets were the same as the 0.5.0 pictures.
  - Firefox on and off: `scripts/firefox_marionette_on.sh`, afterwards `firefox_marionette_quit.py`, then `firefox_marionette_off.sh` (edit its tab list); all sent over ssh to `mars`. Read his open tabs first.
  - Adding without deleting: `scripts/nexus_add_pictures.py`. "Set as thumbnail" also moves the picture to the front of the gallery.
  - The four other Chaos avatars with their buildings went online on 2027-01-01 as pictures 17 and 18 (files: `~/.cache/dow4-build/rel090/avatar-pictures/`), cut from the approval films (1280x720, `delogo` over our caption).
    They are NOT in the pack repos' `docs/` yet, so `nexus_pages.py` does not know them: put them there before the next set is built, or they fall out of it.
- No call creates a page or sets pictures, tags or permissions: that needs the website in his logged-in browser. Updates of existing pages can
  therefore be scripted whole, first uploads only in part.
- The key is his secret: he stored it himself (`read -rsp` into the file, mode 600). Never print it, never ask for it in chat, and do not copy his browser's cookies.

## Discord post

- Check first which pages are live and at which version (GraphQL, `gh release list`): link only those, name the rest as on the way, and say so above
  the post. A version he names may exist on Nexus and not on GitHub.
- One code block to copy, under 2000 characters: bold title, what it is in two sentences, what to install first (BepInEx pack, plugin), the
  factions as a list, one line on unpacking, one on its limits. Links as `[Name](<url>)`: the angle brackets stop a preview per link.
