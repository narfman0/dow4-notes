<!-- Copy of ~/workspace/dow4-chaos/docs/stage1-notes.md. Edit the source, then run tools/sync.py. -->

# Stage 1 notes: how the model tables were made

Working notes for whoever reviews the first art build (stage 3). Everything here was decided from names in a
survey of the source files (mesh names, clip names, the models' motion tables); nothing was converted or looked at.
`pack/sources.json` is the table to edit; `pack/mapping.json` is generated from it.

## What each donor piece is drawn as

| Donor piece (puppet id stem) | Pack model | Source model | Loadout | Certainty |
|---|---|---|---|---|
| `infiltrat` | `cultist` | `cultist` | pistol and sword | names are clear |
| `intercessor` | `chaos_marine` | `chaos_space_marine_melooo` | bolter, horned helmet | taken from the model's own visibility table |
| `eradic` | `havoc` | `chaos_space_marine_melooo` | lascannon | same table |
| `intercessor_pyreblaster` (the Infernus squad's puppet) | `plague_marine` | `plague_marine` | flamer | guess: which pad/backpack/calf pieces belong together |
| `asintercessor` | `berzerker` | `khorne_bezerker` | axe and pistol, no banner | names are clear |
| `asintjumppack` | `raptor` | `raptor_codex` | chainsword and pistol | guess: chest and cloth pieces |
| `bladeguard` | `possessed` | `possessed_chaos_marine` | claw right, tentacle left, mutant head | guess: one of eight mutation sets |
| `eliminator` | `noise_marine` | `noise_marine` | sonic blaster | guess: right pad and chest pieces |
| `terminator` | `terminator` | `chaos_terminator_kekoulis` | combi-bolter and power fist | guess: every unnamed body part kept |
| `outrider` | `biker` | `chaos_bike` | twin bolters | guess: bike parts are named box/cylinder/gengon |
| `intercessorsgt`, `eradicsgt`, `infiltratsgt` | `aspiring_champion` | `aspiring_champion` | power sword and pistol | names are clear; every clip is borrowed |
| `asintercessorsgt` | `berzerker_champion` | `berzerker_champion` | power axe and pistol | small guess (trophy racks off) |
| `asintjumppacksgt` | `raptor_champion` | `aspiring_champion_raptor` | chainsword and pistol | names are clear; most clips borrowed, no death clip |
| `eliminatorsgt` | `noise_champion` | `noise_marine_champion` | power sword and pistol | small guess (mask and second cloth off) |
| `dreadnoughtrdm` | `dreadnought` | `chaos_dreadnought` | plain hull, left claw, right autocannon | guess: right shoulder under the gun |
| `invictor` | `defiler` | `defiler_codex` | autocannon and heavy flamer | taken from the model's own visibility table |
| `gladiator_reaper` | `predator` | `chaos_predator_codex` | autocannon turret, heavy bolter sponsons, hatch closed | guess: bare hull out of 118 meshes |
| `gladiator_valiant` | `vindicator` | `chaos_vindicator` | bare hull | guess: bare hull out of 97 meshes |
| `repulsorexec` | `land_raider` | `chaos_land_raider_codex` | bare hull, lascannon sponsons | guess: bare hull out of 97 meshes |
| `primarch` | `daemon_prince` | `daemonprince` | everything | one look only |
| `termcptuniq` | `lord` | `chaos_lord_terminator` | undivided set, power sword, combi-bolter | weakest guess: 127-mesh kit |
| `chflibruniq` | `sorcerer` | `chaos_sorcerer` | staff and pistol | names are clear |
| `chaplainuniq` | `apostle` | `chaos_icon_bearer` | chain sword, pistol, icon on the back | same kit as `chaos_marine`, by analogy |
| `phoboscptuniq` | `champion` | `chaos_lord_khorne` | axe and pistol | names are clear |
| `hq` | `bld_hq` | `desecrated_stronghold` | tier 1 | names are clear |
| `production1` | `bld_temple` | `chaos_temple` | everything | |
| `production2` | `bld_machine_pit` | `machine_pit` | everything | |
| `production3` | `bld_daemon_pit` | `greater_sacrificial_circle` | everything | |
| `researchcenter` | `bld_circle` | `sacrificial_circle` | everything | |
| `redeployment` | `bld_warpgate` | `warpgate` | everything | |
| `listeningpost` s1 / s2 / s3 | `bld_listening_post`, `_2`, `_3` | `listening_post` | base / + level 2 parts / everything | guess: which parts each level shows |
| `powergenerator` | `bld_generator` | `plasma_generator` | everything | |
| `powernode` | `bld_power_node` | `thermo_plasma_generator` | everything | stand-in |
| `turretsmall` (and its lascannon upgrade) | `bld_turret`, `bld_turret_missile` | `chaos_icon` | gun housing / + missile tubes | names are clear |
| `turretlarge` | `bld_tower` | `tower_of_destruction` | everything | stand-in: a fortress tower as the bunker |
| `droppod` | `bld_dreadclaw` | `assault_pod` | pod and doors, no exhausts | guess: door pose in the idle clip |

## Things the tables rely on

- Heights are metres for the exported loadout, since the plugin scales the model's bind-pose bounds to `height`.
  Only `chaos_marine`, `havoc` and `defiler` are computed from measured bounds (source units x 1.22 for infantry:
  the kit's helmet top sits at 2.05, the donor Intercessor is 2.57 m). All others are estimates and need the bounds
  printed by the model build.
- A mapping clip that is not in the built model leaves the unit frozen, so `--clips` lists exactly the mapping's
  clips and every borrowed clip was checked against the lender model's own clip list (several clips the source
  files refer to do not exist in the lender, e.g. the sergeant's `die_1`).
- Base-game building models carry a `<mesh>_shadow` copy of every mesh (shadow volumes). The building entries list
  the real meshes with `--show` and pass `--allparts 0` so those copies are never exported.
- Buildings without an idle clip use `--clips none` (an option value cannot be empty in `args`).
- Tanks have no move clip: the tread clips animate one side each.
- A model with no firing clip plays its melee clips when the donor shoots (`possessed`, `daemon_prince`).

## Known mismatches

- The donor's Bladeguard twin is named Chosen but drawn as Possessed Marines.
- The Intercessor squad's flamer upgrade model uses the same puppet id as the Infernus squad
  (`spm_intercessor_pyreblaster`), so a squad member carrying that upgrade is probably drawn as a Plague Marine.
- The Last Stand-only puppet `tls_vehicle_spm_primarch_lion` is not covered, and Last Stand unit ids keep donor names.
