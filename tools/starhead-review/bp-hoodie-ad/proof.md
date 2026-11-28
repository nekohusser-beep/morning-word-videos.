# PROOF PACK for BlessedPrayers-Hoodie-Tee-Commercial-v3.mp4
built Nov 28 2026 03:08 PM ET | sha256 51fecd7db0b9014f... | 14007666 bytes

| # | Check | Result |
|---|---|---|
| 1 | FILE (has video and audio, vertical, longer than 1s) | **PASS** |
| 2 | LOUDNESS (-14 LUFS +/-2, true peak at or under -1 dB) | **PASS** |
| 3 | BLACK FRAMES (none in the middle of the video) | **PASS** |
| 4 | SILENT GAPS (no full-mix silence of 1 s or more) | **PASS** |
| 5 | FRAMES (first, quarter, middle, three-quarter, last saved for the reviewer to LOOK at) | **PASS** |
| 6 | BANNED PHRASES (tools/humanize/gate.py on the script) | **PASS** |
| 7 | WORDS PER LINE | **PASS** |
| 8 | HEARD vs WRITTEN (strict word-for-word) | **FAIL** |
| 9 | SCRIPTURE (on screen = live KJV source, word for word) | **NOT RUN** |

## Raw evidence
### 1. FILE (has video and audio, vertical, longer than 1s): PASS
```
duration 15.15s | video h264 1080x1920 | audio aac 48000 Hz
```
### 2. LOUDNESS (-14 LUFS +/-2, true peak at or under -1 dB): PASS
```
integrated -14.29 LUFS | true peak -2.81 dBTP | LRA 20.20
```
### 3. BLACK FRAMES (none in the middle of the video): PASS
```
none found (blackdetect d=0.2 pic_th=0.98; start/end fades ignored: 0)
```
### 4. SILENT GAPS (no full-mix silence of 1 s or more): PASS
```
none found (silencedetect -50 dB, 1 s). A voice dropout under a music bed is NOT caught here; that is the heard-vs-written check.
```
### 5. FRAMES (first, quarter, middle, three-quarter, last saved for the reviewer to LOOK at): PASS
```
5/5 frames in /tmp/ad/pack3/frames; contact sheet /tmp/ad/pack3/contact.png. Face, outfit, set, text, banned picture: reviewer eyes, not a script.
```
### 6. BANNED PHRASES (tools/humanize/gate.py on the script): PASS
```
HUMANIZE GATE: PASS
```
### 7. WORDS PER LINE: PASS
```
no limit set; counts: 4, 9 (total 13)
```
### 8. HEARD vs WRITTEN (strict word-for-word): FAIL
```
similarity 0.846; differences:
replace: wrote 'tees too' / heard 't's two'
```
### 9. SCRIPTURE (on screen = live KJV source, word for word): NOT RUN
```
needs --verse-ref, --verse-file (copied from the live KJV source) and --on-screen (verse as shown)
```

GATE: BLOCKED. 2 of 9 not PASS. Do NOT send to Starhead or Neko. Fix, rebuild, rerun.

## Addendum from the builder (Claude, Nov 28 2026 3:14 PM ET, file v3)
- Check 8 HEARD vs WRITTEN reads FAIL on one homophone only: script "Tees too.", parakeet-tdt-0.6b-v2 wrote "T's two." on the mix and "Tease 2." on the raw clip. Same sounds. Every other word matches.
- Check 9 SCRIPTURE is NOT RUN: no Scripture is quoted in this ad.
- v3 = v2 with a new tee shot (Neko 2:52 PM: QR on the bottom right of the tee front, no sleeve code). Timing proof from the final frames is in timing-v3.txt: cuts at frames 96, 196, 346; captions on frames 0-91, 99-190, 200-339, so no caption touches a cut; darkest frame mean 74.4 (no black frame); QR decodes on every frame of 96-195 and 346-453.
- The end card text block moved up (lowest line now ends near y=1465 of 1920) to clear the Instagram and TikTok buttons, from your Round 2 note.
