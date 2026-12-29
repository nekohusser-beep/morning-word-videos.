# Hell long, audio-only fix (Nov 28 2026, Neko: "constant whining sound... take that out")
Video picture is byte-for-byte the same (muxed with -c:v copy). Voice stems are the same files. Only the music bed changed.

## What was removed
- Sustained sine layer at 880, 932.33 and 1318.5 Hz (a semitone apart, so it beat and whined) that ran from 0:00 to 5:47.
- Sustained shimmer at 1760, 2217.5 and 2637 Hz that ran from 5:47 to the end.
- Pad low-pass moved from 1400 Hz to 700 Hz so no upper partials ring.
## What was kept
Low drone, heartbeat, boom hits, riser into the turn, pad, bells on keys / risen / amen, voice ducking, KJV words untouched.

## Measured (prominence of each tone above its neighbours in the spectrum, dB; over 8 dB is audible as a whine)
| window | tone | old | new |
|---|---|---|---|
| 1:00 | 880 Hz | 11.8 | 2.7 |
| 1:00 | 932 Hz | 13.1 | -3.1 |
| 5:00 | 880 / 932 / 1318 Hz | 12.5 / 15.3 / 8.5 | -1.7 / 1.8 / -2.0 |
| 6:40 | 1760 / 2217 / 2637 Hz | 11.4 / 18.0 / 18.3 | 3.8 / 1.4 / 0.0 |
(The 880 Hz reading at 6:40 in the new file is the intended bell on the word "keys", a 2.6 s decay, not a sustained tone.)
Loudness of the new file: see proof-long-v2.md (-14 LUFS, true peak under -1 dB).

## Please check
1. Listen for any remaining constant high tone from 0:00 to the end.
2. Speech is fully clear and nothing was lost (word-for-word check re-run on the new audio: PASS, proof-long-v2.md check 8).
3. Everything else as before (A to H): nothing visual changed.
Files: long-review-480p-v2.mp4 (480p copy with the new audio), final-audio-v2.mp3 (audio only), proof-long-v2.md.
