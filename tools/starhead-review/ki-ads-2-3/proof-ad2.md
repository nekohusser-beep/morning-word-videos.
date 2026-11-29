# PROOF PACK for KingdomImpact-Ad2-WhereDidYouGetThat-v2.mp4
built Nov 29 2026 12:15 AM ET | sha256 f93bf8ac3d5cb1e3... | 33338062 bytes

| # | Check | Result |
|---|---|---|
| 1 | FILE (has video and audio, vertical, longer than 1s) | **PASS** |
| 2 | LOUDNESS (-14 LUFS +/-2, true peak at or under -1 dB) | **PASS** |
| 3 | BLACK FRAMES (none in the middle of the video) | **PASS** |
| 4 | SILENT GAPS (no full-mix silence of 1 s or more) | **PASS** |
| 5 | FRAMES (first, quarter, middle, three-quarter, last saved for the reviewer to LOOK at) | **PASS** |
| 6 | BANNED PHRASES (tools/humanize/gate.py on the script) | **FAIL** |
| 7 | WORDS PER LINE | **PASS** |
| 8 | HEARD vs WRITTEN (strict word-for-word) | **FAIL** |
| 9 | SCRIPTURE (on screen = live KJV source, word for word) | **NOT RUN** |

## Raw evidence
### 1. FILE (has video and audio, vertical, longer than 1s): PASS
```
duration 23.17s | video h264 1080x1920 | audio aac 48000 Hz
```
### 2. LOUDNESS (-14 LUFS +/-2, true peak at or under -1 dB): PASS
```
integrated -14.74 LUFS | true peak -3.74 dBTP | LRA 7.10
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
5/5 frames in /tmp/kiad/ad2/proof2/frames; contact sheet /tmp/kiad/ad2/proof2/contact.png. Face, outfit, set, text, banned picture: reviewer eyes, not a script.
```
### 6. BANNED PHRASES (tools/humanize/gate.py on the script): FAIL
```
HUMANIZE GATE: FAIL
- TELL (rhythm): sentences all about 5 words; vary them

Fix: rewrite with the humanizer skill (tools/content-skills/ootto/skills/humanizer/SKILL.md), keep every fact, never touch Scripture, re-run until PASS.
```
### 7. WORDS PER LINE: PASS
```
no limit set; counts: 11, 12, 2, 6, 4, 7 (total 42)
```
### 8. HEARD vs WRITTEN (strict word-for-word): FAIL
```
similarity 0.952; differences:
replace: wrote 'wear' / heard 'where'
replace: wrote 'ten' / heard '10'
```
### 9. SCRIPTURE (on screen = live KJV source, word for word): NOT RUN
```
needs --verse-ref, --verse-file (copied from the live KJV source) and --on-screen (verse as shown)
```

GATE: BLOCKED. 3 of 9 not PASS. Do NOT send to Starhead or Neko. Fix, rebuild, rerun.
