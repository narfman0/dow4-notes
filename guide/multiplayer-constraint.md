<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Multiplayer constraint

Packs are on in private multiplayer lobbies as an experiment (`dow4-factions/plugin/Online.cs`). Players report that online matches work; we measured none: say
exactly that. Test it offline with `[Test] PretendOnline`: `tools/online_lobby.sh` (lobby, popups), `STEPS=L tools/determinism.sh` (battle).

Lockstep via a relay server: gameplay data, the packs being played and maps must be identical on every
client; a pack left loaded from an earlier battle also desyncs. Private lobbies only (the game makes them PUBLIC). Ask before anything signs in online
with his account. Vanilla caps at 6 slots and 6 lobby rows (ours draws 8 in single player).
Network, desync test, slots 7/8: `references/multiplayer-slots.md`.
