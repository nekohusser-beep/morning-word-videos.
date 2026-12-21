# CURRENT WAY (Dec 16 2026, Neko: "look at which ones got the most views and make them in that style", "I don't want to repeat over and over same pictures")
Two looks, taken from the best performers on the channel that day:
- MORNING = "Morning prayer for divine favor" (Fo3Afmh5nWU, 1,700 views): golden moving footage, every word on screen, the spoken word lit gold, a full prayer.
- NIGHT = "Psalm 91:1 Bible verse for sleep" (rA180i1cg_E, 951 views): near black, candle gold, serif words arriving as they are said, quiet rain underneath.
Order of every video: pain question, the verse (KJV word for word), the reference, one personal line (mornings), the prayer with its words on screen, the close. 32 to 49 seconds.
RULE: no clip is used twice in a batch and no clip from an earlier batch comes back. `clips_*.json` lists what is used up; the old 12 morning and 11 night loops are retired.

Steps: 1) scripts in week_<date>.py, humanize gate PASS. 2) mkeps2.py writes eps. 3) voicecheck.py PASS. 4) footage: pexels-portrait.yml (names|paths) to temp branches, look at the sheets, pick, write clips json.
5) build2.py <ep> <clips json> <footage dir> <out> (`--still 1.5,6` for a look, `--audio-only` for sound). 6) transcribe.yml on all the audio: every word must match, timing within about 0.3 s; align/<id>.json fixes a drifted phrase.
7) cards2.py writes queue/ready cards; push; card-tags.yml runs IQ Vid; feeder.yml sends them to YouTube, TikTok and Instagram.

---
# Daily Verse Shorts (Neko, Nov 17 2026)
BLESSED MORNING = 5:00 AM ET, ends "Have a blessed day."
REST IN THE WORD = 7:30 PM ET, ends pointing to the KJV audio Bible readings (Psalms sleep reading, link in description).
Free: Pexels portrait footage (Chrome fetch of file URLs -> fetch-branch.yml temp branch tmp-nature2-1117), Kokoro am_michael, KJV text from aruljohn/Bible-kjv.
Build: KOKORO_DIR=<dir with kokoro-v1.0.onnx + voices-v1.0.bin> python3 build.py eps/<ep>.json <footage dir> <out.mp4>
Rules: KJV word-exact on screen, prayer ends in Jesus' name, no prayer requests, closer "Type amen, and send this to ...".
Footage list (m-* morning, n-* night): lake, birds, forest, waterfall, eagle / stars, moon, lake, ocean, candle. Skip n-lake1 (person on dock).

## Voice check (Nov 26 2026, after "goest" went out sounding like "ghost")
- Before building or queueing ANY new card: `KOKORO_DIR=<model dir> python3 tools/daily-verse/voicecheck.py`. It prints how the voice will sound out every word nobody has reviewed. FAIL = read the sounds, then `--accept` the right ones or add a fix.
- Fixes live in build.py `FIX` as SOUNDS (phonemes), never as a respelling. The verse on screen and in the description is never touched. Respelling makes it worse ("go-est" is read as letters).
- Prove every new fix by ear-machine, not Whisper: voice the line, 16 kHz mono wav into the repo, run phonemes.yml, read the phones from the draft release `inbox` (asset phones-<run>.json). Whisper writes the word it expects and hid all five Bible-word errors.
- Fixed so far: goest, hast, strengtheneth, Zephaniah, commune (verb), wind down, tear them down, live like, use the time, read slowly.
- A card that is already scheduled in Buffer keeps its old file until the post's video link is set again (same link with ?v=2 forces Buffer to fetch the new file; check durationMs changed).

## Morning = night formula (Neko, Dec 2 2026: "do the same with the daytime ones")
Night cards win (Restless Tonight Ps 62:1 860, Night Ps 56:3 540, Ps 42:8 428) and mornings lag (37-172) because the night card opens on the viewer's pain and the title leads with it; the morning card opened on "Good morning." (frame-1 greeting) under a generic "Good Morning Bible Verse" title.
- Title: "<Pain question>? Morning Prayer for Today | <ref> KJV" (or "... Morning Prayer for Fear / Anxiety / Strength / Before Work / Guidance"). IQ Vid Dec 3: "morning prayer for today" 208K views/day landing on the top 10.
- Description line 1 = the pain line, no "Good morning."
- Script: no greeting. The opener is the tension, spoken and big on screen (batch.py / week_dec18.py fixed Dec 3). Cards Dec 5-24 were rendered before this fix and still say "Good morning." aloud; re-render them through the Starhead gate to apply it.
