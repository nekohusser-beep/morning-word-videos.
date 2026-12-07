# BP-Weapons v2: Claude 1-fps check 4:00-23:55 (Dec 7 2026) on top of Gemini's list

## NEW (not on Gemini's list)
- 2:48-3:00 the wheat clip has a modern farm silo and buildings on the horizon + a blob at 2:58: REPLACE (V30), not regrade.
- 4:58-5:08 Jael drives the peg in DAYLIGHT outside with other women, right after the night tent scene, over "so he died": cut, stretch the night tent close-ups (4:49-4:57).
- 6:31-6:42 Ehud eating at a table with men over "Ehud made him a dagger": wrong beat; move the dagger close-up (new V01) here.
- 7:00-7:02 white water haze behind Ehud (artifact): trim at 6:59.
- 7:28-7:39 Ehud at a door with a crowd behind him over "sends everyone out of the room", ends in a 3 s light blow-out: trim at 7:35.
- 8:10-8:21 generic village with a well over "they waited until ashamed... got a key": weak match; Gemini's key-clip move (to 8:05) covers it.
- 8:22-8:44 the Italian lakeside aerial is used a THIRD time here (22 s): REPLACE (V11).
- 9:56-9:59 3 s of blurred brown hand frames at a cut: trim.
- 10:32-10:42 11 s empty grey landscape hold: REPLACE (V12).
- 10:55-10:56 ghost face in the bottom right of the small waterfall: covered by V13.
- 10:57-11:07 modern stock waterfall: REPLACE (V13).
- 12:46-12:59 13 s torch flame on a black background: REPLACE (V14).
- 13:42-13:48 men sitting with baskets in DAYLIGHT over the night rout: REPLACE (V16).
- 14:35-14:40 modern shepherd in a white shirt on green grass: REPLACE (V18).
- 15:29-15:40 Goliath still: dark box behind the caption at 15:29: redraw caption.
- 16:17-16:27 the modern river-rock clip is here too (Gemini only caught 18:00): REPLACE (V20); 18:00-18:16 is its second use (V21).
- 20:26-20:38 the modern hiker clip is used a SECOND time: REPLACE (V23).
- 21:36-21:45 Jesus carrying the cross with His face toward camera: story-rule break, REPLACE from behind (V24).
- 23:17-23:23 modern man at a pickup truck tailgate (L01, it was planned as the "you today" shot): banned by rule 22.2, REPLACE (V27).
- 23:43-23:55 the modern hills clip is used twice in the ending: REPLACE (V28 + V29).

## Gemini items CHECKED and NOT FOUND
- "king king" 5:59, "locked locks" 7:59, "against against" 22:00: not in the transcript, word timings normal (no double word, no long word). One ear check before cutting.
- 18:41 stray numbers: none read aloud.
- Captions "plain tool" (3:01) and "pole" (22:48) are already right.

## Gemini item CONFIRMED a different way
- 14:12 the VOICE says "wind" (transcript hears "wind came"); the caption already says "win". Fix = re-voice that one line (voice C, free), not the caption.

## Why the QC script missed some of this
qc_extra's duplicate check compares frames, so two DIFFERENT seconds of the same stock clip pass (Italian aerial x3, river rocks x2, hiker x2, modern hills x2). Rule 22.5 fix: a clip-id manifest (clipmap.csv from build_v3.py) checked for repeated source ids.
