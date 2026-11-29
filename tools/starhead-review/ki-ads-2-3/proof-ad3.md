# PROOF PACK for KingdomImpact-Ad3-ThatsMyHoodie-v1.mp4
built Nov 28 2026 11:36 PM ET | sha256 1145d057a59b53a8... | 33039242 bytes

| # | Check | Result |
|---|---|---|
| 1 | FILE (has video and audio, vertical, longer than 1s) | **PASS** |
| 2 | LOUDNESS (-14 LUFS +/-2, true peak at or under -1 dB) | **PASS** |
| 3 | BLACK FRAMES (none in the middle of the video) | **PASS** |
| 4 | SILENT GAPS (no full-mix silence of 1 s or more) | **PASS** |
| 5 | FRAMES (first, quarter, middle, three-quarter, last saved for the reviewer to LOOK at) | **PASS** |
| 6 | BANNED PHRASES (tools/humanize/gate.py on the script) | **FAIL** |
| 7 | WORDS PER LINE | **PASS** |
| 8 | HEARD vs WRITTEN (strict word-for-word) | **PASS** |
| 9 | SCRIPTURE (on screen = live KJV source, word for word) | **NOT RUN** |

## Raw evidence
### 1. FILE (has video and audio, vertical, longer than 1s): PASS
```
duration 23.63s | video h264 1080x1920 | audio aac 48000 Hz
```
### 2. LOUDNESS (-14 LUFS +/-2, true peak at or under -1 dB): PASS
```
integrated -14.67 LUFS | true peak -3.81 dBTP | LRA 7.10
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
5/5 frames in /tmp/kiad/ad3/proof/frames; contact sheet /tmp/kiad/ad3/proof/contact.png. Face, outfit, set, text, banned picture: reviewer eyes, not a script.
```
### 6. BANNED PHRASES (tools/humanize/gate.py on the script): FAIL
```
HUMANIZE GATE: FAIL
- TELL (rhythm): sentences all about 4 words; vary them

Fix: rewrite with the humanizer skill (tools/content-skills/ootto/skills/humanizer/SKILL.md), keep every fact, never touch Scripture, re-run until PASS.
```
### 7. WORDS PER LINE: PASS
```
no limit set; counts: 5, 3, 10, 4, 8, 7, 1 (total 38)
```
### 8. HEARD vs WRITTEN (strict word-for-word): PASS
```
similarity 1.000; identical after punctuation and case are removed
```
### 9. SCRIPTURE (on screen = live KJV source, word for word): NOT RUN
```
needs --verse-ref, --verse-file (copied from the live KJV source) and --on-screen (verse as shown)
```

GATE: BLOCKED. 2 of 9 not PASS. Do NOT send to Starhead or Neko. Fix, rebuild, rerun.
