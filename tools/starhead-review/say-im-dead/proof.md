# PROOF PACK for v4_1-Say-Im-Dead.mp4
built Dec 29 2026 06:30 PM ET | sha256 e1f3e76dff0ad952... | 42807432 bytes

| # | Check | Result |
|---|---|---|
| 1 | FILE (has video and audio, vertical, longer than 1s) | **PASS** |
| 2 | LOUDNESS (-14 LUFS +/-0.5, true peak at or under -1 dB) | **PASS** |
| 3 | BLACK FRAMES (none in the middle of the video) | **PASS** |
| 4 | SILENT GAPS (no full-mix silence of 1 s or more) | **PASS** |
| 5 | FRAMES (first, quarter, middle, three-quarter, last saved for the reviewer to LOOK at) | **PASS** |
| 6 | BANNED PHRASES (tools/humanize/gate.py on the script) | **PASS** |
| 7 | WORDS PER LINE | **PASS** |
| 8 | HEARD vs WRITTEN (strict word-for-word) | **PASS** |
| 9 | SCRIPTURE on screen vs KJV source (dead4) | **PASS** |
| 10 | SCRIPTURE spoken vs KJV source (dead4) | **PASS** |

## Raw evidence
### 1. FILE (has video and audio, vertical, longer than 1s): PASS
```
duration 65.00s | video h264 1080x1920 | audio aac 48000 Hz
```
### 2. LOUDNESS (-14 LUFS +/-0.5, true peak at or under -1 dB): PASS
```
integrated -14.05 LUFS | true peak -1.41 dBTP | LRA 2.80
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
5/5 frames in qc/proof_dead4/frames; contact sheet qc/proof_dead4/contact.png. Face, outfit, set, text, banned picture: reviewer eyes, not a script.
```
### 6. BANNED PHRASES (tools/humanize/gate.py on the script): PASS
```
HUMANIZE GATE: PASS
```
### 7. WORDS PER LINE: PASS
```
no limit set; counts: 200 (total 200)
```
### 8. HEARD vs WRITTEN (strict word-for-word): PASS
```
similarity 1.000; identical after punctuation and case are removed
```
### 9. SCRIPTURE on screen vs KJV source (dead4): PASS
```
source line: death and life are in the power of the tongue and they that love it shall eat the fruit thereof every idle word that men shall speak they shall give account thereof in the day of judgment
identical
```
### 10. SCRIPTURE spoken vs KJV source (dead4): PASS
```
ok 20/20 words 'death and life are in the...'; ok 17/17 words 'every idle word that men shall...'
```

GATE: PASS (10 of 10). Send to Starhead with the spec.
