# PROOF PACK for v5_2-The-Wife-Store.mp4
built Dec 29 2026 09:02 PM ET | sha256 358d8a85b4901f76... | 42199238 bytes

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
| 9 | SCRIPTURE on screen vs KJV source (wife5) | **PASS** |
| 10 | SCRIPTURE spoken vs KJV source (wife5) | **PASS** |

## Raw evidence
### 1. FILE (has video and audio, vertical, longer than 1s): PASS
```
duration 72.17s | video h264 1080x1920 | audio aac 48000 Hz
```
### 2. LOUDNESS (-14 LUFS +/-0.5, true peak at or under -1 dB): PASS
```
integrated -14.0 LUFS | true peak -1.35 dBTP | LRA 3.40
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
5/5 frames in qc/proof_wife5/frames; contact sheet qc/proof_wife5/contact.png. Face, outfit, set, text, banned picture: reviewer eyes, not a script.
```
### 6. BANNED PHRASES (tools/humanize/gate.py on the script): PASS
```
HUMANIZE GATE: PASS
```
### 7. WORDS PER LINE: PASS
```
no limit set; counts: 218 (total 218)
```
### 8. HEARD vs WRITTEN (strict word-for-word): PASS
```
similarity 1.000; identical after punctuation and case are removed
```
### 9. SCRIPTURE on screen vs KJV source (wife5): PASS
```
source line: who can find a virtuous woman for her price is far above rubies a prudent wife is from the lord husbands love your wives even as christ also loved the church and gave himself for it
identical
```
### 10. SCRIPTURE spoken vs KJV source (wife5): PASS
```
ok 13/13 words 'who can find a virtuous woman...'; ok 7/7 words 'a prudent wife is from the...'; ok 16/16 words 'husbands love your wives even as...'
```

GATE: PASS (10 of 10). Send to Starhead with the spec.
