<!-- Copy of ~/workspace/dow4-campaign/docs/tests.md. Edit the source, then run tools/sync.py. -->

# Sandbox runs, 2026-12-25 and 26

On `ai`, no window, fast start, game speed 5 (really 1.5 to 4.7). Results in `~/dow4-test/runs/<run>`.
`play` builds add a scripted test army, because nobody is playing; everything else in the mission is as shipped.

| Run | What | Result |
|---|---|---|
| p6-m01 | mission 1, test army destroys kannon and base | Victory at 5:07: scouts, kannon reward, warboss scene, outro |
| b1-m02 | mission 2, three ordinary squads a minute as a stand-in for a modest player | Victory at 8:49, all 7 waves, 14 squads left |
| p6-m02 | mission 2, test army sent to the squig pens (before the last waves were cut) | pens reward and Onager arrive; headquarters lost at 7:26 |
| p7-m02 | same, waves partly cut, base left without defenders | headquarters lost at 6:27 |
| p7-m03 | mission 3, resonators destroyed, Void Dragon killed in the open by five Knights and an Onager | Victory at 7:26 |
| c3-ashes | campaign screen opened, campaign started from code (nobody clicked Start Campaign), each mission ended by a test trigger; before mission 2's Gorkanaut wave was trimmed | 1, Continue, 2, Continue, 3, Continue, then the game's credits |
| l1-m01 | headquarters removed | Defeat |
| s2-m01, s2-m02, s3-m03 | cutscenes at normal speed | [pictures](img/campaign.jpg) |

The sandbox lacks a map set the menu preloads (Army Painter); AutoPlay skips that preload there.

## Learned

- The skirmish AI is no stand-in for a player in a campaign mission: it builds Datasmiths and little else.
- "Nothing happens" at the end of mission 3 was the boss winning. AutoPlay now logs the members of every script group.
- A won mission could still be lost while its outro played. The compiler switches the defeat off for closing scenes.
