# Faster testing for Dawn of War IV mods

How to spend less time looking at loading screens while you build a mod. Written for anyone with a BepInEx plugin project; none of our
own tools are needed. Game build 27447005 (Patch 2), December 2026. Later patches may move things.

**In short**

1. Ask first whether the question needs the game at all. Rules of your own can be tested in a second without it.
2. If it does, cut the start: no logos, no shader warmup, no 60 fps cap while loading, no assembly preload.
3. Run the match at game speed 5 when you only need the logs.

## 1. Test without the game what does not need it

The game's combat cannot be run on its own. It is compiled into the game, and one function (`Game.SetupBattle`) creates the battle
together with its graphics. But a mod often adds rules around the fight: rosters, experience, injuries, prices, unlocks, campaign turns.
Those can live in an ordinary .NET project.

- Give that project **no reference** to the game, Unity or BepInEx. If it does not compile without them, the split is not clean.
- Pass data in and out as files or plain classes: a roster into the fight, a result out of it.
- Put a rough stand-in behind the same result type as the real fight, so whole campaigns can be played.
- Use a fixed seed, so a surprising campaign can be played again.
- Your plugin then only translates between those files and the game.

A working example is `core/` in [dow4-necromunda](https://github.com/narfman0/dow4-necromunda) (needs a .NET SDK, not the game):

```
tools/core.sh test data/roster.json
tools/core.sh balance data/roster.json 1000 12
```

What it saved us, on one PC:

| | In the game | Rules only |
|---|---|---|
| One fight | 155-172 s from launch to closed game | 0.1 s |
| A campaign of 12 fights | about 33 min (calculated, one launch per fight) | 0.1 s |
| 1,000 campaigns | about 23 days (calculated) | 1.4 s |

The first thing it showed: with our first numbers one side owned the whole map in 99 % of the campaigns.

**What it cannot tell you:** anything about a real fight. Our stand-in knows no map, cover, movement or weapon ranges and has not been
matched to the game. Weapons, health, looks and crashes still need a real start.

## 2. Cut the start

Where the time went in a normal start on our PC, about 190 s from launch to battle:

| What | Time | Remedy |
|---|---|---|
| BepInEx loads every interop assembly in advance | 43 s (under Proton) | setting, below |
| Filling the unit pools, one step per frame | 35 s | lift the 60 fps cap |
| Logos | 13 s | skip them |
| Shader warmup | 9 s | switch it off |

With all of this, a second and slower-loading setup reached a small battle in 95-110 s. The two figures come from different PCs, so
their difference is not the saving; we have not measured the same PC both ways.

### The BepInEx setting

In `BepInEx/config/BepInEx.cfg`:

```ini
PreloadIL2CPPInteropAssemblies = false
```

Assemblies are then loaded when first used. We have seen no harm from it.

### The plugin

Loading advances one step per frame, so the game's 60 fps limit is what much of the waiting consists of. The game sets the limit again
several times during the start, so it has to be lifted repeatedly.

```csharp
using System;
using BepInEx;
using BepInEx.Unity.IL2CPP;
using HarmonyLib;
using UnityEngine;

namespace FastStart
{
    [BepInPlugin("example.dow4.faststart", "Fast Start", "1.0.0")]
    public sealed class Plugin : BasePlugin
    {
        static bool _inBattle, _logosDone;
        static float _next;

        public override void Load()
        {
            var h = new Harmony("example.dow4.faststart");
            h.Patch(AccessTools.Method(typeof(Code.ShaderWarmup.ShaderWarmupControl), "ProvideTask"),
                prefix: new HarmonyMethod(typeof(Plugin), nameof(NoWarmup)));
            h.Patch(AccessTools.Method(typeof(KingArt.GameLib.Game), "FinalizeGameStart"),
                postfix: new HarmonyMethod(typeof(Plugin), nameof(BattleStarted)));
            // a per-frame hook without adding a MonoBehaviour of our own
            var tick = Type.GetType("KingArt.GameCore.Internal.ApplicationUpdater.ApplicationUpdateBehaviour, KingArt.GameCore.Internal");
            h.Patch(AccessTools.Method(tick, "Update"), postfix: new HarmonyMethod(typeof(Plugin), nameof(Tick)));
        }

        public static void NoWarmup(Code.ShaderWarmup.ShaderWarmupControl __instance) => __instance._shouldPrewarmShaders = false;

        public static void BattleStarted()
        {
            _inBattle = true;
            Application.targetFrameRate = 60; // or whatever you play with
            Application.backgroundLoadingPriority = ThreadPriority.BelowNormal;
        }

        public static void Tick()
        {
            if (_inBattle) return;
            if (QualitySettings.vSyncCount != 0) QualitySettings.vSyncCount = 0;
            if (Application.targetFrameRate != -1) Application.targetFrameRate = -1;
            Application.backgroundLoadingPriority = ThreadPriority.High;
            if (_logosDone || Time.realtimeSinceStartup < _next) return;
            _next = Time.realtimeSinceStartup + 0.25f;
            var logos = UnityEngine.Object.FindObjectOfType<Assets.Code.UI.com.kingart.dow.ui.Views.SplashScreenView>(true);
            if (logos == null || logos.ViewModel == null) return;
            logos.ViewModel.Skip = true;
            _logosDone = true;
        }
    }
}
```

These are the tweaks our test driver uses in every run, cut down to one file. This short version has been compiled against the game's
interop assemblies but not run by itself. It speeds up the first battle after a launch. The first seconds of that battle may stutter,
because the shaders are not warmed up. Leave the plugin out for normal play and for multiplayer, where we have not tried it.

## 3. Run the match faster

The game has speed steps of its own: 0.1, 0.5, 0.7, 0.8, 0.9, 1, 1.25, 2 and 5. Set one through its time service once the battle runs, and
check it now and then, because the game puts its own back at the start of a battle:

```csharp
var time = KingArt.GameCore.ServiceLocator.GetService<KingArt.TimeScale.ITimeScaleManager>();
time.SetTimeIndex(8); // 8 = speed 5; look the step up in time.PossibleTimeScales
```

Do not expect a real 5x: the simulation does at most one tick (1/16 s) per frame. We measured about 3.8x early in a match and 2x late in
one. Compare runs by game time, not by the clock on the wall. Use speed 1 for screenshots and cutscenes.

## 4. Start and stop by script

Most of the gain comes from not sitting there. [AutoPlay](https://github.com/narfman0/dow4-custom-maps/tree/main/AutoPlay) (MIT) reads
`BepInEx/autoplay/request.json` at launch, starts a map, takes screenshots, writes every spawn to a table and closes the game:

```json
{"scenario": "HiveCity_Manufactorum_HiveCity_Skirmish_4P_01", "seconds": 120, "shotEvery": 20, "untilFinished": true, "fast": true, "speed": 5}
```

Without that file it does nothing.

## Traps

- **A run that never started can look like a result.** `Player.log` is left over from the previous launch. Check its time first.
- **Old test settings stay behind.** Another plugin's leftover options spawned foreign units into one of our tests. List what was spawned
  before you trust a result.
- **Change one thing at a time**, and run once without your plugin before you hunt a crash inside it.
- **Rerun a fast match that stalls.** Late in 2 of 12 matches at speed 5 the game stopped advancing; both were fine on the second try. We do
  not know why.
- **Test in a copy of the game folder**, with BepInEx in the copy, so your own installation stays playable.

## Not tried yet

Starting the game once and repeating the fight in it. The game's code has `RestartScenario` and `RestartMission`. That would save the launch
for every fight after the first. If you get it to work, please open an issue.

---

Unofficial. Not affiliated with Games Workshop, KING Art or Deep Silver. The code on this page is MIT licensed, like the repositories it comes
from. Corrections and your own timings are welcome as issues.
