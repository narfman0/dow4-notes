<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Finding mods and news

- nexusmods.com pages hit a Cloudflare wall. Use the public GraphQL API
  instead: POST `https://api.nexusmods.com/v2/graphql`, game domain
  `warhammer40000dawnofwariv`, game id 10934. `mods(filter, count, offset)`
  caps at 20 per page when `description` is requested; `modFiles(modId, gameId)`
  lists files. Downloads need a login. To search, page through ALL mods with only
  `filter: {gameDomainName: [{value: "warhammer40000dawnofwariv", op: "EQUALS"}]}`
  (`count` 20, `offset` += 20 until `totalCount`) and match name + summary locally: a `name`
  WILDCARD filter returned 0 for mods that exist, which reads as "nobody made this".
  Then `mod(modId, gameId){description createdAt downloads}` for the full page text.
- Write curl output to a file and parse the file; terminal output truncation
  breaks large JSON.
- Official announcements: Steam `ISteamNews/GetNewsForApp` and
  `store.steampowered.com/events/ajaxgetpartnereventspageable` for appid 2272360.
- Community wiki with datamined map stats: `dawnofwar4.wikitactics.com`.
- `github.com/NewbornAI/DoW-study` (MIT, Patch 2): code-read notes on combat math, AI, economy,
  pathfinding, performance, with class/method names (addresses go stale per patch; mostly untested
  in game, partly AI-written: spot-check against our dump). Reviewed 2026-12-25; what we took, where it
  went and what is tested: `dow4-factions/docs/dow-study.md`. Its retreat-fix and AI designs were not adopted.
- Lobby starts crash with `DoW4Tyranids` installed (vanilla Labyrinth 6P dies in loading, `PrewarmPoolsTask`
  last; fine without it; OrkTest lobby and direct starts fine). Move the plugin aside for lobby tests of other
  maps until fixed (dow4-tyranids roadmap "Known issue").
- Open-source plugins worth reading for hook points: `ajfdv/DoW4-debug-UI`,
  `Uriel1339/dow4-schemepicker`, `skandranon89/dow4-tactical-pause`.
- Several GitHub "trainer" / "mod menu" / "ping guard" repos look like
  malware bait. Do not download from them.
