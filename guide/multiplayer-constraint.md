<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Multiplayer constraint

Lockstep peer-to-peer: any gameplay or map change must be identical on every
client, private lobbies only. Vanilla caps at 6 slots and the lobby UI has 6
rows; Nexus mod 80 adds slots 7 and 8 at runtime on 3v3 maps. Mod 80
("Dow4Scout", zip in 9900x `~/Downloads`, decompiled with ilspycmd 9.1 to
`scratch/mod80/src`; bundles its own BepInEx, so never unpack it over
ours) works in the lobby, not the map: F5 calls
`ScenarioConfig.AddBattleSlotConfig` for 7/8 on the live scenario, sets
`GameSetupConfig.MaxPlayers/VisibleSlots = 8`, `RefreshSetupSlots()`,
`AssignAIUser`; in battle the host calls `Game.SpawnStructure` for an HQ at
slot 1's camera start +(200,200) / slot 4's -(200,200) and 4 resource
points at fixed offsets. No base template, starter units, hero or turrets
for 7/8, and those offsets fall outside Labyrinth's playable area. It
refuses unless slots 1-6 are exactly 6 playable on 2 teams. Its multiplayer
pieces are the part worth borrowing: `SwitchMultiplayerScenarioAsync`,
hidden-slot `SetUserReadyAsync`, `RequestGameStartAsync`, moving a joined
player into a hidden slot, and its own status panel because
`PartyLobbyViewModel.RefreshPlayerSlots` cannot be made to show rows 7/8.
Its changelog reports runtime-added slot configs vanish over the network.
No mod extends the lobby to 8 real rows; Scheme Picker (open source) shows
lobby rows can be modified.
