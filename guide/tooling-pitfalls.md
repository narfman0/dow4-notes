<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/SKILL.md. Edit the source, then run tools/sync.py. -->

# Tooling pitfalls

- Stock Cpp2IL (2022.1.0-pre-release.21) fails with "Failed to find code
  registration or metadata registration" because the game has ~870k generic
  method entries, over a sanity limit. Fix: clone Cpp2IL at that tag, change
  `mrWords[i] < 0xC_0000` to `0x40_0000` in `LibCpp2IL/BinarySearcher.cs`,
  build with a .NET 9 SDK (`dotnet-install.sh --install-dir <scratch>`, no
  sudo), then run with `--force-binary-path GameAssembly.dll
  --force-metadata-path global-metadata.dat --force-unity-version 6000.3.23f1
  --output-as diffable-cs`. Takes ~12 s and gives every type, field, enum
  value and method signature (no method bodies). Redirect stdin from
  /dev/null or it waits for Enter on failure.
- Stock BepInEx fails for the same reason. The only loader that works is
  "DoW4 BepInEx Pack Be.793" (Nexus mod 2, ~34 MB zip, contains `winhttp.dll`
  and a `dotnet` folder). `BepInEx_linux_x64_5.x.zip` from GitHub is the
  wrong thing: Mono-only and for native Linux games. Extract the pack next to
  `DawnOfWar4.exe` (the inner folder); the first run generates
  `BepInEx/interop` assemblies to compile against.
- To see what a method actually does, run the patched Cpp2IL with
  `--output-as isil` (~20 s, ~850 MB): one text file per type with x86 and
  ISIL per method; `Call <Type.Method>` lines and field offsets (match them
  against `//Field offset` in the diffable-cs dump) are enough to follow logic.
  `scripts/isil_calls.py <Type.txt> <max lines> <method>...` prints just those lines.
  Unity engine calls (`SetActive`, `set_enabled`, ...) go through a pointer and show as a bare `Call 0` or `Call rax`, so a search by name
  finds no caller and proves nothing: take the pointer from the method's `Disassembly:` block (`call qword ptr [188DF5180h]` is
  `GameObject.SetActive` in build 27447005) and `grep -rl` that address over the dump.
- Interop assemblies add a managed-array convenience overload for methods
  with array parameters, so `AccessTools.Method` throws AmbiguousMatch;
  pick the overload without a managed array parameter.
- Before patching any method read its first instructions in the ISIL dump (`Disassembly:` block): short jumps
  in the first ~14 bytes do not survive the detour and the method crashes when next called, on whichever
  branch jumps first, so it can pass on one map and die on another (hunting one: `references/balance-arena.md`). Example:
  `plugin/FactionList.cs` `Arm`. The dump gives no instruction sizes, so settle a close case from the bytes: search
  `GameAssembly.dll` for the opening's byte pattern (one match) and read the offset of the first jump; 14 or more is safe.
  A checking script that prints "ok" with 0 instructions read has checked nothing: make it print the count.
- Before hooking the "same" method on two game classes, compare their addresses in the il2dump list
  (`<scratch>/il2dump/out/addr.pickle`, VA -> names): the linker folds identical code, so one native function
  can serve several classes and a second Harmony patch would put two detours on it. Hook one class and decide
  by instance data. Seen: the SpaceMarine, AdeptusMechanicus and Necron resource brokers share every income
  handler (only `Plan` is per class); the hook's `__instance` may then be any of the three, read base fields only.
  Resource brokers audited in `dow4-factions/docs/resources.md` (pack.json `resource`, `plugin/Resource.cs`).
- Method addresses (neither diffable-cs nor ISIL has them): DoW-study's `scripts/il2cpp-dump`
  links the `LibCpp2IL.dll` in the BepInEx pack's `BepInEx/core` (already carries the sanity-limit
  patch); built against `dow4-mods/ref/core` on net9.0 it lists ~298k methods in 4 s and names ~23 %
  of ISIL's unresolved `Call 0x...`. ~110k methods share addresses (folded), so a name from an address
  can be wrong. Its Ghidra step (untyped pseudo-C) is optional; ask before installing Ghidra.
- Combat rules: `~/workspace/dow4-decomp` (local only): `spec/*.md` first, then `read.py`; settle floats/constants with its `tools/{od.sh,fc.py,xref.py}`.
- The game's ~17 command-line flags are only read when the `CommandLineArguments` feature flag is on
  (probably off in retail), like the dead `-debugport`.
- "Can the game do X for our objects?": before building an own version, look for the game's own service. List types with
  `ilspycmd <interop dll> -l c`, read the signatures (`-t <Type>`), `grep -rl` the ISIL dump for its callers, then read one
  stock asset that uses it with UnityPy (`read_typetree()` on the Material shows shader slots, keywords and colours). That
  order found live building recolouring where the notes said a texture baker would be needed.
- For quick static answers, run `strings` on `global-metadata.dat`. Lines
  under ~110 chars are identifiers; the long lines are the string-literal
  blob, so `grep -o` with bounded context or the output floods.
- Scene and scenario names: `strings` on `catalog_*.bin`.
- Under Proton, BepInEx needs launch option
  `WINEDLLOVERRIDES="winhttp=n,b" %command%`.
