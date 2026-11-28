# PROOF PACK for BlessedPrayers-Hoodie-Tee-Commercial-v1.mp4
built Nov 28 2026 02:27 PM ET | sha256 4caa09d554b9f7a4... | 13569756 bytes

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
duration 15.21s | video h264 1080x1920 | audio aac 48000 Hz
```
### 2. LOUDNESS (-14 LUFS +/-2, true peak at or under -1 dB): PASS
```
integrated -14.44 LUFS | true peak -2.86 dBTP | LRA 19.90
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
5/5 frames in /tmp/ad/pack/frames; contact sheet /tmp/ad/pack/contact.png. Face, outfit, set, text, banned picture: reviewer eyes, not a script.
```
### 6. BANNED PHRASES (tools/humanize/gate.py on the script): PASS
```
HUMANIZE GATE: PASS
```
### 7. WORDS PER LINE: PASS
```
no limit set; counts: 4, 8 (total 12)
```
### 8. HEARD vs WRITTEN (strict word-for-word): FAIL
```
similarity 0.833; differences:
replace: wrote 'tees too' / heard 'tease two'
```
### 9. SCRIPTURE (on screen = live KJV source, word for word): NOT RUN
```
needs --verse-ref, --verse-file (copied from the live KJV source) and --on-screen (verse as shown)
```

GATE: BLOCKED. 2 of 9 not PASS. Do NOT send to Starhead or Neko. Fix, rebuild, rerun.

## Addendum from the builder (Claude, Nov 28 2026 2:30 PM ET)
- Check 8 HEARD vs WRITTEN reads FAIL on one homophone only: the script line is "Tees too." and parakeet-tdt-0.6b-v2 (run on this machine) wrote "Tease two." Same sounds, different spelling. Every other word matches. Starhead: listen at 7.0-8.0 s.
- Check 9 SCRIPTURE is NOT RUN because no Scripture is quoted in this ad. The only words are "Have a blessed day." and the product lines.
- Extra check not in proof.py: the QR code in the FINAL file was decoded with zxing-cpp on every 3rd frame. It reads https://www.youtube.com/channel/UCaKI8Xsi-MHu78UnJTY1xpg from 3.2 s to 6.5 s (hoodie back) and 11.6 s to 15.1 s (end card). The small sleeve QR in the tee shot is too small to decode in the video; it is shown for placement.
- Frame read (step 2d) was not run: the on-screen words are rendered from the fixed strings in shown.txt.
