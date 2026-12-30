# PROOF PACK for v3_3-Daniel-Day-One.mp4
built Dec 29 2026 05:44 PM ET | sha256 ef0076d57230734b... | 61723392 bytes

| # | Check | Result |
|---|---|---|
| 1 | FILE (has video and audio, vertical, longer than 1s) | **PASS** |
| 2 | LOUDNESS (-14 LUFS +/-0.5, true peak at or under -1 dB) | **PASS** |
| 3 | BLACK FRAMES (none in the middle of the video) | **PASS** |
| 4 | SILENT GAPS (no full-mix silence of 1 s or more) | **PASS** |
| 5 | FRAMES (first, quarter, middle, three-quarter, last saved for the reviewer to LOOK at) | **PASS** |
| 6 | BANNED PHRASES (tools/humanize/gate.py on the script) | **PASS** |
| 7 | WORDS PER LINE | **PASS** |
| 8 | HEARD vs WRITTEN (strict word-for-word) | **FAIL** |
| 9 | SCRIPTURE on screen vs KJV source (daniel) | **PASS** |
| 10 | SCRIPTURE spoken vs KJV source (daniel) | **FAIL** |

## Raw evidence
### 1. FILE (has video and audio, vertical, longer than 1s): PASS
```
duration 72.50s | video h264 1080x1920 | audio aac 48000 Hz
```
### 2. LOUDNESS (-14 LUFS +/-0.5, true peak at or under -1 dB): PASS
```
integrated -14.05 LUFS | true peak -1.4 dBTP | LRA 2.60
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
5/5 frames in qc/proof_daniel/frames; contact sheet qc/proof_daniel/contact.png. Face, outfit, set, text, banned picture: reviewer eyes, not a script.
```
### 6. BANNED PHRASES (tools/humanize/gate.py on the script): PASS
```
HUMANIZE GATE: PASS
```
### 7. WORDS PER LINE: PASS
```
no limit set; counts: 208 (total 208)
```
### 8. HEARD vs WRITTEN (strict word-for-word): FAIL
```
similarity 0.998; differences:
insert: wrote '' / heard 'priests'
```
### 9. SCRIPTURE on screen vs KJV source (daniel): PASS
```
source line: fear not daniel for from the first day that thou didst set thine heart to understand and to chasten thyself before thy god thy words were heard and i am come for thy words but the prince of the kingdom of persia withstood me one and twenty days but lo michael one of the chief princes came to help me
identical
```
### 10. SCRIPTURE spoken vs KJV source (daniel): FAIL
```
ok 34/34 words 'fear not daniel for from the...'; BROKEN 21/26 words 'but the prince of the kingdom...'
```

GATE: BLOCKED. 2 of 10 not PASS. Do NOT send to Starhead or Neko. Fix, rebuild, rerun.
