<!-- Copy of ~/workspace/dow4-necromunda/docs/release-readme.md. Edit the source, then run tools/sync.py. -->

# Gang campaign for Dawn of War IV, @VERSION@

An unofficial, single-player fan mod. Early proof of concept.

You need your own copy of the game (build 27447005) and the DoW4 BepInEx Pack (Nexus Mods, mod 2). Unpack this zip into the
folder that holds `DawnOfWar4.exe`, so that its `BepInEx` folder joins the one already there.

1. In the main menu press **F7** and choose one of four gangs.
2. Spend levels under Perks, buy weapons and armour under Gear, hire, pay the medic.
3. **Pick a fight**, choose a rival, press Fight. Your crew waits for your orders, the rivals come to you.
4. After the battle go back to the main menu: the losses, experience and money appear by themselves.

**F6** pauses and resumes a fight; orders given while paused are carried out afterwards. A fight also pauses at its start and when one
of yours falls. Keys and both pauses can be changed in `BepInEx/config/narfman0.dow4.gang.cfg`.

The campaign is saved with the game's own saves, in the folder `DoW4Gang`, with the last five turns beside it. Delete
`campaign.json` there to start again. Leaving a battle early changes nothing: that fight can be picked again.

Known limits: one battlefield, no saving during a battle, numbers balanced by simulation only.

Known fault: during a fight the game can put a stock body in place of a fighter with a grenade launcher. Kills still count, but
that fighter may lose the extra health from levels and armour until the fight is over.

Not affiliated with or endorsed by Games Workshop, KING Art or Deep Silver. Holds no game files. Code: MIT.
