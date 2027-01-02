<!-- Copy of ~/.hermes/skills/software-development/dow4-modding/references/cutscene-audio.md. Edit the source, then run tools/sync.py. -->

# Sound for cutscenes and films

Working code: `~/workspace/dow4-summoning/tools/{extract_audio,arrival_mix,audio_pick}.py`, `mixcheck.sh`. Results hold game audio: local only.

## Where the sounds are

- The game ships about 27,700 `AudioClip`s, all in plain bundles of `Addressables/Base` under 220 MB. UnityPy
  (`~/.cache/unitypy-venv`) decodes them (`AudioClip.read().samples`), hundreds in seconds. Index of names, lengths and bundles:
  `dow4-summoning/assets/audioclips.tsv`; grep it instead of scanning again.
- Names: `sfx_Impact_Explosion_*`, `sfx_Impact_Melee_StompVehicle_on_Stone_*` (giant steps), `sfx_abi_*`, `sfx_strat_*`,
  `sfx_destruction_*`, `amb_*`, `atmo_<biome>_<day|night>_base`, score `<fac>_theme-*`.
- Pack voices: `dow4-<race>/out/audio/speech/<unit>/<event>/*.ogg`. File names say nothing: transcribe them with Speaches on srv.
- The game's own dialogue clips measure about -21 LUFS (17 sampled).

## Playing own sound in a mission (works, `dow4-campaign/film/Sound.cs`, how-to in its `docs/last-dawn.md`)

- One finished mix per cutscene, decoded with NVorbis on a worker thread, `AudioClip.Create` + `SetData` in one-second pieces, on an own
  `AudioSource` (`spatialBlend` 0). `AudioManager.Mixer.FindMatchingGroups("")` gives the groups: `Cutscene_Settings` plays 1:1,
  `VO_Dialog_Settings` comes out about 15 dB quieter than the file (so do the game's own lines).
- Hush the game during a cutscene: `SetFloat` on `Music_Settings_Volume`, `InGameSFX_Settings_Volume`, `Atmo_Settings_Volume`,
  `VO_Gameplay_Settings_Volume`, `VO_Dialog_Settings_Volume`; read the old values first and put them back.
- Follow the picture's clock by `AudioSource.pitch` (3 % at most) and jump only when far off for long: seeking at every hitch repeats words.
  Start when the first frames run evenly; loading light and set at a film's start stutters for about a second.
- Never key anything by a timeline's SUID: every kind of build (normal, scenes, play, live) numbers them differently. Use the name.
- The master volume is multiplied into each category and the sandbox runs at 0 on purpose: a recording of a test run is pure silence.
  `dow4-campaign/tools/hear.sh` (needs `RUN=<name>`) puts only the named run on a silent sink, turns its mixer up and records it. The sandbox
  is shared: never touch a game without checking that it is your own run.
- Voices: Qwen3-TTS 1.7B on the CPU of `ryza`, about 5 s per second of speech in batches of at most 64 words (longer ones ran out of 11 GB).
  Do not install it on srv. Its speaker embedding rates different people 0.92-0.98 alike: useless to compare voices, use pitch.

## Unit voices for a pack without recorded speech

Working example: `dow4-votann/voices/` (`cast.py` descriptions, `lines.json` texts, `speak.py` cast/choose/lines/check/index/report).
560 lines in 14 sets took about 80 minutes, retries included.

- `DTYPE=bfloat16` on a CPU with avx512_bf16 speaks at about real time (12 threads, 160 words per batch, 18 GB in use in all); float32 took 2.5 s per second of speech in one
  small test. Do not set `HF_HUB_OFFLINE`: the tokenizer loader asks the hub and dies.
- VoiceDesign turns "shouts", "roars", "manic", "loud" and exclamation marks into 300-400 Hz screaming, also for a "deep bass". Write
  "raised, chesty voice, low-pitched, without screaming", use full stops in the clip's text, make 4-6 takes and choose by measured pitch.
- Give every voice a wanted pitch and choose the calm clip nearest to it, shout about 1.5 times, hurt about 1.1 times: that keeps voices apart.
- Whisper on srv answers one request at a time, about 2.3 s each: ask the second recogniser only when the first heard other words. Judge
  homophones (sights/sites, hole/whole, ours/hours) by a table, not by speaking the line again. 97 % of the lines were right at the first take.
- Besides words check: cut off at the end, a hole over 1 s, words per second, pitch far from the set's median (the voice slipped).
- **Send the owner a listening sample as soon as a pack's voices exist**, before the release asks for it: the checks above prove words and pitch, never whether a voice fits, and no worker or reviewer has ears.
  One mp3 of about a minute: per set one selection line and one attack line, then announcer, buildings and creature sounds; 0.45 s between lines of a set, 1.1 s between sets (ffmpeg `aresample=44100,apad=pad_dur=..` per
  input, then `concat`). Run it through `volumedetect` and the recogniser first. In the message: the order of the voices, which line the recogniser misheard, that you cannot judge the tone, and "name the voice that does not fit".
  Generated speech lies in `<pack>/out/audio/speech/<set>/<event>/NN_*.ogg`, its texts in `voices/lines.json`.
- The plugin looks for the event first, then for the voice: a small commander set with a second set behind it changes voice in the middle of
  a match for every event it lacks. Give it at least one line for each event.

## Proving that the game plays the mix

1. `film.log` lines (`sound of <film>`, `talk <name>`, `ends: N jumps`) prove only that playback was started. Record with `hear.sh` and look at
   the level first (10 s steps): digital silence means the volume, not the player.
2. Compare in 2 s windows by normalised cross-correlation, each window searched around the start time from the log. One gain or difference
   over a whole film is meaningless: a few milliseconds of drift make two identical signals look unrelated.
3. Compare with the installed `build/sound/<mission id>/*.ogg`, not `build/sound/wav/`: talk names repeat between missions (`offer`, `taken`)
   and the last mission mixed overwrites the others' stems.
4. Good = cutscene windows over 0.9 at 0 dB with little beside them; talk about 0.75-0.8, because the battle goes on at the same level.
5. A film changed after its mix is reported when the mission is installed (`SOUND IS OUT OF STEP`): mix that film again.

Words: `tools/linecheck.py` on the bare lines, then `tools/mixcheck.py` on the mix, which hears each line with and without the bed. A line lost
only in the mix is a level or timing fault: lower steady place effects under speech, move whispers behind a blow. It takes over ten
minutes for all films: run it in the background, and again for every film remixed since. The recogniser trips over invented names; ask the
owner about those instead of speaking them again.

## Mixing without ears

- Take event times from the source, not by eye: strike dice, timeline constants, foot and weapon joints of the `.tyrm` clip.
- Find the score's hit spacing first, then trim the picture so that two hits land on two events.
- Check numbers: loudness about -12 to -14 LUFS, peak under -1 dB, level rise at each hit (steps 5-12 dB), speech recogniser on the full mix.
- First mix was crushed (-9 LUFS, range 2 LU): lower the beds (portal, hum, music), do not raise the hits.
- Ducking effects under a roar hides the blow that lands during it: duck only under spoken lines.
- 0.1 s of near silence before a big hit makes it land. Cut it into the finished mix, or the reverb fills it.
- CLAP scores were useful for shortlisting effects, useless for judging a finished mix. Say plainly that nobody has listened yet.
