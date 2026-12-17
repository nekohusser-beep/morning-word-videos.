# PROOF PACK for hell_long_final.mp4
built Nov 28 2026 09:47 AM ET | sha256 90cdd167386931ce... | 375868001 bytes

| # | Check | Result |
|---|---|---|
| 1 | FILE (has video and audio, landscape, longer than 1s) | **PASS** |
| 2 | LOUDNESS (-14 LUFS +/-2, true peak at or under -1 dB) | **PASS** |
| 3 | BLACK FRAMES (none in the middle of the video) | **PASS** |
| 4 | SILENT GAPS (no full-mix silence of 1 s or more) | **PASS** |
| 5 | FRAMES (first, quarter, middle, three-quarter, last saved for the reviewer to LOOK at) | **PASS** |
| 6 | BANNED PHRASES (tools/humanize/gate.py on the script) | **PASS** |
| 7 | WORDS PER LINE | **PASS** |
| 8 | HEARD vs WRITTEN (strict word-for-word) | **PASS** |
| 9 | SCRIPTURE on screen vs KJV source (19 verses (Acts 17:11 ... 1 Cor 15:55)) | **PASS** |
| 10 | SCRIPTURE spoken vs KJV source (19 verses (Acts 17:11 ... 1 Cor 15:55)) | **PASS** |

## Raw evidence
### 1. FILE (has video and audio, landscape, longer than 1s): PASS
```
duration 483.47s | video h264 1920x1080 | audio aac 48000 Hz
```
### 2. LOUDNESS (-14 LUFS +/-2, true peak at or under -1 dB): PASS
```
integrated -14.19 LUFS | true peak -1.49 dBTP | LRA 2.60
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
5/5 frames in /home/claude/hell3/long/gate/proof/frames; contact sheet /home/claude/hell3/long/gate/proof/contact.png. Face, outfit, set, text, banned picture: reviewer eyes, not a script.
```
### 6. BANNED PHRASES (tools/humanize/gate.py on the script): PASS
```
HUMANIZE GATE: PASS
```
### 7. WORDS PER LINE: PASS
```
no limit set; counts: 33, 27, 23, 29, 3, 15, 14, 31, 3, 22, 12, 22, 3, 25, 28, 5, 25, 21, 3, 16, 11, 19, 5, 18, 44, 19, 3, 17, 24, 4, 13, 12, 23, 4, 40, 54, 22, 36, 4, 24, 24, 18, 20, 5, 15, 12, 4, 69, 18, 3, 25, 37, 15, 5, 23, 10, 25, 3, 16, 40, 19, 4, 12, 5, 35, 59, 26 (total 1303)
```
### 8. HEARD vs WRITTEN (strict word-for-word): PASS
```
similarity 1.000; identical after punctuation and case are removed
```
### 9. SCRIPTURE on screen vs KJV source (19 verses (Acts 17:11 ... 1 Cor 15:55)): PASS
```
source line: these were more noble than those in thessalonica in that they received the word with all readiness of mind and searched the scriptures daily whether those things were so for as jonas was three days and three nights in the whale's belly so shall the son of man be three days and three nights in the heart of the earth when jesus therefore had received the vinegar he said it is finished and he bowed his head and gave up the ghost and when jesus had cried with a loud voice he said father into thy hands i commend my spirit and having said thus he gave up the ghost but this man after he had offered one sacrifice for sins for ever sat down on the right hand of god and jesus said unto him verily i say unto thee to day shalt thou be with me in paradise for thou wilt not leave my soul in hell neither wilt thou suffer thine holy one to see corruption he seeing this before spake of the resurrection of christ that his soul was not left in hell neither his flesh did see corruption whom god hath raised up having loosed the pains of death because it was not possible that he should be holden of it and beside all this between us and you there is a great gulf fixed so that they which would pass from hence to you cannot neither can they pass to us that would come from thence wherefore he saith when he ascended up on high he led captivity captive and gave gifts unto men now that he ascended what is it but that he also descended first into the lower parts of the earth by which also he went and preached unto the spirits in prison and having spoiled principalities and powers he made a shew of them openly triumphing over them in it forasmuch then as the children are partakers of flesh and blood he also himself likewise took part of the same that through death he might destroy him that had the power of death that is the devil and deliver them who through fear of death were all their lifetime subject to bondage i am he that liveth and was dead and behold i am alive for evermore amen and have the keys of hell and of death he is not here but is risen remember how he spake unto you when he was yet in galilee o death where is thy sting o grave where is thy victory
identical
```
### 10. SCRIPTURE spoken vs KJV source (19 verses (Acts 17:11 ... 1 Cor 15:55)): PASS
```
ok 29/29 words 'these were more noble than those...'; ok 31/31 words 'for as jonas was three days...'; ok 22/22 words 'when jesus therefore had received the...'; ok 28/28 words 'and when jesus had cried with...'; ok 21/21 words 'but this man after he had...'; ok 19/19 words 'and jesus said unto him verily...'; ok 19/19 words 'for thou wilt not leave my...'; ok 24/24 words 'he seeing this before spake of...'; ok 23/23 words 'whom god hath raised up having...'; ok 36/36 words 'and beside all this between us...'; ok 18/18 words 'wherefore he saith when he ascended...'; ok 20/20 words 'now that he ascended what is...'; ok 12/12 words 'by which also he went and...'; ok 18/18 words 'and having spoiled principalities and powers...'; ok 37/37 words 'forasmuch then as the children are...'; ok 15/15 words 'and deliver them who through fear...'; ok 25/25 words 'i am he that liveth and...'; ok 19/19 words 'he is not here but is...'; ok 12/12 words 'o death where is thy sting...'
```

GATE: PASS (10 of 10). Send to Starhead with the spec.
