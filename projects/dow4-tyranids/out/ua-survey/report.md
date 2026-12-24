<!-- Copy of ~/workspace/dow4-tyranids/out/ua-survey/report.md. Edit the source, then run tools/sync.py. -->

| race | squads | inf / hero / monster / vehicle / air / titan | unit models (load ok) | biped rigs | clips fill by name | models using XREF clips (unresolved clips) | bones med / max | tris med / max | structure models (ok) | art from base game / mods |
|---|---|---|---|---|---|---|---|---|---|---|
| Chaos Space Marines | 43 | 15 / 9 / 5 / 12 / 1 / 0 | 46 (45) | 35 | 44 of 45 | 24 (53) | 66 / 174 | 5819 / 39456 | 17 (17) | 23 / 40 |
| Chaos Daemons | 50 | 14 / 8 / 18 / 6 / 1 / 2 | 45 (45) | 32 | 39 of 45 | 3 (0) | 63 / 136 | 4360 / 22066 | 13 (11) | 2 / 56 |
| Dark Eldar | 34 | 12 / 4 / 1 / 9 / 1 / 7 | 38 (38) | 14 | 35 of 38 | 4 (0) | 58 / 386 | 3861 / 121567 | 15 (15) | 30 / 23 |
| Eldar | 49 | 16 / 5 / 2 / 21 / 1 / 4 | 55 (55) | 37 | 54 of 55 | 33 (39) | 63 / 194 | 4686 / 15498 | 19 (18) | 23 / 50 |
| Imperial Guard | 56 | 15 / 9 / 0 / 29 / 3 / 0 | 51 (49) | 29 | 46 of 49 | 20 (29) | 70 / 178 | 4579 / 33818 | 21 (21) | 22 / 50 |
| Inquisition Daemonhunters | 50 | 22 / 4 / 0 / 17 / 3 / 3 | 41 (40) | 18 | 37 of 40 | 8 (5) | 78 / 240 | 5052 / 48179 | 19 (17) | 5 / 54 |
| Sisters of Battle | 35 | 11 / 9 / 6 / 7 / 2 / 0 | 38 (36) | 31 | 32 of 36 | 7 (0) | 76 / 230 | 5373 / 18965 | 19 (18) | 1 / 56 |
| Tau Empire | 47 | 17 / 6 / 3 / 13 / 2 / 6 | 49 (47) | 21 | 43 of 47 | 14 (0) | 68 / 258 | 3916 / 25672 | 20 (20) | 33 / 36 |
| Necrons | 31 | 18 / 5 / 0 / 6 / 1 / 0 | 26 (26) | 13 | 22 of 26 | 1 (0) | 103 / 188 | 3562 / 56559 | 18 (18) | 10 / 34 |
| Orks | 40 | 14 / 5 / 1 / 14 / 2 / 4 | 43 (43) | 32 | 32 of 43 | 14 (159) | 57 / 236 | 4972 / 13724 | 19 (18) | 27 / 35 |
| Space Marines | 56 | 14 / 11 / 0 / 24 / 2 / 4 | 55 (55) | 26 | 52 of 55 | 20 (7) | 80 / 185 | 7536 / 48179 | 22 (22) | 16 / 61 |
| Tyranids | 28 | 14 / 4 / 4 / 4 / 1 / 1 | 25 (24) | 8 | 23 of 24 | 0 (0) | 74 / 201 | 5653 / 13775 | 16 (16) | 0 / 41 |

FAILED chaos unit races/chaos/troops/chaos_lord_tgd.whm: TypeError: cannot unpack non-iterable NoneType object
FAILED daemons structure races/daemons/structures/sacrifice_slab.whm: error: bad char in struct format
FAILED daemons structure races/daemons/structures/maledictum.whm: error: bad char in struct format
FAILED eldar structure races/imperial_guard/structures/guard_mechanized_drop_building.whm: not probed
NO FILE eldar races/imperial_guard/structures/guard_mechanized_drop_building.whm
FAILED guard unit races/imperial_guard/troops/commissar_cadet.whm: TypeError: decoding to str: need a bytes-like object, NoneType found
FAILED guard unit races/imperial_guard/troops/marauder_vigilant.whm: error: bad char in struct format
FAILED inquisition_daemonhunt unit races/inquisition/troops/grey_knight_psyker.whm: TypeError: decoding to str: need a bytes-like object, NoneType found
FAILED inquisition_daemonhunt structure races/sisters/structures/shrine_to_the_emperor.whm: TypeError: decoding to str: need a bytes-like object, NoneType found
FAILED inquisition_daemonhunt structure environment/gameplay/strategic_point_op.whm: not probed
NO FILE inquisition_daemonhunt environment/gameplay/strategic_point_op.whm
FAILED sisters unit races/sisters/troops/lightning_strike.whm: TypeError: decoding to str: need a bytes-like object, NoneType found
FAILED sisters unit races/sisters/troops/sentinel.whm: error: bad char in struct format
FAILED sisters structure races/sisters/structures/shrine_to_the_emperor.whm: TypeError: decoding to str: need a bytes-like object, NoneType found
FAILED tau unit races/tau/troops/malo_gunship.whm: TypeError: decoding to str: need a bytes-like object, NoneType found
FAILED tau unit races/tau/troops/riptide.whm: RuntimeError: Error: Invalid slot name '': name must not be empty.

FAILED orks structure races/orks/structures/waagh_cross_wall.whm: error: bad char in struct format
FAILED tyranids unit races/tyranids/troops/gargoyle.whm: error: bad char in struct format
